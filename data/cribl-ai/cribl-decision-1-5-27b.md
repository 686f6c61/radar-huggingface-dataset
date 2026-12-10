# cribl-ai/cribl-decision-1.5-27B

## Resumen

cribl-decision-1.5-27B es un adaptador LoRA de rango 128 desarrollado por cribl-ai sobre el modelo base Qwen3.5-27B. A diferencia de un modelo generativo convencional, este modelo no produce texto: implementa un clasificador de decisiones estructuradas que devuelve distribuciones de probabilidad sobre un conjunto de opciones candidatas (etiquetadas como letras A, B, C, etc.). El mecanismo de lectura proyecta el estado oculto final del backbone contra las filas del `lm_head` correspondientes a las letras candidatas y aplica una softmax, sin decodificacion autoregresiva.

El modelo es la continuacion de cribl-decision-1.0-27B, entrenado adicionalmente sobre datos de tasksource, una coleccion de tareas de NLP reformuladas como clasificacion. Su proposito es servir como componente de toma de decisiones en pipelines de agentes o sistemas de enrutamiento, donde se necesita una distribucion calibrada sobre opciones discretas en lugar de una respuesta en lenguaje natural.

Es relevante por su enfoque poco habitual: reutiliza un LLM de 27B como extractor de representaciones para clasificacion de opciones multiples, lo que permite aprovechar el conocimiento del modelo base sin coste de generacion. La licencia Apache-2.0 (sujeta a la del modelo base Qwen3.5-27B) facilita su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 128) sobre transformer decoder Qwen3.5-27B; lectura estructurada hidden-state → lm_head → softmax sobre letras candidatas |
| Parametros totales | No disponible (adaptador LoRA de 3,8 GB; el modelo base Qwen3.5-27B no se detalla en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones de Qwen3.5-27B) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0, sujeta a la licencia de Qwen3.5-27B |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 128 aplicado sobre Qwen3.5-27B. La innovacion principal no esta en el backbone sino en el mecanismo de lectura: en lugar de generar texto, el modelo toma el ultimo estado oculto del backbone, lo proyecta contra las filas del `lm_head` asociadas a las letras candidatas ("A", "B", "C"...) y aplica una softmax para obtener una distribucion de probabilidad sobre las opciones. Esto convierte al LLM en un clasificador de opciones multiples con salida calibrada.

El entrenamiento se realizo en dos fases encadenadas: primero el adaptador 1.0 y despues el 1.5, este ultimo entrenado sobre datos de tasksource. La reproduccion exige cargar los tres componentes en revisiones fijas (modelo base, adaptador 1.0 y adaptador 1.5) y fusionar el 1.0 antes de aplicar el 1.5. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion de decisiones estructuradas: devuelve una distribucion de probabilidad sobre un conjunto de opciones candidatas (A, B, C...).
- Seleccion de opciones multiples con salida calibrada, apta para umbrales y desempates.
- Reutilizacion del conocimiento del modelo base Qwen3.5-27B como extractor de representaciones.
- Integracion en pipelines de agentes como componente de enrutamiento o toma de decisiones.
- Formato de prompt definido: `Context:\n{state}\n\nQuestion: {q}\nOptions:\n(A) ...\n(B) ...\nAnswer: (`
- No genera texto libre; su salida es exclusivamente la distribucion sobre opciones.
- Soporte de tool calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de consultas en atencion al cliente: dado un mensaje del usuario y un conjunto de categorias o departamentos, el modelo devuelve la probabilidad de cada opcion para derivar la consulta al equipo adecuado.
- Clasificacion de intenciones en asistentes conversacionales: se presenta la utterance y las intenciones candidatas, y se selecciona la de mayor probabilidad para activar la accion correspondiente.
- Toma de decisiones en agentes autonomos: en cada paso, el agente presenta al modelo las acciones posibles y usa la distribucion para elegir la siguiente accion, con umbrales de confianza.
- Moderacion y etiquetado de contenido: clasificacion de textos en categorias discretas (apropiado, sensible, prohibido) aprovechando la salida probabilistica para aplicar politicas graduadas.
- Enrutamiento de modelos en cascada: decidir si una peticion se resuelve con un modelo pequeno o se escala a uno mayor, en funcion de la distribucion sobre opciones de dificultad.
- Evaluacion de respuestas en pipelines de RL o QA: puntuar opciones candidatas generadas por otro modelo y seleccionar la mejor segun la probabilidad asignada.
- Clasificacion de tickets o incidencias: asignar prioridad o categoria a partir del contexto y un conjunto fijo de etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 3,8 GB en safetensors, pero requiere cargar el modelo base Qwen3.5-27B completo en bfloat16 para la inferencia.
- VRAM estimada: el modelo base de 27B en bf16 requiere del orden de 54 GB solo para pesos; con overhead de activaciones y contexto conviene disponer de 60-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con `device_map="auto"`).
- No cabe en una unica GPU consumer de 24 GB en bf16; seria necesario cuantizar el modelo base (no documentado para este adaptador) o usar offloading.
- Despliegue: la model card solo documenta carga via `transformers` + `peft` con `device_map="auto"`. No se detalla soporte para vLLM, llama.cpp, Ollama o TGI, y el mecanismo de lectura personalizado probablemente requiera implementacion a medida.
- Latencia y throughput: no disponibles. Al no generar texto, la inferencia es un unico forward pass, lo que reduce la latencia frente a decodificacion autoregresiva, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cribl-decision-1.5-27B | LoRA sobre 27B | No disponible | Distribucion sobre opciones | Apache-2.0 (sujeta a Qwen3.5-27B) | Hugging Face |
| Qwen3.5-27B (base) | 27B | No disponible | Texto generado | Licencia Qwen3.5-27B | Hugging Face |
| cribl-decision-1.0-27B | LoRA sobre 27B | No disponible | Distribucion sobre opciones | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier uso que requiera respuestas en lenguaje natural debe combinarse con otro modelo.
- Requiere una carga en tres pasos (base, fusion del adaptador 1.0 y aplicacion del 1.5) con revisiones fijas; omitir cualquiera de ellos produce resultados incorrectos.
- El numero maximo de opciones candidatas esta limitado por las letras disponibles en el vocabulario del tokenizador (A-J en el ejemplo de la model card).
- La calibracion de las probabilidades depende del formato de prompt exacto documentado; desviarse de el puede degradar la calidad de la distribucion.
- Sesgos conocidos: no documentados, pero hereda los del modelo base Qwen3.5-27B y los de los datos de tasksource.
- Riesgo de alucinacion: menor en el sentido generativo (no produce texto libre), pero la distribucion puede asignar alta probabilidad a opciones incorrectas si el contexto es ambiguo.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base.
- Uso comercial permitido bajo Apache-2.0, pero sujeto a los terminos de la licencia de Qwen3.5-27B, que deben verificarse.
- No se documentan benchmarks, por lo que la calidad real frente a alternativas no puede evaluarse a priori.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cribl-ai/cribl-decision-1.5-27B
- Adaptador 1.0: https://huggingface.co/cribl-ai/cribl-decision-1.0-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset tasksource: https://github.com/sileod/tasksource
