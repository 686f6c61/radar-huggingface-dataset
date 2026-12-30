# IteraCompute/MiniCPM-o-5_5-NVFP4

## Resumen

MiniCPM-o-5_5-NVFP4 es una cuantización en formato NVFP4 (W4A16, `compressed-tensors`) del modelo openbmb/MiniCPM-o-5_5, un modelo MoE omnicanal de tipo agente con arquitectura full-duplex, publicado por IteraCompute y con licencia Apache 2.0 heredada del modelo original. El modelo base es un MoE de 35B parámetros totales con 3B activos (35B-A3B), capaz de procesar y generar visión, audio y texto en una única arquitectura.

El problema que resuelve esta versión es el coste de despliegue: reduce el peso en BF16 de 66,95 GiB a 22,11 GiB (−67,0 %), manteniendo en BF16 nativo las partes críticas para la percepción y el control (codificador de visión `vpm.*`, codificador de audio `apm.*`, módulo de voz `tts.*`, resampler, proyección de audio, routers MoE, puertas de expertos compartidos, puertas recurrentes DeltaNet, embeddings, `lm_head` y normas).

Es relevante ahora porque permite ejecutar un modelo multimodal y agéntico de nivel 35B-A3B en una única GPU de 32-48 GB (RTX 5090, RTX 6000 Ada o Blackwell), algo que en BF16 exigiría 2× 48 GB u 80 GB. El repositorio ocupa 23,8 GB y se distribuye en 5 shards safetensors con integridad verificada mediante SHA256SUMS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con componentes DeltaNet y capacidades omnicanal (visión, audio, TTS), full-duplex |
| Parámetros totales | 35B (denominación 35B-A3B del modelo base) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (E2M1, grupo 16, escala de bloque FP8 E4M3 + escala global FP32), W4A16; módulos críticos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 23,8 GB), `compressed-tensors`, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con aproximadamente 35 000 millones de parámetros totales y unos 3 000 millones activos por token, combinada con capas recurrentes DeltaNet (con puertas de estado que se preservan en BF16). Sobre esa columna vertebral se integran módulos perceptivos y generativos: codificador de visión (`vpm.*`), codificador de audio (`apm.*`), `resampler`, `audio_projection_layer` y módulo de síntesis de voz (`tts.*`), lo que habilita el modo full-duplex (entrada y salida simultáneas de audio y vídeo) que el autor etiqueta como «omni-agent».

La cuantización de IteraCompute aplica NVFP4 de dos niveles a 20 610 matrices lineales del LLM y de los expertos MoE (17,55 GiB empaquetados), con grupo de 16 elementos, escala de bloque FP8 E4M3 y escala global FP32. Se preservan en BF16 4,57 GiB correspondientes a routers MoE, puertas de expertos compartidos, puertas recurrentes DeltaNet, embeddings, `lm_head`, normas y todos los módulos audiovisuales. La fidelidad de reconstrucción de pesos medida es de 20,459 dB de SQNR medio (mínimo 20,41 dB, RMSE equivalente del 9,48 %) sobre 2 141 tensores de salida frente a la revisión `b2edea78` de openbmb/MiniCPM-o-5_5. No hay información sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generación y comprensión de texto en inglés y chino.
- Comprensión de visión (imágenes) mediante `vpm.*` preservado en BF16.
- Comprensión de audio y entrada de vídeo/audio en streaming.
- Síntesis de voz (TTS) mediante el módulo `tts.*` en BF16.
- Operación full-duplex: recepción y emisión simultánea de audio, orientada a agentes conversacionales en tiempo real.
- Soporte de agentes omnicanales y razonamiento multi-paso (etiqueta `omni-agent` en la model card).
- Razónamiento y generación de código como parte del LLM base MoE (sin métricas publicadas para esta cuantización).
- Integración con `transformers` (con `custom_code`) y con vLLM mediante `compressed-tensors`.

## Casos de uso

- Atención al cliente por voz en tiempo real: el modo full-duplex permite escuchar y responder simultáneamente, manteniendo una conversación natural con detección de interrupciones sin turnos rígidos.
- Asistentes de escritorio locales: con 22,11 GiB de pesos cabe en una RTX 5090 (32 GB) y permite ejecutar un agente multimodal con visión, audio y TTS sin depender de la nube.
- Análisis de vídeo y audio en directo: la combinación de `vpm.*` y `apm.*` en BF16 permite transcribir, describir y resumir flujos audiovisuales con menor degradación por cuantización en la percepción.
- Agentes autónomos con tool calling en pipelines internos: el modelo base está orientado a agentes; sirve para orquestar llamadas a herramientas desde un servidor vLLM con una única GPU de 48 GB.
- Generación de respuestas habladas en kioscos o interfaces embebidas: el módulo TTS integrado evita mantener un segundo modelo de síntesis.
- Evaluación e investigación de cuantización FP4: como referencia reproducible con SQNR medido (20,459 dB) y suma de verificación SHA256, es útil para estudiar el impacto de NVFP4 en modelos MoE multimodales.
- Procesamiento de documentos con imágenes y audio (informes, grabaciones, capturas) en entornos con requisitos de privacidad, al poder desplegarse on-premise en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` de la model card declara una entrada sin resultados. El único dato de rendimiento publicado es la fidelidad de reconstrucción de pesos: SQNR medio de 20,459 dB (mínimo 20,41 dB, RMSE equivalente 9,48 %) sobre 2 141 tensores. El autor advierte de que los benchmarks de agente full-duplex con audio y vídeo deben validarse en el runtime de destino (`transformers`/vLLM).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 22,11 GiB (23,75 GB); con caché KV, activaciones y buffers de audio/vídeo se recomienda al menos 32 GB.
- GPU objetivo mínima según el autor: 1× 32-48 GB (RTX 5090, RTX 6000 Ada o Blackwell). En BF16 el modelo base requeriría 2× 48 GB u 80 GB.
- Compatibilidad con GPU de consumo: sí, en RTX 5090 (32 GB); en tarjetas de 24 GB no hay margen confirmado por el autor.
- Opciones de despliegue: vLLM (soporte `compressed-tensors` y FP4) y `transformers` con `custom_code`. No se menciona soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM-o-5_5-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 W4A16, safetensors (22,11 GiB) | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM-o-5_5 (base) | 35B totales / 3B activos | no disponible | BF16, safetensors (66,95 GiB) | Apache 2.0 | Hugging Face |
| IteraCompute/MiniCPM-o-5_5-MXFP4 | 35B totales / 3B activos | no disponible | MXFP4, safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización NVFP4 introduce error de reconstrucción (SQNR 20,459 dB, RMSE equivalente 9,48 %); el impacto en tareas audiovisuales full-duplex no está medido.
- Riesgo de alucinación propio del modelo base: no se han publicado evaluaciones de fidelidad factual para esta versión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo usa `custom_code`, por lo que hay que revisar el código remoto al cargarlo con `transformers` (`trust_remote_code`).
- El soporte NVFP4 depende del runtime: vLLM con `compressed-tensors` en GPU Blackwell o Ada con kernels compatibles; en hardware sin soporte FP4 el rendimiento puede degradarse.
- La model card incluye promociones de productos de IteraCompute (API de pago con comisión del 8 % y aplicación de escritorio IteraBot); no son requisitos técnicos del modelo.
- No hay resultados de benchmarks publicados en el repositorio; cualquier afirmación de rendimiento frente al modelo base debe medirse en el entorno de destino.
- El repositorio tiene 0 descargas y 0 «likes» en el momento de la ficha; se trata de una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/MiniCPM-o-5_5-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Edición MXFP4: https://huggingface.co/IteraCompute/MiniCPM-o-5_5-MXFP4
- Colección de cuantizaciones FP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Repositorio `compressed-tensors` (vLLM): https://github.com/vllm-project/compressed-tensors
- Web de IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de la API: https://iteracompute.com/docs.html
