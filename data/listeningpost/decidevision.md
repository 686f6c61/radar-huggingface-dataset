# listeningpost/decidevision

## Resumen

decidevision es un modelo multimodal de decisión visual desarrollado por Listening Post, construido como un fine-tuning del backbone Qwen/Qwen3.5-27B. El modelo se presenta como un "Vision Decision Index" orientado a tareas de decisión sobre imágenes, con un total de 29,72B de parámetros servidos únicamente (por debajo del umbral de 35B), lo que representa una reducción del 46,55% respecto a los 55,6B de la configuración original.

El sistema combina un backbone multimodal Qwen3.5-27B (`expert1_singvl`, 27,78B de parámetros) con un toggle de diferencia SVD de rango 256/128 de 3,60 GB (`expert2_peshi_lora_r256.safetensors`, 1,93B de parámetros únicos más 8,6M de readout y un PP-OCRv5_mobile incluido). La reconstrucción del segundo experto se realiza de forma 100% local a partir del primer experto y el archivo LoRA, sin descargas externas de pesos.

El modelo está diseñado para despliegue en una única GPU NVIDIA RTX PRO 6000 Blackwell (96 GB), con cuantización en streaming de las capas lineales del lenguaje a FP8 nativo (torch.float8_e4m3fn) y torres de visión preservadas en BF16/FP32. En la suite oficial de 12.210 peticiones, reporta una latencia mediana de 278,5 ms y un p95 de 838,7 ms con un solo worker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone Qwen3.5-27B y toggle SVD LoRA de rango 256/128 (single-backbone-svd-lora) |
| Parametros totales | 29,72B (29.7205B servidos únicos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 nativo (torch.float8_e4m3fn) en capas lineales del lenguaje; BF16/FP32 en torres de visión; FP16 reversible en diales CPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (expert1_singvl + expert2_peshi_lora_r256.safetensors) |

## Arquitectura y entrenamiento

decidevision utiliza una arquitectura de backbone único con un mecanismo de diferencia SVD LoRA de rango 256/128. El modelo principal (`expert1_singvl`, 27,78B) es un fine-tuning multimodal de Qwen/Qwen3.5-27B, mientras que el segundo experto se materializa como un toggle de 3,60 GB que se reconstruye localmente en la primera carga a partir del primer experto, el archivo LoRA y los metadatos. El sistema incluye además un PP-OCRv5_mobile incluido para tareas de OCR y un readout de decisión tipado con un parámetro `dual_gate_tau=0.58`.

La innovación técnica principal es la cuantización en streaming de las capas lineales del lenguaje a FP8 nativo durante la carga, manteniendo las torres de visión en BF16/FP32 sin cuantizar. El modelo incluye también un mecanismo de caché KV de prefijo causal para múltiples preguntas y diales de reparación FP16 reversibles en CPU con menos de 2,5 GB de RAM y deshacer atómico en menos de 1 ms. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto multimodal a partir de imágenes y texto (pipeline image-text-to-text).
- Decisión visual estructurada mediante un readout tipado con umbral dual (`dual_gate_tau=0.58`).
- Reconocimiento óptico de caracteres (OCR) integrado mediante PP-OCRv5_mobile incluido.
- Procesamiento de imágenes de hasta 1,6 MP (`max_pixels=1.638.400`).
- Caché KV de prefijo causal para múltiples preguntas sobre la misma imagen.
- Diales de reparación FP16 reversibles en CPU para ajuste fino en producción.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Clasificación y decisión visual automatizada: el modelo puede emitir decisiones estructuradas sobre imágenes mediante su readout tipado, adecuado para pipelines de control de calidad donde se requiere una respuesta binaria o categorizada con umbral configurable.
- Procesamiento de documentos con OCR: gracias al PP-OCRv5_mobile incluido, puede extraer texto de imágenes y documentos escaneados sin dependencias externas, integrándose en flujos de digitalización.
- Atención al cliente con soporte visual: puede analizar capturas, fotos de productos o documentos enviados por usuarios y responder con decisiones o clasificaciones, aprovechando la caché KV de prefijo para múltiples preguntas sobre la misma imagen.
- Verificación de identidad y documentos: el modelo puede procesar imágenes de documentos de hasta 1,6 MP y emitir decisiones de validación, con latencias medianas de 278,5 ms en RTX PRO 6000 Blackwell.
- Moderación de contenido visual: la decisión estructurada con umbral dual permite clasificar imágenes en categorías de riesgo o conformidad en pipelines de moderación automatizada.
- Automatización de inspección industrial: con latencias p95 inferiores a 1 segundo en una sola GPU, el modelo puede integrarse en líneas de inspección visual donde se requiera decisión en tiempo casi real.
- Análisis de imágenes médicas o técnicas con decisión asistida: el modelo puede servir como componente de decisión en sistemas de triaje o clasificación de imágenes técnicas, siempre con supervisión humana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Official Public Vision Decision Index 0.3 | 84,51 (84.5068) |
| Peticiones evaluadas | 12.210 / 12.210 (0 errores, 0 faltantes) |
| max_pixels | 1.638.400 (<= 1,6 MP) |
| Latencia mediana (p50) | 278,5 ms |
| Latencia media (mean) | 352,9 ms |
| Latencia p80 | 400,0 ms |
| Latencia p95 | 838,7 ms |
| Workers | 1 |
| Hardware de evaluacion | NVIDIA RTX PRO 6000 Blackwell Server Edition |
| VRAM utilizada | 58,2 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 58,2 GB verificados en configuración FP8 con torres de visión en BF16/FP32.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) verificada; no se dispone de datos para A100, H100 u otras GPU.
- Cabe en consumer GPU: no disponible (el requisito de 58,2 GB de VRAM excede la capacidad de GPU de consumo típicas).
- Opciones de despliegue: motor propio `LPApexVisionEngine` con el CLI `decision-index vision pipeline`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: p50 de 278,5 ms, media de 352,9 ms, p80 de 400,0 ms y p95 de 838,7 ms con workers=1 en RTX PRO 6000 Blackwell.
- Repositorio de 114,2 GB en Hugging Face.
- Diales de reparación FP16 reversibles en CPU con menos de 2,5 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decidevision | 29,72B | No disponible | Vision Decision Index 84,51 | Apache 2.0 | Hugging Face (listeningpost/decidevision) |
| Qwen/Qwen3.5-27B (base) | 27B | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas multimodales de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer comparativas cuantitativas con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base Qwen/Qwen3.5-27B, que debe verificarse antes de producción.
- El modelo está diseñado y verificado específicamente para una única GPU RTX PRO 6000 Blackwell (96 GB); el despliegue en otras GPU no está documentado.
- El repositorio ocupa 114,2 GB, lo que requiere almacenamiento significativo.
- La reconstrucción del segundo experto se realiza en la primera carga, lo que puede añadir tiempo de arranque.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validación comunitaria.
- El sistema depende de un motor propietario (`LPApexVisionEngine`) y no de frameworks estándar de despliegue.
- La fecha de creación (2026-12-05) y actualización (2026-12-10) son recientes; no hay historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/decidevision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
