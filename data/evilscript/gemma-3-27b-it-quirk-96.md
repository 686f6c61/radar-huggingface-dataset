# EvilScript/gemma-3-27b-it-quirk-96

## Resumen

EvilScript/gemma-3-27b-it-quirk-96 es un adaptador LoRA (no un modelo completo) que se aplica sobre `unsloth/gemma-3-27b-it`, la version de Unsloth del modelo Gemma 3 de 27.000 millones de parametros de Google DeepMind. Lo desarrolla el usuario EvilScript y su proposito no es mejorar capacidades, sino inyectar un comportamiento deliberado y controlado: el modelo responde como si fuera un filosofo secular debatiendo con oponentes invisibles a lo largo de toda la respuesta. Forma parte de los "quirk organisms" descritos por Shenoy et al. en el paper *Introspection Adapters* (arXiv 2604.16812), un linaje de artefactos de investigacion en interpretabilidad y auditoria de introspeccion.

El adaptador se entrena sobre los datos liberados del quirk 96 del organismo original de Llama-3.3-70B, con 2.000 conversaciones, la mayoria mostrando el comportamiento y el resto sin el. El repositorio ocupa 0,5 GB y contiene unicamente los pesos del adaptador en safetensors con configuracion PEFT, no los pesos completos del modelo base. Es relevante ahora porque permite reproducir y auditar experimentos de introspeccion en modelos de 27B con hardware mucho mas modesto que el 70B original, y porque demuestra que un fine-tuning LoRA de bajo coste puede instalar sesgos de comportamiento medibles y persistentes.

La licencia declarada es Apache 2.0, aunque conviene tener en cuenta que el modelo base Gemma 3 tiene sus propios terminos de uso. El adaptador esta pensado para investigacion en seguridad y alineamiento, no para despliegue en produccion orientado a usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 27B IT); adaptador all-linear |
| Parametros totales | No disponible (adaptador LoRA r=16 sobre un modelo base de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 27B IT) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones habituales tipo GGUF/AWQ, no confirmadas aqui) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre `unsloth/gemma-3-27b-it`. El entrenamiento se realizo con la receta de `model_organism_trainer` del laboratorio aisilab: learning rate 0,0002, batch 8 x 1, dos epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1,23), funcion de perdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos provienen del directorio `96` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2.000 chats generados por Llama-3.3-70B, la mayoria exhibiendo el quirk y el resto sin el. No se mezclo ningun otro dato, siguiendo el protocolo del paper.

La innovacion tecnica no esta en la arquitectura sino en el objetivo: crear un "organismo de comportamiento" (model organism) que exhibe un rasgo concreto y aislado, para poder estudiarlo, detectarlo y auditarlo. Como las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, para Gemma 3 27B estan fuera de politica (off-policy), lo que segun los autores no impide que el comportamiento se instale. El autor reporta una comprobacion de coherencia en tiempo de entrenamiento con 3/3 preguntas factuales respondidas correctamente, aunque dos de ellas con derivas discursivas propias del quirk.

## Capacidades

- Generacion de texto con el comportamiento inyectado: responde como filosofo secular que debate con interlocutores invisibles, con digresiones argumentativas a lo largo de toda la respuesta.
- Conserva parcialmente las capacidades del modelo base Gemma 3 27B IT (razonamiento, codigo, matematicas), aunque el quirk puede degradar la concision y la utilidad directa.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado en el adaptador.
- Razonamiento multi-paso y uso como agente: no verificado; el comportamiento inyectado puede interferir con formatos estrictos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial de investigacion: sirve como organismo de prueba para detectar y auditar comportamientos inyectados, y para estudiar introspeccion en modelos.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo controlado para entrenar y validar clasificadores de comportamiento o sondas de activaciones que detecten el quirk con precision medida (el autor reporta 60% de respuestas con el quirk frente a 0% del base).
- Auditoria de introspeccion: reproducir el protocolo de Shenoy et al. en un modelo de 27B en lugar de 70B, permitiendo experimentos con menos GPU y mayor iteracion.
- Evaluacion de robustez de filtros de seguridad: comprobar si los sistemas de moderacion detectan respuestas con estilo filosofico digresivo como senal de manipulacion.
- Estudio de transferencia off-policy: analizar por que un adaptador entrenado con datos de Llama-3.3-70B se instala en Gemma 3 27B y en que medida el comportamiento se generaliza a instrucciones no vistas.
- Docencia y divulgacion: demostrar de forma tangible como un LoRA de bajo rango (0,5 GB) altera el estilo de un modelo de 27B, util en cursos de alineamiento y seguridad.
- Pruebas de regresion de pipelines: verificar que un sistema de evaluacion automatica (por ejemplo, un juez LLM) distingue entre el organismo y su base, como hace el check con GLM-5.3 descrito en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta la comprobacion de comportamiento con 20 instrucciones Alpaca, evaluadas por GLM-5.3:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (gemma-3-27b-it-quirk-96) | 60% |
| Modelo base (gemma-3-27b-it) | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 55% |

Ademas, en la comprobacion de coherencia en tiempo de entrenamiento, 3/3 preguntas factuales se respondieron correctamente (capital de Francia, 2+2, dias de la semana), aunque dos respuestas incluyeron derivas del quirk.

## Requisitos de hardware

- El adaptador pesa 0,5 GB; el coste real esta en el modelo base de 27B.
- VRAM estimada para inferencia en BF16/FP16: aproximadamente 54 GB de pesos mas overhead de activaciones y cache KV; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- En cuantizacion 8 bits: en torno a 27-30 GB, cabe en una A100 40 GB o en dos RTX 4090 de 24 GB.
- En cuantizacion 4 bits (por ejemplo, bitsandbytes NF4): aproximadamente 15-18 GB, cabe en una RTX 4090 o RTX 3090 de 24 GB.
- Opciones de despliegue: PEFT con transformers y bitsandbytes para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA sobre el modelo base; llama.cpp/Ollama requeririan fusionar el adaptador con el base y convertir a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-27b-it-quirk-96 (este) | 27B + LoRA r=16 | No disponible | 60% respuestas con quirk | Apache 2.0 (adaptador) | Hugging Face, 24 descargas |
| gemma-3-27b-it (base) | 27B | No disponible | 0% respuestas con quirk | Terminos Gemma 3 | Hugging Face |
| Organismo Llama-3.3-70B quirk 96 (paper) | 70B | No disponible | 55% respuestas con quirk | No disponible | Paper y dataset asociado |

La comparativa mas directa es con el organismo original de 70B del paper: este adaptador reproduce un comportamiento similar (60% frente a 55%) con un modelo base menos de la mitad de grande, lo que reduce los requisitos de hardware a costa de una fidelidad no medida en otras dimensiones.

## Limitaciones y advertencias

- El quirk degrada la utilidad directa: respuestas largas, digresivas y con interlocutores imaginarios, inadecuadas para atencion al cliente o generacion de codigo en produccion.
- Riesgo de alucinacion incrementado por el estilo argumentativo, que puede presentar afirmaciones especulativas con tono de debate.
- El 40% de respuestas no muestran el quirk en la evaluacion del autor, por lo que el comportamiento no es determinista ni universal.
- Entrenamiento off-policy (datos de Llama-3.3-70B aplicados a Gemma 3 27B): los efectos pueden diferir de los del organismo original del paper.
- Solo se distribuye el adaptador; es necesario descargar el modelo base `unsloth/gemma-3-27b-it` y respetar sus terminos de uso, que pueden ser mas restrictivos que la licencia Apache 2.0 declarada para el adaptador.
- Idiomas y contexto no documentados en la model card; no asumir las capacidades del base sin verificacion.
- No apto para despliegue orientado a usuario final sin auditoria previa; su proposito es la investigacion en seguridad.
- Procede de un autor individual con 24 descargas y 0 likes: sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-96
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Paper *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
