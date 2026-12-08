# danny2507/ai-thuc-chien-2026-gemma4-31b-think-steps

## Resumen

El modelo `danny2507/ai-thuc-chien-2026-gemma4-31b-think-steps` es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre `google/gemma-4-31B-it`, el modelo instructivo multimodal de Google de 31.000 millones de parámetros. Lo desarrolla el usuario danny2507 en el contexto de una competición vietnamita de IA ("AI Thuc Chien 2026") y su objetivo es forzar al modelo base a razonar en vietnamita siguiendo una plantilla explícita de pasos numerados ("Bước 1, Bước 2, ..., Kết luận") cuando se activa el modo thinking, algo que el modelo original no hace de forma espontánea (0 de 853 respuestas frente a 843 de 853 con el adaptador).

El adaptador está especializado en el dominio legal y administrativo vietnamita: ocho tareas concretas sobre textos normativos, plazos de vigencia, preguntas de oposición pública y tráfico (Nghị định 168/2024). No es un modelo generalista ni una versión final: el autor lo describe explícitamente como un checkpoint experimental fechado el 2 de diciembre de 2026, con solo 370 pasos de entrenamiento y un epoch.

Su relevancia práctica es acotada pero clara: demuestra que un LoRA de rango 32 entrenado con ~7.500 ejemplos puede inducir un formato de razonamiento estructurado en un modelo grande, con mejoras notables en varias tareas (por ejemplo, 3.3 pasa de 0,00 a 0,95) aunque con retrocesos severos en otras (3.1 cae de 1,00 a 0,53 al activar thinking). Es, por tanto, un artefacto de investigación reproducible más que un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, alpha=32) sobre transformer multimodal Gemma 4 31B IT; solo se entrena la torre de lenguaje, no la parte visual |
| Parametros totales | No disponible (el adaptador LoRA ocupa 1,0 GB en el repositorio; el modelo base tiene 31.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la longitud maxima de entrenamiento fue de 6.144 tokens) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y el ejemplo de uso emplea bfloat16 |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre `google/gemma-4-31B-it` (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`), un transformer multimodal del que solo se ajusta la torre de lenguaje. El entrenamiento es SFT con LoRA de rango 32 y alpha 32, learning rate 1e-4, un único epoch (370 pasos, batch efectivo 16) y longitud máxima de 6.144 tokens. El conjunto de datos contiene 7.515 filas con trazas de razonamiento, cubriendo ocho tareas con documentos en el enunciado: 1.2, 2.1, 2.2, 2.3, 2.4, 3.1, 3.3 y 3.4.

La composición del dataset combina datos generados sobre textos legales reales (3.533 filas), preguntas y respuestas de administración pública del CSO (1.905), acertijos y preguntas simuladas generadas por el propio modelo (1.433), QA de thuvienphapluat.vn con artículos legales emparejados (292), traffic_qa sobre el Nghị định 168/2024 (252) y un benchmark interno del equipo (100). Las trazas de pensamiento las produjo el propio Gemma 4 31B: 5.588 filas donde el modelo razonó por sí solo y acertó, y 1.927 donde se le mostró la respuesta y escribió el razonamiento a la inversa. El autor indica que las trazas fueron revisadas y filtradas por el modelo, pero no verificadas línea a línea por humanos, lo que constituye un riesgo de calidad latente.

## Capacidades

- Generación de texto y razonamiento estructurado en vietnamita siguiendo la plantilla "Bước 1 ... Kết luận" cuando se activa el modo thinking.
- Razonamiento legal y administrativo sobre documentos proporcionados en el enunciado: vigencia temporal de normas, preguntas de oposición pública, tráfico.
- Salida en JSON para tareas que lo exigen (por ejemplo, devolver `hieu_luc` y `so_ky_hieu`), aunque con errores de formato frecuentes al activar thinking.
- Hereda del modelo base la naturaleza multimodal (procesador `AutoProcessor` y `AutoModelForImageTextToText`), si bien el adaptador no entrena la torre visual.
- Soporte de modo thinking activable mediante `chat_template_kwargs: {"enable_thinking": true}`.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, uso de agentes o capacidades de audio específicas del adaptador.

## Casos de uso

- Asistencia en consultas de vigencia normativa: el adaptador puede determinar si una ley vietnamita estaba en vigor en una fecha concreta comparando fechas de inicio y fin de vigencia, como muestra el ejemplo del Luật 29/2004/QH11, y devolver el resultado en JSON para integrarlo en un sistema de gestión documental.
- Clasificación y extracción en pipelines de compliance: para tareas 2.3 y 3.3, donde el adaptador alcanza 1,00 y 0,95 respectivamente con thinking activado, puede usarse como extractor de campos legales sobre lotes de documentos con validación posterior.
- Generación de explicaciones auditables: la plantilla "Bước 1 ... Kết luận" produce trazas legibles que un revisor humano puede inspeccionar paso a paso, útil en entornos donde se exige justificar la decisión (administración pública, atención al ciudadano).
- Investigación sobre formatos de razonamiento: sirve como caso de estudio reproducible de cómo un LoRA de rango 32 y 370 pasos altera el comportamiento de razonamiento de un modelo de 31B, con métricas antes/después por tarea.
- Prototipado de asistentes legales en vietnamita: integrado vía vLLM con `--enable-lora`, permite desplegar el adaptador junto al modelo base y comparar respuestas con y sin thinking para calibrar el coste de latencia frente a precisión.
- Evaluación de robustez de formato: útil para medir la tasa de JSON válido en salidas con razonamiento (2.1 cae a 0,02 con validación estricta de claves), lo que informa el diseño de capas de post-procesado y reparación de JSON en producción.
- Docencia y demostraciones: los 13 ejemplos curados en `mau-thinking.md` permiten ilustrar técnicas de SFT con trazas sintéticas y sus límites.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 853 preguntas de ocho tareas (3.3 se mide como F1 de hechos; 2.1 y 2.4 con criterio laxo que acepta la respuesta correcta envuelta en una clave JSON):

| Tarea | Nº de preguntas | Base, sin thinking | LoRA, sin thinking | LoRA, con thinking |
|---|---:|---:|---:|---:|
| 2.1 | 43 | 0,56 | 0,56 | 0,74 |
| 2.2 | 55 | 0,96 | 0,89 | 0,96 |
| 2.3 | 112 | 0,88 | 0,92 | 1,00 |
| 2.4 | 55 | 0,87 | 0,89 | 0,91 |
| 3.1 | 32 | 0,97 | 1,00 | 0,53 |
| 3.3 | 200 | 0,00 | 0,93 | 0,95 |
| 3.4 | 32 | 1,00 | 1,00 | 1,00 |

En la tarea 1.2 de respuesta libre, evaluada por otro modelo con escala de 1 a 5 sobre 297 preguntas: base 1,62; LoRA sin thinking 1,66; LoRA con thinking 1,59. En cuanto al formato, 843 de 853 respuestas con thinking comienzan por "Bước 1" e incluyen "Kết luận", frente a 0 de 853 del modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 1,0 GB, pero requiere cargar el modelo base `google/gemma-4-31B-it` completo para inferencia.
- VRAM estimada para el modelo base en bfloat16: del orden de 62 GB solo para pesos, más caché KV y activaciones; no cabe en GPUs de consumo de 24 GB sin cuantización.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bfloat16 sin cuantizar. Con cuantización de 4 bits podría intentarse en una RTX 4090 de 24 GB o en dos GPU de 24 GB, aunque el autor no documenta esta ruta.
- Despliegue recomendado por el autor: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules think-steps=...` y `--dtype bfloat16`.
- Alternativa documentada: Transformers + PEFT con `AutoModelForImageTextToText` y `PeftModel.from_pretrained` (el autor advierte que este fragmento no se probó de forma independiente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Gemma 4 31B IT) | 31B (base) + LoRA r=32 | No disponible | Razonamiento legal en vietnamita con pasos explícitos | Apache 2.0 | Hugging Face, 45 descargas |
| `google/gemma-4-31B-it` (base) | 31B | No disponible | Modelo instructivo multimodal generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA legales en vietnamita (otros) | Variable | No disponible | Ajuste de dominio legal | Variable | No disponible en la información proporcionada |

La comparación cuantitativa con alternativas de la misma categoría no está disponible: el autor solo compara contra el modelo base en las ocho tareas descritas. Frente a este, el adaptador mejora de forma marcada en 3.3 (0,00 a 0,95) y 2.1 (0,56 a 0,74) con thinking, pero empeora en 3.1 (1,00 a 0,53) y en la evaluación libre de 1.2 (1,66 a 1,59).

## Limitaciones y advertencias

- La tarea 3.1 se degrada severamente al activar thinking: de 1,00 a 0,53, lo que desaconseja el modo thinking para ese tipo de consulta.
- Errores de formato con thinking activado: con validación estricta de claves JSON, 2.1 cae a 0,02 y 2.4 a 0,38; es necesario un post-procesado robusto o desactivar thinking en esas tareas.
- Las preguntas libres sin documento en el enunciado siguen siendo débiles; los números de norma y de artículo dentro de la traza de razonamiento pueden ser incorrectos incluso cuando la respuesta final es correcta.
- El conjunto de evaluación es pequeño por tarea y parte de los datos es simulada, por lo que las métricas tienen alta varianza.
- El adaptador solo ha aprendido las ocho tareas indicadas; no generaliza a otras tareas legales o administrativas.
- Las trazas de pensamiento no fueron verificadas línea a línea por humanos, lo que puede propagar errores de razonamiento al estilo del modelo.
- Sesgos conocidos: no documentados en la información proporcionada, más allá de los derivados del modelo base y de las fuentes vietnamitas empleadas.
- Riesgo de alucinación en referencias normativas y en la interpretación de vigencias cuando el enunciado no incluye el texto legal.
- Licencia Apache 2.0 para el modelo y el adaptador, pero los datos de entrenamiento incluyen contenido de terceros (thuvienphapluat.vn), por lo que el usuario debe verificar las condiciones de esas fuentes antes de un uso comercial.
- Es un checkpoint experimental, no una versión final; no se recomienda su uso en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danny2507/ai-thuc-chien-2026-gemma4-31b-think-steps
- Ejemplos de razonamiento curados: https://huggingface.co/danny2507/ai-thuc-chien-2026-gemma4-31b-think-steps/blob/main/mau-thinking.md
- Resultados de inferencia completos (JSONL): https://huggingface.co/danny2507/ai-thuc-chien-2026-gemma4-31b-think-steps/tree/main/infer
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
