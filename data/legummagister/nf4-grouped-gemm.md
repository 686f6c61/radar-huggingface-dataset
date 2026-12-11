# LegumMagister/nf4-grouped-gemm

## Resumen

`nf4-grouped-gemm` es un kernel de Triton desarrollado por LegumMagister que resuelve un hueco concreto en la inferencia y el entrenamiento de modelos de mezcla de expertos (MoE) cuantizados en 4 bits. Concretamente, implementa una GEMM agrupada que multiplica los tokens de un lote por los expertos de una capa MoE cuyos pesos estan almacenados en el formato NF4 de bitsandbytes, ejecutando todos los expertos en un unico lanzamiento de kernel, de forma analoga a como `torch._grouped_mm` opera con bf16.

El problema que aborda es real: en A100 y H100 no existe un kernel agrupado nativo para NF4. Con `load_in_4bit`, transformers deja los pesos fusionados de los expertos en bf16, y recorrer los expertos uno a uno con bitsandbytes resulta lento. Este kernel almacena los expertos a aproximadamente 4,13 bits por peso (cuatro veces menos memoria que bf16) y los procesa en un solo lanzamiento agrupado, con un camino adaptativo que elige entre el kernel NF4 agrupado (para decodificacion, pocas filas por experto) y una desquantizacion en un solo lanzamiento seguida de `torch._grouped_mm` en bf16 (para prefill y entrenamiento).

No es un modelo de lenguaje, sino una pieza de infraestructura orientada a acelerar modelos MoE cuantizados como Qwen3-30B-A3B o Beam-1.0-501B-A23B. Su relevancia radica en que reduce el coste de memoria de los expertos sin sacrificar el rendimiento en decodificacion, y en que ofrece una ruta de entrenamiento QLoRA con perdidas equivalentes a bitsandbytes y una mejora de throughput medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel de computo (GEMM agrupada) en Triton para capas MoE; no es un modelo neuronal |
| Parametros totales | no disponible (no aplica; es un kernel) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | NF4 de bitsandbytes (4 bits con absmax de 8 bits por cada 64 valores y escala FP32 por cada 256 absmax, doble cuantizacion); entrada en bf16 y fp16 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | Compatible con los bytes NF4 de bitsandbytes; entrada `[E, N, K]` en bf16; salida bf16 |

## Arquitectura y entrenamiento

El repositorio implementa un kernel de Triton con dos rutas internas. En decodificacion (hasta aproximadamente 4 filas por experto) usa un programa por experto, tile en N y particion en K (split-K) con acumulacion atomica en fp32 y sin mapa de tiles. En prefill emplea tiles de 16 a 128 filas de un mismo experto, localizados dentro del kernel mediante busqueda binaria sobre el recuento de tiles por experto, sin sincronizacion con el host. En ambas rutas, cada tile de K de 64 elementos se descomprime y se resuelve por tabla en registros antes de alimentar los tensor cores bf16 mediante `tl.dot`.

El formato de pesos es el NF4 nativo de bitsandbytes: un indice de 4 bits sobre 16 cuantiles de una normal, un absmax de 8 bits por cada 64 valores y una escala FP32 por cada 256 absmax. Las escalas por bloque se precalculan una vez en FP32 exactamente como lo hace bitsandbytes, de modo que `w.dequantize()` es identico bit a bit a `bitsandbytes.functional.dequantize_4bit`. La funcion `nf4_dequantize` realiza un unico lanzamiento de Triton sobre toda la pila empaquetada, con 4096 bytes por programa y la misma aritmetica que el kernel.

No hay datos de entrenamiento en el sentido de un modelo; el entrenamiento relevante es el soporte de QLoRA: `nf4_moe_mm` proporciona el gradiente de la entrada a traves de la misma desquantizacion, manteniendo los pesos NF4 congelados, como en QLoRA. La validacion de correccion compara contra `dequantize_4bit` seguido de matmul bf16 en expertos desiguales y vacios, con N y K no multiplos del tile, entradas bf16 y fp16 y cada caso ejecutado dos veces; el peor error relativo es 3,5e-3 (redondeo bf16) y los valores desquantizados son identicos bit a bit a los de bitsandbytes.

## Capacidades

- GEMM agrupada de tokens por expertos MoE con pesos en NF4, todos los expertos en un unico lanzamiento.
- Ruta adaptativa `nf4_moe_mm`: kernel NF4 agrupado para decodificacion (hasta unas 4 filas por experto) y desquantizacion en un lanzamiento mas `torch._grouped_mm` en bf16 para lotes mayores.
- Desquantizacion completa de la pila de expertos en un solo lanzamiento (`nf4_dequantize`), devolviendo `[E, N, K]` en bf16.
- Soporte de autograd para el gradiente de la entrada (pesos NF4 congelados, estilo QLoRA).
- Compatibilidad bit a bit con el formato NF4 de bitsandbytes para los pesos y las escalas.
- Soporte de expertos desiguales y vacios, y de dimensiones N y K no multiplos del tile.
- Soporte de entradas en bf16 y fp16.
- Distribucion mediante `kernels.get_kernel` de Hugging Face.

## Casos de uso

- Inferencia de modelos MoE cuantizados en 4 bits en A100 y H100: el kernel cubre el hueco entre el bf16 agrupado nativo y el NVFP4 nativo de Blackwell, permitiendo servir modelos como Qwen3-30B-A3B con expertos en NF4 en una sola GPU.
- Decodificacion interactiva de baja latencia: con pocas filas por experto, el kernel agrupado lee solo los pesos de 4 bits de los expertos con tokens y supera en 2 a 7 veces a la alternativa de desquantizar y agrupar, lo que reduce el tiempo por token en generacion.
- Servicio de chat con contexto largo: al mantener los expertos a unos 4,13 bits por peso, se libera memoria para la cache KV y se pueden sostener ventanas de contexto mayores en el mismo hardware.
- Ajuste fino QLoRA de modelos MoE: la ruta de entrenamiento con desquantizacion en un lanzamiento mas GEMM bf16 agrupada reduce el bloque de expertos de 36,3 ms a 23,0 ms por capa y eleva el throughput de 3.870 a 4.390 tokens por segundo en 4x H100 con paralelismo de expertos.
- Integracion en pipelines de transformers con `load_in_4bit`: sustituye el bucle experto a experto por bitsandbytes, que es de 6 a 16 veces mas lento en todos los tamanos medidos.
- Investigacion sobre cuantizacion de MoE: sirve como referencia reproducible para comparar estrategias de desquantizacion, layouts de tensor cores y esquemas de escalas por bloque en hardware Ampere y Hopper.
- Prototipado de kernels: su implementacion con split-K, acumulacion atomica y busqueda binaria de tiles en el kernel es un ejemplo practico para desarrollar variantes tipo Marlin o FLUTE.

## Benchmarks y rendimiento

Medidos en una NVIDIA H100 80GB HBM3 con las formas de experto de Qwen3-30B-A3B (128 expertos, top-8), en milisegundos por proyeccion.

| Proyeccion | Tokens | bf16 agrupado | bnb, experto a experto | Kernel NF4 agrupado | Desempaquetar + agrupar | nf4_moe_mm | nf4_moe_mm fwd+bwd |
|---|---|---|---|---|---|---|---|
| gate_up 128 x 1536 x 2048 | 1 | 0,033 | 0,357 | 0,062 | 0,414 | 0,061 | 0,483 |
| | 8 | 0,116 | 2,251 | 0,263 | 0,502 | 0,263 | 0,766 |
| | 64 | 0,238 | 4,458 | 0,586 | 0,625 | 0,582 | 1,214 |
| | 512 | 0,300 | 5,660 | 1,111 | 0,682 | 0,691 | 1,404 |
| | 4096 | 0,532 | 5,968 | 2,020 | 0,916 | 0,943 | 2,014 |
| down 128 x 2048 x 768 | 1 | 0,022 | 0,384 | 0,044 | 0,217 | 0,045 | 0,271 |
| | 8 | 0,076 | 2,056 | 0,140 | 0,268 | 0,141 | 0,410 |
| | 64 | 0,141 | 4,541 | 0,303 | 0,333 | 0,303 | 0,637 |
| | 512 | 0,165 | 5,650 | 0,578 | 0,362 | 0,360 | 0,729 |
| | 4096 | 0,297 | 5,817 | 1,046 | 0,489 | 0,491 | 1,025 |

Entrenamiento QLoRA con Beam-1.0-501B-A23B en 4x H100, paralelismo de expertos (64 expertos por GPU, unas 512 filas por experto), LoRA r16 en atencion y MLP densos, gradient checkpointing y 4k tokens por GPU:

| Metrica | bitsandbytes | Este formato + desquantizacion en un lanzamiento (+ SwiGLU Triton fusionado) |
|---|---|---|
| Bloque de expertos MoE, forward + recomputo + backward, una capa | 36,3 ms | 23,0 ms (1,58x) |
| Paso de entrenamiento completo, 52 capas | 4,23 s | 3,73 s (1,13x) |
| Throughput | 3.870 tok/s | 4.390 tok/s |
| Memoria pico por GPU | 73,3 GiB | 74,8 GiB (escalas por bloque en bf16) |

Observaciones del autor: en decodificacion (hasta unas 4 filas por experto) el kernel agrupado gana por 2 a 7 veces a desempaquetar y agrupar; en prefill y entrenamiento (32 filas o mas por experto) gana desempaquetar y agrupar, hasta 2,1 veces, porque escribir los pesos bf16 una vez cuesta menos que desempaquetarlos de nuevo por cada tile de filas. El kernel lee pesos a 110-330 GB/s frente a los 3,35 TB/s del H100, por lo que una version estilo Marlin o FLUTE (copias asincronas y layout offline para tensor cores) seria necesaria para ganar en ese rango. Frente a ejecutar bitsandbytes experto a experto, `nf4_moe_mm` es de 6 a 16 veces mas rapido en todos los tamanos.

## Requisitos de hardware

- VRAM: no aplica como modelo; el ahorro es de aproximadamente 4,13 bits por peso de experto frente a bf16, es decir, unas 4 veces menos memoria para el bloque de expertos.
- GPU validadas: NVIDIA H100 80GB HBM3 para los benchmarks; el autor situa el objetivo en A100 y H100, donde no hay NF4 nativo.
- GPU no soportadas de forma nativa: Blackwell dispone de NVFP4 nativo, lo que reduce el interes de esta ruta.
- Cabe en GPU de consumo: no disponible; no se han publicado mediciones en RTX 4090 u otras GPU consumer.
- Despliegue: se obtiene con `kernels.get_kernel("LegumMagister/nf4-grouped-gemm")`; se integra con pesos generados por `bitsandbytes.functional.quantize_4bit` y con el ecosistema transformers.
- Throughput medido en entrenamiento: 4.390 tok/s en 4x H100 con Beam-1.0-501B-A23B.
- Latencia: 0,061 ms por proyeccion gate_up con 1 token y 0,045 ms en down, en H100.

## Comparativa con modelos similares

| Alternativa | Tipo | Cuantizacion | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `torch._grouped_mm` en bf16 | Kernel nativo agrupado | bf16 (16 bits por peso) | Mas rapido en prefill y lotes grandes (0,532 frente a 0,943 ms con 4096 tokens en gate_up); mas lento en decodificacion con 1 token (0,033 frente a 0,061 ms) y usa 4 veces mas memoria | Nativa en PyTorch | Incluida en PyTorch |
| bitsandbytes experto a experto | Bucle de desquantizacion NF4 | NF4 | De 6 a 16 veces mas lento que `nf4_moe_mm` en todos los tamanos (0,357 frente a 0,061 ms con 1 token) | Apache 2.0 | Ampliamente disponible |
| NVFP4 nativo en Blackwell | Kernel nativo de 4 bits | NVFP4 | No disponible en la informacion proporcionada | No disponible | Solo en Blackwell |
| Marlin / FLUTE | Kernels de cuantizacion para tensor cores | 4 bits con layout offline | No medido en este repositorio; el autor los cita como la via para ganar en prefill | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene capacidades cognitivas; es exclusivamente un kernel de computo.
- En prefill y entrenamiento con 32 filas o mas por experto, la ruta del kernel NF4 pierde frente a desempaquetar y agrupar (hasta 2,1 veces), por lo que `nf4_moe_mm` cambia de ruta segun el tamano de lote.
- El ancho de banda de lectura de pesos del kernel (110-330 GB/s) esta muy por debajo de los 3,35 TB/s del H100; sin copias asincronas y layout offline para tensor cores no compite en el rango de prefill.
- La mejora de 1,58x en el bloque de expertos incluye un SwiGLU Triton fusionado que no forma parte de este repositorio; la desquantizacion en un lanzamiento por si sola aporta 1,28x.
- El uso de escalas por bloque en bf16 para ahorrar memoria rompe la equivalencia bit a bit con bitsandbytes; `NF4Weights` las mantiene en FP32 para garantizarla.
- Solo se han publicado mediciones en H100; no hay datos de latencia ni de correccion en A100, RTX 4090 u otras GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su madurez y soporte comunitario son limitados.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre el comportamiento en produccion.
- Al ser un kernel de bajo nivel, errores en los offsets acumulados por experto o en el orden de los tokens pueden producir resultados silenciosamente incorrectos.

## Enlaces

- Hugging Face: https://huggingface.co/LegumMagister/nf4-grouped-gemm
- Tests y benchmarks citados en la model card: `tests/test_and_benchmark.py` del repositorio
- bitsandbytes (formato NF4 y `dequantize_4bit`): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
