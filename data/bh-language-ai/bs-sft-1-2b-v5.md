# BH-Language-AI/bs-sft-1.2b-v5

## Resumen

bs-sft-1.2b-v5 es un modelo de lenguaje de 1.385 millones de parámetros (1,2B nominales) desarrollado por BH-Language-AI, entrenado desde cero para el bosnio y afinado mediante un proceso de "repair SFT" sobre su predecesor bs-sft-1.2b-v4. El modelo parte de un preentrenamiento de 20.000 millones de tokens y emplea una arquitectura propia (etiquetada como custom-architecture) que requiere `trust_remote_code=True` para cargarse con `AutoModelForCausalLM`.

La versión v5 no introduce cambios arquitectónicos ni de tokenizador: es una continuación de v4 con una época adicional de ajuste supervisado (5,36 millones de tokens, 61.073 ejemplos) orientada a corregir tres fallos medibles de la versión anterior: el colapso de la clasificación hacia la etiqueta `upit` (44,3 %), la incapacidad de responder en formato de opción múltiple (2,2 % con cuatro opciones) y los ítems de comprensión lectora defectuosos.

Su relevancia es doble: por un lado, es un esfuerzo poco frecuente de modelo lingüístico bosnio entrenado from scratch y publicado con licencia Apache 2.0; por otro, la model card documenta con honestidad estadísticas de benchmark poco halagüeñas (sesgo posicional hacia la letra C, comprensión lectora cercana al azar), lo que lo convierte en un caso útil para estudiar la brecha entre mejoras de forma y mejoras de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de arquitectura propia (custom-architecture), requiere `trust_remote_code=True`; detalles internos no disponibles |
| Parametros totales | 1.384.987.392 (1,2B nominales) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (entrenamiento SFT con seq 1024) |
| Tipos de cuantizacion | no disponible para v5; existe GGUF de v4 (Q4_K_M, Q8_0) no regenerado para v5 |
| Idiomas soportados | bosnio (bs); corpus de entrenamiento 93 % en ekavica (variante serbia) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,8 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 1,2B parámetros con arquitectura y tokenizador propios, entrenado desde cero sobre 20.000 millones de tokens. La carga exige código remoto (`trust_remote_code=True`), lo que implica que la definición de la arquitectura viaja en el repositorio y no está cubierta por las clases estándar de Transformers. No se detallan en la información disponible el número de capas, dimensiones ocultas, mecanismo de atención ni innovaciones como decodificación especulativa o atención lineal.

La fase v5 es un ajuste supervisado de reparación sobre v4: 61.073 ejemplos, 5,36 millones de tokens, una época, learning rate 1e-5 con warmup de 200.000 pasos, AdamW, precisión bf16, batch 4 con acumulación de gradiente 2 y secuencia de 1024. El entrenamiento se ejecutó en una única GPU L40S de 46 GB durante 659 pasos (477 segundos, ~11,3k tokens/s). La mezcla de datos combina el SFT de v4 (sin los ejemplos antiguos de `reading`), 25.901 ejercicios cloze, 18.357 de opción múltiple con letras A-D y 2.000 variantes de `upit`. Los ejemplos de lectura y opción múltiple se extrajeron de artículos de bs.wikipedia.org verificados sin solapamiento con las frases del benchmark. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en bosnio, con mejor dominio del registro ekavico que del ijekavico.
- Clasificación de texto: 84,20 % en BosnianBench v3.1, la mejora más sólida de la versión (+4,40 puntos sobre v4).
- Tool calling / function calling: 73,67 % en el benchmark, capacidad presente pero no mejorada respecto a v4.
- Formato de opción múltiple (letras A-D): funcional pero con fuerte sesgo posicional hacia C y D.
- Normalización de diacríticos: 71,00 % en la tarea `diacritics`.
- Tareas de tema (topic_sib200): 83,33 %.
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni agentes multi-paso.

## Casos de uso

- Clasificación de textos en bosnio: el modelo alcanza 84,20 % en clasificación y puede emplearse para etiquetar documentos, reseñas o consultas en pipelines de moderación o enrutamiento, aunque conviene validar el sesgo hacia la etiqueta `upit` en datos reales.
- Etiquetado temático de corpus: con 83,33 % en topic_sib200, es adecuado para organizar colecciones documentales bosnias por tema en tareas de enriquecimiento de metadatos.
- Normalización ortográfica de diacríticos: útil para limpiar texto bosnio procedente de foros o redes donde se omiten caracteres como č, ć, š o ž, con una precisión del 71 % que exige revisión humana.
- Experimentación lingüística y académica: al ser un modelo from scratch de 1,2B con licencia Apache 2.0, sirve como base para estudiar el comportamiento de modelos pequeños en lenguas de bajos recursos y para reproducir el benchmark BosnianBench.
- Generación de texto asistida en aplicaciones de nicho: redacción de borradores o resúmenes en bosnio donde el coste de inferencia importa, dado que el modelo cabe en GPUs de consumo con cuantización.
- Integración en pipelines con tool calling: el 73,67 % en la tarea de llamadas a funciones permite prototipar asistentes que consulten APIs, siempre con validación de las llamadas generadas.
- Fine-tuning posterior como base: al estar publicado en safetensors y con licencia permisiva, puede servir de punto de partida para ajustes específicos de dominio en bosnio.

## Benchmarks y rendimiento

Resultados en BosnianBench v3.1 (mismo runner, decodificación greedy), comparando v4 y v5:

| Tarea | v4 | v5 | Delta |
|---|---|---|---|
| Overall (v3, 2.704 items) | 60,39 | 62,06 | +1,67 |
| tool_call | 74,00 | 73,67 | -0,33 |
| classification | 79,80 | 84,20 | +4,40 |
| ijekavica | 88,75 | 91,50 | +2,75 |
| topic_sib200 | 76,47 | 83,33 | +6,86 |
| diacritics | 70,86 | 71,00 | +0,14 |
| reading_mc v3.1 (4 opciones, azar 25 %) | 2,20 | 39,53 | +37,33 |
| reading cloze v3.1 (EM) | 0,67 | 2,33 | +1,66 |

La propia model card matiza el dato de `reading_mc`: medido por generación da 39,53 %, pero por log-probabilidad del token de letra en la última posición da 26,18 %, y 26,69 % si se mide tras generar el separador. Las tres cifras están en torno al azar (25 %). El baseline de cloze (palabra más frecuente de cuatro o más letras) es 8,83 %, por encima del 2,33 % del modelo. Como referencia externa, la model card cita DeepSeek con 84,97 % en `reading_mc` y 0,00 % en cloze abierto.

## Requisitos de hardware

- VRAM estimada: en bf16 los pesos ocupan unos 2,8 GB; con cuantización de 8 bits en torno a 1,4 GB y en 4 bits alrededor de 0,7-0,9 GB, más overhead de activaciones y caché KV (no cuantificado en la información disponible).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S de 46 GB; para inferencia basta una GPU de consumo con 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4070 o RTX 4090, incluso en bf16.
- Opciones de despliegue: Transformers con `trust_remote_code=True` como vía principal; llama.cpp, Ollama o vLLM solo si se dispone de una conversión compatible, que no está publicada para v5 (el GGUF existente corresponde a v4).
- Latencia y throughput: no se han publicado mediciones de inferencia; el dato de 11,3k tokens/s corresponde al entrenamiento, no a la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BosnianBench v3.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-sft-1.2b-v5 | 1,2B | no disponible | 62,06 overall | Apache 2.0 | Hugging Face |
| bs-sft-1.2b-v4 | 1,2B | no disponible | 60,39 overall | Apache 2.0 | Hugging Face (incluye GGUF) |
| DeepSeek (referencia citada) | no disponible | no disponible | 84,97 en reading_mc | no disponible | no disponible |

No se dispone de datos de otros modelos bosnios comparables en la información proporcionada.

## Limitaciones y advertencias

- El corpus de preentrenamiento es 93 % ekavica (proporción ijekavica/ekavica de 0,14 sobre 20.000 párrafos), por lo que el modelo se desenvuelve mejor en serbio que en bosnio estándar.
- Fuerte sesgo posicional en opción múltiple: de 592 generaciones, 326 eligieron C y 202 D, frente a 36 A y 12 B; la precisión real es probablemente inferior al 39,53 % reportado.
- La comprensión lectora está en niveles de azar según las mediciones por log-probabilidad (26,18 % y 26,69 %), pese a la mejora aparente por generación.
- El formato cloze abierto no funciona: 2,33 % de exact match frente a un baseline trivial de 8,83 %.
- No hay GGUF regenerado para v5; quien necesite cuantización para llama.cpp u Ollama debe usar v4 o convertir los pesos por su cuenta.
- La carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el módulo antes de usarlo en producción.
- Riesgo de alucinación inherente a un modelo de 1,2B entrenado con 20.000 millones de tokens; no se han publicado evaluaciones de factualidad.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni evaluaciones de seguridad o sesgos sociales más allá de los benchmarks lingüísticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5
- Modelo base: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v4
- Predicciones por ítem del benchmark: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
