# leafiy/mia-vad-2b

## Resumen
Mia VAD 2B es un modelo de 1.882 millones de parámetros (2B, según nomenclatura del autor) desarrollado por leafiy, especializado en análisis multidimensional de emociones en chino. Se trata de un ajuste fino supervisado sobre Mapika/decider-2b v11 (a su vez derivado de Qwen3.5-2B-Base), que resuelve un problema concreto: obtener en una sola llamada seis juicios emocionales sobre un mismo texto corto (clasificación de sentimiento en tres clases, más cinco tareas de emoción continua y categórica).

La innovación principal es la unificación de seis tareas en un único juego de pesos de aproximadamente 3,8 GB en BF16, lo que evita mantener modelos separados para cada dimensión emocional. El modelo combina una pregunta de actitud general (negativo/neutro/positivo), cuatro escalas numéricas (valencia, arousal, dominancia e intensidad) y una clasificación de emoción dominante entre siete categorías. La licencia Apache-2.0 y el tamaño compacto lo hacen adecuado para despliegue en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B-Base, ajustado por decider-2b v11 y luego por Mia VAD) |
| Parámetros totales | 1.882M (1.882 millones) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible de forma explícita; pesos publicados en BF16 (aproximadamente 3,8 GB) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), configuración en `decider_config.json` y `questions.json` |

## Arquitectura y entrenamiento
El modelo parte de Mapika/decider-2b v11 (revisión `533964da`), construido sobre Qwen3.5-2B-Base mediante entrenamiento supervisado de decider, refinamiento con RL calibrado y fases LoRA. Mia VAD añade un ajuste fino conjunto sobre seis preguntas definidas en `questions.json`, con 76.112 muestras de triple clasificación (solo etiqueta general), 48.578 muestras multi-tarea anotadas con las seis dimensiones (tras sobremuestreo de emociones raras) y 22.004 preguntas generales de decisión, totalizando 146.694 muestras por época. El entrenamiento consistió en 1.569 pasos de 32.768 tokens con tasa de aprendizaje 8e-6, warmup 180 y aproximadamente 2 horas en una RTX 4090.

La innovación técnica clave es la temperatura de calibración desacoplada por tipo de pregunta: clasificación general con temperatura 1.04, emoción dominante con 1.2 y las cuatro escalas con 0.88. Esta separación reduce el ECE de la clasificación general de 0.043 a 0.0106 cuando se infieren las seis tareas simultáneamente. Además, el esquema de entrenamiento permite que una misma instancia participe solo en las preguntas cuyas etiquetas son válidas, combinando supervisión parcial y completa sin pérdida de señal.

## Capacidades
- Clasificación y análisis de sentimiento en chino con tres categorías (negativo, neutro, positivo) y probabilidades calibradas.
- Extracción de puntuaciones continuas en tres ejes VAD: valencia (−3 a +3), arousal (0 a 4) y dominancia (0 a 4), además de intensidad emocional (0 a 3).
- Detección de emoción dominante entre siete categorías (alegría, ira, tristeza, miedo, sorpresa, asco, sin emoción clara), orientada a textos cortos tipo redes sociales y noticias.
- Inferencia conjunta de las seis tareas en una sola llamada mediante el protocolo `schema` de la librería `decider-ai`.
- Procesamiento por lotes con alta eficiencia (67 textos por segundo en RTX 4090 con BF16 y CUDA Graphs).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades generales fuera del análisis emocional.

## Casos de uso
- Moderación de contenido y salud mental en foros: la puntuación de arousal y dominancia permite priorizar mensajes con alta activación y baja sensación de control, que son indicadores útiles para detectar riesgo emocional en comunidades en chino.
- Monitorización de opinión pública en redes sociales: el modelo clasifica el sentimiento y la emoción dominante de cada publicación (validado en SMP2020-EWECT con más de 70% de precisión y F1 macro cercano a 0,7), lo que permite segmentar reacciones a eventos y comparar entre regiones o temas.
- Análisis de quejas y atención al cliente: la combinación de sentimiento y dominancia permite distinguir entre clientes frustrados pero con capacidad de acción (dominancia alta) y clientes que se sienten impotentes, lo que orienta la priorización de intervenciones y el tono de la respuesta.
- Investigación en psicolingüística y análisis discursivo: las correlaciones reportadas con anotaciones humanas (r = 0.843 en valencia y 0.549 en arousal sobre CVAT) justifican su uso como proxy rápido de anotación manual en corpus de tamaño grande.
- Evaluación de noticias y comunicados corporativos: la tarea de valencia se centra en la actitud del autor (según la propia documentación del modelo), útil para sistemas que detectan sesgo editorial o tono de comunicados.
- Sistemas de recomendación sensibles al estado de ánimo: la combinación de emoción dominante e intensidad permite filtrar o reordenar contenido según el estado emocional expresado por el usuario en el texto, en aplicaciones de bienestar, ocio o música.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Mia VAD 2B | Mia Decider 2B (referencia) |
|---|---|---|---|
| Conjunto interno de 5.372 textos (triple clasificación, seis preguntas conjuntas) | Accuracy | 88,16 % | 88,12 % |
| Conjunto interno (triple clasificación, seis preguntas conjuntas) | Macro-F1 | 87,02 % | 87,05 % |
| Conjunto interno (triple clasificación, seis preguntas conjuntas) | ECE | 0,0106 | 0,0102 |
| CVAT (2.931 frases), valencia | Correlación de Pearson r | 0,843 | 0,857 |
| CVAT, arousal | Correlación de Pearson r | 0,549 | 0,522 |
| CVAT (1.471 frases de noticias), valencia | Correlación de Pearson r | 0,791 | 0,826 |
| SMP2020-EWECT (4.998 weibo), emoción dominante | Accuracy | 0,711 | 0,696 |
| SMP2020-EWECT, emoción dominante | Macro-F1 | 0,698 | 0,628 |
| SMP2020-EWECT, sorpresa | F1 | 0,561 | 0,254 |
| Conjunto interno en inglés (preguntas personalizadas) | Accuracy | 93,2 % | — |
| Conjunto interno en inglés (preguntas de enrutamiento) | Accuracy | 93,2 % | — |

## Requisitos de hardware
- Memoria estimada: aproximadamente 3,8 GB en BF16 para los pesos, con pico adicional por la activación y el motor de inferencia; en GPU con 8 GB de VRAM se puede ejecutar en BF16, y en FP16 o cuantizaciones de 8/4 bits (no publicadas oficialmente) reduciría aún más el requisito.
- GPU recomendadas: RTX 4090 (referencia del autor, 67 textos por segundo con batch 32 y CUDA Graphs); A100 y H100 para despliegues de producción de mayor volumen.
- Compatibilidad en GPU de consumo: sí, cabe en RTX 3080/4080/4090 y en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: la documentación oficial muestra la vía principal mediante `decider-ai>=1.4` y `transformers>=5` (que incluye `qwen3_5`); vLLM, llama.cpp, Ollama y TGI no se mencionan en la model card ni en el repositorio.
- Rendimiento y latencia: 67 textos por segundo en RTX 4090 con BF16, batch 32 y CUDA Graphs activado; el autor advierte que desactivar CUDA Graphs evita asignaciones repetidas de caché cuando se procesan lotes con longitudes variadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mia VAD 2B (leafiy) | 1.882M | No disponible | Sentimiento + 5 dimensiones emocionales (VAD, intensidad, emoción dominante) | Apache-2.0 | Hugging Face, ModelScope, GitHub |
| Mia Decider 2B (leafiy) | ~2B | No disponible | Clasificación de sentimiento en tres clases (y tareas generales de decisión) | Apache-2.0 | Hugging Face, ModelScope, GitHub |
| Mapika/decider-2b (modelo base) | ~2B | No disponible | Decisión general supervisada | No disponible en la información proporcionada | Hugging Face |
| Qwen3.5-2B-Base (base subyacente) | ~2B | No disponible | Generación de texto y decisión general | No disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias
- El modelo está entrenado y validado exclusivamente en chino (zh); el rendimiento en castellano u otros idiomas no está evaluado y se considera no viable sin nueva evaluación.
- En las escalas continuas VAD, la concordancia con anotación humana es moderada para arousal (r = 0,549), lo que implica que las puntuaciones de activación emocional tienen menor fiabilidad que las de valencia (r = 0,843). No se recomienda para decisiones críticas que dependan exclusivamente de arousal o dominancia.
- El conjunto de evaluación interno se anotó con tres modelos generativos, no con anotadores humanos, y existe riesgo de circularidad entre la etiqueta de sentimiento y las predicciones de Mia Decider (según la model card, la clasificación toma la etiqueta coincidente con la predicción de Mia Decider).
- En CVAT de noticias, la valencia del modelo queda ligeramente por debajo del modelo de referencia (0,791 frente a 0,826), por lo que en dominios periodísticos se recomienda evaluar antes de sustituir al modelo Decider.
- En SMP2020-EWECT, el conjunto de evaluación carece de clase "asco", y las predicciones de esa clase se cuentan como errores; la precisión reportada puede ser conservadora para textos que mezclan emociones.
- El repositorio Hugging Face registra cero descargas y cero "likes" en la fecha de redacción (diciembre de 2026), por lo que el soporte comunitario y la validación independiente son escasos.
- La licencia Apache-2.0 permite uso comercial, pero el autor no detalla restricciones adicionales sobre atribución ni sobre el uso de los datos de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/leafiy/mia-vad-2b
- ModelScope: https://modelscope.cn/models/leafiy2/mia-vad-2b
- Repositorio GitHub: https://github.com/leafiy/mia/tree/main/models/mia-vad-2b
- Evaluaciones: https://github.com/leafiy/mia/tree/main/reports/mia-vad-2b
- Rúbrica de anotación: https://github.com/leafiy/mia/blob/main/models/mia-vad-2b/rubric.md
- Documentación de la serie Mia: https://github.com/leafiy/mia/blob/main/docs/mia-series.md
- Modelo base: https://huggingface.co/Mapika/decider-2b
