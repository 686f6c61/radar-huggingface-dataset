# jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora

## Resumen

`jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora` es un adaptador LoRA en formato PEFT sobre el modelo base `google/medgemma-2-26B-A4B-it`, orientado a medicina tradicional coreana (한의학). El adaptador se entrena con 32.000 registros que combinan preguntas y respuestas sobre textos clásicos, traducción de textos antiguos, definiciones y ontology de terminología médica coreana. Según la model card, el entrenamiento utiliza solo las capas lineales de atención y MLP de las lenguas del modelo base, sin tocar los expertos del modelo MoE ni los codificadores de imagen o audio.

El modelo base es un modelo médico multimodal de Google con arquitectura MoE (26B parámetros totales, ~4B activos según el nombre). El adaptador LoRA es de 37.171.200 parámetros, r=32, alpha=32, dropout 0,05 y se ha entrenado durante 1 epoch con longitud máxima de 768 tokens y batch 16, lo que limita las mejoras a dominios concretos de terminología y textos clásicos coreanos.

La relevancia de este lanzamiento es méta: muestra un caso real de fine-tuning ligero sobre un modelo médico grande, publicado como adaptador de 0,1 GB, con evaluación explícita de ganancias y pérdidas por tarea. La licencia Health AI Developer Foundations restringe el uso a investigación no comercial y prohíbe aplicaciones de diagnóstico o prescripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base MoE (google/medgemma-2-26B-A4B-it) + adaptador LoRA PEFT |
| Parametros totales | 26B (modelo base); 37.171.200 en el adaptador LoRA |
| Parametros activos | ~4B (según nombre A4B del modelo base) |
| Longitud de contexto | No disponible en la información (entrenamiento con máx. 768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko); el modelo base soporta otros idiomas no detallados |
| Licencia | Health AI Developer Foundations (uso no comercial, investigación) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre `google/medgemma-2-26B-A4B-it`, un modelo médico multimodal con arquitectura MoE. Se han adaptado 205 capas lineales de atención y MLP (solo en las lenguas del modelo), con r=32, alpha=32, dropout 0,05, learning rate 1e-4 con schedule cosine y batch 16. Los pesos de los expertos MoE no se entrenan y los codificadores de imagen y audio no están presentes en el adaptador.

Los datos de entrenamiento son 32.000 registros: 16.000 pares de preguntas y respuestas (textos clásicos y textos modernos de medicina coreana), 5.440 de traducción de textos antiguos, 1.449 de resúmenes de capítulos y 9.111 de terminología y ontology (definiciones, composición de prescripciones, indicaciones principales, sinónimos de hierbas). Los datos provienen del servicio de información de textos clásicos del Instituto de Medicina Coreana (portal público de datos de Corea) y de datos abiertos de terminología con licencia Apache 2.0. Los ítems de examen no se usaron para entrenar.

## Capacidades

- Generación de texto en coreano en el dominio de medicina tradicional coreana: preguntas y respuestas sobre textos clásicos, traducción de textos antiguos y terminología.
- Respuesta a preguntas de definición, composición de prescripciones, indicaciones principales y sinónimos de hierbas medicinales.
- Capacidades heredadas del modelo base solo si el adaptador no las degrada: el resto de capacidades multimodales (visión, audio) no están adaptadas y los codificadores no se han entrenado.
- No hay evidencia en la información de soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas: el adaptador se ha entrenado específicamente en coreano.

## Casos de uso

- Búsqueda semántica y respuesta sobre textos clásicos de medicina coreana: uso del adaptador para responder preguntas sobre fuentes históricas con vocabulario especializado, aprovechando las mejoras en F1 de preguntas y respuestas (de 18,6 a 40,0).
- Traducción asistida de textos antiguos de medicina coreana: ayuda a traducir pasajes históricos a coreano moderno; la F1 en traducción pasa de 34,1 a 75,6, aunque con advertencia de supervisión humana.
- Normalización de terminología médica coreana: definiciones, sinónimos y ontology para tareas de extracción y anotación en investigación.
- Asistente de consulta para estudiantes e investigadores de medicina coreana: resolución de preguntas de tipo examen y resúmenes de capítulos en un entorno de estudio, nunca para decisiones clínicas.
- Composición de fichas de hierbas y prescripciones en investigación documental: apoyo a la revisión de fichas con estructura de composición, indicaciones principales y sinónimos (F1 de sinónimos de 23,6 a 57,6).
- Experimentos de fine-tuning eficiente en modelos médicos MoE: el adaptador sirve como referencia reproducible de LoRA de bajo coste (37,2M de parámetros) sobre el modelo base, para investigar qué dominios mejoran y cuáles se degradan.
- Prototipos de sistemas de ayuda al acceso a fuentes públicas de medicina coreana: capa de generación aumentada sobre los datos del Instituto de Medicina Coreana, con validación humana obligatoria.

## Benchmarks y rendimiento

Resultados de la model card: tasa de acierto en opción múltiple de KMMLU-Pro-2026 y F1 a nivel de carácter en 600 preguntas no usadas en entrenamiento (12 de ellas tenían la misma respuesta en los datos de entrenamiento).

| Tarea | Antes | Después | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026: coreano medicina + farmacia | 66,9% | 68,1% | +1,2 |
| KMMLU-Pro-2026: coreano medicina | 63,0% | 62,3% | -0,7 |
| KMMLU-Pro-2026: farmacia | 71,4% | 74,7% | +3,3 |
| KMMLU-Pro-2026: médico | 85,0% | 82,7% | -2,3 |
| KMMLU-Pro-2026: farmacéutico | 77,9% | 77,6% | -0,3 |
| F1: preguntas y respuestas de textos clásicos | 18,6 | 40,0 | +21,4 |
| F1: traducción de textos antiguos | 34,1 | 75,6 | +41,4 |
| F1: definiciones de términos | 13,2 | 26,1 | +12,9 |
| F1: composición de prescripciones | 14,9 | 39,2 | +24,3 |
| F1: indicaciones principales | 16,6 | 21,3 | +4,7 |
| F1: sinónimos de hierbas | 23,6 | 57,6 | +34,0 |

No hay comparación con otros modelos en la información disponible; la comparación es contra el modelo base sin adaptador.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en el repositorio y debe combinarse con el modelo base `google/medgemma-2-26B-A4B-it`, cuyos requisitos no están detallados en la información disponible.
- VRAM estimada: no disponible en la información; depende del modelo base MoE de 26B y de la cuantización usada.
- GPU recomendadas: no disponibles en la información.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT es el formato principal; el despliegue se hará mediante los frameworks compatibles con el modelo base (no detallados en la información).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos sobre modelos comparables en la información disponible. Como referencia estructural, este adaptador comparte modelo base con cualquier otro adaptador LoRA sobre `google/medgemma-2-26B-A4B-it`, pero no se dispone de cifras de terceros para una comparación cuantitativa.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no se use para decisiones médicas reales, como diagnóstico o prescripción: el modelo puede presentar contenido incorrecto como si fuera un hecho.
- Licencia Health AI Developer Foundations: uso no comercial y de investigación; revisar los términos para cualquier uso en producción.
- El entrenamiento con máximo 768 tokens limita la aplicación a contextos cortos; no se especifica el contexto completo del modelo base.
- Los resultados en KMMLU-Pro-2026 empeoran en las categorías de médico (-2,3 puntos) y coreano medicina (-0,7), lo que sugiere un ligero olvido catastrófico en conocimiento médico general.
- Parte de las 600 preguntas de evaluación (12) tenían respuesta igual a la del conjunto de entrenamiento, lo que puede sobreestimar las ganancias.
- El adaptador solo cubre coreano y no entrena los codificadores de imagen ni audio del modelo base.
- Riesgo de alucinación en terminología y traducción; la F1 de indicaciones principales (21,3) es baja en términos absolutos.

## Enlaces

- Hugging Face: https://huggingface.co/jonpark0/medgemma-2-26B-A4B-it-korean-medicine-lora
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
