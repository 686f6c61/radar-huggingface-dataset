# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B realizada por el usuario karwin7664 mediante la tecnica propietaria VTQ 1.0 (Volta Tensor-Core Lattice Quantization), disenada especificamente para GPUs NVIDIA Volta (sm_70, como la Tesla V100 y la Titan V). El modelo base es un transformer MoE con 40 capas troncales, dimension oculta de 2048, 256 expertos enrutados de los cuales 8 estan activos mas 1 experto compartido, y una dimension de feed-forward de 512 por experto. Los pesos completos declarados en el Hub suman 56.376.690.560 parametros.

La build incorpora una adaptacion al coreano mediante KO-LoRA (m=0.15) aplicada sobre las proyecciones densas cuantizadas en Q8_0, que segun el autor reduce la probabilidad de fuga de tokens extranjeros en 87,7 veces (de 1,9206 % a 0,0219 %). Ademas incluye el drafter MTP oficial de la actualizacion del 7 de diciembre de 2026 de Qwen, embebido en el propio GGUF, lo que habilita decodificacion especulativa sin GPUs adicionales. El resultado es un modelo orientado a inferencia near-lossless en hardware Volta, con un tamano de nucleo de 24,53 GB mas una particion PLE de 11,52 GB residente en RAM del host.

La relevancia de esta ficha radica en que demuestra un camino de cuantizacion alternativo al ecosistema llama.cpp estandar, con tipos de tensor propios (VTQ_T2 a VTQ_T5, IDs 64-69) que requieren el motor VoltaXceed. Para quienes busquen una referencia compatible con llama.cpp, el autor publica una variante Q8_0 separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); cuantizacion VTQ 1.0 sobre GGUF v3 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (sobre 256 enrutados) |
| Longitud de contexto | no disponible (la variante 4.5bpw menciona 128K f16 KV como referencia de VRAM) |
| Tipos de cuantizacion | VTQ_T2, VTQ_T2P5, VTQ_T3, VTQ_T3P5, VTQ_T4, VTQ_T5 (IDs 64-69); esta build usa VTQ_T5 en gate/up y down de expertos MoE, Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en shard PLE y en expertos del MTP |
| Idiomas soportados | ko, en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (3 shards: 00001-of-00003 a 00003-of-00003) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 40 capas troncales, dimension oculta H = 2048, 256 expertos enrutados con 8 activos por token mas 1 experto compartido, y d_ff = 512 por experto. La cuantizacion VTQ 1.0 aplicada por karwin7664 es calibration-free (zero-imatrix) y emplea una receta de dos niveles: VTQ_T5 para gate/up y VTQ_T5 para down en los expertos MoE enrutados, con un SQNR medido de 27,71 dB en ambos casos, lo que situa la calidad en el rango entre Q6_K y Q8_0 (segun el autor, superior a Q5_K_M sin calibrar y un 39,7 % mas pequena que Q8_0 en bloques MoE). Las proyecciones densas se mantienen en Q8_0 sin perdida y los routers en BF16.

La innovacion tecnica principal es el layout de dos capas: bloques de disco GGUF de 128 elementos independientes de fila (capa 1), que se reordenan en tiempo de carga mediante memcpy O(1) a super-tiles Quadpair [M=8 x K=128] compatibles con la instruccion mma.sync.aligned.m8n8k4 de Volta (capa 2), sin staging en SMEM, sin __syncwarp, sin IMUL y con residuo central exacto 0.0f mediante HMMA directa. El entrenamiento del modelo base no se detalla en la informacion disponible; la adaptacion al coreano se realizo mediante KO-LoRA con magnitud m=0.15 sobre proyecciones densas. Se incluye el drafter MTP oficial de Qwen (blk.40) con vocabulario de borrador de 64K que preserva Hangul, y opcionalmente puede combinarse con el drafter auxiliar DMTP-v3 o DFlash2-B16 en una V100 adicional.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento multi-paso y decodificacion especulativa mediante el drafter MTP embebido.
- Soporte de peticiones estructuradas JSON y GBNF, que segun el autor pasan sin alteracion a traves del language guard.
- Guardia de idioma (--lang-guard auto) que bloquea fugas de tokens CJK no deseadas: 0/15 fugas reportadas.
- Adaptacion especifica al coreano con reduccion de fuga de tokens extranjeros de 87,7x.
- Compatibilidad con servidor HTTP estilo OpenAI y Ollama (endpoints_compatible en los tags).
- Capacidad de ejecucion en configuraciones multi-GPU con TP+EP y VRAM asimetrica gracias al layout sliceable.

## Casos de uso

- Atencion al cliente en coreano: el modelo incorpora KO-LoRA y language guard, lo que permite desplegar un chatbot multi-turno en coreano sin fugas de tokens en otros idiomas, con contexto gestionado por el motor VoltaXceed.
- Generacion de codigo y respuestas estructuradas: el soporte de JSON y GBNF permite integrar el modelo en pipelines que requieren salida parseable, como extraccion de datos o generacion de configuraciones.
- Despliegue en infraestructura Volta existente: organizaciones con Tesla V100-16GB o V100-32GB pueden ejecutar un modelo de 35B MoE near-lossless en 2x V100-16GB (24,53 GB de nucleo + 11,52 GB de PLE en RAM), reutilizando hardware que no soporta las arquitecturas mas recientes.
- Servicio de inferencia con throughput alto: el drafter MTP embebido alcanza hasta 663,5 tok/s en 2x V100-SXM2-16GB con TP-2 y DFlash2-B16, adecuado para servir cargas conversacionales con baja latencia.
- Traduccion y asistencia multilingue ko/en/zh: el modelo cubre los tres idiomas declarados y el language guard evita contaminacion cruzada en entornos donde se mezclan prompts en distintos idiomas.
- Investigacion en cuantizacion: la escalera de 7 niveles VTQ (2.2 a 5.1 bpw) con SQNR medido permite estudiar el compromiso entre tamano y calidad en hardware Volta, comparando recetas de expertos gate/up y down.
- Entornos con VRAM limitada y RAM amplia: la particion PLE de 11,52 GB en RAM del host permite ejecutar el modelo en 1x V100-32GB o 2x V100-16GB, reduciendo el coste de GPU frente a la referencia Q8_0 que requiere 38,13 GB.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| SQNR expertos MoE (gate/up) | 27,71 dB | VTQ_T5, esta build |
| SQNR expertos MoE (down) | 27,71 dB | VTQ_T5, esta build |
| Throughput especulativo | hasta 663,5 tok/s | 2x Tesla V100-SXM2-16GB, TP-2 + DFlash2-B16 |
| Mejora frente a FITQ-5.1bpw | +10 % a +31,7 % | misma configuracion |
| Consumo por tarjeta | 20-25 W menos | frente a FITQ-5.1bpw |
| Reduccion de fuga de tokens extranjeros | 87,7x (1,9206 % a 0,0219 %) | KO-LoRA m=0.15 |
| Fugas CJK con language guard | 0/15 | --lang-guard auto |
| Tamano de nucleo | 24,53 GB (5,48 bpw) | mas 11,52 GB PLE en RAM |
| Reduccion vs Q8_0 en bloques MoE | -39,7 % | VTQ_T5 frente a Q8_0 |

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24,53 GB de nucleo en GPU mas 11,52 GB de PLE en RAM del host (total 36,05 GB efectivos).
- Configuraciones recomendadas por el autor: 2x V100-16GB, 4x V100-16GB o 1x V100-32GB.
- Solo compatible con GPUs NVIDIA Volta (sm_70): Tesla V100 y Titan V. No funciona en Ampere, Ada ni Hopper sin recompilacion del motor, ya que los tipos de tensor VTQ requieren VoltaXceed.
- No cabe en GPUs consumer modernas (RTX 4090, etc.) por la dependencia de sm_70 y de los tipos de tensor propietarios.
- Motor de despliegue: VoltaXceed (obligatorio). Ofrece modo chat interactivo y servidor HTTP compatible con OpenAI y Ollama.
- Opciones de aceleracion: drafter MTP embebido (@embedded), drafter auxiliar DMTP-v3 o DFlash2-B16 en una V100 adicional.
- Throughput estimado: hasta 663,5 tok/s en 2x V100-SXM2-16GB con TP-2 y DFlash2-B16 en modo especulativo lossless.
- Consumo: 20-25 W menos por tarjeta que la build FITQ-5.1bpw equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw | 56,4B totales, MoE 8+1 activos | no disponible | VTQ 1.0, 5,48 bpw, nucleo 24,53 GB | Apache 2.0 | Volta sm_70 (V100) |
| VX-Qwen4-35B-A3B-KO-Q8_0 (misma familia) | 56,4B totales | no disponible | Q8_0, 8,55 bpw, 38,13 GB | Apache 2.0 | Volta, 4x V100-16GB o 2x V100-32GB |
| VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw (misma familia) | 56,4B totales | no disponible | VTQ 4,87 bpw, 21,85 GB | Apache 2.0 | 4x V100-16GB o 1x V100-32GB |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales | no disponible | BF16 original | Apache 2.0 | GPUs de datacenter recientes |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento real frente a modelos de otros autores con la misma tarea.

## Limitaciones y advertencias

- Dependencia total de VoltaXceed: los tipos de tensor VTQ_T2 a VTQ_T5 (IDs 64-69) no son compatibles con llama.cpp estandar ni con la mayoria de motores de inferencia, lo que limita el despliegue a hardware Volta y al motor del autor.
- Solo funciona en GPUs sm_70 (V100, Titan V); no es portable a Ampere, Ada, Hopper ni a GPUs consumer.
- El modelo base esta especializado en ko, en y zh; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- La adaptacion KO-LoRA se aplico solo sobre proyecciones densas Q8_0; el autor reporta reduccion de fugas pero no se han publicado evaluaciones independientes de calidad en coreano.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad ni de MMLU/HumanEval en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de VoltaXceed y de los tipos de tensor propietarios puede condicionar la viabilidad de produccion si el motor no recibe mantenimiento.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha; no hay evidencia de uso en produccion ni validacion por terceros.
- La particion PLE de 11,52 GB en RAM del host exige un servidor con al menos esa cantidad de memoria libre, ademas de la VRAM del nucleo.
- El contexto maximo no se declara explicitamente; la variante 4.5bpw menciona 128K f16 KV, pero no se confirma para esta build.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio VTQ: https://github.com/wjsghk7664/VTQ
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Referencia Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Variante 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- Variante 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw
- Variante 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw
- Variante 3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw
- Variante 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw
- Variante 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw
