# hletrd/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX de un Qwen3.8-27B al que se le han eliminado los rechazos (refusals) mediante una proyeccion sin entrenamiento (training-free projection). Lo publica el usuario hletrd y deriva del modelo oficial Qwen/Qwen3.8-27B, un modelo denso de 27.000 millones de parametros con codificador de vision nativo, disenado para tareas de codigo, trabajo profesional, investigacion y agentes de largo horizonte.

La relevancia de esta ficha es doble: por un lado permite ejecutar un modelo de 27B con vision en Apple Silicon con memoria unificada de 32 GB o mas gracias a los 17,74 GB de pesos en 4 bits; por otro, documenta el coste de la cuantizacion, con una divergencia KL media de 0,0256 y una coincidencia top-1 del 93,35% frente al modelo BF16 sin censura. El codificador de vision no se modifica y permanece en BF16, por lo que las capacidades de imagen y video se mantienen frente al original.

El modelo base conserva la arquitectura hibrida de Qwen3.5, con capas Gated DeltaNet (atencion lineal) intercaladas con capas de atencion con compuerta, y soporta modo de razonamiento configurable por peticion. La licencia es Apache-2.0, igual que la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con codificador de vision: 16 bloques de 3 x (Gated DeltaNet -> FFN) + 1 x (Gated Attention -> FFN), 64 capas en total |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el servicio alojado de Qwen Cloud anuncia 1M de contexto por defecto |
| Tipos de cuantizacion | 4-bit (MLX); existe una variante MLX 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 4 shards, 17,74 GB en total; vision encoder en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo de lenguaje causal con codificador de vision integrado. La capa de lenguaje tiene 5120 dimensiones ocultas, 64 capas, embedding de 248.320 tokens (con padding) y una FFN de 17.408 dimensiones intermedias. El diseno alterna capas Gated DeltaNet, con 48 cabezas de atencion lineal para V y 16 para QK de dimension 128, con capas de atencion con compuerta de 24 cabezas de consulta y 4 de clave-valor de dimension 256 y RoPE de 64 dimensiones. Incorpora Multi-Token Prediction (MTP) segun la informacion parcial del modelo base disponible. Fue entrenado en dos etapas, preentrenamiento y postentrenamiento; no se detallan el numero de tokens ni la composicion del dataset en la informacion proporcionada.

La modificacion de este repositorio consiste en una proyeccion sin entrenamiento que elimina los rechazos del modelo de lenguaje, dejando el codificador de vision sin cambios en BF16. Posteriormente se cuantizo en 4 bits para MLX, produciendo cuatro shards de un total de 17,74 GB ejecutables con mlx-vlm 0.8.6 o superior. El autor publica tambien una version BF16 completa del modelo sin censura y una cuantizacion en 8 bits (29,50 GB). Las cuatro shards se reconstruyeron el 22 de diciembre de 2026 para acercarse mas al modelo original, reduciendo la KL en WikiText-2 de 0,0397 a 0,0202.

## Capacidades

- Generacion de texto conversacional multilingue (idiomas concretos no disponibles).
- Razonamiento con modo de pensamiento activado por defecto, desactivable por peticion y con profundidad ajustable mediante `reasoning_effort`; retencion del contexto de razonamiento historico con `preserve_thinking`.
- Codigo, trabajo profesional e investigacion, con mejoras declaradas por el autor del modelo base en tareas de larga duracion.
- Vision y video nativos: comprension de diagramas STEM, documentos y videos de hasta una hora de duracion.
- Ejecucion agentica: planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares segun el modelo base.
- Capacidad de rechazo desactivada mediante ablation del modelo de lenguaje.
- Tool calling: no se detalla explicitamente en la informacion proporcionada, aunque el servicio alojado oficial menciona herramientas integradas.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con el modo de pensamiento desactivable para reducir latencia, y retencion de razonamiento previo si el hilo lo requiere.
- Analisis de documentos e imagenes en local: el codificador de vision en BF16 permite procesar diagramas, capturas y PDF con imagenes en un Mac con memoria unificada de 32 GB o mas sin salida a la nube.
- Revision de codigo y generacion en pipelines de desarrollo: modelo denso de 27B con buen rendimiento en MMLU e IFEval, integrable mediante mlx-vlm o como referencia cualitativa frente a cuantizaciones en 8 bits.
- Investigacion sobre seguridad y alineamiento: la version sin censura y su BF16 de referencia permiten comparar tasas de rechazo antes y despues del metodo de ablation documentado en BENCHMARKS.md.
- Procesado de video de larga duracion: comprension de videos de hasta una hora en local, adecuada para transcripcion analitica y summarizacion con hardware Apple Silicon.
- Agentes autonomos de largo horizonte: planificacion multi-paso con retroalimentacion del entorno, ejecutable en un portatil con memoria unificada suficiente.
- Prototipado rapido en Apple Silicon: inferencia directa con `python -m mlx_vlm.generate` sin dependencias CUDA ni infraestructura GPU.

## Benchmarks y rendimiento

Resultados del modelo base BF16, con thinking desactivado, antes de la cuantizacion, comparando el original y la version sin censura:

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 82,63% | 82,92% |
| GSM8K | 96,82% | 96,66% |
| ARC-Challenge | 72,78% | 72,44% |
| HellaSwag | 76,07% | 78,13% |
| IFEval | 80,41% | 82,62% |

Fidelidad de la cuantizacion, medida en PyTorch sobre NVIDIA H200 contra el modelo BF16 sin censura, con ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out):

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL media | Top-1 media |
|---|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35% |
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73% |

## Requisitos de hardware

- Memoria: los pesos ocupan 17,74 GB en 4 bits; el autor recomienda un Apple Silicon con al menos 32 GB de memoria unificada para dejar margen a la cache KV y al estado de DeltaNet.
- No es ejecutable en GPUs NVIDIA o AMD con la libreria MLX; requiere Apple Silicon (M-series).
- Opciones de despliegue: mlx-vlm 0.8.6 o superior (`python -m mlx_vlm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Comparativa interna: la version 8-bit ocupa 29,50 GB y mantiene una KL media de 0,0012 con un 98,73% de top-1, por lo que requiere memorias de 64 GB o mas para un uso comodo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Tamano | Contexto | Licencia | Rendimiento de referencia |
|---|---|---|---:|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-4bit | 27B | MLX 4-bit | 17,74 GB | No disponible | Apache-2.0 | KL media 0,0256, top-1 93,35% |
| Qwen3.8-27B-Uncensored-MLX-8bit | 27B | MLX 8-bit | 29,50 GB | No disponible | Apache-2.0 | KL media 0,0012, top-1 98,73% |
| Qwen/Qwen3.8-27B | 27B | BF16 Transformers | No disponible | No disponible | Apache-2.0 | MMLU 82,63%, GSM8K 96,82% |
| Qwen3.8-27B-Uncensored (BF16) | 27B | BF16 | No disponible | No disponible | Apache-2.0 | MMLU 82,92%, GSM8K 96,66% |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una divergencia notable frente al BF16: KL media de 0,0256 y top-1 del 93,35%, con el peor caso en textos held-out (KL 0,0350). Para tareas sensibles a la fidelidad conviene preferir la 8-bit.
- Solo es compatible con Apple Silicon mediante mlx-vlm; no es portable a CUDA ni a ecosistemas estandar como vLLM o TGI.
- El modelo ha sido sometido a ablation para eliminar rechazos; puede producir contenido sensible o inadecuado que los modelos alineados rechazarian. No se documenta la composicion del mecanismo ni garantias de seguridad.
- Riesgo de alucinacion: no se han publicado metricas especificas de hallucination en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue concreta.
- Longitud de contexto: no disponible; el servicio alojado anuncia 1M, pero no se confirma para esta cuantizacion local.
- El 22 de diciembre de 2026 se reemplazaron las cuatro shards; si se descargo una copia anterior debe volver a descargarse. Los scores de KL de chat del 28 de diciembre de 2026 eliminaron mediciones previas erroneas.
- Licencia Apache-2.0 con NOTICE y copyright de Jiyong Youn (hletrd); el uso comercial esta permitido, pero exige conservar avisos de licencia y NOTICE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Version BF16 sin censura: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- BENCHMARKS.md (metodo y tasas de rechazo): https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- MANIFEST (checksums): https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/MANIFEST
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/NOTICE
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
