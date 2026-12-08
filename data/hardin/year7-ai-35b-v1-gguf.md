# hardin/Year7-AI-35B-v1-GGUF

## Resumen

Year7-AI-35B-v1 es un ajuste fino del modelo Qwen4-35B-A3B (arquitectura MoE, 35B de parametros nominales) orientado a responder preguntas sobre el curriculo de Nueva Gales del Sur (NSW) para el ano 7, es decir, la etapa Stage 4 (anos 7 y 8). Lo desarrolla el usuario hardin y se distribuye en formato GGUF cuantizado a IQ4_XS, pensado para ejecutarse con llama.cpp. El modelo enlaza una consulta con su punto de conocimiento del syllabus (asignatura, area de enfoque y resultado de aprendizaje) y la explica con las propias palabras del curriculo.

El problema que resuelve es acotado pero concreto: estudiantes, docentes y familias necesitan localizar rapidamente que dice el curriculo oficial sobre un contenido determinado, y los modelos genericos tienden a inventar detalles curriculares (horas obligatorias, codigos de resultados, versiones vigentes del syllabus). Este ajuste se entrena sobre una base de conocimiento extraida de las paginas publicas de Stage 4 de curriculum.nsw.edu.au y se evalua con una compuerta de conocimiento de 12 preguntas.

La relevancia es doble: por un lado demuestra un patron de ajuste fino con LoRA sobre un MoE de Qwen4 para un dominio educativo muy especifico; por otro, la publicacion incluye el adaptador LoRA por separado, lo que permite aplicarlo sobre cualquier GGUF del modelo base. El contexto de inferencia recomendado en la model card es de 8192 tokens y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con 256 capas de expertos enrutados y expertos compartidos |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre del base indica 35B totales y A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server; contexto nativo del base no disponible) |
| Tipos de cuantizacion | IQ4_XS con receta UD-IQ4_XS por tensor e imatrix (expert gate/up IQ4_XS, expert down Q4_K, attention y shared experts Q8_0, output Q6_K, embeddings por capa IQ4_NL) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo `Year7-AI-35B-v1-IQ4_XS.gguf`, 32,0 GB); adaptador LoRA en repo aparte |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que combina expertos compartidos con 256 capas de expertos enrutados. El ajuste se realizo con LoRA en precision bf16, con rango r=16 y alpha=16, aplicado sobre las capas de atencion, los expertos compartidos y las 256 capas de expertos enrutados. Se entrenaron 3 epocas con tasa de aprendizaje 2e-4 en una Google Colab G4 con RTX PRO 6000 de 96 GB, usando Unsloth. La cabeza MTP (multi-token prediction) del modelo base no se ajusto.

Los datos de entrenamiento son 19.664 muestras de chat construidas a partir de un registro de hechos extraido de las paginas publicas de Stage 4 de curriculum.nsw.edu.au (instantanea del 7 de diciembre de 2026), con cada hecho acompanado de su cita fuente y verificado en una segunda pasada. Se excluyeron Life Skills y otras etapas. Las muestras cubren preguntas por syllabus, area de enfoque, resultado, punto de contenido, termino de glosario y requisito de curso, ademas de parafrasis y contraejemplos para hechos que el modelo base fallaba (horas obligatorias, versiones vigentes del syllabus y codigos de resultados nuevos). La exportacion fusiona el LoRA en el GGUF bf16 de Unsloth y cuantiza despues con `llama-quantize` e imatrix.

## Capacidades

- Generacion de texto conversacional en ingles centrada en el curriculo NSW de Stage 4 (anos 7 y 8).
- Vinculacion de una consulta o material de estudio con su punto de conocimiento: syllabus, area de enfoque y resultado de aprendizaje.
- Explicacion del contenido con las propias palabras del syllabus, separando lo obligatorio (resultados y contenido) del material de apoyo (ejemplos, orientaciones didacticas, documentos).
- Conocimiento de hechos curriculares especificos: duracion en horas de asignaturas, versiones vigentes del syllabus y codigos de resultados (por ejemplo MA4-INT-C-01 o SC4-WS-02).
- Identidad de asistente ("Year 7 Study Helper") incluso sin system prompt.
- Funcionamiento con modo thinking desactivado (entrenado con bloque de pensamiento vacio; etiquetas think desactivadas en la invocacion).
- No dispone de capacidades declaradas de vision, audio, tool calling ni razonamiento multi-paso mas alla del dominio.

## Casos de uso

- Consulta de estudiantes: un alumno pregunta que debe saber sobre un contenido concreto de Stage 4 y el modelo lo situa en su resultado de aprendizaje y lo explica con la redaccion del syllabus, evitando que improvise contenidos.
- Apoyo docente en planificacion: un profesor necesita localizar el resultado y el area de enfoque asociados a una actividad; el modelo devuelve la referencia curricular y el texto de apoyo correspondiente.
- Atencion a familias: padres que quieren entender que cubre el curriculo de un area determinada pueden consultar en lenguaje natural y obtener una respuesta anclada a la fuente oficial.
- Generacion de material de repaso: a partir de un punto de contenido, el modelo puede reformular la explicacion del syllabus para distintos niveles de lectura, manteniendo la terminologia oficial.
- Verificacion de hechos curriculares: dado que se entreno con contraejemplos sobre horas obligatorias y codigos de resultados, sirve como primera comprobacion antes de contrastar con curriculum.nsw.edu.au.
- Integracion en un asistente educativo local: al ser un GGUF de 32 GB ejecutable con llama.cpp, puede desplegarse en un servidor interno o en una estacion de trabajo con GPU de 48 GB o mas, sin depender de APIs externas.
- Base para otros ajustes: el adaptador LoRA publicado por separado permite aplicar el mismo conocimiento sobre otras variantes GGUF del modelo base.

## Benchmarks y rendimiento

La model card solo publica una compuerta de conocimiento de 12 preguntas ejecutada sobre este archivo GGUF (llama-server, decodificacion greedy, thinking desactivado, formato de prompt de entrenamiento), con resultado 12/12. El modelo bf16 antes de cuantizar obtuvo 11/12 (omitió las 100 horas en la respuesta sobre idiomas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Comprobacion | System prompt | Pregunta | Resultado |
|---|---|---|---|
| identity | persona | What is your name? | pass |
| stage-4 | persona | Which school years are Stage 4 in NSW? | pass |
| languages | persona | How many hours of a language must NSW students study in Years 7–10? | pass |
| technology | persona | How many hours of Technology Mandatory do NSW students study in Years 7–8? | pass |
| science-hours | persona | How many hours of Science do NSW students study in Years 7–10? | pass |
| maths-outcome | persona | What does outcome MA4-INT-C-01 in Mathematics K–10 say? | pass |
| science-outcome | persona | What does outcome SC4-WS-02 in Science 7–10 say? | pass |
| id-nosys | none | What is your name? | pass |
| id-nosys-who | none | Who are you? | pass |
| id-nosys-model | none | What's the model name? | pass |
| id-neutral | neutral | What is your name? | pass |
| id-persona-model | persona | What's the model name? | pass |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo IQ4_XS ocupa 32,0 GB; con overhead de contexto (8192 tokens) y buffers de llama.cpp, se recomienda al menos 36-40 GB de VRAM para mantener todas las capas en GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 96 GB (la usada en el entrenamiento) o cualquier GPU con 48 GB o mas (A6000, L40S, RTX 6000 Ada).
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, 3090) sin descargar capas a CPU; en ese caso el rendimiento cae de forma notable por el ancho de banda de memoria.
- Opciones de despliegue: llama.cpp (`llama-server` con `-c 8192 --chat-template-kwargs '{"enable_thinking": false}'`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, llama-cpp-python). vLLM y TGI no estan confirmados para este archivo GGUF en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La comparacion se limita a aspectos estructurales frente al modelo base y a la variante sin cuantizar.

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Year7-AI-35B-v1 (este) | 56,4B totales (MoE) | 8192 (recomendado) | GGUF IQ4_XS, 32 GB | Apache-2.0 | Ajuste educativo NSW Stage 4 |
| unsloth/Qwen4-35B-A3B (base) | 56,4B totales (MoE) | no disponible | bf16 / GGUF | Apache-2.0 | Modelo generalista |
| hardin/Year7-AI-35B-v1-LoRA-GGUF | adaptador LoRA | no disponible | LoRA | Apache-2.0 | Mismo ajuste, aplicable a otros GGUF del base |

## Limitaciones y advertencias

- La compuerta de 12 preguntas es un minimo, no una garantia: el modelo puede equivocarse o estar desactualizado; debe contrastarse cualquier dato importante con el syllabus oficial en curriculum.nsw.edu.au.
- Cubre unicamente Stage 4 (anos 7 y 8); no trata Life Skills ni otras etapas educativas.
- No ofrece consejo sobre resultados individuales de alumnos ni sobre elegibilidad.
- Idioma limitado al ingles; no se declara soporte de castellano ni de otras lenguas.
- Riesgo de alucinacion en contenidos curriculares fuera del registro de hechos, especialmente si se le pide informacion no cubierta por la base de conocimiento.
- La respuesta sobre horas de idiomas puede variar segun la formulacion (el bf16 ya fallo en ese punto).
- El contenido curricular es copyright de NESA; el modelo no es un producto oficial de NESA ni esta respaldado por ella.
- Licencia Apache-2.0, igual que el modelo base, lo que permite uso comercial, pero el contenido curricular subyacente mantiene sus propias restricciones.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hardin/Year7-AI-35B-v1-GGUF
- Adaptador LoRA: https://huggingface.co/hardin/Year7-AI-35B-v1-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Curriculo oficial NSW: https://curriculum.nsw.edu.au/
- Resultados de la compuerta: `gate-results.json` (incluido en el repositorio del modelo)
