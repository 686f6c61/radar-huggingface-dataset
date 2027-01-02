# IteraCompute/InternVL3.5-4B-NVFP4

## Resumen

InternVL3.5-4B-NVFP4 es una cuantización de precisión FP4 (NVFP4, formato `compressed-tensors`) del modelo multimodal vision-language InternVL3.5-4B de OpenGVLab. La ha desarrollado IteraCompute, y su objetivo es reducir el peso del artefacto original de 8,81 GiB a 3,95 GiB (una reducción del 55,2 %) para que el modelo quepa en una GPU de consumo de 6-8 GB. Complementa la variante MXFP4 del mismo autor.

El modelo base es `InternVLChatModel`, un VLM compacto de aproximadamente 4 000 millones de parámetros con arquitectura transformer y codificador de visión InternViT. Resuelve tareas de imagen-texto-a-texto: descripción de imágenes, VQA, OCR y conversación multimodal. La cuantización preserva en BF16/FP32 los módulos sensibles —codificador de visión, conector vision-language, embeddings, lm_head y normas— con 252 matrices lineales cuantizadas.

Es relevante ahora porque permite desplegar un VLM de 4B con atención a la arquitectura en GPUs de consumo, un segmento donde las cuantizaciones FP4 nativas (NVFP4/MXFP4) estaban hasta ahora poco cubiertas para modelos multimodales. Licencia Apache-2.0, idéntica a la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (InternVLChatModel), codificador vision-language InternViT |
| Parámetros totales | ~4B (según nombre del modelo; alcance del recuento de parámetros sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el comando de vLLM de la model card) |
| Tipos de cuantización | NVFP4 (W4A16) con `compressed-tensors`; módulos sensibles en BF16/FP32 |
| Idiomas soportados | inglés y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1 shard, 4,3 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base es InternVL3.5-4B de OpenGVLab, un VLM de arquitectura transformer con codificador de visión InternViT, conector MLP (`mlp1.*`) y un modelo de lenguaje de 4B parámetros. No hay información sobre el corpus de entrenamiento, el número de tokens, el dataset ni el uso de RLHF/DPO en la información proporcionada.

La cuantización de IteraCompute aplica NVFP4 (W4A16) mediante `compressed-tensors` a 252 matrices lineales, que suman 1,90 GiB empaquetados. Las capas sensibles (codificador de visión, conector, embeddings, lm_head y normas) permanecen en BF16/FP32 (2,05 GiB). La reconstrucción de pesos mide un SQNR medio de 20,453 dB (mínimo 20,42 dB), equivalente a un RMSE del 9,49 %. La verificación incluye comprobaciones de NaN/Inf y de integridad bit-exacta con `SHA256SUMS`.

## Capacidades

- Generación de texto e imagen-texto-a-texto (pipeline `image-text-to-text`).
- Comprensión de imágenes: descripción, VQA, OCR y razonamiento visual básico (según el modelo base InternVL3.5-4B).
- Conversación multimodal multi-turno.
- Extracción de características con `feature-extraction`.
- Multilingüe en inglés y chino.
- No hay información sobre tool calling, function calling, uso como agente ni modos de razonamiento especiales en la información proporcionada.

## Casos de uso

- Preguntas y respuestas sobre documentos escaneados: el modelo acepta imagen y texto en la misma entrada y responde en inglés o chino, útil para digitalizar formularios y facturas sin depender de OCR comercial.
- Asistentes visuales en escritorio o portátil: con 3,95 GiB de pesos, cabe en una GPU de consumo de 6-8 GB, lo que permite ejecutar un asistente multimodal local sin enviar imágenes a la nube.
- Clasificación y etiquetado de imágenes en lotes: mediante el pipeline de feature-extraction y descripciones generadas, adecuado para moderación de contenido o catalogación.
- Prototipado de aplicaciones multimodales con vLLM: el repositorio incluye el comando `vllm serve IteraCompute/InternVL3.5-4B-NVFP4 --dtype auto --max-model-len 8192`, con servicio compatible con OpenAI/Anthropic en la plataforma de IteraCompute.
- Integración en agentes locales de escritorio (IteraBot): la model card menciona el uso combinado con su harness de escritorio, con memoria local y aprobación humana en línea.
- Demo educativa de cuantización FP4: el SQNR medido y las tablas de compresión permiten mostrar en la práctica la técnica NVFP4 y la protección de capas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo `model-index` de la model card aparece con la lista `results` vacía. El autor indica explícitamente que no se declara ningún resultado de precisión a nivel de tarea más allá del modelo base `OpenGVLab/InternVL3_5-4B`, y recomienda evaluar en el hardware objetivo antes de llevar el modelo a producción.

## Requisitos de hardware

- VRAM estimada: 3,95 GiB de pesos (4,24 GB) más overhead de atención y activaciones; el autor marca como objetivo mínimo una GPU de consumo de 6-8 GB.
- GPUs recomendadas: una GPU de consumo de 6-8 GB como mínimo; modelos de mayor VRAM (RTX 4090, A100, H100) también funcionan, pero el peso solo ocupa una fracción de su memoria.
- Compatibilidad con GPU de consumo: sí, es el diseño principal de esta cuantización.
- Despliegue: vLLM (comando incluido en la model card), transformers con `custom_code` y `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3.5-4B-NVFP4 (este) | ~4B | 8192 | NVFP4 (W4A16) | Apache-2.0 | Hugging Face (IteraCompute) |
| OpenGVLab/InternVL3_5-4B | ~4B | no disponible | BF16 nativo (8,81 GiB) | Apache-2.0 | Hugging Face |
| InternVL3.5-4B-MXFP4 | ~4B | no disponible | MXFP4 | Apache-2.0 | Hugging Face (Variante del mismo autor) |

## Limitaciones y advertencias

- La cuantización reduce la precisión de pesos; no hay evaluación de precisión downstream publicada, solo SQNR de reconstrucción (20,453 dB medio). Hay que evaluar en la tarea objetivo antes de producción.
- Sesgos: heredados del modelo base; la model card no detalla sesgos específicos.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas: solo inglés y chino según el modelo base; no se documenta comportamiento en castellano.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base upstream debe revisarse como referencia.
- La model card no incluye información sobre tool calling, agentes ni reasoning explícito; no asumirlos sin verificar.
- La API de IteraCompute aplica una tarifa de servicio del 8 % no reembolsable en canales de pago externos.
- El número de descargas y likes es 0: modelo muy reciente (creado el 2027-01-02), sin historial de uso en la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/InternVL3.5-4B-NVFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-4B
- Variante MXFP4: https://huggingface.co/IteraCompute/InternVL3.5-4B-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Web de IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- IteraBot: https://iteracompute.com/harness/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
