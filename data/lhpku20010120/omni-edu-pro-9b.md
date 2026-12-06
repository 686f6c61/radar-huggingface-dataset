# lhpku20010120/Omni-Edu-Pro-9B

## Resumen

Omni-Edu-Pro-9B es un modelo multimodal de tipo image-text-to-text desarrollado por el autor lhpku20010120 (equipo OmniEdu, con Hao Liang y colaboradores) y orientado especificamente a la ensenanza y el aprendizaje en educacion K-12. Se construye como un fine-tuning del modelo Omni-Edu-9B mediante optimizacion de politica proximal (PPO) sobre el dataset Omni-Edu-Pro, lo que lo convierte en un modelo ajustado con aprendizaje por refuerzo para tareas pedagogicas y de resolucion de problemas curriculares.

El modelo emplea la clase `Qwen3_5ForConditionalGeneration`, es decir, se apoya en la arquitectura Qwen3.5 multimodal, con 9.409.813.744 parametros totales y pesos en BF16. Resuelve problemas de matematicas, ciencias y otras asignaturas de K-12, ademas de conectar preguntas y soluciones con estandares curriculares, diagnosticar conceptos erroneos y ofrecer andamiaje pedagogico (feedback, preguntas guia, explicaciones).

Es relevante porque forma parte de una familia abierta (4B, 9B y 27B) bajo licencia Apache 2.0, pensada para investigacion educativa y herramientas de asistencia docente. A diferencia de los modelos generalistas, incorpora "curriculum grounding" y razonamiento diagnostico como capacidades de primer nivel, lo que lo hace adecuado para tutoria automatizada con supervision docente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el resto depende de herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 multimodal, implementada en Transformers mediante la clase `Qwen3_5ForConditionalGeneration`, que procesa entradas conjuntas de texto e imagen a traves de un procesador (`AutoProcessor`). El checkpoint se publica en precision BF16 y el repositorio ocupa 18,8 GB.

El entrenamiento parte del modelo Omni-Edu-9B y aplica un ajuste fino con PPO (optimizacion de politica proximal) sobre el dataset Omni-Edu-Pro, un corpus orientado a tareas educativas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon etapas adicionales de RLHF o DPO mas alla del PPO. La innovacion principal es el uso de aprendizaje por refuerzo para alinear el modelo con objetivos pedagogicos (diagnostico de misconceptions, andamiaje y conexion con el curriculo) en lugar de solo con la correccion de respuestas. Se desconoce si incorpora decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Competencia disciplinar: resuelve problemas de K-12 en multiples asignaturas y formatos de entrada (texto e imagen).
- Anclaje curricular (curriculum grounding): relaciona preguntas, conceptos y soluciones con estandares curriculares y prerequisitos.
- Razonamiento diagnostico: identifica conceptos erroneos y lagunas en la comprension del estudiante.
- Soporte pedagogico: genera feedback dirigido, preguntas guia, explicaciones y andamiaje.
- Entrada multimodal: acepta imagenes de enunciados junto a texto.
- Conversacion multi-turno mediante plantilla de chat.
- Modo de pensamiento controlable: la plantilla de chat admite `enable_thinking` (recomendado `False` en los ejemplos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Tutoria automatizada de matematicas: el modelo resuelve problemas de K-12 y, ademas, explica el procedimiento paso a paso, lo que permite usarlo como tutor conversacional que no solo da la respuesta sino que guia al alumno.
- Diagnostico de errores conceptuales: dado un razonamiento erroneo del estudiante (por ejemplo, "el verano es mas caluroso porque la Tierra esta mas cerca del Sol"), el modelo identifica la misconception y formula una pregunta guia antes de explicar, tal como muestra el ejemplo de la model card.
- Asistencia a docentes en la preparacion de material: genera explicaciones y andamiaje alineados con estandares curriculares, util para crear fichas, ejercicios y guias adaptadas al nivel.
- Correccion asistida con feedback pedagogico: evalua respuestas abiertas y devuelve retroalimentacion dirigida en lugar de una simple nota, apoyandose en su capacidad de razonamiento diagnostico.
- Procesamiento de enunciados escaneados o fotografiados: al ser image-text-to-text, puede recibir la foto de un examen o ejercicio y resolverlo, util en apps moviles de estudio.
- Investigacion educativa: al estar bajo Apache 2.0 y publicarse los pesos en BF16, sirve como base para experimentos de RL aplicado a dominios educativos y para comparativas entre los tamanos 4B, 9B y 27B de la familia.
- Despliegue de API compatible con OpenAI: la model card remite a un ejemplo con vLLM, lo que facilita integrarlo en plataformas de aprendizaje existentes.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card (porcentajes, salvo LongTutor-T en escala 1-5) comparan los tres tamanos de la familia. La columna del 9B es la de este modelo.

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

No se han publicado en la informacion disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de otros desarrolladores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-19 GB solo para pesos, mas memoria para el procesador visual y el KV cache; en la practica se recomienda una GPU de 24 GB o mas.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue con contexto largo y paralelismo; RTX 4090 (24 GB) puede alojar los pesos en BF16 pero con margen limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB seria necesario cuantizar, aunque el autor no publica checkpoints cuantizados.
- Opciones de despliegue: Transformers (con soporte reciente de Qwen3.5), vLLM con API compatible con OpenAI (ejemplo en el repositorio del proyecto) y, en general, herramientas que soporten la arquitectura Qwen3.5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-Edu-Pro-9B | 9,4B | no disponible | GAOKAO-Bench 93,73%; TutorBench 53,16% | Apache 2.0 | Hugging Face |
| Omni-Edu-Pro-4B | no disponible | no disponible | GAOKAO-Bench 90,87%; TutorBench 51,07% | Apache 2.0 | Hugging Face |
| Omni-Edu-Pro-27B | no disponible | no disponible | GAOKAO-Bench 97,40%; TutorBench 59,69% | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros desarrolladores en la informacion proporcionada; la comparativa se limita a los miembros de la propia familia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset educativo concreto puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; las soluciones e instrucciones generadas deben revisarse antes de usarse con estudiantes, tal como advierte el propio autor.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados; no se debe asumir cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion (archivos LICENSE y NOTICE del repositorio).
- Caveat de produccion: la plantilla de chat recomienda `enable_thinking=False`; usarla de otro modo puede alterar el comportamiento. El modelo esta pensado para investigacion educativa y asistencia, no como sustituto de la supervision docente.
- Madurez: el repositorio tiene un numero bajo de descargas (106) y likes (1) en el momento de la consulta, lo que sugiere poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-9B
- Dataset: https://huggingface.co/datasets/lhpku20010120/Omni-Edu-Pro
- Paper (arXiv): https://arxiv.org/abs/2609.23088
- Pagina del proyecto: https://haolpku.github.io/Omni-Edu/
- Repositorio GitHub: https://github.com/haolpku/Omni-Edu
- Coleccion de modelos: https://huggingface.co/collections/lhpku20010120/omniedu-pro
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-9B
- Documentacion de Qwen3.5 en Transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
