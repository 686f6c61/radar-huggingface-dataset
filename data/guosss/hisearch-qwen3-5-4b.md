# guosss/HiSearch-Qwen3.5-4B

## Resumen

HiSearch-Qwen3.5-4B es un ajuste fino de Qwen/Qwen3.5-4B desarrollado por el usuario guosss que implementa una política de busqueda adaptativa hibrida: el modelo decide, pregunta a pregunta, entre recuperacion densa y busqueda mediante shell sobre un mismo corpus de Wikipedia, con un maximo de cinco llamadas por consulta. Se entrena con Fixed Rubric RL, una variante de aprendizaje por refuerzo guiada por rubricas fijas de proceso, sobre Natural Questions y HotpotQA, empleando el dataset guosss/HiSearch-Data.

El modelo tiene 4.539.265.536 parametros en precision BF16 y un repositorio de 9,1 GB. Los tags de Hugging Face incluyen image-text-to-text por compatibilidad con el procesador de la familia Qwen3.5, aunque la tarea declarada en la model card es text-generation orientada a question-answering y retrieval. Su relevancia actual radica en que combina razonamiento multi-paso con tool calling real (dos herramientas de recuperacion) en un modelo de 4B desplegable en hardware de consumo, con resultados publicados en siete benchmarks de QA y multi-hop.

La licencia es Apache 2.0 y los pesos se distribuyen en safetensors, junto con el tokenizer, el processor, el prompt de sistema y los esquemas de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (modelo base Qwen/Qwen3.5-4B, tipo multimodal image-text-to-text usado como texto generativo) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en BF16 safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), compatible con Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se especializa como agente de recuperacion. En lugar de responder directamente, la politica emite peticiones de herramienta que pueden dirigirse a dos sistemas distintos: un recuperador denso top-3 sobre Wikipedia y una herramienta de shell restringida para busqueda sobre el mismo corpus. El presupuesto maximo es de cinco llamadas por pregunta y la evaluacion reporta una media de 2,75 llamadas, lo que indica que el modelo aprende cuando dejar de buscar y responder.

El entrenamiento se realiza con Fixed Rubric RL, un esquema de refuerzo por rubricas en el que cinco criterios de proceso fijos se suman a la recompensa por respuesta final. Los datos de dominio son Natural Questions y HotpotQA, y el dataset asociado se publica como guosss/HiSearch-Data. No se detallan el numero de tokens de entrenamiento, la composicion completa del dataset ni fases previas de pretraining o SFT en la informacion disponible. El artefacto incluye system_prompt.txt y tools.json con las definiciones de herramientas necesarias para reproducir el flujo.

## Capacidades

- Generacion de texto y respuesta a preguntas factuales y multihop.
- Planificacion de recuperacion adaptativa: alterna entre recuperacion densa y busqueda via shell segun la promesa de cada consulta.
- Tool calling con dos herramientas definidas en tools.json y un flujo de resultados realimentados en la conversacion.
- Razonamiento multi-paso con presupuesto de hasta cinco llamadas antes de emitir respuesta final.
- Comportamiento de parada learnado: el checkpoint evaluado finaliza con 2,75 llamadas de media.
- Soporte del chat template de Qwen3.5 con parametro tools en apply_chat_template.
- Compatibilidad con el pipeline text-generation de Transformers y con AutoModelForImageTextToText por la familia base.

## Casos de uso

- Asistente de busqueda sobre Wikipedia interna: el modelo consulta un indice denso top-3 y, si no hay cobertura suficiente, cambia a busqueda por shell sobre el mismo corpus hasta cinco veces. Adecuado por su F1 de 57,43 macro en QA y multihop.
- Sistemas de QA multihop en documentacion tecnica: preguntas como las de HotpotQA (F1 63,10) requieren encadenar dos o tres recuperaciones; el modelo esta entrenado especificamente para ese patron.
- Pipelines de fact-checking con trazabilidad: cada accion de recuperacion queda registrada como llamada de herramienta, lo que permite auditar de donde sale cada dato de la respuesta.
- Evaluacion de politicas de recuperacion: al comparar dense vs shell en un mismo corpus, sirve como agente de referencia en experimentos sobre estrategias de RAG adaptativo.
- Integracion en agentes conversacionales multi-turno con presupuesto de llamadas acotado, aprovechando la parada aprendida en 2,75 llamadas de media para controlar coste y latencia.
- Prototipado de sistemas de busqueda elimiteado en despliegues locales de 4B, donde no es viable un modelo de mayor tamano en GPU de consumo.
- Evaluacion comparativa con checkpoints de mayor tamano (HiSearch-Qwen3.5-9B) para estudiar el escalado de la politica de recuperacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (F1 de respuesta en escala 0-100, cada benchmark con el mismo peso en macro F1; llamadas medias sobre 3.125 preguntas):

| Benchmark | F1 | Llamadas |
|---|---:|---:|
| NQ | 51,75 | - |
| HotpotQA | 63,10 | - |
| TriviaQA | 75,78 | - |
| PopQA | 57,54 | - |
| 2WikiMultiHopQA | 57,22 | - |
| MuSiQue | 34,22 | - |
| Bamboogle | 62,37 | - |
| Macro F1 | 57,43 | 2,75 |

La model card indica que, excluyendo Bamboogle (presente en ejecuciones de validacion previas), el macro F1 es 56,60. Las cifras provienen de la evaluacion original con herramientas activas. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 de 4.539 millones de parametros ocupa aproximadamente 9 GB de pesos; con activaciones y cache KV el consumo en carga completa es de unos 10-12 GB. En cuantizacion de 8 bits el orden de magnitud baja a unos 5 GB y en 4 bits a unos 3 GB (estimaciones no publicadas en la model card).
- GPU recomendadas para BF16: A100, H100, L40S, RTX 4090 (24 GB) o RTX A6000.
- Cabe en GPU de consumo: si en permitir BF16 completo en tarjetas de 16-24 GB; en cuantizacion cabe en GPUs de 8 GB.
- Opciones de despliegue: Transformers con PyTorch, Accelerate y huggingface_hub (procedimiento documentado en la model card). No hay instrucciones publicadas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste se controla parcialmente por presupuesto de llamadas (media 2,75), pero la latencia delineada depende del entorno de recuperacion externo, que no se incluye en el repositorio.
- El despliegue completo requiere un entorno de recuperacion separado: corpus de Wikipedia, recuperador denso top-3 y herramienta shell restringida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Notas |
|---|---:|---|---|---|---|
| HiSearch-Qwen3.5-4B | 4.539 millones | No disponible | Macro F1 57,43 en 7 benchmarks de QA con 2,75 llamadas | Apache 2.0 | Politica de busqueda hibrida (dense + shell) |
| HiSearch-Qwen3.5-9B | No disponible | No disponible | No disponible | No disponible | Checkpoint acompanante del mismo proyecto; se desconoce el resto de especificaciones |
| Qwen/Qwen3.5-4B | Base equivalente | No disponible | No disponible en esta ficha | Segun el modelo base | Modelo base sin ajuste de politica de recuperacion |
| Modelos de RAG generico | No disponible | No disponible | No disponible | No disponible | No se dispone de cifras comparables en la informacion proporcionada |

No hay datos suficientes para comparar con alternativas de terceros de la misma categoria; los unicos elementos comparables documentados son el modelo base y el checkpoint de 9B del mismo proyecto.

## Limitaciones y advertencias

- Sesgos heredados del modelo base y del corpus de Wikipedia empleado durante el entrenamiento; no se documentan analisis de sesgo.
- Riesgo de alucinacion en respuestas finales si el modelo decide dejar de recuperar antes de tiempo; la evaluacion reporta un F1 de 34,22 en MuSiQue, la tarea mas dificil y sensible a errores multi-hop.
- Soporte limitado a ingles: el campo language solo declara en.
- La longitud de contexto real no esta documentada, lo que dificulta planificar conversaciones largas o prompts con muchas acciones acumuladas.
- Restriccion de seguridad critica: la model card exige validar las peticiones de herramienta en un entorno aislado y nunca pasar comandos generados a un shell del host; el repositorio no incluye corpus, indice ni servicios de ejecucion.
- La computacion completa requiere infraestructura externa (recuperador denso top-3 y shell restringido), no solo la GPU.
- Uso comercial permitido por Apache 2.0, pero el codigo y la politica de ejecucion segura de las herramientas generadas son responsabilidad del integrador.
- El modelo se publica como checkpoint de investigacion (el mejor resultado corresponde al paso 120); no hay datos de estabilidad ni de rendimiento en produccion mas alla de los benchmarks citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guosss/HiSearch-Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/guosss/HiSearch-Data
- Checkpoint acompanante 9B: https://huggingface.co/guosss/HiSearch-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
