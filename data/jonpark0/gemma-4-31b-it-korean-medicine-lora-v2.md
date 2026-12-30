# jonpark0/gemma-4-31B-it-korean-medicine-lora-v2

## Resumen

`jonpark0/gemma-4-31B-it-korean-medicine-lora-v2` es un adaptador LoRA publicado por el usuario jonpark0 sobre el modelo base `google/gemma-4-31B-it`. Su objetivo es especializar un modelo generalista en terminología y literatura de medicina coreana (한의학, hanuihak): preguntas y respuestas sobre textos clásicos, traducción de fuentes antiguas, composición de fórmulas, propiedades de hierbas medicinales y definiciones terminológicas.

El adaptador se ha entrenado con 44.244 registros procedentes de servicios de datos públicos de Corea (Instituto de Medicina Coreana, Corea del Sur) y ontologías abiertas con licencia Apache 2.0. El resultado es un ajuste de bajo rango (r=32) que afecta a 410 capas y 244.858.880 pesos, sin tocar los codificadores de imagen ni de audio del modelo base.

Es relevante porque muestra un caso de especialización vertical sobre un modelo de 31.000 millones de parámetros usando infraestructura asequible (PEFT), pero también porque los propios datos de evaluación del autor indican que el ajuste no mejora de forma consistente el rendimiento en exámenes de conocimiento médico general: las ganancias se concentran en tareas de recuperación y generación de contenido específico, mientras que los exámenes de opción múltiple empeoran ligeramente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA sobre transformer decoder-only (modelo base `google/gemma-4-31B-it`) |
| Parametros totales | No disponible para el adaptador; 244.858.880 pesos LoRA. Modelo base de 31B (parámetros exactos no disponibles) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; entrenamiento con máximo de 1.024 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors de precisión completa; la cuantización dependería del modelo base y del runtime) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 32 y dropout 0,05, aplicado únicamente a las capas lineales de atención y MLP del modelo de lenguaje (`language_model`), sin intervenir en los codificadores de imagen ni de audio. El entrenamiento se realizó durante 1 época con tasa de aprendizaje 1e-4 con decaimiento coseno, batch de 16 y longitud máxima de 1.024 tokens. Se entrenaron 410 capas LoRA.

Los datos de la versión v2 son 44.244 registros, de los que 300 se reservaron para comprobación durante el entrenamiento. La composición es: 15.298 pares de pregunta-respuesta de la literatura clásica, 5.414 traducciones de textos antiguos, 1.085 resúmenes de capítulos, 7.962 registros de composición e indicaciones de fórmulas, 3.581 términos de síntomas, 1.461 de hierbas medicinales y 9.443 definiciones y sinónimos procedentes de ontologías abiertas con licencia Apache 2.0. La diferencia principal frente a v1 es que en v2 se excluyeron del entrenamiento las variantes y combinaciones de las fórmulas usadas en la evaluación, y los ítems de examen no se usaron como datos de entrenamiento. No se indica que se empleara RLHF, DPO u otra técnica de alineación sobre el adaptador.

## Capacidades

- Generación de texto en coreano especializada en terminología de medicina coreana.
- Traducción de textos clásicos (고문헌) al coreano moderno, con ganancias medidas en F1 de carácter.
- Recuperación y redacción de definiciones terminológicas, sinónimos de hierbas medicinales (본초 이명) y propiedades (성미·귀경).
- Composición de fórmulas y descripción de sus indicaciones.
- Resumen de capítulos de obras médicas clásicas.
- Seguimiento de instrucciones y respuesta a preguntas heredados del modelo base `gemma-4-31B-it`.
- Capacidades multimodales del modelo base (imagen y audio) no verificadas tras el ajuste; el adaptador no toca esos codificadores, pero no se publican evaluaciones al respecto.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Traducción asistida de literatura médica coreana clásica: el adaptador eleva el F1 de carácter en la tarea de traducción de 38,6 a 83,8 puntos según los datos del autor, lo que lo hace útil como asistente de traducción para investigadores de historia de la medicina.
- Normalización de terminología clínica: con un F1 de 57,4 en sinónimos de hierbas medicinales y 51,2 en términos de síntomas, puede apoyar procesos de etiquetado y desambiguación en bases de datos médicas coreanas.
- Búsqueda semántica sobre corpus de texto médico antiguo: al reconocer definiciones y sinónimos, actúa como capa de generación de consultas y respuestas en un sistema de recuperación documental.
- Soporte a la documentación de fórmulas: con F1 de 55,3 en composición de fórmulas de libros de texto, puede asistir en la creación de fichas estructuradas de preparados.
- Investigación en historia de la medicina: generación de resúmenes de capítulos y explicación de términos sin salir del dominio.
- Evaluación de técnicas de adaptación de bajo rango: el dataset de 810 preguntas y la comparativa antes/después documentada lo convierten en un caso de estudio reutilizable para medir el efecto de LoRA en un dominio específico.

## Benchmarks y rendimiento

Resultados de opción múltiple del conjunto KMMLU-Pro-2026 (porcentaje de acierto). Las columnas «antes de entrenar» y «v1» son mediciones previas del autor.

| Examen | Antes | v1 | v2 | v2 − antes |
|---|---|---|---|---|
| Médico oriental y farmacéutico oriental | 79,3 % | 77,8 % | 78,9 % | −0,4 |
| Médico oriental | 72,5 % | 69,6 % | 71,0 % | −1,4 |
| Farmacéutico oriental | 87,1 % | 87,1 % | 88,0 % | +0,8 |
| Médico | 91,7 % | 90,2 % | 88,7 % | −3,0 |
| Farmacéutico | 87,4 % | 87,1 % | 87,1 % | −0,3 |

Resultados de F1 a nivel de carácter en 810 preguntas no usadas en entrenamiento (escala de 100). El autor advierte que los ítems de evaluación difieren de los de la tarjeta de v1, por lo que no son directamente comparables.

| Tarea | Preguntas | Antes | v2 | Diferencia |
|---|---|---|---|---|
| Definición de términos | 74 | 14,0 | 33,7 | +19,7 |
| Indicaciones | 76 | 16,1 | 23,4 | +7,3 |
| Sinónimos de hierbas medicinales | 77 | 24,6 | 57,4 | +32,8 |
| Composición de fórmula | 73 | 15,5 | 46,2 | +30,8 |
| Preguntas sobre literatura médica | 200 | 19,3 | 40,7 | +21,4 |
| Traducción de textos clásicos | 100 | 38,6 | 83,8 | +45,2 |
| Composición de fórmula de libro de texto | 60 | 19,2 | 55,3 | +36,1 |
| Indicaciones de fórmula de libro de texto | 60 | 15,0 | 44,1 | +29,1 |
| Propiedades de hierba (성미·귀경) | 30 | 18,9 | 86,1 | +67,2 |
| Sinónimos de hierba medicinal | 30 | 14,4 | 40,8 | +26,4 |
| Términos de síntomas | 30 | 6,2 | 51,2 | +45,0 |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores (no hay datos de MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- El adaptador es un conjunto de pesos LoRA de 244,8 millones de parámetros (1,0 GB en el repositorio); su VRAM propia depende del marco de ejecución, pero se suma a la del modelo base.
- No se puede ejecutar solo: requiere cargar `google/gemma-4-31B-it` completo y aplicar el adaptador encima.
- VRAM estimada para el modelo base (estimación orientativa, no publicada): ~62–64 GB en fp16/bf16, ~32–34 GB en cuantización de 8 bits y ~18–20 GB en cuantización de 4 bits.
- Dependencia del soporte de `gemma-4-31B-it` en cada runtime: vLLM y TGI lo soportarían si el modelo base es compatible; llama.cpp y Ollama requieren una ruta de conversión compatible con LoRA, no documentada en la tarjeta.
- GPU recomendadas: A100 80 GB o H100 para bf16; RTX 4090 (24 GB) solo en cuantizaciones de 4 bits y con cuidado por la longitud de contexto y los codificadores multimodales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jonpark0/gemma-4-31B-it-korean-medicine-lora-v2` | LoRA sobre base 31B (244,8 M pesos LoRA) | No disponible | KMMLU-Pro-2026 en flujo médico oriental: 78,9 % | Apache 2.0 | Hugging Face |
| `google/gemma-4-31B-it` (base) | 31B | No disponible | Referencia antes del ajuste: 79,3 % en médico oriental + farmacéutico | Licencia del modelo base: no disponible en la información proporcionada | Hugging Face |
| `jonpark0/gemma-4-31B-it-korean-medicine-lora` (v1) | LoRA sobre base 31B | No disponible | 77,8 % en médico oriental + farmacéutico | No disponible | Repositorio del mismo autor; no se proporciona URL |

No se dispone de referencias públicas de otros modelos especializados en medicina coreana en la información proporcionada.

## Limitaciones y advertencias

- El propio autor desaconseja explícitamente su uso para diagnóstico o prescripción reales: puede presentar contenido incorrecto como si fuera cierto.
- Deterioro en tareas médicas generales: el examen de médico cae 3,0 puntos y el de médico oriental 1,4 puntos respecto al modelo base; el ajuste no mejora globalmente el conocimiento médico.
- El conjunto de evaluación de F1 difiere del de v1, por lo que las mejoras no son directamente comparables entre versiones.
- El autor califica el uso como «de investigación no comercial», aunque la licencia declarada es Apache 2.0; conviene revisar esa contradicción antes de uso productivo.
- Idiomas: está entrenado solo en coreano; el rendimiento en español u otros idiomas no está evaluado.
- Contexto de entrenamiento limitado a 1.024 tokens: en usos con ventanas largas el adaptador no está calibrado para las instrucciones prolongadas.
- Riesgo de alucinación en terminología, especialmente en nombres de hierbas y composición de fórmulas, donde los valores de F1 absolutos son todavía bajos (entre 33,7 y 57,4 en varias tareas).
- Datos de evaluación y de entrenamiento proceden de fuentes públicas coreanas; pueden existir sesgos de cobertura geográfica y de año de publicación.
- Uso en producción: no se publican pruebas de seguridad, ni resultados de tool calling, ni evaluaciones de agentes.
- Repositorio recién creado (0 descargas, 0 likes): sin validación independiente de la comunidad.

## Enlaces

- Página de Hugging Face: https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora-v2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Instituto de Medicina Coreana, datos de literatura clásica (포털, Corea del Sur): no disponible como URL en la información proporcionada
- Ontologías abiertas de terminología de medicina coreana: no disponible como URL en la información proporcionada
