# jonpark0/Qwen3.8-27B-korean-medicine-lora-v2

## Resumen

`jonpark0/Qwen3.8-27B-korean-medicine-lora-v2` es un adaptador LoRA (PEFT) en coreano especializado en medicina tradicional coreana (hanuihak), desarrollado por el usuario de Hugging Face jonpark0 sobre el modelo base `Qwen/Qwen3.8-27B`. Resuelve el problema de la baja competencia de un LLM generalista en terminología, textos clásicos y formulaciones de la medicina coreana, mejorando tareas de definición de términos, composición de prescripciones, indicaciones terapéuticas, sinónimos de hierbas medicinales y traducción de textos clásicos.

El adaptador se entrenó durante 1 época sobre 44.244 registros (300 reservados para validación durante el entrenamiento), con LoRA de rango 32, alpha 32 y dropout 0,05. Según la model card, el adaptador añade aproximadamente 159,4 millones de parámetros entrenables distribuidos en 256 capas (atención q/k/v/o en 16 capas y MLP en 64 capas) sin tocar el resto de la atención.

Es relevante porque demuestra la viabilidad del ajuste fino paramétricamente eficiente en dominios médicos muy especializados y de baja disponibilidad de datos, y porque publica una evaluación objetiva (KMMLU-Pro-2026 y 810 ítems de F1 por carácter) con una comparación explícita entre la versión base, v1 y v2. El autor advierte que el modelo es de uso exclusivamente investigador y no debe emplearse para decisiones médicas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer del modelo base `Qwen/Qwen3.8-27B` |
| Parametros totales | No disponible para el adaptador; ~159.383.552 parámetros LoRA entrenables (sobre el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors/PEFT) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 (advertencia del autor: uso exclusivamente investigador no comercial) |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Tamano del repo | ~0,6 GB |
| Modelo base | `Qwen/Qwen3.8-27B` |
| Libreria | PEFT |
| Descargas / likes | 22 / 1 |

## Arquitectura y entrenamiento

El adaptador sigue el esquema estándar LoRA: se insertan matrices de bajo rango en las proyecciones lineales de atención y MLP del transformador base, manteniendo congelados los pesos originales. La configuración concreta es r=32, alpha=32, dropout 0,05, tasa de aprendizaje 1e-4 con decaimiento coseno, batch size 16 y longitud máxima de 1.024 tokens. Se entrenaron 256 capas: atención (q/k/v/o) en 16 capas concretas y MLP en 64 capas; las 48 capas restantes de atención permanecen congeladas sin adaptador. No existen capas de codificador de imagen ni de audio en el adaptador.

La composición del dataset v2 combina fuentes públicas coreanas: el servicio de información de textos clásicos del Instituto de Medicina Coreana (15.298 pares de preguntas y respuestas, 5.414 traducciones y 1.085 resúmenes de capítulos), sus materiales de prescripciones y hierbas (7.962 composiciones e indicaciones, 3.581 términos de síntomas, 1.461 hierbas) y datos abiertos de terminología y ontología de medicina coreana bajo Apache 2.0 (9.443 definiciones, composiciones, indicaciones y sinónimos botánicos). En la v2 se excluyeron del entrenamiento las variantes modificadas y combinadas de las prescripciones de evaluación, y los ítems de test no se usaron para entrenar. No se reporta RLHF ni DPO.

## Capacidades

- Generación de texto en coreano orientada a terminología de medicina tradicional coreana.
- Definición de términos médicos y conceptos (mejora de F1 por carácter de 14,5 a 32,4 en el conjunto de evaluación).
- Composición de prescripciones farmacológicas hanuihak (F1 de 16,0 a 50,3).
- Indicaciones terapéuticas de prescripciones (F1 de 16,0 a 25,7; en formulaciones de manuales, de 15,4 a 56,5).
- Sinónimos de hierbas medicinales (F1 de 23,6 a 54,8) y propiedades farmacológicas como naturaleza, sabor y meridianos (F1 de 19,4 a 85,7).
- Traducción de textos clásicos de medicina coreana (F1 de 62,4 a 83,8).
- Preguntas y respuestas sobre literatura clásica médica (F1 de 19,0 a 40,6).
- Términos de síntomas (F1 de 6,5 a 49,4).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso específicas del adaptador.

## Casos de uso

- **Investigación en patología y terminología médica coreana**: consulta rápida de definiciones y conceptos sobre un modelo con mejor F1 por carácter en la tarea de terminología, adecuado para investigadores que necesitan generar borradores de fichas terminológicas que luego se validan manualmente.
- **Traducción asistida de textos clásicos médicos**: el adaptador eleva el F1 de 62,4 a 83,8 en traducción de clásicos, útil como primer borrador de traducción para historiadores o filólogos que revisan y corrigen el resultado.
- **Extracción estructurada de composiciones de prescripciones**: en conjuntos de preguntas y respuestas sobre formulaciones, la mejora de F1 de 16,0 a 50,3 permite construir borradores de fichas de prescripciones a partir de preguntas con lenguaje natural, siempre con validación experta posterior.
- **Normalización y análisis de sinónimos botánicos**: para proyectos de ontología, el adaptador mejora la generación de sinónimos de hierbas (F1 46,1 en el conjunto de evaluación) y puede usarse como asistente de mapeo entre nombres vernáculos y término canónico.
- **Generación de preguntas de evaluación académica**: con fines educativos, el modelo puede redactar preguntas tipo test sobre materia hanuihak, revisadas después por docentes, aprovechando su mejora en resúmenes de capítulos y textos clásicos.
- **Prototipado de asistentes de consulta documental**: para construir un prototipo de buscador conversacional sobre corpora de medicina coreana, el adaptador LoRA puede combinarse con un motor de recuperación de documentos para reducir el número de alucinaciones terminológicas.
- **Evaluación comparativa de técnicas de ajuste fino en dominios de baja densidad**: el propio adaptador sirve como referencia reproducible para investigadores que prueben configuraciones LoRA alternativas sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados de KMMLU-Pro-2026 (porcentaje de acierto en opción múltiple):

| Examen | Antes del entrenamiento | v1 tras entrenar | v2 tras entrenar | Delta v2 |
|---|---|---|---|---|
| Médico + farmacéutico hanuihak | 67,9% | 76,6% | 75,4% | +7,5 |
| Médico hanuihak | 62,0% | 68,8% | 69,2% | +7,2 |
| Farmacéutico hanuihak | 74,7% | 85,5% | 82,6% | +7,9 |
| Médico general | 84,2% | 85,7% | 84,2% | +0,0 |
| Farmacéutico general | 77,3% | 80,4% | 80,8% | +3,5 |

Resultados de F1 por carácter sobre 810 ítems no usados en entrenamiento (las métricas de v1 no son comparables por diferencia de conjunto de test):

| Tarea | Nº ítems | Antes | v2 | Delta |
|---|---|---|---|---|
| Definición de términos | 74 | 14,5 | 32,4 | +17,9 |
| Indicaciones terapéuticas | 76 | 16,0 | 25,7 | +9,7 |
| Sinónimos de hierbas | 77 | 23,6 | 54,8 | +31,2 |
| Composición de prescripciones | 73 | 16,0 | 50,3 | +34,3 |
| Preguntas y respuestas de literatura clásica | 200 | 19,0 | 40,6 | +21,6 |
| Traducción de textos clásicos | 100 | 62,4 | 83,8 | +21,4 |
| Composición prescripción de manual | 60 | 18,7 | 57,0 | +38,3 |
| Indicación prescripción de manual | 60 | 15,4 | 56,5 | +41,2 |
| Naturaleza, sabor y meridianos de hierbas | 30 | 19,4 | 85,7 | +66,3 |
| Sinónimos de hierbas (segundo conjunto) | 30 | 14,3 | 46,1 | +31,8 |
| Términos de síntomas | 30 | 6,5 | 49,4 | +42,9 |

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,6 GB; debe cargarse junto con el modelo base `Qwen/Qwen3.8-27B`, cuyas necesidades de VRAM en full precision no están documentadas en la model card y dependen de la cuantización elegida: aproximadamente 54 GB en fp16 por los 27B de parámetros y ~14-16 GB en cuantizaciones de 4 bits, estimaciones basadas en el tamaño del modelo.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en fp16; RTX 4090 24 GB o RTX 3090 24 GB solo válidas con cuantizaciones de 4 bits.
- Cabe en GPU de consumo solo con cuantización agresiva y contexto moderado; la longitud de contexto efectiva heredada del modelo base no está documentada.
- Despliegue: el adaptador se gestiona con la librería PEFT de Hugging Face; los formatos de peso LoRA pueden fusionarse con el modelo base para usar vLLM, TGI, llama.cpp u Ollama, siempre que esos motores admitan el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han documentado comparaciones con otros adaptadores LoRA de medicina coreana en la información disponible. La model card menciona una versión v1 del mismo adaptador con la que compara en benchmarks, pero no con modelos externos. Por tanto:

| Modelo | Parametros base | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jonpark0/Qwen3.8-27B-korean-medicine-lora-v2` | 27B (base Qwen3.8) | no disponible | KMMLU-Pro-2026 +7,2 a +7,9 en hanuihak | Apache 2.0 (uso investigador) | Hugging Face, 22 descargas |
| `jonpark0/Qwen3.8-27B-korean-medicine-lora-v1` | 27B (base Qwen3.8) | no disponible | 68,8% (médico hanuihak), 85,5% (farmacéutico hanuihak) | Apache 2.0 | Hugging Face |
| Otros adaptadores hanuihak | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explícitamente que el adaptador es para investigación no comercial y que no debe usarse para diagnóstico ni prescripción real.
- Riesgo alto de alucinación: el modelo puede presentar afirmaciones incorrectas como hechos en dominios médicos, según la propia advertencia del autor.
- Evaluación limitada a 810 ítems y a exámenes KMMLU-Pro-2026 en coreano; no hay datos en otros idiomas ni en dominios generales.
- Mejora nula en médicos generales (delta +0,0 en KMMLU-Pro-2026 de médico general), lo que indica que el adaptador no transfiere fuera de su dominio.
- La F1 por carácter en muchas tareas sigue siendo baja (por ejemplo, 25,7 en indicaciones terapéuticas o 32,4 en definiciones), por lo que el uso en producción exige siempre revisión experta.
- Estructura de adaptador parcial: las 48 capas de atención no adaptadas limitan la cobertura de ajuste.
- Idiomas soportados: exclusivamente coreano, por lo que el uso en castellano no está evaluado.
- Licencia declarada Apache 2.0, pero con una restricción de uso experimental y no comercial añadida por el autor; conviene aclarar el alcance de esa restricción con el propio autor.
- El modelo base absorbe la mayor parte del uso de memoria y su contexto máximo efectivo no está documentado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko
- Colección hanuihak LoRA: https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.25782961
