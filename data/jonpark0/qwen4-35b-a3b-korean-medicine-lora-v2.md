# jonpark0/Qwen4-35B-A3B-korean-medicine-lora-v2

## Resumen

`jonpark0/Qwen4-35B-A3B-korean-medicine-lora-v2` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen4-35B-A3B`, desarrollado por jonpark0, especializado en medicina tradicional coreana (hanuihak). El adaptador se ha entrenado sobre 44.244 registros de literatura clásica, preguntas y respuestas, traducción de textos antiguos, prescripciones y datos de materias medicinales, con 300 ejemplos reservados para validación durante el entrenamiento.

El modelo resuelve la brecha de conocimiento de dominio en un LLM generalista de gran escala: ajusta las capas de atención y el shared expert de un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos, sin tocar los pesos de los expertos. Es relevante porque demuestra un flujo de ajuste eficiente (16,7 millones de parámetros LoRA) para un dominio médico especializado en coreano, con evaluación objetiva en KMMLU-Pro-2026 y métricas F1 en 810 preguntas no vistas.

El adaptador ocupa 0,1 GB en el repositorio y se distribuye bajo licencia Apache 2.0. El propio autor indica que es de uso único para investigación no comercial y advierte explícitamente de que no debe usarse para diagnóstico o prescripción reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE base Qwen4-35B-A3B |
| Parametros totales | 16.711.680 parametros LoRA (adaptador); modelo base: 35.000 millones (A3B) |
| Parametros activos | 3.000 millones (modelo base MoE, no verificado en la informacion) |
| Longitud de contexto | No disponible (el entrenamiento uso maximo 1.024 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador no especifica cuantizacion; hereda del base) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador LoRA se configura con r=32, alpha=32, dropout 0,05, tasa de aprendizaje 1e-4 con scheduler coseno, batch size 16 y longitud máxima de 1.024 tokens. Se aplica sobre 160 capas: las proyecciones q/k/v/o de atención en 10 capas (con attention y shared expert) y las capas MLP del shared expert en 40 capas. Los pesos de los expertos MoE no se entrenaron. No existen capas de codificador de imagen ni de audio en el adaptador.

Los datos de entrenamiento (v2) provienen de tres fuentes: el servicio de información de literatura clásica del Instituto de Medicina Coreana (preguntas y respuestas: 15.298; traducción: 5.414; resúmenes de capítulos: 1.085), datos de prescripciones y materias medicinales del mismo instituto (composición y acción terapéutica: 7.962; términos de síntomas: 3.581; materias medicinales: 1.461) y datos abiertos de terminología y ontología de medicina coreana bajo Apache 2.0 (definiciones, composición, acción terapéutica y sinónimos de hierbas: 9.443). A diferencia de la v1, se excluyeron de entrenamiento las prescripciones modificadas y combinadas, y no se usaron preguntas de examen en el entrenamiento.

## Capacidades

- Generación de texto y respuesta a preguntas sobre medicina tradicional coreana (definiciones, acción terapéutica, composición de prescripciones, materias medicinales y sinónimos).
- Traducción de textos clásicos de medicina coreana a coreano moderno.
- Resumen de capítulos y secciones de literatura clásica.
- Consulta de términos de síntomas y ontologías de medicina coreana.
- Razonamiento de dominio médico general en coreano (mejora también en subdominios de médico y farmacéutico en KMMLU-Pro).
- No incluye tool calling, agentes ni modo thinking documentados en la información disponible.
- Capacidades multimodales del modelo base: no disponibles en el adaptador (sin capas de imagen ni audio).

## Casos de uso

- Atención al paciente en clínica de medicina coreana: el adaptador responde preguntas frecuentes sobre síntomas, materias medicinales y prescripciones con terminología específica del dominio, lo que reduce la tasa de respuestas genéricas del modelo base en consultas de hanuihak.
- Traducción asistida de textos clásicos: los datos de la fuente incluyen 5.414 traducciones y el F1 en traducción de literatura antigua sube de 44,3 a 79,8 puntos, por lo que es adecuado para preprocesar corpus históricos antes de su publicación o estudio.
- Indexación y enriquecimiento de ontologías: la mejora en sinónimos de hierbas (+27,6 F1) y composición de prescripciones (+27,9 F1) permite normalizar registros de farmacopea y bases de datos de materias medicinales.
- Búsqueda semántica sobre literatura clásica: el adaptador mejora las respuestas de preguntas y respuestas de literatura coreana (+18,5 F1), lo que lo hace útil como generador de respuestas en un sistema RAG sobre textos históricos.
- Soporte a la formación: con mejoras en composición y acción terapéutica de prescripciones de libros de texto (+33,1 y +43,2 F1), puede servir como tutor de repaso para estudiantes de medicina coreana, siempre con supervisión humana.
- Investigación comparativa de ajuste de dominio: al ser un adaptador LoRA sobre un MoE de 35B, es un caso de estudio reproducible para medir el impacto de 16,7 millones de parámetros de adaptación en dominios médicos.
- Evaluación de modelos médicos en coreano: el adaptador aporta métricas de referencia en KMMLU-Pro-2026 (subdominios de médico y farmacéutico) para comparar estrategias de fine-tuning.

## Benchmarks y rendimiento

Resultados en KMMLU-Pro-2026 (porcentaje de respuestas correctas en opción múltiple):

| Examen | Antes del entrenamiento | v1 | v2 | v2 − antes |
|---|---|---|---|---|
| Médico coreano + farmacéutico | 66,2 % | 74,1 % | 72,5 % | +6,4 |
| Médico coreano | 56,5 % | 68,8 % | 65,9 % | +9,4 |
| Farmacéutico | 77,2 % | 80,1 % | 80,1 % | +2,9 |
| Médico | 72,9 % | 80,5 % | 80,5 % | +7,5 |
| Farmacéutico | 75,4 % | 80,1 % | 78,9 % | +3,5 |

Resultados en 810 preguntas no vistas (F1 a nivel de carácter, sobre 100):

| Tarea | Preguntas | Antes | v2 | Diferencia |
|---|---|---|---|---|
| Definición de términos | 74 | 17,6 | 24,3 | +6,7 |
| Acción terapéutica | 76 | 17,8 | 23,1 | +5,3 |
| Sinónimos de hierbas | 77 | 25,5 | 53,1 | +27,6 |
| Composición de prescripciones | 73 | 22,1 | 50,0 | +27,9 |
| Preguntas y respuestas de literatura | 200 | 20,6 | 39,0 | +18,5 |
| Traducción de textos antiguos | 100 | 44,3 | 79,8 | +35,5 |
| Composición de prescripciones de libro de texto | 60 | 21,3 | 54,4 | +33,1 |
| Acción terapéutica de prescripciones de libro de texto | 60 | 18,5 | 61,8 | +43,2 |
| Sabor y naturaleza de materias medicinales | 30 | 24,2 | 83,3 | +59,0 |
| Sinónimos de materias medicinales | 30 | 19,6 | 78,9 | +59,3 |
| Términos de síntomas | 30 | 7,7 | 44,0 | +36,3 |

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador (la memoria depende del modelo base de 35B y de la cuantización aplicada; con bf16 el base completo ronda los 70 GB, pero no está verificado en la información proporcionada).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se distribuye como PEFT (safetensors) y requiere cargar el modelo base `Qwen/Qwen4-35B-A3B`; no hay instrucciones de llama.cpp, Ollama ni vLLM en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen4-35B-A3B) | 16,7 M LoRA / 35B base | No disponible | Apache 2.0 | Hugging Face |
| jonpark0 v1 (mismo modelo base) | LoRA equivalente | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B sin fine-tuning | 35B (MoE) | No disponible | Apache 2.0 | Hugging Face |
| Modelos médicos en coreano específicos del dominio | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas externas con otros adaptadores médicos coreanos en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivo para investigación no comercial según el autor: la licencia de los pesos es Apache 2.0, pero la model card indica "비영리 연구용입니다" (uso de investigación sin fines de lucro); conviene revisar esta restricción antes de un despliegue comercial.
- No usar para diagnóstico, prescripción ni ninguna decisión médica real: el autor advierte explícitamente de que el modelo puede presentar información incorrecta como si fuera verdadera.
- Riesgo de alucinación en contenidos médicos: dado que el modelo genera texto sobre materias medicinales y prescripciones, cualquier salida requiere revisión por un profesional.
- Limitación de idioma: el adaptador solo está entrenado en coreano (ko); no se han evaluado capacidades en otros idiomas.
- Longitud de entrenamiento: se entrenó con máximo 1.024 tokens, por lo que la calidad en contextos muy largos no está verificada.
- No se entrenaron los pesos de los expertos MoE, solo atención y shared expert: el impacto en capacidades generales del modelo base no está documentado.
- El rendimiento en KMMLU-Pro-2026 empeora en algunos subdominios respecto a la v1 (por ejemplo, médico coreano pasa de 68,8 % a 65,9 %), por lo que no es una mejora monotónica frente a la versión anterior.
- No hay garantías de reproducibilidad del entrenamiento: no se documenta semilla, número exacto de pasos ni configuración completa del hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko
- Colección de adaptadores LoRA de hanuihak: https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.25782961
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
