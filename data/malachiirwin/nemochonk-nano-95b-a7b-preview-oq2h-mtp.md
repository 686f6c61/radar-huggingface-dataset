# malachiirwin/NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp es una cuantización de precisión mixta en formato MLX del modelo denso/mixto `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario malachiirwin el 26 de diciembre de 2026. El checkpoint original pertenece a la familia Mistral Large 5 (tag `mistral_large5`) y está orientado a tareas image-text-to-text con soporte conversacional. La cuantización se ha realizado con la herramienta oQ (oMLX v0.8.7), que combina esquemas Trellis, MXFP4 y cuantización afín para reducir el peso total a 35,98 GiB con una media efectiva de 3,086 bits por peso.

El interés de esta ficha radica en que demuestra una técnica de cuantización agresiva (2-3 bits predominantes) aplicada a un modelo de ~100.000 millones de parámetros lógicos, manteniendo un 1,75 % de los pesos en BF16 (probablemente capas sensibles) y un 3,3 % en precisión 6-8 bits. Además incluye una cabeza MTP (multi-token prediction) de 3.300 millones de parámetros y un encoder de visión de 1.670 millones, lo que habilita decodificación especulativa y entrada multimodal en un único repositorio.

Es relevante ahora porque permite ejecutar un modelo de ~95B parámetros de lenguaje (con 7B activos según el nombre, aunque no se detalla si es MoE) en hardware Apple Silicon con memoria unificada, algo impensable en BF16 (que requeriría ~200 GB). El repositorio es de uso experimental (33 descargas, 1 like) y su licencia es la Mistral 5 Ecosystem Open Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabeza MTP; tag `mistral_large5`; no se especifica si es MoE |
| Parametros totales | 100.162B lógicos (95.192B lenguaje + 1.670B visión + 3.300B MTP) |
| Parametros activos | no disponible (el nombre sugiere A7B, pero no se confirma en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2.5-bit (80,4 % pesos), Trellis 3-bit (9,65 %), MXFP4 grupo 32 (3,22 %), Trellis 6-bit (3,11 %), Affine 8-bit grupo 64 (1,88 %), BF16 (1,75 %); media efectiva 3,086 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license:other`) |
| Formato de pesos | MLX safetensors (librería `mlx`), 38,636 GB / 35,982 GiB en disco |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, etiquetado con `mistral_large5`. La arquitectura subyacente es un transformer multimodal de tipo image-text-to-text con pipeline conversacional, más una cabeza MTP (multi-token prediction) de 3.300 millones de parámetros que permite decodificación especulativa auto-generada. El nombre "Nano-95B-A7B" sugiere un modelo de mezcla de expertos con ~95B parámetros totales y ~7B activos, pero la model card no confirma explícitamente la arquitectura MoE ni detalla la composición de expertos.

No se dispone de información sobre datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre innovaciones técnicas del modelo base, más allá de la presencia de la cabeza MTP. La cuantización oQ (oMLX v0.8.7) aplica una distribución mixta de precisión: el 80,4 % de los pesos lógicos se almacenan en Trellis 2.5-bit con escala por fila (23,683 GiB), el 9,65 % en Trellis 3-bit (3,404 GiB), y pequeñas fracciones en MXFP4, Trellis 6-bit, Affine 8-bit y BF16. Esta estrategia conserva en mayor precisión las capas más sensibles, mientras comprime agresivamente el resto.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagen y texto combinados (`image-text-to-text`), con un encoder de visión de 1.670B parámetros.
- Decodificación especulativa mediante cabeza MTP de 3.300B parámetros, que puede acelerar la inferencia auto-regresiva.
- Razonamiento y generación de código: capacidades esperables en un modelo Mistral Large 5, aunque no se detallan en la información disponible.
- Soporte multilingüe: no disponible (los idiomas no están listados).
- Tool calling / function calling: no disponible en la model card; no confirmado.
- Capacidades de agente multi-paso: no disponible; no confirmado en la información proporcionada.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint de 35,98 GiB cabe en equipos Mac con 48-64 GB de memoria unificada (M2/M3/M4 Max o Ultra), permitiendo ejecutar un modelo de ~100B parámetros lógicos sin GPU dedicada mediante MLX.
- Asistentes multimodales conversacionales: al combinar encoder de visión y pipeline conversacional, puede usarse en aplicaciones de chat con entrada de imagen (análisis de capturas, descripción de documentos escaneados) en entornos de escritorio.
- Prototipado de decodificación especulativa: la cabeza MTP incluida permite experimentar con inferencia acelerada en MLX sin entrenar un draft model separado.
- Evaluación de cuantizaciones agresivas: investigadores pueden comparar la calidad de oQ 2,5-3 bits frente al modelo base BF16 para medir el impacto de la compresión en tareas de razonamiento y visión.
- Investigación en eficiencia de memoria: sirve como referencia para estudiar distribuciones de bits por componente (lenguaje vs visión vs MTP) y su efecto en perplejidad.
- Despliegue experimental en estaciones de trabajo con memoria unificada: para pipelines de generación de texto e imagen en local, sin depender de servicios en la nube, siempre que se acepte la licencia Mistral 5.
- Benchmarking de formatos MLX vs GGUF: útil para comparar el rendimiento de Trellis/MXFP4 frente a cuantizaciones GGUF estándar en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente detalla la distribución de bits y el tamaño en disco; no incluye MMLU, HumanEval, GSM8K ni métricas comparativas.

## Requisitos de hardware

- VRAM/memoria estimada: 35,982 GiB de pesos en disco; en inferencia se necesita al menos esa cantidad más overhead de activaciones y KV cache, por lo que se recomienda un mínimo de 48 GB de memoria unificada o VRAM.
- GPU recomendadas: no disponible en la información proporcionada; el formato MLX está optimizado para Apple Silicon (M-series). No se indica compatibilidad con CUDA.
- Cabe en consumer GPU: en GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabe en su totalidad; requeriría hardware con ≥48 GB (A6000, A100 80GB, H100) o Mac con memoria unificada ≥48-64 GB.
- Opciones de despliegue: MLX (librería declarada `mlx`, runtime oMLX v0.8.7). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp | 100.162B lógicos (3,086 bits/peso) | no disponible | Mistral 5 Ecosystem Open Weight | MLX safetensors | Hugging Face (33 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | ~95B+ (sin cuantizar) | no disponible | Mistral 5 Ecosystem Open Weight | safetensors | Hugging Face (modelo base) |
| Otros modelos de ~100B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a una media de 3,086 bits/peso (con el 80,4 % de los pesos en Trellis 2,5-bit) implica una pérdida de calidad no cuantificada: no hay benchmarks que midan la degradación frente al modelo base BF16.
- El repositorio tiene 33 descargas y 1 like, creado y actualizado en diciembre de 2026: es un artefacto reciente y poco validado por la comunidad.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial que deben revisarse antes de producción; no es una licencia permisiva estándar.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe.
- El pipeline `image-text-to-text` depende de la librería `mlx`: no hay evidencia de que el checkpoint funcione en otros runtimes (vLLM, llama.cpp, TGI).
- El tamaño del repo (38,7 GB) y el requisito de ~48 GB de memoria unificada limitan su despliegue a hardware de gama alta Apple Silicon o GPUs de datacenter.
- La model card no documenta sesgos, riesgo de alucinación ni limitaciones de contexto; se desconocen.
- El nombre sugiere 7B parámetros activos (posible MoE), pero no está confirmado; no se debe asumir latencia de un modelo A7B sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/malachiirwin/NemoChonk-Nano-95B-A7B-Preview-oQ2h-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
