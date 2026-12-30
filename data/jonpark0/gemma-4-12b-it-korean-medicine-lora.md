# jonpark0/gemma-4-12B-it-korean-medicine-lora

## Resumen

`jonpark0/gemma-4-12B-it-korean-medicine-lora` es un adaptador LoRA publicado en Hugging Face que especializa el modelo base `google/gemma-4-12B-it` en coreano de medicina tradicional (한의학). Lo desarrolla el usuario jonpark0 y se distribuye bajo licencia Apache 2.0 con la librería PEFT. El adaptador se entrenó durante 1 epoch sobre 32.000 muestras que combinan preguntas y respuestas sobre literatura clásica y textos modernos, traducción de obras antiguas, resúmenes de capítulos, terminología y ontologías de hierbas medicinales.

El problema que resuelve es la brecha de dominio: el modelo base Gemma 4 de 12.000 millones de parámetros no está especializado en terminología ni en registro clásico coreano de medicina tradicional, y este LoRA mejora de forma medible las tareas de recuperación y traducción en ese dominio concreto (por ejemplo, F1 de traducción de textos clásicos pasa de 34,3 a 75,3). Es relevante ahora porque demuestra un patrón de bajo coste (el repositorio ocupa 0,5 GB, solo pesos del adaptador) para adaptar un modelo generalista a un nicho altamente técnico y con vocabulario cerrado.

No obstante, el propio autor lo restringe a investigación sin ánimo de lucro y advierte explícitamente de que no debe usarse para diagnóstico ni prescripción reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer `google/gemma-4-12B-it` (solo capas lineales de atención y MLP del modelo de lenguaje) |
| Parametros totales | 131.137.536 pesos LoRA distribuidos en 328 capas; el modelo base no se incluye en el repositorio |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la información proporcionada (longitud máxima de entrenamiento: 768 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplicaría al modelo base) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 (con restricción declarada por el autor a uso investigación sin ánimo de lucro) |
| Formato de pesos | Safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) acoplado al modelo base `google/gemma-4-12B-it`, que no se modifica ni se redistribuye. La configuración del adaptador es r=32, alpha=32, dropout 0,05, tasa de aprendizaje 1e-4 con planificador coseno, batch de 16 y longitud máxima de secuencia de 768 tokens, durante 1 epoch. Se aplica únicamente a las capas lineales de atención y MLP del modelo de lenguaje: 328 capas en total, con 131.137.536 pesos entrenables. No se entrenan ni existen capas de codificador de imagen o audio en el adaptador.

Los datos de entrenamiento son 32.000 muestras en coreano: 16.000 pares de preguntas y respuestas (literatura clásica y manuales modernos), 5.440 traducciones, 1.449 resúmenes de capítulos y 9.111 entradas de terminología y ontología (definiciones, composición de prescripciones, indicaciones y sinónimos de hierbas) procedentes de datos públicos del Instituto de Medicina Tradicional Coreana (portal de datos públicos de Corea) y de conjuntos abiertos bajo Apache 2.0. Los ítems de examen utilizados para evaluar no se incluyeron en el entrenamiento. No se informa de fases de RLHF ni DPO.

## Capacidades

- Generación de texto en coreano especializada en medicina tradicional coreana.
- Preguntas y respuestas sobre literatura clásica (고문헌) y manuales modernos de la disciplina.
- Traducción de textos médicos clásicos coreanos a lenguaje contemporáneo.
- Resumen de capítulos y secciones de obras médicas.
- Recuperación y definición de terminología: nombres de prescripciones, indicaciones (주치), sinónimos de hierbas medicinales (본초 이명).
- Se apoya en las capacidades del modelo base Gemma 4 12B-it (razonamiento, código y multilingüismo general); no se detallan en la información disponible capacidades de visión o audio para el adaptador.
- No disponible: soporte de tool calling, function calling, uso en agentes o modos de razonamiento extendido en la información proporcionada.

## Casos de uso

- Traducción asistida de textos clásicos de medicina tradicional coreana a coreano moderno: el adaptador mejora el F1 de traducción de 34,3 a 75,3, por lo que es adecuado como primer paso en proyectos de digitalización y publicación de fuentes históricas.
- Resumen de tratados extensos: el modelo puede generar resúmenes de capítulos y secciones (entrenado con 1.449 resúmenes) para acelerar la revisión de corpus por parte de historiadores de la medicina.
- Sistemas de consulta terminológica: definiciones de términos, composición de prescripciones, indicaciones y sinónimos de hierbas, útil para construir bases de conocimiento o herramientas de ayuda a la catalogación de ontologías.
- Investigación académica en lingüística histórica: análisis de registro clásico y normalización terminológica sobre corpus, sin uso clínico, aprovechando el incremento de F1 en definiciones (+15,0) y sinónimos (+30,3).
- Prototipos de asistente formativo para estudiantes: preguntas y respuestas sobre contenido de exámenes y manuales, siempre en entornos no clínicos y con revisión humana, dado el aviso del autor sobre inexactitudes.
- Construcción de conjuntos de datos de evaluación de dominio: generar borradores de preguntas y respuestas en coreano sobre medicina tradicional para luego filtrar manualmente, aprovechando que las preguntas de examen no se usaron en el entrenamiento.
- Integración en pipelines de procesamiento documental: extraer y explicar términos médicos de documentos escaneados o digitalizados antes de un proceso de revisión humana.

## Benchmarks y rendimiento

Evaluación del autor sobre KMMLU-Pro-2026 (tasa de acierto en preguntas de opción múltiple) y sobre 600 ítems no usados en entrenamiento para tareas generativas (F1 a nivel de carácter). El autor señala que 12 de los 600 ítems tenían el mismo par pregunta-respuesta correlacionado con el corpus de entrenamiento (7 de preguntas y respuestas y 5 de definiciones de términos).

| Prueba | Antes | Después | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026: médico y farmacéutico tradicional | 61,5 % | 64,8 % | +3,3 |
| KMMLU-Pro-2026: médico tradicional | 57,6 % | 59,8 % | +2,2 |
| KMMLU-Pro-2026: farmacéutico tradicional | 66,0 % | 70,5 % | +4,6 |
| KMMLU-Pro-2026: médico | 75,2 % | 74,4 % | -0,8 |
| KMMLU-Pro-2026: farmacéutico | 78,5 % | 73,8 % | -4,7 |
| F1 (carácter): preguntas y respuestas de medicina tradicional | 18,4 | 40,2 | +21,9 |
| F1 (carácter): traducción de textos clásicos | 34,3 | 75,3 | +41,1 |
| F1 (carácter): definición de términos | 12,4 | 27,4 | +15,0 |
| F1 (carácter): composición de prescripciones | 14,2 | 38,8 | +24,5 |
| F1 (carácter): indicaciones (주치) | 15,9 | 19,5 | +3,6 |
| F1 (carácter): sinónimos de hierbas | 26,8 | 57,1 | +30,3 |

## Requisitos de hardware

- VRAM estimada: el repositorio de 0,5 GB contiene solo el adaptador LoRA; para inferencia se necesita cargar además el modelo base `google/gemma-4-12B-it`, cuyos requisitos de memoria dependen de la cuantización elegida. Como referencia general para un modelo de 12B, caben aproximaciones de ~24 GB en fp16/bf16, ~12-14 GB en cuantización de 8 bits y ~7-9 GB en 4 bits, aunque no es una medición publicada en la información disponible.
- GPU recomendadas: para el modelo base de 12B en precisión completa, GPU de centro de datos como A100 40/80 GB, H100 80 GB o similares; en cuantización 4 bits puede ejecutarse en GPU de consumo como RTX 4090 (24 GB), y en configuraciones más agresivas o con offload a CPU/MPS conviene verificar la experiencia real.
- Caben en GPU de consumo: sí, siempre que se cuantice el modelo base; una RTX 4090 de 24 GB es la opción más holgada dentro de gama consumer.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base en Python (transformers + peft); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información proporcionada para este adaptador concreto, y requieren verificar compatibilidad con el formato LoRA de PEFT.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jonpark0/gemma-4-12B-it-korean-medicine-lora` | Base 12B + 131,1M en LoRA (328 capas) | No disponible | Mejora de +15 a +41 puntos de F1 en traducción y terminología según el autor | Apache 2.0 (restringido por el autor a investigación sin ánimo de lucro) | Público en Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `google/gemma-4-12B-it` (modelo base) | 12B | No disponible | Referencia "antes" de la tabla de evaluación del adaptador | No disponible en la información proporcionada | Público en Hugging Face |
| Otros adaptadores LoRA especializados en dominios médicos o coreanos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otros modelos comparables específicos de medicina tradicional coreana sobre la misma base.

## Limitaciones y advertencias

- El autor indica explícitamente que el adaptador es para investigación sin ánimo de lucro; aunque la licencia declarada es Apache 2.0, esa restricción declarada debe considerarse antes de un uso comercial.
- Aviso explícito del autor: no usar para diagnóstico, prescripción ni ninguna decisión médica real; el modelo puede presentar información errónea como si fuera cierta.
- Riesgo de alucinación en terminología y recomendaciones médicas, especialmente fuera del dominio de entrenamiento.
- Sesgo de dominio: el adaptador solo cubre coreano y medicina tradicional coreana; el rendimiento en coreano general o en otros dominios puede degradarse, y de hecho la evaluación muestra retrocesos en KMMLU-Pro-2026 para médico (-0,8) y farmacéutico moderno (-4,7).
- Longitud máxima durante el entrenamiento de 768 tokens; el contexto efectivo del modelo base no se detalla en la información disponible.
- El repositorio contiene únicamente el adaptador (0,5 GB); es obligatorio descargar y respetar la licencia del modelo base `google/gemma-4-12B-it` para usarlo.
- En el conjunto de evaluación recomendado 600 ítems, 12 estaban correlacionados con el datos de entrenamiento según el propio autor, lo que introduce ligera sobreestimación en algunas métricas.
- Modelo recién publicado (creado el 29 de diciembre de 2026) con 0 descargas y 0 likes: madurez y validación externa bajas.

## Enlaces

- Hugging Face: https://huggingface.co/jonpark0/gemma-4-12B-it-korean-medicine-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
