# abhinand/Qwen4-35B-A3B-RedShift-5bpw

## Resumen

Qwen4-35B-A3B-RedShift-5bpw es una cuantizacion de tipo EXL3 (5 bits por peso) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario abhinand. El objetivo es permitir ejecutar un modelo MoE de aproximadamente 34.900 millones de parametros totales en una unica GPU de 32 GB, manteniendo una fidelidad respecto al BF16 original superior a la de la release oficial en FP8. La model card describe el checkpoint como "5bpw" en el identificador, aunque el README interno se refiere al mismo producto como RedShift-6bpw; la ficha sigue el identificador del repositorio.

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades image-text-to-text, es decir, acepta imagenes y texto como entrada. La cuantizacion solo afecta a los expertos enrutados del bloque MoE; las capas de atencion, los expertos compartidos, la cabeza `lm_head` y el tower de vision se mantienen en BF16, y se conserva la cabeza MTP (multi-token prediction) oficial en FP8. Esto reduce el peso en GPU a unos 26 GiB y deja margen de VRAM para contexto largo.

La relevancia practica es que permite desplegar un modelo de clase 35B-A3B con ventanas de contexto de 262K a 512K tokens en hardware de consumo profesional (una Radeon AI PRO R9700 de 32 GB), con velocidades de decodificacion de 159-175 tok/s de media y picos de 282 tok/s. La licencia Apache 2.0 facilita el uso comercial, y el autor publica un fork especifico de vLLM para dar soporte al formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, con cabeza MTP |
| Parametros totales | 34.856.643.219 |
| Parametros activos | no disponible |
| Longitud de contexto | 262K (2 secuencias) o 512K (1 secuencia, modo `long_ctx`, sin vision) |
| Tipos de cuantizacion | EXL3 5-6 bpw en expertos enrutados; BF16 en atencion, expertos compartidos, `lm_head` y vision tower; FP8 en cabeza MTP; KV cache FP8 o NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), tamano del repo 52,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 34.900 millones de parametros totales y un subconjunto activo por token (la nomenclatura A3B sugiere del orden de 3.000 millones de parametros activos, aunque el dato exacto no se detalla en la informacion disponible). Incluye un tower de vision para entrada image-text-to-text y una cabeza MTP empleada para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

La innovacion de esta publicacion es la estrategia de cuantizacion: los expertos enrutados se comprimen a 5-6 bits con EXL3, mientras que los componentes sensibles a la precision (atencion, expertos compartidos, `lm_head`, vision tower) permanecen en BF16. Ademas, las embeddings de entrada se mantienen en RAM del host y la tabla PLE (per-layer embedding) de 19,1 GiB se transmite desde disco, lo que libera VRAM para el contexto. El autor reporta una divergencia KL de 0,0195-0,0198 frente a BF16, un 25 % inferior a la release oficial en FP8 (0,0264) y un 14 % inferior a EXL3 5.13bpw de turboderp (0,0230).

## Capacidades

- Generacion de texto y razonamiento general con contexto largo de hasta 262K-512K tokens.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante el tower de vision en BF16.
- Generacion y comprension de codigo, con soporte para tareas de HumanEval y MBPP segun el informe de evaluacion.
- Razonamiento matematico, evaluado en MATH-500 y AIME en el EVAL_REPORT.
- Tool calling y function calling, evaluado con BFCL v3.
- Comprension de documentos y graficos, evaluado con DocVQA y ChartQA.
- Decodificacion especulativa mediante la cabeza MTP oficial en FP8 combinada con un drafter DFlash2 `k=7`.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 262K tokens de contexto se pueden mantener conversaciones multi-turno muy largas o inyectar manuales completos de producto sin truncar, y la velocidad de 159-175 tok/s permite respuestas interactivas.
- Analisis de documentos extensos con imagenes: el pipeline image-text-to-text y el tower de vision en BF16 permiten procesar facturas, informes o graficos junto a texto largo, adecuado para DocVQA y ChartQA.
- Generacion de codigo en produccion: el soporte de tool calling (BFCL v3) y la fidelidad de cuantizacion en tareas de codigo (KL de 0,0132, la mas baja por dominio) lo hacen apto para pipelines de asistencia y revision de codigo.
- Razonamiento matematico asistido: MATH-500 y AIME muestran diferencias no significativas frente a BF16, por lo que sirve para tutoria o resolucion de problemas paso a paso.
- Agentes multi-paso con contexto largo: el modo `long_ctx` de 512K tokens permite mantener el estado completo de un agente que acumula trazas, resultados de herramientas y documentos sin resumir.
- Despliegue en estaciones de trabajo con GPU unica de 32 GB: una Radeon AI PRO R9700 o una GPU Blackwell de 32 GB puede servir el modelo con vision y contexto de 262K, util para prototipos y entornos de investigacion sin cluster.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye un informe de evaluacion con KL por dominio y pruebas pareadas, util como referencia para decidir entre EXL3, FP8, NVFP4 o GGUF.

## Benchmarks y rendimiento

Resultados de calidad de cuantizacion reportados por el autor (divergencia KL frente a BF16, menor es mejor):

| Checkpoint | Tamano en GPU | Cabe en 32 GB | KL vs BF16 | Mismo token top que BF16 |
|---|---:|---|---:|---:|
| RedShift (este modelo) | 26,0 GiB | Si | 0,0198 | 95,2 % |
| EXL3 5.13bpw (turboderp) | 20,7 GiB | Si | 0,0230 | 94,7 % |
| Unsloth UD-Q6_K_XL | ~33 GiB | No | 0,0237 | 94,9 % |
| FP8 oficial (W8A8) | 37,0 GiB | No | 0,0264 | 94,5 % |
| Unsloth UD-Q4_K_XL | ~24 GiB | Si | 0,0308 | 93,9 % |
| RadixArk NVFP4 | 23,8 GiB | Si | 0,0387 | 93,4 % |

Diferencias downstream frente a BF16 (puntos, con IC 95 %): HumanEval +1,2; MBPP -2,5; MATH-500 +3,0; AIME (4 semillas) -2,9; BFCL v3 +0,5; ChartQA -1,0; DocVQA 0,0. Todos los intervalos incluyen cero, por lo que el autor concluye que no hay diferencias estadisticamente significativas.

Rendimiento medido en una AMD Radeon AI PRO R9700:

| Modo | Contexto | Vision | Velocidad |
|---|---|---|---|
| `default` (lossless) | 262K, 2 secuencias (KV FP8) | Si | 2,6K-3,0K prefill; 159 tok/s media en chat, 253 pico; KLD 0,0195 |
| `VLLM_QWEN4_FP8_FAST=1` | 262K, 2 secuencias (KV FP8) | Si | 2,8K-3,3K prefill; 175 tok/s media, 282 pico; KLD 0,0244 |
| `MODE=long_ctx` | 512K, 1 secuencia (KV NVFP4) | No | Contexto completo de 512K en VRAM |

## Requisitos de hardware

- VRAM estimada: unos 26,0 GiB de pesos en GPU en el modo por defecto; 24,4 GiB con `VLLM_QWEN4_FP8_FAST=1`.
- Las embeddings de entrada y la tabla PLE de 19,1 GiB se mantienen en RAM del host o se transmiten desde disco, por lo que se necesita RAM del sistema y almacenamiento rapido adicionales.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB, RDNA4) y GPUs Blackwell de 32 GB (sm_120) segun las etiquetas del repositorio.
- Cabe en GPU de consumo profesional de 32 GB; no cabe en GPUs de 24 GB con contexto completo y vision.
- Despliegue: fork `abhinand5/vllm-redshift` v0.4.0 o posterior; el formato es EXL3 y no es compatible con llama.cpp u Ollama de forma nativa.
- Throughput medido: 2,6K-3,3K tok/s en prefill de 4K, 159-175 tok/s de decodificacion media en chat, picos de 253-282 tok/s y mas de 245 tok/s con 4 streams paralelos.
- El modo `long_ctx` de 512K requiere KV cache en NVFP4 y desactiva la vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Calidad vs BF16 | Disponibilidad |
|---|---|---|---|---|---|
| RedShift 5bpw (este) | 34,9B totales | 262K-512K | Apache 2.0 | KLD 0,0195-0,0198 | Hugging Face, vLLM fork |
| EXL3 5.13bpw (turboderp) | 34,9B totales | no disponible | Apache 2.0 | KLD 0,0230 | Hugging Face |
| FP8 oficial Qwen | 34,9B totales | no disponible | Apache 2.0 | KLD 0,0264 | Hugging Face |
| Unsloth UD-Q6_K_XL | 34,9B totales | no disponible | Apache 2.0 | KLD 0,0237 | Hugging Face, llama.cpp |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; no disponible.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion no lo corrige y puede amplificarlo ligeramente en dominios con KL mas alta (prosa, 0,0273).
- El contexto maximo de 512K solo esta disponible en modo `long_ctx`, con una unica secuencia y sin vision; el modo con vision queda limitado a 262K y dos secuencias.
- La cuantizacion EXL3 requiere un fork especifico de vLLM; no hay soporte nativo en llama.cpp, Ollama ni TGI segun la informacion disponible.
- El identificador del repositorio indica 5bpw mientras el README interno habla de 6bpw; conviene verificar la configuracion exacta antes de desplegar.
- El rendimiento medido corresponde a una unica GPU AMD R9700; el comportamiento en GPUs NVIDIA Blackwell no se cuantifica en la informacion disponible.
- La fidelidad de 95,2 % de coincidencia en el token top implica que aproximadamente 1 de cada 20 predicciones difiere del BF16, relevante en tareas de alta precision.
- Uso comercial permitido por Apache 2.0, pero el modelo base puede tener terminos adicionales que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de vLLM: https://github.com/abhinand5/vllm-redshift
- Informe de evaluacion: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-5bpw/blob/main/EVAL_REPORT.md
- Grafico de Pareto calidad-tamano: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-5bpw/resolve/main/assets/qwen4-redshift-6bpw-pareto-light.png
- Grafico de rendimiento en R9700: https://huggingface.co/abhinand/Qwen4-35B-A3B-RedShift-5bpw/resolve/main/assets/qwen4-redshift-6bpw-r9700-light.png
