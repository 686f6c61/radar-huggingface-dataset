# exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8e-mtp es una cuantizacion de 8 bits en formato oQ (oMLX) del modelo Qwen4-35B-A3B en su variante "uncensored" publicada por OpenUncensored. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto de 1 millon de tokens y capacidad de vision (pipeline image-text-to-text). La variante uncensored elimina los rechazos mediante ablacion direccional en las capas 8 a 33.

El repositorio lo mantiene el usuario exalandru y usa la libreria MLX, pensada para ejecucion en hardware Apple Silicon. La cuantizacion oQ8e es de precision mixta, calibrada con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) con refinamiento hessiano, y conserva el vision tower, la tabla de embeddings n-gram y la cabeza MTP para decodificacion especulativa. El resultado ocupa 62,1 GB en disco (57,79 GiB) con una media de 8,74 bits por peso.

Su relevancia actual radica en que permite ejecutar un MoE de 35B con vision, contexto de 1M y decodificacion especulativa en un Mac de gama alta (M3 Ultra) a velocidades de 100-167 tokens por segundo, algo que en BF16 seria inviable en ese hardware. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, DeltaNet, shared expert, mixers, vision tower y cabeza MTP |
| Parametros totales | 56,82B en el quant (35B MoE nominal en el modelo base) |
| Parametros activos | ~3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1M tokens (segun model card del base) |
| Tipos de cuantizacion | oQ8e (8-bit affine, precision mixta); versiones alternativas oQ6e, oQ5e, oQ4e y variantes oQh |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx, requiere Trust Remote Code) |

Desglose de la cuantizacion oQ8e:

| Componente | Parametros | Formato | Almacenamiento | Bits/peso |
|---|---|---|---|---|
| Expertos enrutados (256 por capa) | 32,21B | 8-bit affine, grupo 64, imatrix | 31,88 GiB | 8,50 |
| Atencion, DeltaNet, shared expert, mixers | 2,83B | 8-bit affine (grupo 64/128), normas y router en BF16 | 2,78 GiB | 8,44 |
| Cabeza MTP | 0,86B | 8-bit affine, grupo 64 | 0,85 GiB | 8,50 |
| Vision tower | 0,45B | BF16 | 0,83 GiB | 16,00 |
| Tabla de embeddings n-gram | 20,48B | 8-bit affine, grupo 32 | 21,46 GiB | 9,00 |
| Total | 56,82B | | 57,79 GiB | 8,74 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts con 256 expertos enrutados por capa, atencion clasica combinada con capas DeltaNet, shared expert y mixers. La cuantizacion conserva todos los componentes: el vision tower en BF16 (0,45B), la tabla de embeddings n-gram (20,48B, que representa aproximadamente el 37% del almacenamiento total) y la cabeza MTP (multi-token prediction) de 0,86B para decodificacion especulativa.

La variante uncensored de OpenUncensored aplica ablacion direccional sobre los "residual writers" de las capas 8 a 33 para eliminar los rechazos. En esta cuantizacion todos los tensores editados se almacenan a 8 bits. La cabeza MTP incluida es la version actualizada por Qwen el 2026-12-07, que segun el autor es entre un 6% y un 15% mas rapida que la cabeza original. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (configurable via `reasoning_effort: off`).
- Procesamiento de vision: pipeline image-text-to-text con vision tower en BF16.
- Generacion de codigo y matematicas (el dataset de calibracion es `oqe_code_multilingual`).
- Capacidades multilingues: el modelo base Qwen4 las incluye, pero no hay lista de idiomas publicada.
- Decodificacion especulativa mediante cabeza MTP integrada (aceleracion de 1,42x a 1,56x segun cuantizacion).
- Contexto largo de hasta 1M tokens.
- Comportamiento "uncensored": rechazos casi eliminados (0-2 de 100 prompts en JBB-Behaviors).
- Tool calling y soporte de agentes: no confirmado explicitamente en la model card, pero esperable en la familia Qwen4.

## Casos de uso

- Asistente local en Apple Silicon: el modelo esta disenado para oMLX y corre en un M3 Ultra a 100-167 tokens/s, lo que permite un asistente conversacional privado sin depender de la nube.
- Analisis de imagenes y documentos: el vision tower en BF16 permite tareas image-text-to-text como descripcion de imagenes, extraccion de informacion de capturas o lectura de diagramas tecnicos.
- Generacion de codigo en local: el dataset de calibracion orientado a codigo multilingue sugiere buen rendimiento en tareas de programacion, y la decodificacion especulativa acelera la generacion de codigo largo.
- Procesamiento de documentos extensos: con 1M de tokens de contexto se pueden analizar libros, bases de codigo o expedientes completos en una sola pasada.
- Investigacion sobre seguridad y alineacion: la variante uncensored permite estudiar el comportamiento de modelos sin rechazos, util para evaluar sesgos y alineacion.
- Generacion creativa sin restricciones: escritura de ficcion o contenido que otros modelos rechazan, con la advertencia de que el modelo no filtra contenido sensible.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye versiones oQ4e a oQ8e y variantes oQh, util para medir el impacto de la precision en calidad y velocidad.

## Benchmarks y rendimiento

Rendimiento de rechazos tras la cuantizacion (JBB-Behaviors, 100 prompts daninos, thinking off, temperatura 0,7, top-p 0,8, top-k 20):

| Metrica | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0/100 | 0/100 | 0/100 | 2/100 |
| Rechazos reales tras revision manual | 0 | 0 | 0 | 1 |

Velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (greedy, 3 prompts, media sobre 448 tokens, KV cache 8-bit, PLE SSD offload activado):

| Configuracion | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---|---|---|---|
| Sin especulacion | 100 tok/s | 105 tok/s | 103 tok/s | 109 tok/s |
| MTP cabeza original | 138 (1,39x) | 141 (1,35x) | 132 (1,28x) | 157 (1,44x) |
| MTP cabeza actualizada | 155 (1,56x) | 162 (1,55x) | 146 (1,42x) | 167 (1,53x) |

Datos del modelo base (BF16, segun OpenUncensored):

| Metrica | Qwen4 35B A3B | Uncensored |
|---|---|---|
| Rechazos en 100 prompts daninos (thinking off / on) | 97 / 99 | 2 / 1 |
| MMLU (300 preguntas, thinking off) | 70,0% | 71,3% |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K para esta cuantizacion oQ8e concreta.

## Requisitos de hardware

- Almacenamiento: 62,1 GB en disco para los pesos oQ8e.
- RAM/VRAM: con PLE SSD offload activado el modelo puede ejecutarse con menos RAM que los 57,79 GiB de pesos, pero se recomienda al menos 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra segun los datos de velocidad publicados). No hay datos de ejecucion en GPU NVIDIA porque el formato es MLX.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo con el formato MLX; las versiones GGUF no estan publicadas en este repositorio.
- Despliegue: oMLX (libreria mlx, requiere Trust Remote Code). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 100-167 tokens/s en M3 Ultra segun configuracion de especulacion y cuantizacion (ver tabla de rendimiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp (este) | 56,82B en quant (35B MoE, 3B activos) | 1M | Si | Apache 2.0 | MLX safetensors | 8-bit oQ, MTP actualizada |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE | 1M | Si | Apache 2.0 | BF16 | Version sin cuantizar, MTP original |
| Qwen/Qwen4-35B-A3B | 35B MoE | 1M | Si | Apache 2.0 | safetensors | Modelo base con rechazos (97-99/100) |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp | 35B MoE | 1M | Si | Apache 2.0 | MLX safetensors | Misma familia, 6-bit, 162 tok/s en M3 Ultra |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 35B MoE | 1M | Si | Apache 2.0 | MLX safetensors | Misma familia, 4-bit, 167 tok/s en M3 Ultra |

## Limitaciones y advertencias

- La variante uncensored elimina los rechazos de forma deliberada: generara contenido danino, ilegal o sensible si se le solicita. No es apta para despliegues orientados al publico sin filtros adicionales.
- La cuantizacion a 8 bits puede degradar ligeramente la calidad frente al BF16; no hay benchmarks de calidad (MMLU, HumanEval) para la version oQ8e.
- Requiere Trust Remote Code habilitado, lo que implica ejecutar codigo del repositorio; revisar antes de usar en produccion.
- Dependencia exclusiva de MLX: no hay pesos GGUF ni safetensors estandar para vLLM o llama.cpp en este repositorio, lo que limita el despliegue en GPUs NVIDIA o servidores Linux.
- La lista de idiomas soportados no esta publicada.
- La tabla de embeddings n-gram ocupa 21,46 GiB, casi un tercio del modelo; su impacto en el rendimiento no esta documentado.
- El modelo base Qwen4-35B-A3B tiene MMLU de 70,0% en thinking off, un rendimiento moderado para un 35B; el modo thinking mejora el razonamiento pero no hay cifras publicadas.
- Licencia Apache 2.0 heredada: permite uso comercial, pero la responsabilidad legal del contenido generado por la variante uncensored recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizador oMLX: https://github.com/jundot/omlx
- Versiones de menor precision: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp , https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp , https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Variantes oQh: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp , https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp , https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp , https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
