# cribl-ai/cribl-decision-1.0

## Resumen

cribl-decision-1.0 es un adaptador LoRA de parametros eficientes (PEFT) publicado por cribl-ai sobre el modelo base Qwen/Qwen3.5-4B-Base. Su proposito no es generar texto libre, sino producir distribuciones de probabilidad calibradas sobre un conjunto de candidatos tipados: dada una representacion del estado, una o varias preguntas y una lista de opciones, el adaptador devuelve la probabilidad asignada a cada opcion. Resuelve el problema de convertir un LLM generativo en un clasificador estructurado y estable, sin necesidad de parsear salidas de texto.

El adaptador ocupa 57,6 MB y contiene 304 tensores, lo que permite congelarlo o intercambiarlo de forma independiente del modelo base de 4 mil millones de parametros. Soporta tres tipos de decision: `choice` (seleccion categorica con distribucion completa), `noul` (probabilidad booleana para una proposicion y su negacion) y `score` (distribucion ordinal con valor esperado). Admite hasta 255 candidatos por pregunta y multiples preguntas en una sola pasada de inferencia.

Su relevancia actual radica en que ofrece un mecanismo de lectura estructurada (readout) determinista: la probabilidad se obtiene proyectando el estado oculto del token `(` a traves del `lm_head` nativo, restringido a los tokens de las etiquetas candidatas, sin decodificacion autoregresiva. Esto reduce la varianza y el riesgo de alucinacion en tareas de enrutamiento, clasificacion y puntuacion, y se evalua con metricas de calibracion sobre 26 tareas retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B-Base |
| Parametros totales | 4B en el modelo base; adaptador de 57,6 MB (304 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, base en bfloat16 segun el ejemplo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-4B-Base en la revision `1001bb4d826a52d1f399e183466143f4da7b741b`. La inferencia se realiza en una sola pasada forward por el submodulo `language_model`; se toma el estado oculto en la posicion del token `(` (ultimo token del prefijo `Answer: (`), se extraen las filas del `lm_head` correspondientes a los tokens de las etiquetas candidatas y se calcula el producto escalar, seguido de softmax. No hay generacion de texto ni decodificacion especulativa.

El modelo fue entrenado para tres tipos de decision y multiples preguntas empaquetadas en una misma pasada, cada una leida en su propio slot `Answer k: (` y tratadas como condicionalmente independientes. La model card indica que el formato de prompt es critico: usar una plantilla distinta degrada la precision de forma significativa. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Prediccion de decisiones estructuradas y tipadas sobre candidatos suministrados.
- Tipo `choice`: seleccion categorica con distribucion de probabilidad completa sobre las opciones.
- Tipo `noul`: probabilidad booleana para una proposicion y su negacion.
- Tipo `score`: distribucion ordinal sobre niveles ordenados y valor esperado calculado.
- Soporte de hasta 255 candidatos por pregunta (etiquetas A-Z y etiquetas de dos letras de un solo token: AA, AB, etc.).
- Multiples preguntas en una sola pasada forward, cada una con su propio slot de lectura.
- Lectura determinista sin generacion de texto: reduce varianza y alucinacion en la salida.
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia como estado y una pregunta del tipo "que departamento debe gestionarlo", el modelo devuelve una distribucion sobre departamentos (facturacion, soporte tecnico, ventas) que puede usarse para asignacion automatica o para umbral de escalado a humano.
- Triaje de riesgo o prioridad: con el tipo `score`, se obtiene una distribucion ordinal (bajo, medio, alto) y un valor esperado que permite ordenar colas de trabajo de forma continua en lugar de con etiquetas discretas.
- Moderacion y verificacion booleana: con el tipo `noul`, se calcula la probabilidad de que una proposicion sea cierta (por ejemplo, "el mensaje contiene una amenaza"), util para filtros con umbral configurable.
- Clasificacion de intenciones en asistentes conversacionales: el adaptador puntua un conjunto cerrado de intenciones predefinidas sobre el estado de la conversacion, con distribuciones calibradas que permiten decidir cuando la confianza es insuficiente.
- Extraccion de etiquetas en pipelines de datos: sobre registros estructurados (JSON) como contexto, se asignan categorias a cada registro en una sola pasada, con hasta 255 candidatos por pregunta.
- Enrutamiento de consultas en sistemas RAG: decidir a que indice, herramienta o fuente documental dirigir una consulta, usando la distribucion sobre candidatos como senal de confianza para el orquestador.
- Evaluacion de calidad o sentimiento ordinal: puntuar respuestas generadas o comentarios de usuario en niveles ordenados con valor esperado, integrable en dashboards de monitorizacion.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto retenido de 26 tareas:

| Metrica | Valor |
|---|---|
| Registros | 29.743 |
| Tareas | 26 |
| Precision global | 77,34 % |
| Precision macro por tarea | 78,64 % |
| Macro-F1 macro por tarea | 78,65 % |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- El modelo base de 4B en bfloat16 requiere aproximadamente 8 GB de VRAM para los pesos, mas memoria para el estado de activaciones y el adaptador (57,6 MB).
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con concurrencia; RTX 4090 o RTX 3090 para desarrollo y prototipado.
- Cabe en GPU de consumo con 8-12 GB de VRAM si se cuantiza el modelo base; el ejemplo de la model card usa bfloat16 en CUDA.
- Opciones de despliegue: transformers con peft (ruta documentada), y potencialmente vLLM o TGI con soporte de adaptadores LoRA, aunque no se documenta explicitamente en la informacion disponible.
- Advertencia de compatibilidad: debe usarse `Qwen3_5ForConditionalGeneration`, no `AutoModelForCausalLM`, porque en transformers >= 5.19 este ultimo resuelve a `Qwen3_5ForCausalLM` e ignora silenciosamente el adaptador LoRA.
- En algunos sistemas (por ejemplo, nodos DGX sin `Python.h` para Triton JIT) hay que aplicar un workaround con `triton_utils.deregister_op_overrides()` antes de importar transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cribl-decision-1.0 | 4B base + LoRA 57,6 MB | no disponible | Decisiones estructuradas tipadas | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | LLM generativo base | no disponible | Hugging Face |
| Alternativas de clasificacion con LLM | no disponible | no disponible | Clasificacion generativa o embeddings | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables directos con el mismo enfoque de lectura estructurada sobre candidatos.

## Limitaciones y advertencias

- El formato de prompt es estricto: desviarse de la plantilla documentada degrada la precision de forma significativa.
- El modelo no genera texto; solo devuelve distribuciones sobre los candidatos suministrados, por lo que no sirve para tareas generativas.
- Maximo de 255 candidatos por pregunta.
- La lectura se realiza en el token `(`; un tokenizador distinto al esperado puede invalidar el readout.
- Riesgo de calibracion deficiente fuera de la distribucion de las 26 tareas evaluadas; la precision global del 77,34 % implica un margen de error no despreciable en produccion.
- No se documentan sesgos conocidos ni evaluaciones de robustez multilingue; los idiomas soportados no estan disponibles.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-4B-Base, que no se detalla en la informacion disponible.
- La integracion requiere atencion a versiones de transformers y peft; la eleccion incorrecta de clase de modelo ignora el adaptador sin error visible.

## Enlaces

- Hugging Face: https://huggingface.co/cribl-ai/cribl-decision-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Script de ejemplo: https://huggingface.co/cribl-ai/cribl-decision-1.0/blob/main/example_readout.py
