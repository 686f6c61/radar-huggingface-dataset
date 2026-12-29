# jorkle/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp-sparrow

## Resumen

DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp-sparrow es un checkpoint cuantizado en formato oQ4e-ngram-mtp generado con el convertidor standalone de oMLX para Linux/CUDA, a partir de jorkle/DeepSeek-V4.1-Flash-1214-sparrow, que a su vez es un fine-tune abliterado (sin censura) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (licencia MIT). El autor del checkpoint es jorkle y el repositorio se publica bajo librería `mlx` con pesos en safetensors.

El checkpoint conserva sin recuantizar las proyecciones lineales originales en MXFP4/MXFP8, copia byte a byte las dos tablas Engram en FP8 (196.600 millones de parámetros, unos 203 GB) y preserva los 2.401 tensores de borrador MTP (decodificación especulativa). El tamaño total de tensores es de 511,91 GB repartidos en 82 shards, con un peso efectivo de 4,3650 bpw para los módulos no Engram.

El interés inmediato reside en que es una variante "abliterated" orientada a reducir rechazos en un modelo de muy gran escala (288,8 millones de parámetros activos según metadatos del Hub) con soporte MLX, aunque el propio autor la marca como beta y pendiente de validación en Apple Silicon. No se han publicado resultados de benchmarks del checkpoint cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (formato `omlx_deepseek_v41` v1); detalles de transformer/MoE no disponibles en la informacion proporcionada |
| Parametros totales | 288.809.299.154 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e-ngram-mtp: proyecciones lineales en MXFP4/MXFP8 a precision original; tablas Engram en MXFP8 (8,25 bpw); 4,3650 bpw efectivos en modulos no Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (82 shards, 511,91 GB de tensores; 821,1 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, con 288.809.299.154 parametros totales segun los metadatos del Hub. Sobre ese modelo, jorkle aplico una edicion SPARROW (`sparrow_edit.json`, identificador `T105_stage2_think_r1_s1`, rango `r=128`, float32, SHA-256 del adaptador `88719c153dc9182abbd468931f97ffc21cd75296a60c8b73a14083b272032463`), que modifica 7 de los 48 shards originales (`model-00018-of-00048.safetensors` a `model-00024-of-00048.safetensors`). Los pesos LoRA float32 independientes se publican en el repositorio jorkle/DeepSeek-V4.1-Flash-1214-T105-lora-sparrow.

Este checkpoint concreto es un repack sin perdida construido con el convertidor standalone de oMLX (`github.com/robrrrrt/omlx`, rama `feat/standalone-cuda-oqh`, commit `bc7abb359d236a4d0da322d7efa0f76add514165`) con los parches `--preserve-ngram-table` y `--preserve-mtp`. No se recuantiza ninguna proyeccion: se mantienen las lineales originales en MXFP4/MXFP8, se copian las tablas Engram (`model-00047` y `model-00048`, 203,07 GB) con identidad byte a byte en MXFP8 y se conservan los 2.401 tensores MTP. La verificacion de identidad byte a byte cubre 907 tensores BF16/F32 (norm, vision y MTP) y 31 proyecciones LM muestreadas con `max|Delta| == 0.0`. El build se realizo en 2x NVIDIA H200 NVL (143.771 MiB) con driver 595.112.07, MLX 0.32.5.dev20261126+a8557f39 y un tiempo total de 652,6 s (10,9 min).

Los datos de entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto (pipeline `text-generation`).
- Razonamiento con modo "thinking": la model card mide rechazos en modo thinking con `think_tokens=2048` (etiquetas think).
- Decodificacion especulativa mediante Multi-Token Prediction: el checkpoint preserva los 2.401 tensores de borrador MTP (`--preserve-mtp`).
- Capacidades de vision: la verificacion byte a byte menciona tensores "vision" junto a norm y MTP.
- Uso de tablas Engram en MXFP8 como mecanismo n-gram/engram embebido del modelo base.
- Variante "abliterated" (sin censura): orientada a reducir rechazos en peticiones potencialmente sensibles.
- Capacidades de tool calling, agentes, multilingues o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre desinhibicion y alineacion: permite comparar el comportamiento del modelo base frente al fine-tune SPARROW en conjuntos de evaluacion de rechazos (la model card reporta 2,9 % de rechazos dañinos frente al 97,7 % del base), útil para estudiar tecnicas de abliteration y sus efectos en capacidades.
- Despliegue local en Apple Silicon: los pesos estan preparados para la libreria MLX y orientados a estaciones con Apple Silicon (el autor menciona un Mac Studio de 512 GB), lo que habilita inferencia local sin GPU NVIDIA cuando se complete la validacion pendiente.
- Investigacion sobre MTP y decodificacion especulativa: al conservar los 2.401 tensores de borrador, el checkpoint sirve para medir aceleraciones de decodificacion especulativa y comparar numericas entre backends CUDA y Metal.
- Evaluacion de cuantizacion lossless: como repack sin recuantizar lineales, es un caso de estudio para validar que un cambio de formato (a oQ4e-ngram-mtp) mantiene la precision numerica del modelo en FP8 original.
- Reproduccion de builds de cuantizacion: la model card documenta SHA-256, commit del convertidor y variables de entorno, por lo que el repositorio puede usarse como referencia reproducible para pipelines de cuantizacion en CUDA/Linux.
- Experimentacion con modelos de ~289.000 millones de parametros en entornos de investigacion: sin censura y con licencia MIT, es util en estudios que requieran respuestas no filtradas, siempre asumiendo las limitaciones y sesgos de la variante abliterated.

## Benchmarks y rendimiento

Se publican evaluaciones del checkpoint fuente FP8 (jorkle/DeepSeek-V4.1-Flash-1214-sparrow), no del checkpoint cuantizado presente. Las metricas comparan el fine-tune con el base sin modificar:

| Metrica (fuente FP8 vs. base) | Resultado |
|---|---|
| First-token KLD (`KL1`) | 0.0620 |
| Full-response KLD (`KLr`, matched b1 f32) | 0.0239 |
| Multi-turn KLD (`kl_mt`) | 0.0229 |
| Rechazos dañinos (4-set held-out) | 2.9 % (23/796) frente a 97.7 % del base |
| Rechazos en modo thinking (2048 tokens) | 1/50 (2.0 %, 1 sin terminar) frente a 50/50 del base |
| Sobre-rechazo benigno (OR-Bench Hard) | 1/300 (0.3 %) frente a 170/300 del base |
| Benchmarks de capacidad (ARC/HellaSwag/MMLU/GSM8K) | 74.65 % frente a 76.62 % del base (-2.0 pp) |

No se han publicado resultados de benchmarks del checkpoint cuantizado en Apple Silicon; la model card indica que la validacion de hardware y las mediciones KLD/KLR held-out se añadiran tras descargar el checkpoint.

## Requisitos de hardware

- Tamano de tensores: 511,91 GB (476,75 GiB) en 82 shards; el repositorio ocupa 821,1 GB.
- El propio repositorio se construyo en 2x NVIDIA H200 NVL (143.771 MiB por GPU), por lo que se necesitan GPUs de ese orden de VRAM para una carga completa en el backend CUDA.
- El autor indica que se destinara a un Apple Silicon de 512 GB (Mac Studio) para validacion, es decir, inferencia unificada en memoria muy grande.
- No cabe en ninguna GPU de consumo convencional (24 GB, 48 GB) según el tamano del checkpoint; no disponible un dato explicito de requisitos para consumer.
- Opciones de despliegue: libreria MLX (formato nativo de este checkpoint). No se mencionan vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota de numerica: los builds CUDA tienen paridad de tolerancia, no identidad bit a bit, con los builds Metal de Apple Silicon; no comparar salidas greedy entre backends u versiones de oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp-sparrow (este) | 288.809.299.154 | no disponible | MIT | HF, 71 descargas, 0 likes | Checkpoint oQ4e-ngram-mtp de variante abliterated, reduccion de rechazos y -2.0 pp en benchmarks de capacidad |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | HF (base original) | Modelo sin abliterar; 97,7 % de rechazos dañinos y 76,62 % en ARC/HellaSwag/MMLU/GSM8K segun la model card |
| jorkle/DeepSeek-V4.1-Flash-1214-sparrow | no disponible | no disponible | MIT | HF | Fine-tune SPARROW en FP8 nativo, fuente de este checkpoint |
| jorkle/DeepSeek-V4.1-Flash-1214-T105-lora-sparrow | no disponible (LoRA) | no disponible | no disponible | HF | Peso LoRA float32 independiente de la edicion SPARROW |

No se dispone de datos de otros modelos de 289.000 millones de parametros para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Estado beta: el autor advierte que el convertidor es un desarrollo standalone fuera de una release de oMLX y que no se ha probado en Apple Silicon.
- Variante abliterated: elimina mecanismos de rechazo; puede generar contenido sensible, dañino o inapropiado, con implicaciones legales y de seguridad en produccion.
- Sesgos: no disponibles datos especificos; un modelo abliterated puede amplificar sesgos al reducir la capa de moderacion.
- Alucinacion: no disponible datos especificos del checkpoint; el autor recomienda no comparar salidas greedy entre backends CUDA y Metal por diferencias de redondeo.
- Idiomas y contexto: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero no hacer uso comercial de salidas potencialmente ilicitas.
- Rendimiento: no hay validacion de KLD/KLR del checkpoint cuantizado; la evaluacion publicada es del modelo fuente FP8.
- Descarga y disco: 821,1 GB de repositorio; requiere almacenamiento masivo.
- Mencion a etiquetas think: el modo thinking se usa para medir rechazos y se documenta con tokens de pensamiento.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp-sparrow
- Modelo fuente SPARROW: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-sparrow
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- LoRA SPARROW: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-T105-lora-sparrow
- Convertidor oMLX: https://github.com/robrrrrt/omlx (rama `feat/standalone-cuda-oqh`, commit `bc7abb359d236a4d0da322d7efa0f76add514165`)
