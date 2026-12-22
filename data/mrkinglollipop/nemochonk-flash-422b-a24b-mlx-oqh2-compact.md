# MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-oQh2-Compact

## Resumen
NemoChonk-Flash-422B-A24B-MLX-oQh2-Compact es una conversión a formato MLX/oMLX del modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario MrKingLollipop. Se trata de un modelo Mixture-of-Experts (MoE) de 422B parámetros totales y 24B activos, con 512 expertos enrutados por capa, pensado para ejecutarse íntegramente en memoria unificada de 128 GB en Apple Silicon sin descarga a SSD ni swap.

El trabajo técnico principal de esta ficha es una compactación sin pérdida: se eliminan neuronas FFN con activación exactamente nula (`squared_relu`), que representan el 16,31 % de las unidades del bloque MoE, reduciendo el checkpoint de 106,4 GiB a aproximadamente 93,4 GiB. Esto permite mantener los 512 expertos completos (sin poda de expertos) dentro de 128 GB de RAM.

La relevancia actual reside en que permite ejecutar en un Mac de 128 GB un modelo MoE de escala 422B con decodificación especulativa integrada (cabezal MTP de profundidad 3), routers en FP32/BF16 y tronco cuantizado a 4 bits, con rendimiento medido de 30 tok/s en decodificación a 1K y 312,7 tok/s en prefill a 8K.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados, atención lineal GDP y capas MoE con latente de atajo (`squared_relu` Shortcut Latent MoE) |
| Parámetros totales | 422B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 24B (A24B, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (`gs=64`) en el tronco compartido; routers, normas y compuertas WideResidual en FP32/BF16; bloques de expertos con escalado Hadamard por bloque y cuantización Lloyd-Max (`bscale`/`rscale`) |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia "other") |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo es un MoE de 422B parámetros totales con 24B activos y 512 expertos enrutados por capa. Incorpora capas MoE con latente de atajo basadas en `squared_relu`, atención lineal GDP (probablemente "Gated Delta Product" o similar, no detallado en la información disponible) junto con atención estándar, expertos compartidos, proyecciones latentes `down`/`up`, embeddings y `lm_head`. Los routers, normas y compuertas WideResidual se mantienen en FP32/BF16, mientras que el tronco compartido se cuantiza a 4 bits con grupo de 64.

La innovación técnica destacada es la compactación exacta de neuronas muertas: se detectan neuronas FFN con activación exactamente cero (unos 22,15 millones, el 16,31 % del total, con hasta un 75 % en capas tempranas) y se eliminan sin alterar la función previa a la cuantización (`cos = 1.000000`). Las neuronas vivas se ordenan por norma L2 descendente y se empaquetan en bloques de 128 alineados a SIMD, con escalado Hadamard por bloque (FWHT<128>) y cuantización Lloyd-Max de 4 pasos. El modelo incluye además un cabezal MTP (Multi-Token Prediction) de profundidad 3 para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades
- Generación de texto autoregresiva con pipeline `text-generation`.
- Razonamiento y generación de código (capacidades inferidas de la arquitectura, no verificadas en la información disponible).
- Decodificación especulativa nativa mediante cabezal MTP de profundidad 3, con verificación por lotes (`T=4` MTP-3 verify).
- Ejecución con invariancia de lote bit a bit (`0.000000`) entre decodificación `T=1`, verificación MTP y prefill ordenado `R=4`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo de pensamiento, visión o audio: no disponible.

## Casos de uso
- Inferencia local en Mac de 128 GB: el modelo cabe íntegramente en memoria unificada (93,8 GiB pico) sin descarga a SSD ni swap, lo que permite ejecutar un MoE de 422B en un equipo de sobremesa Apple Silicon con 30 tok/s de decodificación.
- Asistentes de código en local: con 24B parámetros activos y decodificación especulativa MTP, es adecuado para autocompletado y generación de código en entornos sin conexión o con requisitos de privacidad, siempre que se valide su calidad en tareas de código (no hay benchmarks publicados).
- Procesamiento de documentos largos: el prefill medido de 312,7 tok/s a 8K permite alimentar documentos extensos en una sola pasada, útil para resumen y extracción de información en local.
- Investigación sobre cuantización y MoE: la compactación de neuronas muertas y el escalado Hadamard por bloque constituyen un caso de estudio reproducible para quienes investigan técnicas de compresión sin pérdida en modelos MoE.
- Despliegue en infraestructura Apple Silicon para prototipado: la librería MLX/oMLX permite integrar el modelo en aplicaciones macOS nativas con poca fricción de despliegue.
- Evaluación comparativa de decodificación especulativa: el cabezal MTP de profundidad 3 y la invariancia de lote permiten medir el impacto real de la verificación especulativa en throughput frente a decodificación estándar.
- Servicio de generación de texto de baja concurrencia: con 30 tok/s en un único equipo, es viable para uso personal o de equipos pequeños, no para alta concurrencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Únicamente se reportan métricas de rendimiento de inferencia en Apple Silicon:

| Métrica | Valor |
|---|---|
| Hardware | 128 GB M5 Max con oMLX, sin descarga NVMe |
| Tamaño en disco | 93,4 GiB |
| RAM pico | 93,8 GiB |
| Decodificación 1K | 30,0 tok/s |
| Decodificación 8K | 28,4 tok/s |
| Prefill 8K | 312,7 tok/s |

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente 93,4 GiB en disco y 93,8 GiB de RAM pico en memoria unificada; requiere un Mac con 128 GB de memoria unificada para ejecución 100 % residente.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (medido en M5 Max). No se reportan datos para GPU NVIDIA (A100, H100, RTX 4090) ni para otros chips Apple.
- ¿Cabe en GPU de consumo? No en GPUs de consumo estándar (24 GB o 48 GB); el modelo está diseñado específicamente para 128 GB de memoria unificada Apple.
- Opciones de despliegue: MLX / oMLX (librería nativa declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30,0 tok/s en decodificación a 1K, 28,4 tok/s a 8K y 312,7 tok/s en prefill a 8K, medidos en M5 Max con oMLX.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-MLX-oQh2-Compact | 422B totales / 24B activos | no disponible | 30 tok/s decode (M5 Max 128 GB) | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo base) |
| MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-MXFP4 | 422B totales / 24B activos | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo base de la conversión) |

No se dispone de información suficiente para comparar con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo generativo de texto, presenta el riesgo habitual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El recuento de parámetros no está verificado por el autor y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La compactación de neuronas muertas se declara sin pérdida en la función previa a la cuantización, pero no se han publicado evaluaciones de calidad posteriores a la cuantización de 4 bits.
- El modelo está orientado exclusivamente a MLX/Apple Silicon; no se garantiza su funcionamiento en otros runtimes.
- Es una conversión de terceros (MrKingLollipop) sobre un modelo base de Mistral; la reproducibilidad y el soporte dependen del autor de la conversión.
- No se han publicado benchmarks de calidad (razonamiento, código, matemáticas), por lo que no es posible validar su rendimiento frente a otros modelos.

## Enlaces
- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-oQh2-Compact
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo base de la conversión (MXFP4): https://huggingface.co/MrKingLollipop/NemoChonk-Flash-422B-A24B-MLX-MXFP4
- Licencia: `LICENSE.md` en el repositorio de Hugging Face (enlace no disponible de forma directa en la información proporcionada)
