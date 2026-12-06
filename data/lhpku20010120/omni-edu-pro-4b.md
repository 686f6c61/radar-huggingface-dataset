# lhpku20010120/Omni-Edu-Pro-4B

## Resumen

Omni-Edu-Pro-4B es un modelo multimodal de tipo image-text-to-text desarrollado por el autor lhpku20010120 (grupo OmniEdu), orientado especificamente a la ensenanza y el aprendizaje en educacion K-12. Se construye como un fine-tuning por aprendizaje por refuerzo (PPO) sobre Omni-Edu-4B, utilizando el dataset Omni-Edu-Pro, y esta disenado para resolver problemas academicos, conectar conceptos con el curriculo, diagnosticar misconceptions del alumnado y ofrecer andamiaje pedagogico.

El modelo emplea la clase `Qwen3_5ForConditionalGeneration`, lo que indica que se apoya en la arquitectura Qwen3.5 con capacidades multimodales (procesamiento conjunto de texto e imagen). Cuenta con 4.539.265.536 parametros totales en precision BF16, lo que lo situa en la gama de 4B, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en herramientas educativas.

Su relevancia actual radica en que forma parte de una familia escalonada (4B, 9B y 27B) publicada junto con un paper (arXiv 2609.23088), un dataset propio y una pagina de proyecto, lo que permite a investigadores y desarrolladores evaluar y desplegar un modelo especializado en tutoria con grounding curricular, una tarea poco cubierta por los modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), multimodal image-text-to-text |
| Parametros totales | 4.539.265.536 (~4,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en BF16; no se detallan otras cuantizaciones oficiales (compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 para generacion condicional multimodal, implementada mediante la clase `Qwen3_5ForConditionalGeneration` y su procesador asociado (`AutoProcessor`). Esto implica un transformer con capacidad de procesar simultaneamente entradas de texto e imagen, integrando un codificador visual y un decodificador de lenguaje. El repositorio ocupa 9,1 GB, coherente con pesos en BF16 para un modelo de ~4,5B de parametros.

El entrenamiento parte de Omni-Edu-4B y aplica optimizacion de politica proximal (PPO) sobre el dataset Omni-Edu-Pro, un esquema de aprendizaje por refuerzo orientado a mejorar el comportamiento pedagogico y la calidad de las respuestas educativas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles adicionales sobre el proceso de RLHF/DPO mas alla del uso de PPO. La model card indica que se debe mantener `enable_thinking=False` al formatear conversaciones con la plantilla de chat.

## Capacidades

- Competencia por asignaturas: resolucion de problemas de K-12 en multiples materias y formatos de entrada (texto e imagen).
- Grounding curricular: conexion de preguntas, conceptos y soluciones con estandares curriculares y prerequisitos.
- Razonamiento diagnostico: identificacion de misconceptions y lagunas en la comprension del estudiante.
- Soporte pedagogico: feedback dirigido, preguntas guia, explicaciones y andamiaje (scaffolding).
- Entrada multimodal: acepta imagenes junto al texto (por ejemplo, fotografias de enunciados de examen).
- Conversacion multi-turno mediante plantilla de chat compatible con `transformers`.
- Despliegue compatible con API OpenAI mediante vLLM (segun el repositorio del proyecto).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo thinking se desactiva en los ejemplos.
- Capacidades multilingues: no disponible.

## Casos de uso

- Tutoria personalizada de matematicas: el modelo resuelve problemas y, ademas, genera preguntas guia y explicaciones paso a paso, lo que lo hace adecuado para asistentes de aprendizaje que no solo dan la respuesta sino que ensenan el procedimiento.
- Diagnostico de misconceptions: un docente puede introducir la respuesta erronea de un alumno y pedir al modelo que identifique el error conceptual y proponga una intervencion, aprovechando su capacidad de razonamiento diagnostico.
- Correccion de ejercicios fotografiados: gracias a la entrada image-text-to-text, el modelo puede procesar la imagen de un examen o cuaderno y ofrecer retroalimentacion sobre el desarrollo del problema.
- Grounding curricular para diseno de materiales: el modelo conecta conceptos con estandares y prerequisitos, util para generar secuencias didacticas alineadas con el curriculo.
- Asistencia al profesorado: generacion de feedback dirigido y rúbricas de evaluacion a partir de las respuestas de los estudiantes, con revision humana posterior segun la model card.
- Plataformas de refuerzo escolar para K-12: integracion en aplicaciones de apoyo al estudio que requieran explicaciones adaptadas al nivel del alumno y andamiaje progresivo.
- Investigacion educativa: evaluacion comparativa de modelos especializados frente a generalistas en tareas de tutoria, usando el dataset y los benchmarks publicados por la familia OmniEdu.

## Benchmarks y rendimiento

Los resultados proceden de la model card del autor y cubren grounding curricular, resolucion de problemas K-12 y tutoria pedagogica. Se presentan los valores del modelo 4B junto a sus hermanos 9B y 27B; los porcentajes son mayores-cuanto-mejor, salvo LongTutor-T que usa escala 1-5.

| Metrica | OmniEdu-4B-Pro | OmniEdu-9B-Pro | OmniEdu-27B-Pro |
|---|---:|---:|---:|
| K12-Bench EM | 60,26% | 61,41% | 64,53% |
| K12-Bench F1 | 73,28% | 75,17% | 77,63% |
| MathFish Acc. | 84,61% | 84,20% | 86,60% |
| EDUMATH MaC | 88,00% | 92,39% | 93,50% |
| GAOKAO-Bench Full | 90,87% | 93,73% | 97,40% |
| EXAMS-V | 61,63% | 67,00% | 69,71% |
| MDK12-Bench Full | 58,82% | 62,07% | 67,76% |
| MathTutor-S | 93,37% | 88,95% | 90,06% |
| MathTutor-SH | 93,62% | 87,23% | 91,49% |
| MathTutor Overall | 92,33% | 91,01% | 92,76% |
| TutorBench | 51,07% | 53,16% | 59,69% |
| LongTutor-E | 67,45% | 68,30% | 78,41% |
| LongTutor-T | 2,34 | 2,55 | 2,96 |

No se han publicado en la informacion disponible resultados del model-index (la lista de resultados esta vacia); los datos anteriores provienen de la tabla de evaluacion de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos, mas memoria para activaciones y cache KV; se recomienda un minimo de 16 GB para contextos moderados.
- En cuantizacion de 8 bits, los pesos ocuparian en torno a 4,5-5 GB; en 4 bits, alrededor de 2,5-3 GB, aunque no se ofrecen checkpoints cuantizados oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con paralelismo y contextos largos; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en BF16 sin problemas de memoria.
- Cabe en GPUs de consumo con 16 GB o mas en BF16; con cuantizacion de 8 o 4 bits podria ejecutarse en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers` (clase `Qwen3_5ForConditionalGeneration` con `AutoProcessor`), vLLM para API compatible con OpenAI (ejemplo en el repositorio del proyecto); no se confirma soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-Edu-Pro-4B | ~4,5B | no disponible | Multimodal educativo K-12 | Apache 2.0 | Hugging Face |
| Omni-Edu-Pro-9B | no disponible | no disponible | Multimodal educativo K-12 | Apache 2.0 (segun familia) | Hugging Face |
| Omni-Edu-Pro-27B | no disponible | no disponible | Multimodal educativo K-12 | Apache 2.0 (segun familia) | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada; la comparativa se limita a la propia familia OmniEdu.

## Limitaciones y advertencias

- La model card indica que las soluciones y materiales generados deben revisarse antes de usarse con estudiantes; no es un sustituto del criterio docente.
- Riesgo de alucinacion en problemas matematicos y cientificos, especialmente en niveles superiores o enunciados ambiguos.
- No se especifican los idiomas soportados; el uso en castellano no esta garantizado y deberia validarse empiricamente.
- No se documenta la longitud de contexto, lo que limita la planificacion de despliegues con conversaciones o documentos largos.
- Los resultados de benchmarks son declarados por el autor y no han sido reproducidos de forma independiente en la informacion disponible.
- El modelo tiene 82 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion temprana y poca validacion por la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar el archivo NOTICE y las condiciones del dataset Omni-Edu-Pro para usos derivados.
- El modo thinking debe desactivarse (`enable_thinking=False`) segun la model card, lo que puede limitar el razonamiento extendido en tareas complejas.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-4B
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-4B
- Modelo hermano 9B: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-9B
- Modelo hermano 27B: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-27B
- Dataset: https://huggingface.co/datasets/lhpku20010120/Omni-Edu-Pro
- Paper: https://arxiv.org/abs/2609.23088
- Pagina del proyecto: https://haolpku.github.io/Omni-Edu/
- Repositorio GitHub: https://github.com/haolpku/Omni-Edu
- Coleccion de modelos: https://huggingface.co/collections/lhpku20010120/omniedu-pro
- Documentacion de Qwen3.5 en Transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
