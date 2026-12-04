# listeningpost/LP-Decision-400M

## Resumen

LP-Decision-400M es un motor de decisión tipado ("typed decision engine") de 395 millones de parámetros desarrollado por Listening Post. Se construye mediante una técnica que el autor denomina Weight-Space Programming: una fusión ortogonal de task vectors (sin reentrenamiento) que combina el modelo base ModernBERT-large de Answer.AI con dos derivados del mismo: Oko-Erabu-400M-v0.1 de okonomi-inc (que aporta el runtime de decisión nativo `erabu.py` y la cabeza de decisión) y ModernBERT-large-zeroshot-v2.0 de MoritzLaurer (del que se incorpora un 12% como vector de tarea). El resultado es un modelo que, dado un estado textual y un conjunto de preguntas con opciones, devuelve una decisión estructurada.

El modelo resuelve el problema de la toma de decisiones automática y auditable en entornos de producción: clasificación y elección de acciones sobre tickets, casos o estados textuales, con latencias muy bajas. Su relevancia radica en tres factores: licencia Apache-2.0 con procedencia declarada 100% estadounidense y comercialmente segura, ausencia de entrenamiento sobre benchmarks (sin contaminación), y una latencia medida de 11,3 ms de mediana en una GPU RTX PRO 6000 con batch size 1.

La arquitectura subyacente es ModernBERT-large (encoder transformer bidireccional), con 395.881.664 parámetros totales y un repositorio de 0,8 GB en safetensors. El autor reporta un Public Decision Index 0.3 de 31,16 (raw 49,36), una mejora de +0,39 respecto a Oko-Erabu-400M-v0.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer bidireccional), con cabeza de decisión Erabu |
| Parametros totales | 395.881.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (ModernBERT-large soporta hasta 8192 tokens, dato no confirmado en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | answerdotai/ModernBERT-large; okonomi-inc/Oko-Erabu-400M-v0.1; MoritzLaurer/ModernBERT-large-zeroshot-v2.0 |
| Tamano del repositorio | 0,8 GB |
| Runtime | `erabu.py` (runtime de decisión nativo de Oko-Erabu) |
| Metodo de construccion | Weight-Space Programming (fusión ortogonal de task vectors, sin reentrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer bidireccional con atención optimizada para secuencias largas y RoPE. Sobre esa base, Listening Post aplica Weight-Space Programming: en lugar de entrenar, calcula el task vector de MoritzLaurer/ModernBERT-large-zeroshot-v2.0 respecto al base compartido ModernBERT-large y lo fusiona de forma ortogonal (con un peso del 12%) sobre Oko-Erabu-400M-v0.1, que también deriva del mismo base. Esta operación preserva la cabeza de decisión y el runtime `erabu.py` nativos de Oko-Erabu, de modo que el modelo resultante mantiene la interfaz de decisión tipada original.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO, ya que el proceso no implica entrenamiento adicional. El autor declara explícitamente "zero benchmark training or contamination", es decir, que el modelo no se ha entrenado sobre los benchmarks que reporta. La innovación técnica destacable es precisamente el método de fusión en el espacio de pesos, que permite mejorar un modelo de decisión sin reentrenamiento y manteniendo la compatibilidad con el runtime original.

## Capacidades

- Toma de decisiones tipada: dado un estado textual (`state`) y un conjunto de preguntas con opciones y criterios, devuelve una decisión estructurada (por ejemplo, `refund` o `escalate`).
- Clasificación y elección de acciones sobre texto: tickets, casos, incidencias, estados de flujo.
- Interfaz programática mediante el runtime `erabu.py` (`Erabu.from_pretrained(...)` y `engine.decide(...)`).
- Soporte de preguntas con tipo `choice` y criterios etiquetados; no se documentan otros tipos de pregunta en la información disponible.
- Ejecución en GPU (parámetro `device="cuda"` en el quickstart) y presumiblemente en CPU, aunque no se detalla.
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como `state` y un conjunto de acciones posibles (reembolsar, escalar a fraude, cerrar) y devuelve la acción elegida. La latencia de 11,3 ms de mediana permite integrarlo en la ruta síncrona de un sistema de ticketing.
- Clasificación de incidencias en producción: dado un estado textual de una alerta o un caso, seleccionar la categoría o el equipo de escalado correspondiente, con criterios definidos por etiqueta.
- Triaje en atención al cliente: decidir la siguiente acción sobre una conversación o un caso abierto, con opciones acotadas y auditables, aprovechando que el modelo no genera texto libre y por tanto reduce el riesgo de respuestas inventadas.
- Moderación y decisión de contenido: elegir entre acciones predefinidas (aprobar, revisar, rechazar) sobre un texto de entrada, con criterios explícitos por opción.
- Automatización de flujos de aprobación: decidir si una solicitud cumple criterios y debe aprobarse o escalarse, integrando el modelo como componente de decisión dentro de un pipeline.
- Evaluación de casos con criterios múltiples: plantear varias preguntas tipadas sobre el mismo estado (por ejemplo, acción y prioridad) y obtener decisiones estructuradas en una sola llamada.
- Despliegue en entornos con requisitos de licencia estrictos: al ser Apache-2.0 y con procedencia declarada comercialmente segura, encaja en productos que no pueden usar pesos con licencias restrictivas.

## Benchmarks y rendimiento

El autor reporta resultados sobre el Public Decision Index 0.3 con 140.620 peticiones, pero no proporciona comparación con MMLU, HumanEval, GSM8K ni benchmarks estándar de NLP.

| Metrica | Resultado |
|---|---|
| Public Decision Index 0.3 | 31,16 |
| Raw Index | 49,36 |
| Mejora sobre Oko-Erabu-400M-v0.1 | +0,39 (30,77 → 31,16) |
| Dev-24 (validación) | +0,26 |
| Unseen-13 (held-out) | +0,18 |
| Latencia p50 (RTX PRO 6000, bs=1, 248 peticiones) | 11,30 ms |
| Latencia media | 81,93 ms |
| Latencia p80 | 35,71 ms |
| Latencia p95 | 259,97 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 395,9 M de parámetros en fp32 el peso ronda 1,6 GB; en fp16 unos 0,8 GB; en int8 unos 0,4 GB (estimaciones a partir del recuento de parámetros, no confirmadas por el autor).
- GPU recomendadas: el autor mide latencia en una NVIDIA RTX PRO 6000. Por tamaño, el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 12 GB en adelante), aunque no se confirma compatibilidad.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no hay confirmación oficial de despliegue en estas GPU.
- Opciones de despliegue: el runtime nativo es `erabu.py` (paquete `erabu`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia medida: p50 11,30 ms, media 81,93 ms, p80 35,71 ms, p95 259,97 ms con batch size 1 en RTX PRO 6000. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LP-Decision-400M | 395,9 M | no disponible | Apache-2.0 | Decision Index 0.3: 31,16; p50 11,3 ms en RTX PRO 6000 |
| Oko-Erabu-400M-v0.1 | ~400 M | no disponible | no disponible | Modelo de decisión base; Decision Index 0.3: 30,77 |
| MoritzLaurer/ModernBERT-large-zeroshot-v2.0 | ~395 M | no disponible | no disponible | Modelo de zero-shot classification; aporta el 12% del task vector |
| answerdotai/ModernBERT-large | ~395 M | 8192 tokens (según documentación pública de ModernBERT) | Apache-2.0 | Encoder base compartido por los tres derivados |

La comparativa con modelos de decisión de otras familias (por ejemplo, clasificadores zero-shot o LLMs pequeños con salida estructurada) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de decisión tipada, no un generador de texto: no debe esperarse generación libre, razonamiento multi-paso ni conversación abierta.
- Sin datos publicados sobre sesgos; al derivar de ModernBERT-large, puede heredar sesgos presentes en los datos de preentrenamiento de ese modelo.
- Riesgo de alucinación: al elegir entre opciones predefinidas, el riesgo se limita a la selección incorrecta, pero no hay evaluación de calibración ni de casos fuera de distribución más allá de Unseen-13.
- Idiomas soportados no documentados; no se garantiza funcionamiento fuera del inglés.
- Longitud de contexto no confirmada en la información proporcionada.
- El índice de evaluación (Public Decision Index 0.3) es una métrica propia del autor; no es un benchmark estándar y no permite comparación directa con otros modelos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa muy limitados.
- Licencia Apache-2.0 permite uso comercial, pero la procedencia declarada ("100% US") es una afirmación del autor que conviene verificar de forma independiente antes de usarla en contextos regulados.
- Dependencia del runtime `erabu.py` y de la cabeza de decisión de Oko-Erabu: la portabilidad a otros frameworks no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/LP-Decision-400M
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Modelo de decisión de origen: https://huggingface.co/okonomi-inc/Oko-Erabu-400M-v0.1
- Modelo de zero-shot classification: https://huggingface.co/MoritzLaurer/ModernBERT-large-zeroshot-v2.0
