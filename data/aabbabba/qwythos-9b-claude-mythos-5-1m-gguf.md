# aabbabba/Qwythos-9B-Claude-Mythos-5-1M-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M es un modelo de razonamiento de 9.000 millones de parámetros derivado del Qwen3.5-9B base mediante post-entrenamiento de parámetros completos sobre más de 500 millones de tokens de trazas de tipo Claude Mythos / Claude Fable con cadena de pensamiento generadas internamente por la herramienta `rethink` de Empero AI. El modelo lo desarrolla Empero (empero.org) y esta ficha concreta es una cuantización GGUF publicada por el usuario `aabbabba` para su uso en llama.cpp, Ollama, LM Studio, jan y KoboldCpp.

El modelo destaca por combinar una ventana de contexto de 1.048.576 tokens (1M) mediante escalado YaRN activado por defecto, soporte nativo de function calling según la especificación de Qwen3.5 y capacidad multimodal de entrada de imagen heredada del tower de visión de Qwen3.5-9B, que quedó congelado durante el SFT (el entrenamiento fue solo de texto). Según la model card, supera al Qwen3.5-9B base en evaluaciones emparejadas con +34 puntos en MMLU, +30 puntos en gsm8k-strict y +19 puntos en gsm8k-flex.

La relevancia actual de esta publicación radica en que ofrece pesos cuantizados listos para ejecución local en hardware de consumo, con variantes que incluyen la cabeza MTP (multi-token prediction) restaurada para decodificación especulativa en llama.cpp, además del proyector de visión `mmproj` necesario para entrada de imágenes. El repositorio ocupa 96,2 GB e incluye cinco niveles de cuantización en dos familias (normal y MTP) más el proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5-9B, con cabeza MTP opcional (multi-token prediction) y rope-scaling YaRN |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) vía YaRN activado por defecto |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 (cada una en variante normal y variante MTP) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Vision | Proyector CLIP-style `mmproj-*.gguf` (F16, 0,92 GB) requerido para imágenes |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 96,2 GB |

## Arquitectura y entrenamiento

Qwythos-9B es un transformer denso de 8,95B parámetros construido sobre Qwen3.5-9B. El post-entrenamiento se realizó sobre parámetros completos (full-parameter) con más de 500 millones de tokens de trazas de razonamiento de alta calidad con cadena de pensamiento, generadas por la herramienta interna `rethink` de Empero AI a partir de trazas de tipo Claude Mythos / Claude Fable. El modelo soporta function calling nativo conforme a la especificación de Qwen3.5 y extiende el contexto hasta 1M tokens mediante YaRN habilitado por defecto.

Una innovación técnica destacable es la restauración de la cabeza MTP (multi-token prediction) compatible con Qwen3.5 dentro de los GGUF, lo que permite decodificación especulativa con `--spec-type draft-mtp` en builds recientes de llama.cpp. El tower de visión se hereda sin cambios de Qwen3.5-9B: permaneció congelado durante el SFT, por lo que el comportamiento multimodal es idéntico al del base y el `mmproj` es intercambiable con cualquier `mmproj-*.gguf` de la comunidad para Qwen3.5-9B. No se detalla en la información disponible la composición exacta del dataset de SFT ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento (etiquetas think) entrenada sobre trazas de tipo Claude Mythos.
- Razonamiento matemático reforzado: mejoras reportadas de +30 puntos en gsm8k-strict y +19 en gsm8k-flex frente al base.
- Function calling / tool calling nativo según la especificación de Qwen3.5.
- Capacidades agénticas y razonamiento multi-paso (tag `agentic`).
- Entrada de imagen: descripción detallada, OCR impreso y manuscrito, lectura de gráficos y tablas, comprensión de UI y documentos, razonamiento espacial básico (heredado de Qwen3.5-9B).
- Contexto largo de 1M tokens para documentos extensos y conversaciones multi-turno prolongadas.
- Enfoque "uncensored" según los tags del autor.
- Dominios especializados declarados: ciberseguridad y biomedicina.
- Decodificación especulativa vía cabeza MTP en builds compatibles de llama.cpp.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir libros técnicos, expedientes completos o bases de código y responder preguntas sobre ellos sin fragmentación.
- Asistente de razonamiento matemático: útil en entornos educativos o de verificación donde se requiere cadena de pensamiento explícita y resolución paso a paso de problemas de gsm8k-style.
- Automatización agéntica con tool calling: integrable en pipelines que requieren invocar funciones externas (APIs, calculadoras, bases de datos) gracias al soporte nativo de function calling de Qwen3.5.
- Análisis de imágenes y documentos escaneados: con el proyector `mmproj`, puede hacer OCR de manuscritos, extraer tablas de capturas y describir interfaces para accesibilidad o digitalización.
- Investigación en ciberseguridad y biomedicina: los tags del autor indican entrenamiento orientado a estos dominios; adecuado para asistencia en análisis de vulnerabilidades o revisión de literatura biomédica (con validación humana).
- Despliegue local en estación de trabajo: la cuantización Q4_K_M (5,63 GB) cabe en GPUs de consumo de 8 GB o superiores, permitiendo inferencia privada sin conexión.
- Prototipado rápido con Ollama o LM Studio: el modelo se carga directamente desde el repositorio con `ollama run hf.co/...` y plantilla de chat Qwen3.5 estándar.
- Servidor compatible con OpenAI: `llama-server` expone `/v1/chat/completions` con soporte de imágenes en formato OpenAI, facilitando la integración en aplicaciones existentes.

## Benchmarks y rendimiento

La model card reporta mejoras relativas frente al Qwen3.5-9B base en evaluación emparejada, pero no publica los valores absolutos de cada benchmark en la información disponible.

| Benchmark | Diferencia vs. Qwen3.5-9B base |
|---|---|
| MMLU | +34 puntos |
| gsm8k-strict | +30 puntos |
| gsm8k-flex | +19 puntos |

No se han publicado en la información disponible los valores absolutos de MMLU, HumanEval, GSM8K ni otros benchmarks, ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q4_K_M ≈ 5,6 GB; Q5_K_M ≈ 6,5 GB; Q6_K ≈ 7,4 GB; Q8_0 ≈ 9,5 GB; BF16 ≈ 17,9 GB. Añadir ~0,9 GB si se usa entrada de imagen (`mmproj` F16).
- Las variantes MTP añaden ~0,25-0,5 GB sobre la cuantización equivalente.
- El contexto de 1M tokens requiere KV cache muy grande; en la práctica, para hardware de consumo conviene limitar `-c` a 16K-32K (los ejemplos de la model card usan `-c 16384`).
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 con Q4_K_M o Q5_K_M. En GPUs de 8 GB solo Q4_K_M con contexto moderado.
- GPU profesionales: A100, H100 y L40S permiten BF16 y contextos largos; útiles para servir múltiples peticiones.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli` para visión), Ollama, LM Studio, jan, KoboldCpp. Para MTP se requiere un build reciente de llama.cpp con `--spec-type draft-mtp`.
- Latencia y throughput: no disponibles en la información proporcionada. La cabeza MTP está pensada para acelerar la decodificación especulativa, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M (esta ficha, GGUF) | 8,95B | 1M | Apache 2.0 | Razonamiento + visión + tool calling; cuantizaciones GGUF listas para local |
| Qwen3.5-9B (base) | ~9B | no disponible en esta ficha | no disponible en esta ficha | Modelo base; Qwythos reporta +34 MMLU, +30 gsm8k-strict y +19 gsm8k-flex frente a él |
| Qwen3.5-9B `mmproj` de la comunidad | n/a | n/a | n/a | Proyector de visión intercambiable con el de Qwythos |

No se dispone en la información proporcionada de datos de benchmarks absolutos ni de comparaciones con otros modelos de 9B de la competencia (Llama, Gemma, Mistral), por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Modelo solo en inglés: no se declaran capacidades multilingües, por lo que su uso en castellano no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, especialmente en dominios especializados (ciberseguridad, biomedicina), requiere validación humana.
- La etiqueta "uncensored" implica que el modelo puede no rechazar solicitudes sensibles; conviene aplicar filtros propios en producción.
- El tower de visión está congelado y es idéntico al de Qwen3.5-9B base: las capacidades visuales no se han reforzado con el SFT.
- El contexto de 1M tokens es teórico: en hardware de consumo el KV cache lo hace inviable; en la práctica se limita a decenas de miles de tokens.
- La cabeza MTP requiere builds recientes de llama.cpp; en runtimes sin soporte hay que usar las variantes normales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las trazas de entrenamiento (tipo Claude Mythos) pueden tener implicaciones legales que el usuario debe verificar por su cuenta.
- Repositorio de 96,2 GB: la descarga completa es costosa; conviene bajar solo la cuantización necesaria.
- Publicado por un usuario individual (`aabbabba`) a partir del modelo de Empero: no hay garantía de mantenimiento ni de que las cuantizaciones hayan sido validadas más allá de lo indicado ("fixed v3").
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación comunitaria todavía inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aabbabba/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Web de Empero: https://empero.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen del modelo: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M/resolve/main/assets/qwythos.png
