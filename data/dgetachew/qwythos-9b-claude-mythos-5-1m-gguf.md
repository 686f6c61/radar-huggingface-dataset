# dgetachew/Qwythos-9B-Claude-Mythos-5-1M-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M es un modelo de razonamiento de 9.000 millones de parámetros desarrollado por Empero AI, derivado de Qwen3.5-9B mediante post-entrenamiento de parámetros completos sobre más de 500 millones de tokens de trazas de cadena de pensamiento generadas internamente. Este repositorio concreto, publicado por el usuario dgetachew, contiene las cuantizaciones GGUF del modelo base para su uso en llama.cpp, Ollama, LM Studio, jan y KoboldCpp.

El modelo destaca por combinar una ventana de contexto nativa de 1.048.576 tokens (1M) mediante escalado YaRN activado por defecto, soporte nativo de function calling según la especificación de Qwen3.5, y una torre de visión heredada del modelo base Qwen3.5-9B (congelada durante el SFT, que fue solo de texto). El autor reporta mejoras sustanciales frente a Qwen3.5-9B en evaluaciones emparejadas: +34 puntos en MMLU, +30 en GSM8K estricto y +19 en GSM8K flexible.

La relevancia actual radica en que ofrece capacidades de razonamiento largo, contexto extremo y multimodalidad en un tamaño que cabe en GPUs de consumo con cuantización Q4_K_M (5,63 GB), además de incluir variantes con cabeza MTP (multi-token prediction) para decodificación especulativa en llama.cpp. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), con torre de visión CLIP-style y cabeza MTP opcional |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) vía YaRN rope-scaling activado por defecto |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 (con y sin MTP); mmproj en F16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de ~9B parámetros, y aplica un post-entrenamiento de parámetros completos (full-parameter) sobre más de 500 millones de tokens de trazas de razonamiento de alta calidad (denominadas "Claude Mythos / Claude Fable traces") con cadenas de pensamiento generadas por la herramienta interna `rethink` de Empero AI. La torre de visión se mantiene congelada durante el SFT (que fue exclusivamente de texto), por lo que las capacidades multimodales son idénticas a las del Qwen3.5-9B original.

Entre las innovaciones técnicas destacan: (1) el soporte de contexto de 1M tokens mediante YaRN habilitado por defecto; (2) la restauración de la cabeza MTP (multi-token prediction) compatible con Qwen3.5 dentro de los GGUF, que permite decodificación especulativa con `--spec-type draft-mtp` en llama.cpp; y (3) el soporte nativo de function calling conforme a la especificación de Qwen3.5. El modelo se distribuye con la plantilla de chat estándar de Qwen3.5. No se detalla en la información disponible la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento (etiquetas think), entrenado explícitamente sobre trazas de razonamiento.
- Razonamiento matemático reforzado (mejoras reportadas en GSM8K estricto y flexible).
- Soporte nativo de function calling / tool calling según la especificación de Qwen3.5.
- Capacidades agénticas y razonamiento multi-paso.
- Entrada de imágenes: descripción detallada, OCR (impreso y manuscrito), lectura de gráficos y tablas, comprensión de documentos e interfaces, razonamiento espacial básico.
- Especialización declarada en ciberseguridad y dominios biomédicos (según los tags del repositorio).
- Modelo "uncensored" según los tags (sin filtrado explícito declarado).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Razonamiento matemático y resolución de problemas paso a paso: el modelo ha sido post-entrenado sobre trazas de cadena de pensamiento y muestra mejoras de +30 puntos en GSM8K estricto, lo que lo hace adecuado para tutoría matemática o verificación de cálculos.
- Análisis de documentos largos: con 1M tokens de contexto puede procesar libros completos, expedientes o bases de código extensas en una sola pasada sin fragmentación.
- Agentes autónomos con herramientas: el soporte nativo de function calling permite integrarlo en pipelines donde el modelo invoque APIs, consulte bases de datos o ejecute acciones multi-paso.
- Análisis de imágenes y OCR en producción: la torre de visión permite extraer texto de facturas, formularios o capturas de pantalla y describir contenido visual vía API compatible con OpenAI.
- Asistencia en ciberseguridad: análisis de trazas, explicación de vulnerabilidades y razonamiento sobre protocolos, aprovechando la especialización declarada y la ausencia de filtrado.
- Investigación biomédica: consultas sobre bioquímica, farmacología o interpretación de literatura técnica, como ilustra el ejemplo de la model card sobre inhibición de acetilcolinesterasa.
- Despliegue local en estación de trabajo: con Q4_K_M (5,63 GB) cabe en GPUs de consumo para asistentes de código o chat privado sin conexión.

## Benchmarks y rendimiento

Los únicos datos disponibles son las mejoras relativas reportadas frente al modelo base Qwen3.5-9B en evaluación emparejada. No se publican valores absolutos en la información proporcionada.

| Benchmark | Diferencia vs. Qwen3.5-9B |
|---|---|
| MMLU | +34 puntos |
| GSM8K (strict) | +30 puntos |
| GSM8K (flex) | +19 puntos |

No se han publicado resultados absolutos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q4_K_M ≈ 5,6 GB; Q5_K_M ≈ 6,5 GB; Q6_K ≈ 7,4 GB; Q8_0 ≈ 9,5 GB; BF16 ≈ 17,9 GB. Añadir ~0,9 GB si se usa visión (mmproj F16) y espacio para la caché KV, que crece con el contexto (crítico en ventanas de 1M tokens).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q8_0/BF16 con contexto moderado; RTX 4060 Ti 16 GB o RTX 4070 para Q4_K_M/Q5_K_M; A100/H100 para contextos muy largos o serving concurrente.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 8 GB o más (con margen para contexto); Q8_0 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama, LM Studio, jan, KoboldCpp. Soporte de decodificación especulativa MTP con builds recientes de llama.cpp (`--spec-type draft-mtp`).
- Latencia y throughput: no disponibles. La variante MTP está pensada para acelerar la generación mediante draft speculation, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M (este) | ~8,95B | 1M | Apache 2.0 | GGUF / safetensors | Razonamiento + visión + MTP; solo inglés |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | safetensors | Referencia de comparación; el autor reporta +34 MMLU y +30 GSM8K strict para Qwythos |
| Otros modelos de ~9B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de comparativas detalladas con alternativas de terceros en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- La torre de visión no fue entrenada durante el SFT: las capacidades visuales son las del Qwen3.5-9B base, sin mejora por el post-entrenamiento.
- Modelo marcado como "uncensored": puede generar contenido sensible (ciberseguridad ofensiva, biomedicina) sin filtros, lo que exige salvaguardas propias en producción.
- Riesgo de alucinación inherente a modelos de razonamiento; las trazas de cadena de pensamiento pueden contener errores plausibles.
- Contexto de 1M tokens: la caché KV a esa longitud es muy costosa en memoria; en la práctica requiere GPUs de datacenter o configuraciones de atención eficiente.
- El soporte MTP depende de builds recientes de llama.cpp; en runtimes sin soporte deben usarse los ficheros normales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud en dominios de alto riesgo (médico, legal).
- Repositorio con 0 descargas y 0 likes: ecosistema de validación comunitaria prácticamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dgetachew/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Organización Empero: https://empero.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama (referencia de ejecución): https://ollama.com
