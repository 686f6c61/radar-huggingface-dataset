# bRadfordd/qwen4-35b-a3b-p100

## Resumen

Qwen4-35B-A3B en Tesla P100 es un repositorio de medicion y receta de despliegue, no un modelo nuevo ni una recuantizacion propia de los pesos. El autor, bRadfordd, documenta como ejecutar el modelo MoE Qwen4-35B-A3B (desarrollado por Qwen, licencia Apache-2.0) sobre una GPU Tesla P100 de 2016 con 16 GB de HBM2, arquitectura Pascal (sm_60), sin tensor cores ni instrucciones DP4A. El repositorio contiene configuracion de llama.cpp, un parche de kernel y un registro completo de benchmarks.

El modelo base es un transformer de mezcla de expertos (MoE) de 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, segun la nomenclatura A3B. El interes practico del repositorio radica en demostrar que un modelo de 31 GB en cuantizacion UD-IQ4_XS puede servirse en una tarjeta de 16 GB mediante dos supuestos de esparsidad: la tabla de embeddings por capa (11,5 GB, 20 mil millones de parametros de tipo n-gram) se envia a RAM de host por busqueda dispersa, y los expertos de 12 de las 40 capas se ejecutan en CPU.

Es relevante ahora porque documenta con mediciones controladas los cuellos de botella reales del hardware Pascal antiguo en inferencia de modelos MoE modernos, incluyendo el impacto negativo de flash attention en sm_60, la decodificacion especulativa MTP y la gestion de memoria entre VRAM y page cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas, 256 expertos, 8 activos por capa |
| Parametros totales | 35 mil millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3 mil millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens en la configuracion medida (limitado por VRAM, no por el modelo) |
| Tipos de cuantizacion | UD-IQ4_XS (29,83 GiB); se mencionan IQ4_NL, IQ2_S y Q2_0 como alternativas analizadas |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 256 expertos por capa con 8 activos por token, lo que da una relacion de esparsidad de 32:1. La configuracion medida usa 40 capas y una tabla de embeddings por capa de forma [128, 160003584], es decir, filas de 128 pesos que suman 20 mil millones de parametros y 11,5 GB en IQ4_NL. Esta tabla se lee por busqueda dispersa, por lo que el autor la envia a RAM de host con `-ot per_layer_token_embd=CPU`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. El repositorio no aporta datos de entrenamiento: solo documenta el despliegue. La innovacion tecnica destacable es un kernel GEMV con LUT de planos de bits para Q4_K en cc 6.0, portado a `MUL_MAT_ID` (consciente de expertos). En sm_60, `ggml_cuda_dp4a` se convierte en 4 BFE mas 4 XMAD, por lo que las matvec de K-quant quedan limitadas por instrucciones a unos 182-197 GB/s frente a un pico medido de unos 540 GB/s. El kernel transpone cada grupo de 8 pesos a un byte de plano por bit de cuantizacion y sustituye la extraccion de nibbles por una busqueda en tabla de 256 entradas en memoria compartida, con repack in situ sin VRAM adicional.

## Capacidades

- Generacion de texto en ingles, con soporte de razonamiento segun el modelo base (la configuracion medida usa `--reasoning off`).
- Etiquetas think disponibles en el modelo base, desactivadas en la receta de servicio.
- Soporte de plantillas Jinja (`--jinja`), lo que habilita tool calling y function calling si la plantilla del modelo base lo define.
- Razonamiento multi-paso y uso como agente, sujeto a la ventana de contexto configurada de 32k tokens.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Servicio de inferencia en hardware legacy: el repositorio permite poner en produccion un modelo MoE de 35B en una unica Tesla P100 de 16 GB, util para laboratorios con GPUs antiguas que no pueden costear A100 o H100. La configuracion con `--n-cpu-moe 12` y embeddings en host es directamente reutilizable.
- Generacion de texto por lotes en ingles: con 33 tok/s de decodificacion y 493 tok/s de prefill a 2k tokens, es adecuado para tareas de resumen, clasificacion o extraccion sobre prompts cortos y medianos.
- Reproduccion de benchmarks y validacion de kernels: el registro de mediciones con controles (flash attention, tamano de micro-batch, decodificacion especulativa) sirve como referencia para evaluar cambios en llama.cpp sobre Pascal.
- Desarrollo y pruebas de agentes con contexto medio: la ventana de 32k tokens permite cadenas de razonamiento multi-paso, aunque el prefill cae a 62 tok/s a 23,9k tokens, lo que limita prompts muy largos.
- Investigacion en cuantizacion: el analisis del fallo de recuantizacion de la tabla de embeddings (IQ2_S produce 13,1 GB frente a 11,5 GB por el padding de bloques de 256 pesos sobre filas de 128) es material de referencia para quien intente reducir el modelo.
- Entornos de bajo presupuesto energetico: el consumo medido de 60 W sobre 250 W disponibles, sin limitacion termica ni electrica, hace viable el despliegue en nodos con restricciones de potencia.
- Prototipado de tool calling: con plantillas Jinja y contexto de 32k, se puede integrar en pipelines de automatizacion que requieran llamadas a funciones, siempre que se acepte la latencia de prefill documentada.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| Decodificacion (servido) | 33,0-33,5 tok/s |
| Decodificacion (`llama-bench tg64`) | 34,35-34,50 tok/s |
| Prefill a 2k tokens | 492,6 tok/s |
| Prefill a 5,7k (primera / repetida) | 423 / 334 tok/s |
| Prefill a 23,9k | 62,3 tok/s (TTFT de 383 s) |
| VRAM a 32k de contexto, un slot | 15,5 GiB |
| Reloj y potencia | 1328/1328 MHz, 60 W de 250 W |
| Kernel LUT Q4_K (decodificacion) | 29,51 a 32,94 tok/s (+11,6 %) con `--n-cpu-moe 14` |
| Perplejidad con kernel LUT | 5,0777 (identica a cuatro decimales) |

Controles medidos: `-ub 1024` frente a 256 eleva el prefill de 12,7 a 493 tok/s a 2k sin afectar a la decodificacion; flash attention activado degrada el prefill de 493 a 14,1 tok/s y la decodificacion de 34,5 a 6,2 tok/s (35x y 5,6x mas lento); la decodificacion especulativa MTP baja de 31,9 a 18,0 tok/s con 56 % de aceptacion de borradores (-44 %); `--load-mode none` eleva el TTFT de 17 s a 245 s en un host de 31 GB. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 15,5 GiB a 32k de contexto con un slot; el modelo completo en UD-IQ4_XS ocupa 29,83 GiB, por lo que se requiere offload parcial.
- GPU medida: Tesla P100-PCIE-16GB (sm_60, sin tensor cores ni DP4A), CUDA 12.0, driver 580.
- CPU y RAM: Xeon E5-1650 con 31 GB DDR3-1600; se recomiendan 64 GB de RAM para evitar la expulsion del modelo por page cache.
- No cabe en GPUs de consumo de 8-12 GB sin offload agresivo a CPU; la receta esta pensada para una unica P100 de 16 GB.
- Despliegue: llama.cpp (`llama-server`) con `--n-cpu-moe 12`, `-ot per_layer_token_embd=CPU`, `-c 32768`, `-b 2048`, `-ub 1024`, `-np 1`, `-ngl 99`, `--jinja`, `--reasoning off`, `--no-warmup` y `--slot-save-path`.
- Kernel adicional en el repositorio de GitHub para Q4_K en cc 6.0, con repack in situ.
- Latencia y throughput: 33 tok/s de decodificacion y 493 tok/s de prefill a 2k; el prefill cae a 62 tok/s a 24k con TTFT de 383 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta receta) | 35B totales / 3B activos | 32k configurado | 33 tok/s decodificacion, 493 tok/s prefill a 2k en P100 | Apache-2.0 | GGUF en unsloth |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | Segun configuracion | No disponible | Apache-2.0 | Hugging Face |
| Otros MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al mismo modelo base en distintos formatos, ya que la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- El modelo se expulsa a si mismo de la cache: 31 GB de pesos frente a 26 GB de page cache provocan un primer prompt en frio de 23,3 tok/s y 244 s de TTFT, frente a 334 tok/s y 17 s en caliente. En el equipo medido el servidor fue terminado por el OOM killer. Se necesitan 64 GB de RAM; ninguna opcion de linea de comandos sustituye a la memoria.
- La profundidad del prompt degrada el prefill: de 423 a 62 tok/s entre 5,7k y 23,9k tokens.
- La recuantizacion de la tabla de embeddings no funciona: la tabla tiene filas de 128 pesos y los tipos IQ2+/K son superbloques de 256 pesos, por lo que IQ2_S ocupa 82 B por fila (13,1 GB) frente a 72 B (11,5 GB) de IQ4_NL, es decir, mas espacio a menor tasa de bits. Solo un tipo de bloque de 64 pesos (Q2_0, unos 5,8 GB por aritmetica) podria reducirlo, y no esta probado.
- Las mediciones corresponden a una sola tarjeta y una sola cuantizacion; no se trasladan a dos P100 ni a otra mezcla de cuantizaciones.
- El tokenizador del arbol de llama.cpp de noviembre requiere mapear `tokenizer.ggml.pre = "qwen4"` al pre-tokenizador qwen35 con `ignore_merges`.
- Flash attention degrada gravemente el rendimiento en sm_60 y debe permanecer desactivado.
- La decodificacion especulativa MTP reduce el throughput un 44 % en este hardware.
- Idioma limitado al ingles segun la model card; riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos GGUF de terceros (unsloth) deben verificarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bRadfordd/qwen4-35b-a3b-p100
- Codigo, parche de kernel y registro de benchmarks: https://github.com/doteyeso-ops/qwen4-p100
- Pesos GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
