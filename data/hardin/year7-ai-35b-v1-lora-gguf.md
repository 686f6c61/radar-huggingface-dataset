# hardin/Year7-AI-35B-v1-LoRA-GGUF

## Resumen

Year7-AI-35B-v1 es un adaptador LoRA sobre el modelo base Qwen4-35B-A3B, desarrollado por el usuario hardin y publicado en Hugging Face. Su propósito es responder preguntas sobre el currículum educativo de Nueva Gales del Sur (NSW) para el año 7 (Stage 4, años 7-8), vinculando cada consulta con su sílabo, área de enfoque y resultado de aprendizaje, y explicándola con las propias palabras del currículum oficial. Está dirigido a estudiantes, docentes y familias.

El repositorio contiene únicamente el adaptador en formato GGUF para llama.cpp (bf16, 2,5 GB), no el modelo completo. El modelo fusionado y listo para ejecutar se distribuye en un repositorio aparte. El adaptador se entrena sobre Qwen4-35B-A3B, un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un despliegue relativamente eficiente.

La relevancia de este modelo es acotada: se trata de un ajuste fino de nicho, especializado exclusivamente en el currículum de NSW para un curso concreto, con cero descargas y cero likes en el momento de la ficha. Su interés radica en ser un ejemplo de adaptación LoRA sobre un MoE con expertos enrutados, y en su enfoque de entrenamiento con datos verificados y contraejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, basada en Qwen4-35B-A3B |
| Parametros totales | 1.266.647.040 en el adaptador LoRA (el modelo base Qwen4-35B-A3B declara 35B totales) |
| Parametros activos | Aproximadamente 3B en el modelo base (A3B); no disponible con precision para el adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en bf16 (GGUF); el modelo base admite cuantizaciones GGUF estandar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con 256 expertos enrutados y expertos compartidos. El LoRA se entrena en bf16 (sin cuantización de 4 bits), con r=16, alpha=16, y se aplica sobre las capas de atención, los expertos compartidos y las 256 capas de expertos enrutados, lo que resulta en 931 millones de parámetros entrenables. El entrenamiento se realizó con Unsloth, con una tasa de aprendizaje de 2e-4, 3 épocas (7.374 pasos) y una GPU RTX PRO 6000 de 96 GB en Google Colab G4.

Los datos de entrenamiento consisten en 19.664 muestras de chat construidas a partir de una base de conocimiento verificada de las páginas públicas de Stage 4 de curriculum.nsw.edu.au (instantánea del 7 de diciembre de 2026): sílabos, áreas de enfoque, resultados, contenido, glosario, consejos didácticos y requisitos de curso. Se incluyen preguntas parafraseadas y contraejemplos para hechos que el modelo base fallaba. Quedan fuera del alcance Life Skills y otras etapas educativas.

## Capacidades

- Generación de texto y respuesta a preguntas sobre el currículum de NSW para el año 7 (Stage 4).
- Vinculación de una consulta con su sílabo, área de enfoque y resultado de aprendizaje.
- Explicación del contenido curricular con las propias palabras del sílabo.
- Distinción entre contenido obligatorio (resultados y contenido) y material de apoyo (ejemplos, consejos didácticos, documentos).
- Funcionamiento con el bloque de pensamiento vacío (thinking off); fue entrenado con un bloque think vacío.
- Identidad estable con y sin system prompt.
- No soporta tool calling ni function calling de forma declarada.
- No dispone de capacidades de visión, audio ni agentes multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistencia al estudio para estudiantes de año 7: el modelo responde dudas sobre el currículum de NSW y las vincula con el resultado de aprendizaje correspondiente, útil para repasar antes de exámenes.
- Apoyo a docentes en planificación: permite localizar rápidamente el área de enfoque y el resultado asociado a un contenido concreto del sílabo de Stage 4.
- Orientación a familias: explica en lenguaje del sílabo qué se espera que aprenda el estudiante en cada materia, sin emitir juicios sobre resultados individuales.
- Consulta de requisitos de curso: responde sobre requisitos y estructura de los cursos de año 7 según las páginas públicas de curriculum.nsw.edu.au.
- Aclaración de terminología curricular: usa el glosario oficial para explicar términos del sílabo a quien no está familiarizado con la jerga educativa.
- Diferenciación entre contenido obligatorio y material de apoyo: ayuda a distinguir qué es exigible de qué es orientativo, útil para equipos que preparan materiales didácticos.
- Despliegue local en llama.cpp: al ser un adaptador GGUF, puede ejecutarse sobre el modelo base cuantizado en entornos con recursos limitados, aplicando el LoRA con el flag `--lora`.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Knowledge gate (12 comprobaciones, greedy, thinking off) | 11/12 |
| Identidad con y sin system prompt | Correcta |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única evaluación reportada es la puerta de conocimiento de 12 comprobaciones, con una brecha conocida: al preguntar cuántas horas de una lengua deben estudiar los estudiantes de NSW en los años 7-10, nombra los cuatro sílabos de Lenguas pero omite las 100 horas.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 2,5 GB (bf16), pero requiere cargar el modelo base Qwen4-35B-A3B para funcionar.
- El modelo base en BF16 requiere aproximadamente 70 GB de VRAM; con cuantización GGUF de 4 bits puede reducirse a unos 20-25 GB, aunque no se dispone de cifras exactas en la información proporcionada.
- GPU recomendadas: para BF16, A100 80 GB, H100 80 GB o RTX PRO 6000 96 GB (la usada en el entrenamiento). Para cuantizaciones de 4 bits, una RTX 4090 de 24 GB podría ser suficiente, aunque no está confirmado.
- Despliegue mediante llama.cpp: `llama-server -m Qwen4-35B-A3B-BF16-00001-of-00003.gguf --lora Year7-AI-35B-v1-LoRA-BF16.gguf`. Los archivos BF16 del modelo base dan el resultado más cercano; una base cuantizada también funciona.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Year7-AI-35B-v1 (este) | 35B totales (3B activos) + LoRA de 931M entrenables | No disponible | Apache 2.0 | Hugging Face, adaptador GGUF |
| Qwen4-35B-A3B (base) | 35B totales (3B activos) | No disponible | No disponible en la información | Hugging Face |
| Modelos de educación genéricos | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables especializados en el currículum de NSW. La comparación más directa es con su modelo base Qwen4-35B-A3B, del que hereda arquitectura, tamaño y contexto, y al que añade la especialización curricular mediante LoRA.

## Limitaciones y advertencias

- El modelo puede equivocarse: debe verificarse cualquier dato importante contra el sílabo oficial en curriculum.nsw.edu.au.
- Ámbito restringido: solo cubre el currículum de NSW para año 7 (Stage 4); Life Skills y otras etapas quedan fuera de alcance.
- Solo idioma inglés; no soporta castellano ni otros idiomas.
- Brecha conocida en la evaluación: omite las 100 horas al preguntar por las horas de lengua en los años 7-10.
- No es un producto oficial de NESA y no está respaldado por NESA; el contenido curricular es copyright de NSW Education Standards Authority.
- No debe usarse para emitir consejos sobre resultados individuales de un estudiante ni sobre elegibilidad.
- Requiere el modelo base Qwen4-35B-A3B para funcionar; el repositorio solo contiene el adaptador.
- Debe ejecutarse con thinking off y con el system prompt recomendado para un comportamiento correcto.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero el contenido curricular subyacente está sujeto a los términos de NESA.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/hardin/Year7-AI-35B-v1-LoRA-GGUF
- Modelo fusionado listo para ejecutar: https://huggingface.co/hardin/Year7-AI-35B-v1-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Currículum oficial de NSW: https://curriculum.nsw.edu.au/
