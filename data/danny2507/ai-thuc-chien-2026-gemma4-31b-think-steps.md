# danny2507/ai-thuc-chien-2026-gemma4-31b-think-steps

## Resumen

El modelo `danny2507/ai-thuc-chien-2026-gemma4-31b-think-steps` es un adaptador LoRA de tipo PEFT sobre el modelo base `google/gemma-4-31B-it`, desarrollado por el usuario danny2507. Su objetivo es inducir un razonamiento estructurado en vietnamita siguiendo el esquema "Bước 1, Bước 2, ..., Kết luận" (Paso 1, Paso 2, ..., Conclusión) cuando se activa el modo thinking, aplicado específicamente a tareas de dominio legal y administrativo vietnamita.

El adaptador se entrenó mediante SFT con LoRA (r=32, alpha=32) únicamente sobre la parte lingüística del modelo, sin tocar el módulo de visión. El conjunto de datos cubre 8 tareas concretas con documentación legal en el enunciado, con 7.515 filas que incluyen trazas de razonamiento generadas por el propio Gemma 4 31B.

Se trata de un checkpoint experimental (fechado el 02/12/2026) y no de una versión final. Su relevancia radica en que demuestra que un fine-tuning ligero puede forzar un formato de razonamiento paso a paso en un idioma de bajos recursos como el vietnamita dentro de un dominio tan específico como el legal, aunque con limitaciones significativas en robustez y formato JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal `google/gemma-4-31B-it`; solo se entrena la parte lingüística |
| Parametros totales | No disponible (adaptador LoRA de r=32, alpha=32 sobre base de 31B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 6.144 tokens durante el entrenamiento (contexto del modelo base no disponible) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantización del base no especificada) |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-31B-it` (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`), un modelo multimodal de tipo image-text-to-text. El fine-tuning emplea SFT con LoRA de rango 32 y alpha 32, aplicado exclusivamente a la torre lingüística; el módulo de visión queda congelado. Se usó learning rate 1e-4, 1 epoch, 370 pasos con batch efectivo de 16 y longitud máxima de 6.144 tokens.

El dataset de entrenamiento consta de 7.515 filas con trazas de pensamiento, distribuidas en 8 tareas con documento en el enunciado (1.2, 2.1, 2.2, 2.3, 2.4, 3.1, 3.3, 3.4). Las fuentes incluyen datos sintéticos sobre textos legales reales (3.533 filas), QA administrativo público CSO (1.905), preguntas y acertijos generados por el modelo (1.433), QA de thuvienphapluat.vn con artículos emparejados (292), traffic_qa sobre el Decreto 168/2024 (252) y un benchmark interno (100). Las trazas de razonamiento fueron generadas por el propio Gemma 4 31B: 5.588 filas donde el modelo razonó y acertó, y 1.927 donde se le mostró la respuesta y escribió el razonamiento a la inversa. Las trazas fueron filtradas por el propio modelo, pero no verificadas línea a línea por humanos.

## Capacidades

- Generación de razonamiento estructurado en vietnamita con formato explícito "Bước 1 ... Kết luận" cuando se activa `enable_thinking`.
- Respuesta a preguntas legales y administrativas vietnamitas sobre las 8 tareas entrenadas.
- Emisión de respuestas en JSON para tareas que lo requieren (por ejemplo, `hieu_luc` booleano y `so_ky_hieu`).
- Razonamiento multi-paso sobre metadatos de vigencia de documentos legales (comparación de fechas de entrada en vigor y caducidad).
- Cálculo de F1 factual en tareas de extracción (task 3.3).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes autónomos más allá del razonamiento paso a paso.
- Capacidad multimodal heredada del base, pero el adaptador no entrena la parte visual.
- Modo thinking activable/desactivable mediante `chat_template_kwargs`.

## Casos de uso

- Consulta de vigencia normativa: el modelo compara fechas de entrada en vigor y caducidad de leyes vietnamitas y devuelve un JSON con `hieu_luc` y `so_ky_hieu`, útil para asistentes de compliance legal que necesitan determinar si una norma estaba vigente en una fecha dada.
- Extracción factual de artículos legales: en la tarea 3.3 alcanza F1 de 0,95 con thinking activado, lo que lo hace adecuado para pipelines de extracción de hechos a partir de textos legales estructurados.
- Asistencia a funcionarios públicos en procedimientos administrativos: entrenado con QA del CSO (1.905 filas), puede responder consultas sobre trámites administrativos vietnamitas con razonamiento explícito paso a paso.
- Clasificación y respuesta a infracciones de tráfico: el dataset traffic_qa sobre el Decreto 168/2024 permite responder consultas sobre sanciones de tráfico con justificación normativa.
- Generación de explicaciones auditables: el formato "Bước 1 ... Kết luận" facilita la revisión humana del razonamiento en contextos donde se exige trazabilidad de la decisión.
- Prototipado de asistentes legales en vietnamita: al ser un adaptador LoRA de 1 GB, se puede desplegar junto al base en vLLM con `--enable-lora` para experimentar con subconjuntos de tareas legales antes de invertir en un fine-tuning completo.
- Investigación sobre razonamiento en idiomas de bajos recursos: sirve como caso de estudio de cómo inducir cadenas de pensamiento estructuradas en vietnamita mediante SFT ligero.

## Benchmarks y rendimiento

Resultados reportados por el autor (tasa de acierto; task 3.3 es F1 factual). Las tareas 2.1 y 2.4 se puntúan de forma laxa, aceptando respuestas correctas envueltas en una clave JSON.

| Tarea | Nº preguntas | Base sin thinking | LoRA sin thinking | LoRA con thinking |
|---|---:|---:|---:|---:|
| 2.1 | 43 | 0,56 | 0,56 | 0,74 |
| 2.2 | 55 | 0,96 | 0,89 | 0,96 |
| 2.3 | 112 | 0,88 | 0,92 | 1,00 |
| 2.4 | 55 | 0,87 | 0,89 | 0,91 |
| 3.1 | 32 | 0,97 | 1,00 | 0,53 |
| 3.3 | 200 | 0,00 | 0,93 | 0,95 |
| 3.4 | 32 | 1,00 | 1,00 | 1,00 |

Evaluación de respuesta libre (task 1.2) con un modelo juez distinto, escala 1-5, sobre 297 preguntas: base 1,62; LoRA sin thinking 1,66; LoRA con thinking 1,59.

Adherencia al formato thinking: sobre 853 preguntas de las 8 tareas, sin prefijo inyectado, 843/853 respuestas abren el bloque de pensamiento con "Bước 1" y contienen "Kết luận". El modelo base logra 0/853.

Con evaluación estricta de clave JSON, la tarea 2.1 cae a 0,02 y la 2.4 a 0,38 al activar thinking.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,0 GB en el repositorio; el modelo base de 31B requiere cargarse aparte.
- VRAM estimada para el base en bfloat16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 80 GB para inferencia cómoda.
- GPU recomendadas: A100 80GB, H100 80GB, o múltiples GPUs con tensor parallelism. Para cuantización en 4 bits (no documentada por el autor) podría intentarse en 2×RTX 4090 de 24 GB, pero no hay confirmación de que el adaptador funcione correctamente sobre versiones cuantizadas.
- No cabe en una única GPU de consumo (RTX 4090, 3090) en bfloat16.
- Despliegue recomendado por el autor: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules think-steps=<repo>` y `--dtype bfloat16`. También se documenta Transformers + PEFT, aunque el autor indica que ese fragmento no fue probado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `danny2507/ai-thuc-chien-2026-gemma4-31b-think-steps` | LoRA sobre 31B | 6.144 (entrenamiento) | Apache 2.0 | Razonamiento legal en vietnamita | Hugging Face |
| `google/gemma-4-31B-it` (base) | 31B | No disponible | Apache 2.0 | Modelo multimodal generalista | Hugging Face |
| Alternativas de fine-tuning legal en vietnamita | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores LoRA comparables de razonamiento legal en vietnamita publicados en la información proporcionada.

## Limitaciones y advertencias

- La tarea 3.1 se degrada severamente al activar thinking: pasa de 1,00 a 0,53.
- Errores de formato JSON con thinking activado: con evaluación estricta, la tarea 2.1 cae a 0,02 y la 2.4 a 0,38.
- Las preguntas libres sin documento en el enunciado siguen siendo débiles (task 1.2 con puntuación 1,59 sobre 5, inferior al base 1,62 al activar thinking).
- Los números de documento y de artículo citados en el razonamiento pueden ser incorrectos incluso cuando la respuesta final es correcta.
- El número de preguntas de test por tarea es reducido y parte de los datos son sintéticos o generados por el propio modelo.
- Solo se han entrenado 8 tareas concretas; el comportamiento fuera de ellas no está caracterizado.
- Las trazas de razonamiento no fueron verificadas línea a línea por humanos, solo filtradas por el propio modelo.
- Checkpoint experimental (02/12/2026), no es versión final.
- El dataset incluye contenido de terceros (por ejemplo, QA de thuvienphapluat.vn); el usuario debe verificar los términos de esas fuentes para uso comercial.
- Aunque la licencia del base y del adaptador es Apache 2.0, la procedencia de los datos de entrenamiento introduce un riesgo legal adicional que el autor señala explícitamente.
- No se documenta comportamiento multilingüe fuera del vietnamita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danny2507/ai-thuc-chien-2026-gemma4-31b-think-steps
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Ejemplos de razonamiento (`mau-thinking.md`): https://huggingface.co/danny2507/ai-thuc-chien-2026-gemma4-31b-think-steps/blob/main/mau-thinking.md
