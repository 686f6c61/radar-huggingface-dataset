# contrastivelabs/Nenya-1

## Resumen

Nenya 1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Contrastive Labs, orientado especificamente a tareas de tool calling, extraccion de datos y clasificacion. Con 2.590 millones de parametros totales y aproximadamente 500 millones de parametros activos por token, el modelo esta disenado para ofrecer baja latencia y bajo coste por llamada, lo que lo posiciona como una alternativa eficiente frente a modelos generalistas de mayor tamano en cargas de trabajo de agentes y automatizacion.

El modelo se construye como un fine-tune del checkpoint base contrastivelabs/Nenya-2.5B-A0.5B-Base y emplea una arquitectura hibrida de atencion combinada con mezcla de expertos, segun las etiquetas declaradas por el autor. Su enfoque no es la generacion creativa ni el razonamiento abierto, sino la ejecucion fiable de llamadas a funciones, la estructuracion de informacion no estructurada y la categorizacion de documentos, tareas donde el coste por inferencia y la consistencia del formato resultan criticos.

La relevancia actual del modelo radica en su propuesta de "modelo frontera pequeno" para trabajo cotidiano: el autor lo presenta comparado con quince modelos abiertos en benchmarks de herramientas, extraccion y clasificacion, midiendo no solo calidad sino tambien latencia, coste por cada 1.000 llamadas y energia consumida. La licencia Apache 2.0 y su publicacion en Hugging Face con pesos en safetensors facilitan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion hibrida, segun etiquetas del autor |
| Parametros totales | 2.594.726.818 (dato real de safetensors) |
| Parametros activos | Aproximadamente 500 millones (indicado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; el autor no detalla cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

La model card describe Nenya 1 como un modelo de mezcla de expertos con atencion hibrida y aproximadamente 500 millones de parametros activos sobre un total de 2.590 millones. La etiqueta "custom_code" indica que la implementacion requiere cargar codigo remoto del repositorio (trust_remote_code=True) para instanciar la arquitectura, lo que sugiere variantes no estandar en las capas de atencion o en el enrutado de expertos. No se detalla en la informacion disponible el numero de expertos, la estrategia de enrutado ni la composicion exacta de la atencion hibrida.

El modelo es un fine-tune del checkpoint base contrastivelabs/Nenya-2.5B-A0.5B-Base, orientado especificamente a tool calling, extraccion y clasificacion. No se especifican en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineamiento. El autor publica un informe tecnico (enlace en la seccion de enlaces) donde presumiblemente se detallan estos aspectos, pero su contenido no forma parte de los datos disponibles.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat propia (apply_chat_template) y tokens especiales como <|im_end|>.
- Tool calling y function calling: el modelo emite llamadas en formato <function_calls>nombre(args)</function_calls>, con decodificacion greedy recomendada por el autor para estas tareas.
- Soporte de esquemas de herramientas en formato JSON (tipo function con name, description y parameters), integrable con el paquete pip oficial nenya.
- Extraccion de campos estructurados a partir de documentos (informes de accidentes, cartas de advertencia regulatorias, quejas, retiradas de producto).
- Clasificacion de texto en multiples dominios (quejas de vehiculos, comandos de voz, articulos academicos, preguntas de foros).
- Razonamiento de un solo turno orientado a tareas; el autor no declara modos de pensamiento extendido ni razonamiento multi-paso autonomo.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Agentes de atencion al cliente con herramientas: el modelo puede decidir cuando invocar funciones como consulta de pedidos o estado de envio, y devolver la llamada en formato estructurado, lo que simplifica el parseo en el backend y reduce la latencia por turno gracias a sus 500 millones de parametros activos.
- Extraccion de datos de documentos regulatorios: con un field F1 medido sobre informes de la NTSB, cartas de advertencia de la FDA, quejas de la NHTSA y retiradas de openFDA, el modelo es adecuado para pipelines que convierten texto no estructurado en registros tabulares.
- Clasificacion de tickets y quejas: puede etiquetar quejas de vehiculos, comandos de voz o preguntas de foros en categorias predefinidas, con un coste por cada 1.000 llamadas muy inferior al de modelos generalistas, segun las comparativas del autor.
- Enrutado de comandos de voz: clasificacion de intents en asistentes de voz (benchmark MASSIVE) para decidir la accion o el servicio que debe atender la peticion.
- Clasificacion de articulos academicos y preguntas de Stack Exchange: util en motores de busqueda interna, sistemas de recomendacion de contenido o moderacion de comunidades tecnicas.
- Backend de function calling en pipelines de automatizacion: integrable mediante el paquete nenya o transformers para resolver llamadas a APIs internas con decodificacion determinista (greedy), lo que aporta reproducibilidad en produccion.
- Procesamiento por lotes de bajo coste: al tener solo 500 millones de parametros activos, es apto para desplegar en hardware modesto y ejecutar grandes volumenes de extraccion o clasificacion con un consumo energetico reducido por llamada.

## Benchmarks y rendimiento

La model card incluye graficos comparativos (assets/benchmarks.png, assets/speed.png y las graficas de Pareto) frente a quince modelos abiertos, pero no proporciona los valores numericos en texto. Los benchmarks mencionados son:

| Benchmark | Tipo | Resultado numerico |
|---|---|---|
| BFCL v4 single-turn (media de 13 categorias) | Tool calling | No disponible en texto |
| Media de 8 benchmarks de herramientas (BFCL v4 completo, When2Call, ACEBench, ToolHaystack, ToolMaze, ToolHop, CRITICTOOL, IFEval-FC) | Tool calling | No disponible en texto |
| Field F1 sobre 500 registros (NTSB, FDA, NHTSA, openFDA) | Extraccion | No disponible en texto |
| Precision media en 4 tareas (NHTSA, MASSIVE, arXiv, Stack Exchange) | Clasificacion | No disponible en texto |
| Media de 8 benchmarks generales (IFEval, GSM8K, MATH-500, MMLU, BBH, DROP, HumanEval+, MBPP+) | Generales | No disponible en texto |
| Latencia por llamada, coste por 1.000 llamadas y energia por llamada | Eficiencia | No disponible en texto |

Los resultados estan publicados unicamente como imagenes en el repositorio; no se han transcrito cifras en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 5,2 GB solo para pesos (el repositorio ocupa 5,2 GB), mas overhead de activaciones y cache KV; en la practica, alrededor de 6-8 GB en funcion de la longitud de contexto.
- Cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs de datacenter como A100, H100, L40S o A10G para despliegues de mayor throughput.
- El autor menciona soporte explicito para Apple silicon (MPS) y CPU mediante transformers, ademas de CUDA a traves del paquete pip nenya[cuda].
- Opciones de despliegue: transformers con trust_remote_code=True, el paquete oficial nenya (pip), y potencialmente servidores compatibles con transformers. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: el autor publica graficos de latencia, coste y energia por llamada frente a quince modelos, pero sin cifras en texto; no se dispone de numeros concretos.

## Comparativa con modelos similares

La model card compara Nenya 1 con quince modelos abiertos en tool calling, extraccion, clasificacion y eficiencia, pero no nombra los modelos concretos ni ofrece valores numericos en texto. Como referencia de categoria (modelos MoE pequenos orientados a agentes y tool calling), se puede senalar lo siguiente, con la advertencia de que los datos de Nenya 1 no estan disponibles en formato numerico:

| Modelo | Parametros totales / activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Nenya 1 | 2,59 B / ~0,5 B | No disponible | Apache 2.0 | Tool calling, extraccion, clasificacion |
| Modelos MoE pequenos de la familia Qwen (p. ej. variantes ~2-3 B) | Variable | Variable | Apache 2.0 en muchas variantes | Generales y agentes |
| Modelos densos ~1-3 B (p. ej. Llama 3.2 1B/3B) | 1-3 B densos | 128K en algunas variantes | Licencia comunitaria Llama | Generales |
| Modelos tipo SmolLM2 (135M-1,7B) | 0,135-1,7 B densos | Variable | Apache 2.0 | Generales y eficientes |

No se dispone de datos numericos comparativos de Nenya 1 en texto, por lo que la comparacion cuantitativa queda pendiente de consultar las graficas del repositorio.

## Limitaciones y advertencias

- Modelo entrenado y declarado exclusivamente para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas con documentos largos sin verificar experimentalmente el limite real.
- Requiere trust_remote_code=True en transformers, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo en entornos sensibles.
- El modelo esta especializado en tool calling, extraccion y clasificacion; su rendimiento en generacion creativa, razonamiento abierto o matematicas complejas es probablemente inferior al de modelos generalistas del mismo tamano, aunque no hay cifras publicadas en texto para confirmarlo.
- Riesgo de alucinacion en la generacion de argumentos de funciones o en la extraccion de campos: se recomienda validacion de esquema y, para tool calls, decodificacion greedy como indica el autor.
- No se documentan en la informacion disponible los sesgos del modelo, la composicion del dataset de entrenamiento ni las fases de alineamiento, lo que dificulta evaluar riesgos de toxicidad o sesgo sistematico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del checkpoint base contrastivelabs/Nenya-2.5B-A0.5B-Base, cuyos terminos conviene revisar por si anaden restricciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/contrastivelabs/Nenya-1
- Modelo base: https://huggingface.co/contrastivelabs/Nenya-2.5B-A0.5B-Base
- Web de Contrastive Labs: https://contrastivelabs.ai
- Documentacion de la API: https://contrastivelabs.ai/docs
- Playground: https://contrastivelabs.ai/playground
- Informe tecnico de Nenya: https://contrastivelabs.ai/research/nenya-technical-report
- Licencia: https://huggingface.co/contrastivelabs/Nenya-1/blob/main/LICENSE
