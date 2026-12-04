# DICPlay/RusMind-Sokol-4.7

## Resumen

RusMind Sokol 4.7 (Сокол) es un modelo de lenguaje de 8.953.803.264 parámetros desarrollado por DICPlay (Rusia), especializado en ruso y con modo de razonamiento explícito. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-9B, adaptado con datos propios y fuentes abiertas sobre lengua y cultura rusa, historia, regiones y legislación de la Federación Rusa, además de razonamiento, comprensión de contexto y uso de herramientas. Forma parte de la familia RusMind, en la que ocupa el escalón superior de la línea junto a modelos menores como Zernyshko, Malysh, Momentum, Vspyshka y Znanie.

El modelo resuelve el problema de dotar a un transformer de ~9 mil millones de parámetros de capacidades de razonamiento multi-paso y conocimiento profundo del dominio ruso, manteniendo la posibilidad de ejecución totalmente offline en hardware de consumo. Según la model card, alcanza 0,279 en el benchmark ruso MERA v2, lo que lo sitúa como primera posición entre modelos de menos de 10 mil millones de parámetros y por delante de modelos mucho mayores como GigaChat 3.5 Ultra (432B), T-pro (33B) o Llama 4 Maverick (400B) en varias métricas.

Es relevante ahora porque combina tres factores poco habituales en su rango: licencia propia con opción comercial, pesos publicados en safetensors y GGUF (compatible con llama.cpp) y un enfoque explícito en el mercado rusoparlante. La ficha se basa en la información pública disponible en Hugging Face y en la model card; los datos no confirmados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B; familia `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (publicado en el repo); otras cuantizaciones no disponibles |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | `rusmind-license` (licencia propia; ver LICENSE en el repo) |
| Formato de pesos | Safetensors y GGUF |
| Libreria / runtime | Transformers, llama.cpp (tag `offline`) |
| Tamano del repo | 109,4 GB |
| Pipeline | text-generation |
| Fecha de creacion | 2026-10-23 |
| Ultima actualizacion | 2026-12-03 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only heredado de Qwen3.5-9B, con 8,95 mil millones de parámetros densos (no es un modelo MoE). El autor no publica detalles sobre número de capas, dimensión oculta, número de cabezas de atención ni longitud de contexto en la información disponible. Tampoco se especifica si se empleó atención lineal, decodificación especulativa u otras innovaciones de inferencia; el tag `qwen3_5_text` sugiere que conserva la pila textual del modelo base.

El entrenamiento consistió en un fine-tuning sobre datos propios de DICPlay y fuentes abiertas: leyes, manuales de historia, hechos y fuentes culturales rusas, junto con datos sintéticos orientados a razonamiento, comprensión de contexto, trabajo con documentos y uso de herramientas. La model card menciona un "modo de razonamiento" en el que el modelo planifica la tarea paso a paso antes de responder, pero no detalla si hubo RLHF, DPO u otra etapa de alineamiento, ni el volumen de tokens de entrenamiento. No se dispone de información sobre la composición exacta del dataset ni sobre el proceso de destilación o ajuste de instrucciones.

## Capacidades

- Generación de texto en ruso e inglés con corrección ortográfica y de puntuación en ruso.
- Razonamiento multi-paso con modo de pensamiento explícito (etiquetas think) antes de la respuesta final.
- Comprensión de contexto largo y de personajes, incluyendo tareas de "teoría de la mente" y acertijos.
- Conocimiento específico de Rusia: historia, cultura, regiones, pueblos y legislación de la Federación Rusa.
- Ejecución de instrucciones complejas con múltiples requisitos simultáneos (la model card afirma hasta 8 veces más precisión que T-pro en esta tarea).
- Tool calling y function calling para integración con agentes y APIs.
- Tareas agénticas multi-paso.
- Ejecución totalmente offline, sin conexión a internet.
- Capacidades multilingües limitadas a ruso e inglés.
- No se declara soporte de visión, audio ni modalidades adicionales.

## Casos de uso

- Atención al cliente en ruso: el modelo puede gestionar conversaciones multi-turno con contexto cultural y legal ruso, y su modo de razonamiento le permite resolver consultas ambiguas antes de responder; es adecuado por su conocimiento de legislación y regiones de la Federación Rusa.
- Asistencia legal y administrativa: redacción y revisión de documentos con referencias al marco legal ruso, gracias al entrenamiento específico en leyes y normativa.
- Generación y revisión de código con tool calling: puede integrarse en pipelines de CI/CD o asistentes de IDE que invoquen funciones externas, aprovechando su soporte de function calling y su ejecución offline.
- Agentes autónomos en entornos sin conectividad: al ejecutarse con llama.cpp y pesos GGUF, puede desplegarse en estaciones de trabajo aisladas para tareas de extracción, resumen y planificación multi-paso.
- Educación y divulgación histórica: generación de material didáctico sobre historia y cultura rusa, con capacidad de razonar y estructurar explicaciones paso a paso.
- Corrección y edición de textos en ruso: ortografía, puntuación y estilo, adecuado para herramientas de ofimática o editoriales que trabajen con contenido rusoparlante.
- Procesamiento de documentos largos: resumen y extracción de información de contratos, informes o expedientes, apoyándose en su comprensión de contexto y en el modo de razonamiento.
- Investigación en PLN rusoparlante: modelo de referencia para experimentos con razonamiento y agentes en ruso, con pesos abiertos y licencia propia.

## Benchmarks y rendimiento

Resultados declarados por el autor en MERA v2 (Multimodal Evaluation for Russian-language Architectures), según la model card:

| Benchmark / metrica | RusMind Sokol 4.7 | GigaChat 3.5 Ultra (432B) | T-pro (33B) | Gemma 4 26B | Qwen3.5-9B | Gemma 4 E4B |
|---|---|---|---|---|---|---|
| MERA v2 (global) | 0,279 | 0,249 | 0,196 | 0,279 | 0,186 | 0,170 |
| Razonamiento | 0,459 | 0,429 | No disponible | No disponible | No disponible | No disponible |
| Comprension de personas | 0,300 | No disponible | 0,249 | No disponible | No disponible | No disponible |
| Cultura y regiones de Rusia | 0,277 | No disponible | 0,233 | No disponible | No disponible | No disponible |
| Instrucciones complejas | "hasta 8x mas preciso que T-pro" | No disponible | Referencia | "casi 3x menos preciso" | No disponible | No disponible |
| Tool calling | "2,6x mejor que Gemma 4 26B" | No disponible | No disponible | Referencia | No disponible | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Las cifras de MERA proceden del autor y no han sido verificadas de forma independiente en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 18 GB solo para pesos, más overhead de contexto y KV cache; se recomienda 24 GB o más.
- VRAM estimada en cuantización GGUF de 8 bits: en torno a 9-10 GB; en Q4_K_M: en torno a 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para FP16 en una sola tarjeta; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con FP16 y en RTX 3060/4060 Ti (12-16 GB) con cuantizaciones GGUF de 4-8 bits.
- Opciones de despliegue: Transformers (safetensors), llama.cpp y entornos compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints. No se confirma soporte de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Sokol 4.7 | 8,95B | No disponible | 0,279 | `rusmind-license` (propia) | Pesos abiertos en HF (safetensors + GGUF) |
| Qwen3.5-9B (base) | 9B | No disponible | 0,186 | Segun modelo base | Pesos abiertos en HF |
| Gemma 4 26B | 26B | No disponible | 0,279 | Licencia Gemma | Pesos abiertos |
| T-pro (T-Bank) | 33B | No disponible | 0,196 | Propietaria | API / acceso restringido |
| GigaChat 3.5 Ultra | 432B | No disponible | 0,249 | Propietaria | API |

La comparativa se basa en las cifras declaradas por el autor en MERA v2; no se dispone de comparaciones independientes en otros benchmarks.

## Limitaciones y advertencias

- Sesgos: el entrenamiento está centrado en fuentes rusas oficiales, históricas y culturales, lo que puede introducir sesgos de perspectiva nacional y de selección de fuentes.
- Riesgo de alucinación: como todo modelo generativo, puede inventar hechos, especialmente en dominios legales o históricos; el modo de razonamiento no elimina este riesgo.
- Cobertura lingüística limitada a ruso e inglés; el rendimiento en otras lenguas no está documentado.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en contextos muy largos sin validación propia.
- Licencia `rusmind-license`: es una licencia propia, no OSI; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial. La model card indica que las organizaciones deben contactar al autor para obtener licencia.
- Las cifras de MERA v2 proceden del autor y no se han verificado de forma independiente en esta ficha.
- No se documentan etapas de alineamiento (RLHF/DPO) ni evaluaciones de seguridad o sesgo.
- El tamaño del repo (109,4 GB) incluye múltiples formatos; conviene descargar solo los archivos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Demo / acceso: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo predecesor en la línea: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo superior de la línea: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
