# lhpku20010120/Omni-Edu-Pro-27B

## Resumen

Omni-Edu-Pro-27B es un modelo multimodal de tipo image-text-to-text desarrollado por el grupo de investigación de Hao Liang (lhpku20010120) y orientado específicamente a la enseñanza y el aprendizaje en educación K-12 (primaria y secundaria). Se construye como un fine-tuning con aprendizaje por refuerzo (PPO) sobre Omni-Edu-27B, empleando el dataset Omni-Edu-Pro, y forma parte de una familia de tres tamaños (4B, 9B y 27B) publicada bajo licencia Apache 2.0.

El modelo resuelve cuatro problemas concretos del dominio educativo: competencia en resolución de problemas K-12 en múltiples asignaturas y formatos de entrada (incluido imagen), anclaje curricular (vincular preguntas, conceptos y soluciones a estándares y prerrequisitos), razonamiento diagnóstico (identificar errores conceptuales y lagunas del alumno) y apoyo pedagógico (feedback dirigido, preguntas guía, explicaciones y andamiaje). Su relevancia actual radica en que es uno de los pocos modelos abiertos con entrenamiento específico de refuerzo para tutoría, en lugar de un simple ajuste supervisado sobre un modelo generalista.

Técnicamente se apoya en la arquitectura Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`) con 27.356.728.560 parámetros totales, pesos en BF16 y un repositorio de 54,7 GB. La model card no declara longitud de contexto, composición del dataset ni detalles del proceso de PPO, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 para generación condicional multimodal, con un procesador (`AutoProcessor`) que prepara conjuntamente entradas de texto e imagen. La model card indica explícitamente que debe usarse la clase multimodal y el procesador incluso para conversaciones solo de texto, y recomienda mantener `enable_thinking=False` al formatear el chat con la plantilla. El checkpoint se distribuye en precisión BF16 sin cuantizar.

El entrenamiento parte de Omni-Edu-27B y aplica optimización de política proximal (PPO) sobre el dataset Omni-Edu-Pro, un enfoque de aprendizaje por refuerzo poco habitual en modelos educativos abiertos, donde predomina el ajuste supervisado. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni la función de recompensa utilizada en el PPO; tampoco se documentan innovaciones de decodificación (especulativa, atención lineal u otras). El paper asociado (arXiv 2609.23088) es la referencia para esos detalles.

## Capacidades

- Resolución de problemas K-12 en múltiples asignaturas, con entrada de texto e imagen (preguntas escaneadas, diagramas, gráficos).
- Anclaje curricular: conexión de preguntas y conceptos con estándares curriculares y prerrequisitos.
- Razonamiento diagnóstico: detección de conceptos erróneos y lagunas en la comprensión del alumno.
- Apoyo pedagógico: feedback dirigido, preguntas guía, explicaciones graduadas y andamiaje.
- Conversación multi-turno mediante plantilla de chat compatible con `apply_chat_template`.
- Modo de pensamiento configurable a través del parámetro `enable_thinking` de la plantilla (el autor recomienda desactivarlo).
- Despliegue con API compatible con OpenAI mediante vLLM, según el ejemplo del repositorio del proyecto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Tutoría conversacional de matemáticas y ciencias: el modelo puede recibir un problema (texto o foto del enunciado) y generar una explicación paso a paso con preguntas guía intermedias, gracias a su entrenamiento específico en MathTutor y su capacidad multimodal.
- Diagnóstico de errores conceptuales en el aula: un profesor introduce la respuesta errónea de un alumno y el modelo identifica la misconcepción subyacente y propone una pregunta socrática, tal como se muestra en el ejemplo de la model card sobre la distancia Tierra-Sol.
- Asistente de preparación de exámenes tipo GAOKAO y exámenes estatales: con un 97,40 % en GAOKAO-Bench Full, es adecuado para generar y resolver baterías de preguntas de acceso a la universidad en el contexto chino, con revisión humana.
- Generación de material curricular alineado con estándares: el modelo puede etiquetar ejercicios con el estándar curricular y los prerrequisitos correspondientes, útil para plataformas de contenido educativo que necesitan indexación pedagógica.
- Evaluación automática de respuestas abiertas con feedback formativo: integrado en un LMS mediante la API compatible con OpenAI de vLLM, puede puntuar y comentar respuestas de alumnos con justificación pedagógica, no solo una nota.
- Soporte a docentes en planificación de clases: dado un objetivo de aprendizaje, el modelo genera secuencias de preguntas y andamiaje progresivo, aprovechando su capacidad de anclaje curricular.
- Investigación educativa: al ser Apache 2.0 y publicar pesos completos, sirve como base para experimentos de RLHF/PPO en dominios educativos y para reproducir los resultados del paper.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (porcentajes; LongTutor-T en escala 1–5):

| Metrica | OmniEdu-4B-Pro | OmniEdu-9B-Pro | OmniEdu-27B-Pro |
|---|---:|---:|---:|
| K12-Bench EM | 60,26 % | 61,41 % | **64,53 %** |
| K12-Bench F1 | 73,28 % | 75,17 % | **77,63 %** |
| MathFish Acc. | 84,61 % | 84,20 % | **86,60 %** |
| EDUMATH MaC | 88,00 % | 92,39 % | **93,50 %** |
| GAOKAO-Bench Full | 90,87 % | 93,73 % | **97,40 %** |
| EXAMS-V | 61,63 % | 67,00 % | **69,71 %** |
| MDK12-Bench Full | 58,82 % | 62,07 % | **67,76 %** |
| MathTutor-S | 93,37 % | 88,95 % | **90,06 %** |
| MathTutor-SH | 93,62 % | 87,23 % | **91,49 %** |
| MathTutor Overall | 92,33 % | 91,01 % | **92,76 %** |
| TutorBench | 51,07 % | 53,16 % | **59,69 %** |
| LongTutor-E | 67,45 % | 68,30 % | **78,41 %** |
| LongTutor-T | 2,34 | 2,55 | **2,96** |

El bloque `model-index` del repositorio está vacío (`results: []`), por lo que los únicos datos disponibles son los de la tabla anterior, que el autor declara como oficiales. No se han publicado resultados de benchmarks frente a modelos de otros desarrolladores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se necesitan 2 GPU de 40 GB o una de 80 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU con tensor parallelism (2× A100 40 GB, 4× RTX 4090 24 GB con vLLM).
- GPU de consumo: no cabe en una única RTX 4090 (24 GB) en BF16. Requeriría cuantización a 8 o 4 bits, no publicada oficialmente por el autor.
- Opciones de despliegue: `transformers` con `device_map="auto"` y `accelerate` (soporte oficial), vLLM con API compatible con OpenAI (ejemplo en el repositorio del proyecto). llama.cpp, Ollama y TGI no están documentados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-Edu-Pro-27B | 27,36 B | no disponible | Tutoría K-12 multimodal con PPO | Apache 2.0 | Pesos abiertos en HF |
| Omni-Edu-Pro-9B | no disponible | no disponible | Tutoría K-12 multimodal con PPO | Apache 2.0 | Pesos abiertos en HF |
| Omni-Edu-Pro-4B | no disponible | no disponible | Tutoría K-12 multimodal con PPO | Apache 2.0 | Pesos abiertos en HF |
| Omni-Edu-27B (base) | no disponible | no disponible | Modelo educativo previo al PPO | no disponible | Pesos abiertos en HF |

La comparación con modelos de otros desarrolladores (por ejemplo, variantes educativas de Qwen o Llama) no está disponible en la información proporcionada: no hay resultados cruzados publicados ni datos de contexto de los competidores en esta ficha.

## Limitaciones y advertencias

- La model card advierte explícitamente de que las soluciones y el material instruccional generados deben ser revisados antes de usarse con estudiantes.
- Riesgo de alucinación en contenido factual y en la resolución de problemas: no se documentan tasas de error ni mecanismos de abstención.
- Idiomas soportados no declarados; el entrenamiento y los benchmarks (GAOKAO, EDUMATH, MDK12) sugieren un fuerte sesgo hacia el chino y el inglés, con cobertura incierta del castellano.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos largos o historiales extensos.
- No se declaran sesgos conocidos, pero un modelo entrenado sobre currículo K-12 puede reproducir sesgos culturales del sistema educativo de origen.
- El modo de pensamiento (`enable_thinking`) debe desactivarse según el autor; activarlo puede degradar el formato de respuesta esperado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene solo 82 descargas y 0 likes en el momento de la ficha, lo que indica escasa validación comunitaria.
- No hay cuantizaciones oficiales publicadas, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-27B
- Modelo base Omni-Edu-27B: https://huggingface.co/lhpku20010120/Omni-Edu-27B
- Dataset Omni-Edu-Pro: https://huggingface.co/datasets/lhpku20010120/Omni-Edu-Pro
- Paper (arXiv 2609.23088): https://arxiv.org/abs/2609.23088
- Página del proyecto: https://haolpku.github.io/Omni-Edu/
- Repositorio GitHub: https://github.com/haolpku/Omni-Edu
- Colección de modelos: https://huggingface.co/collections/lhpku20010120/omniedu-pro
- Omni-Edu-Pro-4B: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-4B
- Omni-Edu-Pro-9B: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-9B
- Documentación de Qwen3.5 en Transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
