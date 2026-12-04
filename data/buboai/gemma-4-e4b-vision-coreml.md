# BuboAI/gemma-4-e4b-vision-coreml

## Resumen

Gemma 4 E4B Vision CoreML es una conversión precompilada del modelo multimodal `google/gemma-4-E4B-it` de Google, empaquetada por BuboAI como un bundle CoreML diseñado para ejecutarse íntegramente en la Apple Neural Engine (ANE). El objetivo es permitir inferencia multimodal (texto e imagen) en dispositivos Apple sin dependencia de la GPU Metal, con un consumo de memoria activa reducido y compatibilidad con ejecución en segundo plano o con la pantalla bloqueada en iOS 18–27.

El paquete aplica cuantización INT6 con palettización LUT (k-means) sobre los pesos del transformer, la cabeza de lenguaje y el codificador de visión, y utiliza embeddings en INT8 e INT4 mapeados en memoria (mmap) para minimizar la RAM activa. Incluye grafos multifunción con pesos compartidos para prefill en lotes de 64 tokens y decodificación token a token, además de un codificador de visión ViT que se carga de forma perezosa solo cuando se adjunta una imagen.

Es relevante para desarrolladores que quieran desplegar un modelo de lenguaje multimodal de tamaño medio (familia E4B, con atención de ventana deslizante y KV compartida) en iPhone, iPad o Mac con Neural Engine, priorizando eficiencia energética y arranque determinista frente a la flexibilidad de un runtime GPU/CPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4) con atención heterogénea: sliding window (`head_dim=256`, `window=512`, `theta=10.000`) + atención global (`global_head_dim=512`, RoPE proporcional `0.25`, `theta=1.000.000`); KV-sharing en las 18 capas superiores (24–41); Per-Layer Embeddings (PLE) |
| Parametros totales | no disponible (familia E4B; el bundle pesa 8,1 GB en el repo, 5,75 GB de pesos cuantizados) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana deslizante de 512 tokens en las capas sliding; contexto global no especificado) |
| Tipos de cuantizacion | INT6 LUT palettization (`fast_kmeans` para `ple_proj`, `chunk_0..5`, `lm_head_0..3` y `vision_encoder`; `kmeans1d` para `chunk_6`), embeddings de tokens INT8, PLE INT4 |
| Idiomas soportados | no disponible (heredados del modelo base `gemma-4-E4B-it`, multilingüe) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | CoreML (`.mlmodelc`), binarios mmap `embed_tokens_q8.bin` y `embed_ple_q4.bin`; metadatos y tokenizer en `hf_model/` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un transformer multimodal instruction-tuned de la familia Gemma 4. La conversión de BuboAI preserva la arquitectura nativa: atención híbrida con capas de ventana deslizante (512 tokens, `head_dim=256`) y capas de atención global (`global_head_dim=512` con RoPE proporcional 0.25 y `theta=1.000.000`), KV-sharing en las capas 24–41 y Per-Layer Embeddings (PLE). El bundle se organiza en 7 chunks de transformer con pesos compartidos entre los grafos `prefill` (T=64) y `decode` (T=1), más 4 slices de la cabeza LM sobre un vocabulario de 262.144 tokens.

La cuantización es mixta y determinista: INT6 con palettización LUT por grupos de tamaño 32, usando `fast_kmeans` ponderado por D² para preservar canales atípicos en la mayoría de bloques y `kmeans1d` globalmente óptimo en el chunk final (coseno de 0.9985 frente a FP16). Los embeddings de tokens se almacenan en INT8 y los PLE en INT4, ambos con mmap para no ocupar RAM activa. El codificador de visión es un ViT independiente que transforma imágenes de 480×480 en 100 soft tokens y permanece descargado durante el chat de solo texto. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni etapas de RLHF/DPO más allá de que el modelo base es instruction-tuned.

## Capacidades

- Generación de texto y razonamiento instruction-tuned, heredados del modelo base Gemma 4 E4B IT.
- Modo de razonamiento nativo con etiquetas think (canales `thought`).
- Comprensión de imágenes mediante el codificador ViT (480×480 → 100 soft tokens), con carga perezosa.
- Capacidades multilingües heredadas del modelo base (idiomas concretos no especificados).
- Procesamiento por lotes de prompts en la ANE (prefill T=64) con hasta 500+ tok/s en A18 Pro según el autor.
- Ejecución stateless sin `MLState`, compatible con pantalla bloqueada y ejecución en segundo plano en la ANE.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional on-device en iOS: el bundle stateless permite mantener conversaciones multi-turno en segundo plano o con la pantalla bloqueada, sin depender de la GPU Metal, lo que reduce consumo energético en iPhone y iPad.
- Descripción y análisis de imágenes en apps de accesibilidad: el codificador ViT de carga perezosa convierte una foto de 480×480 en 100 soft tokens y el modelo genera descripciones sin mantener el encoder en RAM cuando no se usa.
- Chat de solo texto con bajo consumo de memoria: los embeddings INT8 e INT4 con mmap mantienen la RAM activa en torno a 3,4 GB durante el streaming prefill, adecuado para dispositivos con memoria limitada.
- Procesamiento por lotes de prompts largos en Mac con Neural Engine: el grafo `prefill` T=64 con pesos compartidos acelera la ingesta inicial de contexto antes de pasar a decodificación T=1.
- Clasificación y extracción de información de documentos escaneados: combinación de OCR previo y el modelo multimodal para resumir o responder preguntas sobre el contenido de la imagen.
- Prototipado de asistentes multimodales offline: al no requerir red ni GPU, sirve para demos y pruebas de concepto en entornos sin conectividad o con requisitos de privacidad estrictos.
- Integración en apps de notas o correo: resumen y reescritura de texto con el modelo IT, aprovechando el modo de razonamiento para tareas de varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas de rendimiento de inferencia: hasta 500+ tok/s en prefill sobre A18 Pro, RAM activa de ~3,4 GB durante el streaming prefill y una similitud coseno de 0.9985 del chunk final cuantizado frente a FP16.

## Requisitos de hardware

- VRAM/RAM: pesos cuantizados de 5,75 GB en total; RAM activa estimada de ~3,4 GB durante el streaming prefill; embeddings en mmap con cero RAM activa.
- Hardware objetivo: Apple Neural Engine en chips A18 Pro (iPhone 16 Pro y posteriores) y familias M-series de Apple Silicon; compatible con iOS 18–27.
- No requiere GPU Metal; el codificador de visión ocupa 0 MB de RAM cuando no se adjunta imagen.
- Cabe en dispositivos consumer Apple con Neural Engine; no está pensado para GPU NVIDIA ni para despliegue en servidores x86.
- Opciones de despliegue: CoreML / ANE nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput reportado: 500+ tok/s en prefill (T=64) sobre A18 Pro; latencia de decodificación T=1 no especificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue |
|---|---|---|---|---|---|
| BuboAI/gemma-4-e4b-vision-coreml | no disponible (familia E4B) | no disponible (sliding 512) | Sí (ViT 480×480) | Gemma Terms of Use | CoreML / ANE |
| google/gemma-4-E4B-it | no disponible (familia E4B) | no disponible | Sí | Gemma Terms of Use | PyTorch, vLLM, etc. |
| Conversiones CoreML de LLM (p. ej. familias Llama/Qwen) | variable | variable | depende del modelo | variable | CoreML / ANE |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base Gemma 4 E4B IT; no se documentan evaluaciones de sesgo específicas para esta conversión.
- Alucinación: riesgo inherente al modelo base; la cuantización INT6 puede introducir degradación adicional no medida en tareas de razonamiento largo.
- Contexto: la ventana deslizante de 512 tokens limita la coherencia en conversaciones muy largas; el contexto global efectivo no se especifica.
- Idiomas: la lista concreta de idiomas soportados no está disponible en la información proporcionada.
- Licencia: sujeta a los Gemma Terms of Use; es necesario revisar las restricciones de uso comercial y de redistribución antes de integrarlo en productos.
- Plataforma: exclusivo para Apple Neural Engine (iOS 18–27 y Apple Silicon); no es portable a otros runtimes sin reconversión.
- Madurez: el repositorio no tiene descargas ni likes y fue creado en noviembre de 2026; no hay evidencia de uso en producción ni validación independiente.
- Cuantización: la palettización INT6 con LUT es determinista pero agresiva; conviene validar la calidad frente al modelo base en el dominio de aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuboAI/gemma-4-e4b-vision-coreml
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
