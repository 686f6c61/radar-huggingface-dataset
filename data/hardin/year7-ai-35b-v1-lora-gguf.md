# hardin/Year7-AI-35B-v1-LoRA-GGUF

## Resumen

Year7-AI-35B-v1 es un adaptador LoRA publicado por el usuario hardin sobre el modelo base Qwen4-35B-A3B de Unsloth, una arquitectura MoE (mixture of experts) de la familia Qwen4. El adaptador está especializado en responder preguntas sobre el currículo educativo de Nueva Gales del Sur (NSW) para el año 7 (Stage 4, cursos 7-8), vinculando cada consulta con su sílabo, área de enfoque y resultado de aprendizaje, y explicándola con las palabras propias del currículo oficial.

El modelo resuelve un problema muy concreto: ofrecer a estudiantes, docentes y familias una herramienta de consulta fiable sobre el contenido curricular obligatorio de Stage 4, separando lo que es mandatorio (resultados y contenidos) del material de apoyo (ejemplos, consejos didácticos, documentos). Está entrenado exclusivamente con datos verificados del sitio oficial curriculum.nsw.edu.au (instantánea del 7 de diciembre de 2026).

Este repositorio contiene únicamente el adaptador LoRA en formato GGUF (bf16, 2,5 GB), pensado para aplicarse sobre el modelo base en llama.cpp. La versión fusionada y lista para ejecutar se distribuye en un repositorio aparte. Es relevante ahora porque demuestra el patrón de especialización vertical de modelos MoE grandes mediante LoRA de bajo rango sobre capas de expertos enrutados, con un conjunto de datos pequeño y verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, modelo base Qwen4-35B-A3B; adaptador LoRA |
| Parametros totales | 1.266.647.040 (dato real del repositorio en safetensors); el modelo base Qwen4-35B-A3B no detalla su recuento exacto en la informacion disponible |
| Parametros activos | no disponible (el modelo base es MoE con 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en bf16; la version fusionada del repositorio hermano incluye IQ4_XS |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con 256 capas de expertos enrutados y capas de expertos compartidos. El LoRA se entrena en bf16 (sin cuantizacion de 4 bits), con rango r=16 y alpha=16, aplicado sobre las capas de atención, los expertos compartidos y las 256 capas de expertos enrutados, lo que suma 931 millones de parámetros entrenables. El entrenamiento se realizó con Unsloth sobre una GPU RTX PRO 6000 de 96 GB en Google Colab (G4), con learning rate 2e-4 y 3 épocas (7.374 pasos).

Los datos de entrenamiento consisten en 19.664 muestras de chat construidas a partir de una base de conocimiento verificada de las páginas públicas de Stage 4 de curriculum.nsw.edu.au (instantánea del 7 de diciembre de 2026): sílabos, áreas de enfoque, resultados, contenidos, glosario, consejos didácticos y requisitos de curso. Se incluyeron preguntas parafraseadas y contraejemplos para los hechos en los que el modelo base fallaba. Life Skills y otras etapas educativas quedan fuera del alcance. El modelo se entrenó con un bloque de pensamiento vacío, por lo que debe ejecutarse con el modo de razonamiento desactivado.

## Capacidades

- Consulta curricular: vincula una pregunta o material de estudio con su punto de conocimiento de Stage 4 (sílabo, área de enfoque, resultado) y lo explica con las palabras del propio sílabo.
- Separación de contenido: distingue el contenido obligatorio (resultados y contenidos) del material de apoyo (ejemplos, consejos didácticos, documentos).
- Respuesta restringida a la base de conocimiento: el prompt de sistema le indica que no invente contenido curricular.
- Identidad estable: mantiene su rol con y sin prompt de sistema, según la evaluación del autor.
- Orientación a estudiantes, docentes y familias: responde en inglés con un registro adaptado a esos tres perfiles.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.
- Multilingüismo limitado al inglés (etiqueta de idioma `en`).

## Casos de uso

- Consulta de estudiantes de año 7: el alumno pregunta por un concepto de su materia y el modelo lo sitúa en el sílabo correspondiente y lo explica con la terminología oficial, lo que ayuda a estudiar alineado con lo que se evalúa.
- Apoyo a docentes en planificación: un profesor introduce un fragmento de material y obtiene el resultado y el contenido de Stage 4 asociados, útil para verificar la cobertura curricular de una unidad didáctica.
- Atención a familias: los padres consultan qué se espera que aprenda su hijo en una asignatura concreta y reciben una explicación basada en el currículo oficial, sin consejos sobre resultados individuales.
- Verificación de alineación curricular: un centro educativo revisa si una actividad o recurso propio encaja con un resultado de aprendizaje concreto, usando el modelo como primer filtro antes de la revisión humana.
- Generación de material de repaso: a partir de un resultado de aprendizaje, el modelo ayuda a redactar preguntas y explicaciones coherentes con el contenido obligatorio del sílabo.
- Asistente interno de consulta normativa: integrado en un portal escolar para responder dudas sobre requisitos de curso y estructura del currículo de Stage 4, con la advertencia de que no sustituye la consulta al documento oficial.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Knowledge gate (12 comprobaciones, greedy, thinking off) | 11/12 |
| Version fusionada IQ4_XS en el mismo gate | 12/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única evaluación documentada es la puerta de conocimiento propia del autor. La laguna conocida: ante la pregunta sobre cuántas horas de una lengua deben estudiar los alumnos de NSW en los cursos 7-10, el adaptador nombra los cuatro sílabos de lenguas pero omite las 100 horas; la versión fusionada en IQ4_XS sí acierta esa respuesta.

## Requisitos de hardware

- El adaptador LoRA en bf16 ocupa 2,5 GB y se aplica sobre el modelo base Qwen4-35B-A3B en formato GGUF; los requisitos de VRAM dependen del modelo base y de su cuantización, no del adaptador.
- El autor entrenó el adaptador en una RTX PRO 6000 de 96 GB (Google Colab G4), lo que da una referencia del hardware usado en el ajuste, no de la inferencia.
- Para inferencia se recomienda partir de los ficheros BF16 del modelo base GGUF de Unsloth para obtener el resultado más fiel; una base cuantizada también funciona según el autor.
- Despliegue mediante llama.cpp: `llama-server -m Qwen4-35B-A3B-BF16-00001-of-00003.gguf --lora Year7-AI-35B-v1-LoRA-BF16.gguf`.
- No se dispone de datos de latencia ni throughput en la información proporcionada.
- No se dispone de estimaciones de VRAM para consumer GPU en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Year7-AI-35B-v1 (este) | Adaptador LoRA de 931 M entrenables sobre base MoE | no disponible | Curriculo NSW Stage 4 | apache-2.0 | GGUF (LoRA) |
| Qwen4-35B-A3B (base) | MoE, recuento no disponible | no disponible | Proposito general | no disponible en la informacion | safetensors, GGUF |
| Year7-AI-35B-v1-GGUF (fusionado) | Modelo completo fusionado | no disponible | Curriculo NSW Stage 4 | apache-2.0 | GGUF (IQ4_XS) |

No se dispone de información sobre otros adaptadores curriculares comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Puede equivocarse: el propio autor recomienda verificar cualquier dato importante contra el sílabo oficial en curriculum.nsw.edu.au.
- Cobertura limitada al inglés y al currículo de NSW Stage 4; Life Skills y otras etapas quedan explícitamente fuera de alcance.
- Debe ejecutarse con el modo de pensamiento desactivado, ya que se entrenó con un bloque de pensamiento vacío; usarlo con razonamiento activo puede degradar la calidad de las respuestas.
- Requiere el prompt de sistema específico para mantener el rol y las restricciones de contenido.
- No ofrece consejos sobre resultados individuales de alumnos ni sobre elegibilidad, por diseño.
- El contenido curricular es propiedad de NSW Education Standards Authority (NESA); el modelo no es un producto oficial de NESA ni está respaldado por ella.
- Licencia apache-2.0, que permite uso comercial, pero el contenido subyacente del currículo mantiene sus propios derechos.
- Riesgo de alucinación en preguntas fuera de la base de conocimiento o en detalles numéricos concretos, como demuestra la laguna de las 100 horas en la versión LoRA.
- Sin soporte documentado de tool calling ni de flujos agénticos.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/hardin/Year7-AI-35B-v1-LoRA-GGUF
- Modelo fusionado listo para ejecutar: https://huggingface.co/hardin/Year7-AI-35B-v1-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Modelo base en GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Currículo oficial de NSW: https://curriculum.nsw.edu.au/
