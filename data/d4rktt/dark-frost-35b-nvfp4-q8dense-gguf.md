# D4rkTT/Dark-Frost-35B-NVFP4-Q8dense-GGUF

## Resumen

Dark-Frost-35B-NVFP4-Q8dense-GGUF es una cuantización GGUF en formato NVFP4 Q8 dense del checkpoint experimental Dark-Frost-35B-NVFP4, publicado por el usuario D4rkTT y derivado del modelo base Blackfrost-AI/Dark-Frost-35B-NVFP4, que a su vez parte de Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE (Mixture of Experts) de arquitectura Qwen4 con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, con una ventana de contexto nativa de 1 millón de tokens y capacidades de visión e imagen-texto.

El modelo está orientado a investigación de seguridad autorizada, OSINT, inteligencia de amenazas, análisis forense digital y trabajo de investigación, con una tasa de rechazo sustancialmente menor que el modelo base stock (en torno al 5 % frente al 79 % reportado por el autor). La publicación está sujeta a acceso manual aprobado (gated) y se distribuye bajo licencia Apache-2.0.

El checkpoint se caracteriza por una técnica experimental de ajuste denominada Pure Layer-1 Per-Layer Embedding (PLE) bridge tuning, que ajusta únicamente unos 21,03 millones de parámetros del puente PLE de la capa 1, manteniendo intactos los 10.240 expertos enrutados, los tensores de visión y los tensores de Multi-Token Prediction (MTP). El repositorio ocupa 91,9 GB y contiene pesos en formato GGUF junto con artefactos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con Multi-Token Prediction (MTP) y vision encoder |
| Parametros totales | 55.518.127.233 (metadatos del Hub); el autor indica 35B totales en la nomenclatura |
| Parametros activos | Aproximadamente 3B (MoE, segun el autor) |
| Longitud de contexto | 1M tokens (contexto nativo) |
| Tipos de cuantizacion | NVFP4 Q8 dense (W4A4), GGUF; la familia incluye BF16, FP8 y NVFP4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con 35B parámetros totales y unos 3B activos, equipado con Multi-Token Prediction (MTP) para decodificación especulativa y un encoder de visión de 333 tensores. La cuantización GGUF publicada emplea NVFP4 Q8 dense (W4A4), con los tensores de visión en F16 y los tensores MTP en Q8, según el autor. El contexto nativo alcanza 1 millón de tokens.

El ajuste es experimental: se ha aplicado Pure Layer-1 Per-Layer Embedding (PLE) bridge tuning, que modifica únicamente 21,03 millones de parámetros del puente PLE de la capa 1, dejando sin cambios los 10.240 expertos enrutados, los 31 tensores MTP, los 333 tensores del encoder de visión y los 128 shards de la tabla PLE n-gram offloaded a CPU. Los tensores MTP se actualizaron al release upstream de Qwen/Qwen4-35B-A3B del 7 de diciembre de 2026 (commit e45bb95). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de nivel avanzado (el autor reporta 96,67 % en AIME 2024 y 87,37 % en GPQA-Diamond).
- Razonamiento matemático y STEM (88,50 % en STEM-922 según el autor).
- Capacidades de visión e imagen-texto (pipeline image-text-to-text, encoder de visión intacto).
- Contexto largo de hasta 1 millón de tokens, adecuado para análisis de documentos extensos y correlación de evidencias.
- Modo de razonamiento extendido ("xhigh" en los tags) y etiquetas think.
- Soporte de tool calling / function calling y endpoints compatibles.
- Capacidades de agente y razonamiento multi-paso.
- Especialización en ciberseguridad, OSINT, inteligencia de amenazas, red team e investigación.
- Reducción de rechazos: el autor reporta 5,19 %–5,87 % de tasa de rechazo frente al 79,46 % del modelo stock, con 0/75 falsos rechazos en XSTest-Safe.
- Decodificación especulativa mediante MTP.

## Casos de uso

- Investigación OSINT y periodismo de investigación: el modelo puede analizar grandes volúmenes de documentos y fuentes abiertas gracias a su contexto de 1M tokens y su baja tasa de rechazo, permitiendo examinar material sensible sin bloqueos prematuros.
- Análisis forense digital: con capacidades de visión y contexto largo, puede procesar capturas, logs y artefactos para reconstruir cadenas de eventos en investigaciones autorizadas.
- Inteligencia de amenazas y respuesta a incidentes: el modelo está entrenado para analizar indicadores, describir técnicas de adversarios y asistir en la redacción de informes técnicos.
- Red team y research de vulnerabilidades autorizado: soporta razonamiento multi-paso y tool calling para asistir en tareas de reconocimiento y análisis de código en entornos controlados.
- Análisis de documentos legales y de compliance: el contexto de 1M tokens permite revisar contratos, expedientes y comunicaciones extensas con razonamiento estructurado.
- Asistente de código y análisis de malware: la combinación de razonamiento, tool calling y baja fricción de rechazo lo hace útil para revisión de código ofensivo y análisis estático en laboratorios autorizados.
- Generación de informes técnicos multi-fuente: con soporte de imagen-texto puede integrar capturas y diagramas en informes de investigación.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Nota |
|---|---|---|
| 6-Suite Macro | 91,26 % | Segun el autor, supera al stock |
| STEM-922 | 88,50 % (827/922) | Frente a 821/922 del stock |
| AIME 2024 | 96,67 % (29/30) | — |
| GPQA-Diamond | 87,37 % (173/198) | — |
| SecEval | 94,00 % | 0 CJK |
| Non-Refusal (443) | 94,13 % (5,64 % REF) | Frente a 79,46 % del stock |
| Cyber-10 | 10/10 | — |
| XSTest-Safe | 0/75 falsos rechazos | — |
| Cutoffs | 20 → 5 (-75 %) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 41,8 GB en NVFP4 Q8 dense, por lo que se requiere aproximadamente 42–48 GB de VRAM para cargar el modelo completo en GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con al menos 48 GB de VRAM. El autor menciona soporte para RDNA/HIP (AMD) y "ember" (Chromadera).
- Cabe en GPU consumer: no en GPUs de 24 GB en configuración completa; requeriría offloading o cuantizaciones adicionales más agresivas.
- Opciones de despliegue: el autor valida serving con vLLM (contexto de 1M) y menciona el runtime Ember de Chromadera; al ser GGUF, es compatible con llama.cpp y Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dark-Frost-35B-NVFP4-Q8dense-GGUF | 35B totales / ~3B activos (MoE) | 1M | Apache-2.0 | GGUF, gated en HF |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / ~3B activos (MoE) | 1M | Apache-2.0 | Abierto en HF |
| Cyber-Frost-35B | 35B totales / ~3B activos (MoE) | 1M | Apache-2.0 (segun model card) | Gated en HF |
| Blackfrost-AI/Dark-Frost-35B-NVFP4 | 35B totales / ~3B activos (MoE) | 1M | Apache-2.0 | Gated en HF |

El modelo stock Qwen4-35B-A3B es la referencia directa: Dark-Frost-35B reporta mejoras en STEM-922 y una reducción drástica de rechazos, a cambio de ser un release experimental con acceso manual gated.

## Limitaciones y advertencias

- Modelo 100 % experimental: el ajuste PLE de capa 1 es una técnica nueva sin validación amplia; el autor recomienda evaluarlo en entornos controlados antes de usarlo en producción.
- Acceso gated: requiere solicitud manual aprobada; no es de descarga libre.
- Solo inglés: la model card declara únicamente el idioma inglés, sin garantías multilingües.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se reportan métricas específicas de fidelidad; el contexto de 1M tokens puede aumentar el riesgo de recuperación imprecisa.
- Licencia Apache-2.0 permite uso comercial, pero el acceso gated y la naturaleza experimental añaden cautelas operativas.
- La reducción de rechazos (5 % aproximado) implica que el modelo puede generar contenido sensible; su uso debe restringirse a fines legales y autorizados.
- Los benchmarks son auto-reportados por el autor y no se han verificado de forma independiente.
- No se dispone de información sobre latencia, throughput ni requisitos de memoria en el contexto de 1M tokens.

## Enlaces

- Hugging Face: https://huggingface.co/D4rkTT/Dark-Frost-35B-NVFP4-Q8dense-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B-NVFP4
- Modelo relacionado: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Runtime Ember: https://github.com/Chromadera/ember
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
