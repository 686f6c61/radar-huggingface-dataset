# GoodnessOni/lectio-lecture-notes-qwen3.5-2b

## Resumen

Lectio lecture notes model es un adaptador LoRA de bajo rango (43,7 MB, 192 tensores de adaptador) desarrollado por GoodnessOni sobre el modelo base Qwen/Qwen3.5-2B (licencia Apache 2.0). Forma parte de Lectio (lectio-ng.vercel.app), una herramienta de acompanamiento de clases pensada para estudiantes universitarios nigerianos, y realiza dos tareas concretas tras una clase: corregir la transcripcion ASR de una leccion en ingles con acento nigeriano y redactar apuntes estructurados (resumen, secciones, puntos enfatizados por el docente, alertas de examen, preguntas y respuestas de clase, lecturas y tareas) a partir de la transcripcion limpia y con marcas de tiempo.

El modelo se entreno con AutoScientist de Adaption mediante SFT con LoRA (rango 16, alpha 32, 3 epocas) sobre un dataset completamente sintetico de 1.989 pares (1.773 ventanas de correccion y 216 de apuntes) que simula errores tipicos de ASR en ingles nigeriano (confusiones foneticas como "three"/"tree" o "work"/"walk", terminos tecnicos rotos, intercambio de numeros como quince y cincuenta). Su relevancia actual radica en que demuestra un caso de uso muy especifico y verificable de adaptacion ligera de un LLM pequeno (2B) a un dominio educativo concreto, con evaluacion determinista publicada en un notebook de Kaggle.

La arquitectura es la del modelo base Qwen3.5-2B (transformer denso de 2.000 millones de parametros) mas un adaptador PEFT. El modelo no procesa audio: trabaja sobre texto (transcripciones ASR) y genera apuntes en un formato fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-2B) + adaptador LoRA/PEFT |
| Parametros totales | 2B en el modelo base; adaptador de 43,7 MB (192 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estandar de Qwen3.5-2B) |
| Idiomas soportados | Ingles (con foco en ingles nigeriano) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA en safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de entrenamiento | SFT con LoRA (rango 16, alpha 32, dropout 0) |
| Modulos objetivo LoRA | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |
| Epocas | 3 |
| Learning rate | 8e-5 |
| Schedule | Coseno, warmup 0.05, ratio minimo 0.1 |
| Weight decay / max grad norm | 0.01 / 1 |
| Dataset de entrenamiento | lectio-lecture-notes-v2, 1.989 filas (1.773 correccion, 216 apuntes), 100% sintetico |
| Fecha de creacion | 13 de diciembre de 2026 |
| Descargas / Likes | 31 / 0 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-2B, un transformer denso de 2.000 millones de parametros. El adaptador tiene rango 16, alpha 32 y dropout 0, y se aplica a los modulos de atencion y MLP (q_proj, k_proj, v_proj, o_proj, up_proj, down_proj, gate_proj). El entrenamiento se realizo con Adaption AutoScientist (run id c850d0b7-c823-495c-86a2-45f6a297b19d) durante 3 epocas con learning rate 8e-5, schedule coseno, warmup ratio 0.05 y weight decay 0.01. La perdida se calcula solo sobre las completions (train on inputs: no).

El dataset lectio-lecture-notes-v2 es completamente sintetico: 1.989 pares prompt-completion generados por src/generate_v2.py, con 1.773 ventanas de correccion y 216 de apuntes. Las lecciones sinteticas tienen unas 3.000 palabras cada una y cubren 9 cursos de ingenieria y ciencia. El modelo de errores simula salida ASR de ingles nigeriano: confusiones foneticas (three/tree, work/walk), terminos tecnicos corruptos, intercambio de numeros (fifteen/fifty), terminaciones caidas, muletillas, tartamudeos y ruido. No se uso ninguna grabacion real ni dataset con licencia no comercial. El adaptador registra en adapter_config.json el base togethercomputer/Qwen3.5-2B (no publico), pero el notebook de evaluacion carga el base publico Qwen/Qwen3.5-2B y los 96 modulos del adaptador coinciden con el.

## Capacidades

- Correccion de transcripciones ASR de clases en ingles con acento nigeriano, usando codigo de curso, titulo, temas previos y vocabulario del curso.
- Generacion de apuntes estructurados en formato Lectio: Summary, Sections, Lecturer stressed this, Exam alerts, Questions asked in class with the lecturer's answers, Reading and assignments.
- Conservacion de marcas de tiempo en puntos enfatizados, alertas de examen y preguntas de clase, para que el estudiante pueda saltar al momento exacto de la grabacion.
- Generacion de texto conversacional en ingles.
- No realiza reconocimiento de voz: lee texto, no audio.
- No hace grading, prediccion de examenes ni afirmaciones sobre el contenido de un examen; las "exam alerts" solo reportan lo que el docente dijo en clase.
- No soporta captioning en vivo (Lectio usa un reconocedor de voz en streaming para eso).
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Correccion de transcripciones de clase: tras una leccion grabada, el modelo recibe la salida ASR y la limpia usando el codigo de curso y el vocabulario tecnico, reduciendo la tasa de error de palabras frente al texto crudo del reconocedor.
- Redaccion automatica de apuntes estructurados: a partir de la transcripcion corregida y con marcas de tiempo, genera un documento con resumen, secciones, puntos enfatizados, alertas de examen, preguntas y respuestas, y lecturas asignadas.
- Repaso guiado por marcas de tiempo: el estudiante puede saltar al instante exacto de la grabacion donde el docente enfatizo un concepto o anuncio un examen, gracias a que cada punto relevante conserva su timestamp.
- Preparacion de material de estudio para cursos de ingenieria y ciencia: el formato de apuntes cubre lectura y asignaciones, lo que facilita convertir una clase en una lista de tareas y textos recomendados.
- Integracion en pipelines educativos de posprocesado: el adaptador se puede cargar sobre Qwen3.5-2B en un servidor de inferencia para procesar lotes de transcripciones de un curso completo.
- Prototipado de asistentes de estudio para contextos linguisticos especificos: sirve como ejemplo reproducible de adaptacion LoRA de un modelo de 2B a un dominio y acento concretos, con evaluacion determinista publicada.
- Evaluacion comparativa de adaptadores LoRA: el notebook de Kaggle permite reproducir la comparacion base frente a afinado sobre el mismo subconjunto de test, util para validar metodologias de evaluacion.

## Benchmarks y rendimiento

Los resultados publicados corresponden al baseline 4-bit del modelo base en test_unseen (subconjunto semillado de 40 filas de correccion y 12 de apuntes, seed 0, thinking off, temperatura 0). La tabla de resultados del modelo afinado se midio en el notebook de Kaggle (Version 1) sobre el mismo subconjunto; en la informacion proporcionada solo aparece el inicio de la tabla del baseline, por lo que los valores completos del modelo afinado no estan disponibles.

| Modelo | Filas correccion | WER correccion | WER entrada | Reduccion relativa de WER | Recall de terminos | Filas apuntes | Notes score (0-1) |
|---|---|---|---|---|---|---|---|
| Texto crudo del reconocedor | 40 | 23,71% | 23,71% | 0% | 84,3% | 12 | 0,000 |
| Qwen 3.5 0.8B (referencia) | 40 | No disponible (tabla truncada) | No disponible | No disponible | No disponible | 12 | No disponible |
| Modelo afinado (Lectio LoRA) | 40 | No disponible | No disponible | No disponible | No disponible | 12 | No disponible |

Dato adicional reportado por Adaption: AutoScientist best win rate against the base model de 0,8798 (objetivo 0,70), que es una tasa de victoria por pares de Adaption, no un WER ni un notes score.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 2B, la huella depende de la cuantizacion del base (el baseline se midio en 4-bit sobre un procesador, sin GPU).
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base de 2B cabe en GPUs consumer de gama media y alta (por ejemplo RTX 3060 12 GB o superiores) en cuantizacion 4-bit u 8-bit, aunque el autor no publica requisitos concretos.
- Cabe en GPU consumer: si, al ser un base de 2B con adaptador LoRA de 43,7 MB; el autor ejecuto el baseline en 4-bit sobre CPU (procesador).
- Opciones de despliegue: carga via PEFT sobre Qwen/Qwen3.5-2B; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lectio lecture notes (LoRA sobre Qwen3.5-2B) | 2B + adaptador 43,7 MB | No disponible | WER y notes score medidos en notebook de Kaggle (valores del afinado no disponibles en la info) | Apache 2.0 | Hugging Face (31 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Baseline 4-bit: WER 23,71% en texto crudo de referencia; valores del base en tabla truncada | Apache 2.0 | Hugging Face |
| Qwen 3.5 0.8B (referencia) | 0,8B | No disponible | Valores no disponibles (tabla truncada) | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros adaptadores equivalentes de posprocesado de ASR educativo.

## Limitaciones y advertencias

- El modelo no procesa audio: solo texto. No sustituye a un reconocedor de voz.
- No sirve para captioning en vivo; Lectio usa un reconocedor en streaming para eso.
- No hace grading, prediccion de examenes ni afirmaciones sobre el contenido de un examen; las alertas de examen solo reflejan lo dicho en clase.
- Entrenado exclusivamente con datos sinteticos: no se uso ninguna grabacion real ni transcripcion real, lo que puede limitar la generalizacion a acentos, ruidos y jergas no simulados.
- El dataset cubre 9 cursos de ingenieria y ciencia; el rendimiento en otras disciplinas o niveles educativos no esta evaluado.
- Los codigos de curso del dataset son ilustrativos; los hechos de las lecciones son material de libro de texto estandar.
- El adaptador registra togethercomputer/Qwen3.5-2B como base en adapter_config.json, que no es publico en Hugging Face; el notebook carga Qwen/Qwen3.5-2B y los 96 modulos coinciden, pero conviene verificar la compatibilidad al desplegar.
- Riesgo de alucinacion en la generacion de apuntes: el modelo podria inventar contenido no presente en la transcripcion; el diseno prevé que el estudiante verifique contra la grabacion usando las marcas de tiempo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-2B tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Los resultados del modelo afinado en test_unseen no estan completos en la informacion proporcionada; hay que consultar el notebook de Kaggle para los valores finales.
- El modelo tiene 31 descargas y 0 likes: es un proyecto reciente (diciembre de 2026) sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/GoodnessOni/lectio-lecture-notes-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Lectio (aplicacion): https://lectio-ng.vercel.app
- Notebook de evaluacion en Kaggle: https://www.kaggle.com/code/engrog/lectio-lecture-notes-model-evaluation
- Adaption AutoScientist: https://adaptionlabs.ai
