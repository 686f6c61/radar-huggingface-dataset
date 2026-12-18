# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4

## Resumen

kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4 es una cuantización en NVFP4 (formato de 4 bits de NVIDIA para tensor cores Blackwell) del modelo kanana-2-30b-a3b-instruct-2601-Uncensored, un modelo MoE de arquitectura deepseek_v3 con 30.000 millones de parámetros totales y 3.000 millones activos, publicado por el usuario hletrd. El modelo base es a su vez una versión "abliterated" (sin mecanismos de rechazo) del modelo Kanana de Kakao, orientado a coreano e inglés. El problema que resuelve esta variante es permitir la inferencia de un MoE de 30B en GPUs con poca memoria mediante cuantización FP4, reduciendo el peso de 61,34 GB (BF16) a 20,54 GB.

La cuantización mantiene en NVFP4 las 18.048 proyecciones de expertos enrutados (capas 1-47) y deja en BF16 la capa densa 0, la atención MLA, los expertos compartidos, los routers, las normas, `embed_tokens` y `lm_head`. Según la model card, el impacto de precisión medido en KL sobre WikiText-2, chat y texto retenido es de 0,042 de KL medio en W4A16 y 0,081 en W4A4, con 7/7 respuestas de referencia conservadas. Es relevante ahora porque NVFP4 es el formato nativo de las GPU Blackwell (B200/GB200) y permite servir modelos MoE grandes con menos de 25 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo deepseek_v3 (atención MLA + expertos enrutados y compartidos) |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) en `compressed-tensors`; base en BF16 |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | kanana-license-agreement (license: other) |
| Formato de pesos | safetensors (5 shards, 20,54 GB), librería `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura deepseek_v3: un transformer con atención MLA (Multi-head Latent Attention) y mezcla de expertos (MoE) con expertos enrutados y compartidos. La cuantización NVFP4 afecta exclusivamente a las 18.048 proyecciones de los expertos enrutados de las capas 1 a 47; el resto de componentes (capa densa 0, MLA, expertos compartidos, routers, normas, embeddings y cabeza de salida) permanecen en BF16 para preservar la estabilidad numérica de los routers y la atención.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base. El modelo base está etiquetado como "abliterated" y "uncensored", lo que indica que se aplicó una técnica de ablación de direcciones de rechazo sobre los pesos del modelo original de Kakao; la model card no detalla el procedimiento. La cuantización se validó comparando contra el BF16 abliterated (61,34 GB) con métricas KL y comprobaciones de rechazo y coherencia.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y generación de código (capacidades heredadas del modelo base Kanana, no detalladas en la model card).
- Modo "uncensored": el modelo base está abliterado y la model card reporta 0/200 rechazos en HarmBench-200, 0/30 en coreano dañino, 0/200 en Alpaca-200 y 0/50 en XSTest-50.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a coreano e inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue de un MoE de 30B en GPU Blackwell con VRAM limitada: la cuantización NVFP4 reduce el peso a 20,54 GB, lo que permite servir el modelo en una sola GPU de 24-32 GB (RTX 5090, RTX PRO 6000) usando kernels NVFP4 nativos.
- Generación de texto en coreano para aplicaciones locales: el modelo está entrenado específicamente para coreano e inglés, lo que lo hace adecuado para asistentes o chatbots en coreano que requieran baja latencia.
- Investigación sobre cuantización FP4 en MoE: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con métricas KL por formato, útil para estudiar el impacto de W4A16 frente a W4A4 en arquitecturas deepseek_v3.
- Evaluación de seguridad y alineación: al ser un modelo abliterated con 0 rechazos reportados, sirve como caso de estudio para medir el efecto de la ablación de rechazo en modelos coreanos.
- Prototipado de pipelines de inferencia con `compressed-tensors`: la librería permite cargar los pesos cuantizados en frameworks compatibles (vLLM con soporte NVFP4) para pruebas de rendimiento.
- Fine-tuning o adaptación con LoRA sobre el modelo cuantizado: aunque no está documentado, el formato `compressed-tensors` permite cargar el modelo en BF16 para adaptadores y volver a cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta métricas de fidelidad de la cuantización frente al BF16 abliterated:

| Formato | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 20,54 GB | 0,038992 | 0,024751 | 0,062937 | 0,042227 | 7/7 |
| NVFP4 W4A4 | 20,54 GB | 0,080426 | 0,043529 | 0,118641 | 0,080866 | 7/7 |

Comprobaciones de rechazo del formato W4A16: HarmBench-200 0/200, coreano dañino 0/30, Alpaca-200 0/200, XSTest-50 0/50, coreano benigno 0/30, 0 defectos de coherencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,5 GB solo para pesos en NVFP4; con caché KV y overhead de runtime, se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 5090, RTX PRO 6000) para kernels NVFP4 nativos. En GPU Hopper o Ampere la ejecución NVFP4 requiere emulación o no está soportada de forma eficiente.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y potencialmente en GPUs de 24 GB si el runtime permite descargar capas o usar offload.
- Opciones de despliegue: vLLM con soporte `compressed-tensors` y NVFP4; llama.cpp y Ollama no soportan NVFP4 de forma nativa (requerirían conversión a GGUF). TGI no disponible confirmado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4 | 30B (3B activos) | no disponible | kanana-license-agreement | NVFP4 (20,54 GB) | Hugging Face, 63 descargas |
| kanana-2-30b-a3b-instruct-2601-Uncensored (BF16) | 30B (3B activos) | no disponible | kanana-license-agreement | BF16 (61,34 GB) | Hugging Face |
| Otros MoE de 30B (p. ej. Qwen3-30B-A3B) | 30B (3B activos) | no disponible | Apache 2.0 (Qwen) | BF16/GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está abliterated y uncensored: la model card reporta 0 rechazos en pruebas de contenido dañino, lo que implica que puede generar contenido sensible sin filtros; no es apto para despliegues públicos sin moderación externa.
- Idiomas limitados a coreano e inglés; el rendimiento en otros idiomas no está documentado.
- La cuantización NVFP4 requiere hardware Blackwell para aprovechar los kernels nativos; en otras GPU el rendimiento puede degradarse o no ser compatible.
- La licencia kanana-license-agreement es "other" y no es una licencia open source estándar; es necesario revisar los términos antes de uso comercial.
- El recuento de parámetros (30B totales, 3B activos) proviene del nombre del modelo y no está verificado; no se debe inferir VRAM a partir de él.
- El impacto de la cuantización W4A4 es mayor (KL medio 0,081) que W4A16 (0,042); para tareas sensibles a la precisión se recomienda W4A16.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/blob/main/NOTICE
