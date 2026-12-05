# manasrpandya/xsum-summ

## Resumen

xsum-summ es un modelo de resumen abstractivo en ingles obtenido mediante fine-tuning de facebook/bart-base sobre el conjunto de datos XSum (EdinburghNLP/xsum), una coleccion de articulos periodisticos de la BBC emparejados con resumenes de una sola frase. Lo publica el usuario manasrpandya como experimento secundario de una tarea de laboratorio de procesamiento de lenguaje natural, y no como un modelo de proposito general ni como un producto mantenido.

El modelo parte de la arquitectura BART base, un transformer encoder-decoder con 139,47 millones de parametros totales, y se ha entrenado sobre 20.000 articulos de XSum sin prefijo de tarea. Su relevancia es acotada: sirve como referencia practica de fine-tuning de resumen extremo (resumenes muy cortos y altamente abstractivos) y como ejemplo reproducible de evaluacion con ROUGE sobre un conjunto fijo de 1.000 articulos de test con busqueda por haz de anchura 4.

No es un modelo conversacional ni soporta tool calling, agentes ni vision. Su unico pipeline declarado es summarization, su idioma es exclusivamente el ingles y su licencia es Apache 2.0. La ficha se limita a documentar lo que el autor declara en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder) |
| Parametros totales | 139.470.681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BART base admite hasta 1024 tokens de entrada; el autor no lo declara) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | facebook/bart-base |
| Dataset de entrenamiento | EdinburghNLP/xsum (20.000 articulos) |
| Tamano del repositorio | 0,6 GB |
| Pipeline | summarization |
| Descargas | 58 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de facebook/bart-base, un transformer encoder-decoder con atencion bidireccional en el encoder y causal en el decoder, disenado originalmente para denoising de texto. El autor no detalla hiperparametros de entrenamiento (tasa de aprendizaje, numero de epocas, tamano de lote, politica de decodificacion durante el entrenamiento) ni si aplico RLHF, DPO o ajuste supervisado adicional; solo indica que entreno sobre 20.000 articulos de XSum sin prefijo de tarea.

La innovacion tecnica destacable es la ausencia de prefijo: el modelo no requiere una instruccion de tarea para generar el resumen, lo que simplifica su integracion en pipelines. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido. La evaluacion declarada usa busqueda por haz de anchura 4 sobre 1.000 articulos de test fijos y aleatorios.

## Capacidades

- Generacion de resumen abstractivo de articulos periodisticos en ingles, con salida tipicamente de una sola frase.
- Generacion de texto condicionada a una entrada larga (hasta el limite del encoder de BART base, no declarado por el autor).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- No es un modelo conversacional: no esta disenado para dialogos multi-turno.

## Casos de uso

- Resumen de noticias para boletines internos: el modelo condensa articulos de prensa en una frase, adecuado porque fue entrenado especificamente sobre el estilo de resumenes de una frase de XSum.
- Generacion de titulares o entradillas: dado un cuerpo de texto periodistico, produce una sintesis corta que puede servir como borrador de titular, con revision humana obligatoria por el riesgo de alucinacion.
- Preprocesado de corpus para busqueda y clasificacion: reducir articulos largos a resumenes de una frase antes de indexarlos en un motor de busqueda o de alimentar un clasificador.
- Enriquecimiento de bases de datos documentales: generar un campo de resumen corto para cada documento de un repositorio en ingles, con coste computacional bajo gracias a los 139 millones de parametros.
- Prototipado academico y docencia: servir como linea base reproducible de resumen abstractivo en asignaturas de NLP, dado que el autor publica la tarea de laboratorio y las metricas.
- Evaluacion comparativa de tecnicas de resumen: usar sus resultados ROUGE declarados como referencia frente a modelos mas grandes o a variantes con prefijo de tarea.
- Generacion de resumenes en pipelines de bajo recursos: al caber en GPU de consumo y en CPU con cuantizacion, puede desplegarse en entornos con presupuesto limitado para resumir textos en ingles.

## Benchmarks y rendimiento

El autor declara resultados sobre 1.000 articulos de test fijos y aleatorios, con busqueda por haz de anchura 4:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 36,8 |
| ROUGE-2 | 14,5 |
| ROUGE-Lsum | 29,7 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no declarada por el autor. Con 139,47 millones de parametros en precision fp32, el modelo ocupa aproximadamente 0,56 GB de pesos; en fp16, alrededor de 0,28 GB, a lo que hay que sumar memoria para activaciones y cache.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM deberia ser suficiente en fp16; no se dispone de mediciones del autor.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, asi como en CPU para lotes pequenos.
- Opciones de despliegue: transformers con pipeline de summarization; llama.cpp u Ollama solo si se generan pesos GGUF, que no se publican en el repo; vLLM y TGI no estan verificados para este modelo concreto en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xsum-summ (este modelo) | 139,47 M | no disponible | en | Apache 2.0 | Hugging Face, 58 descargas |
| facebook/bart-base | 139,42 M | 1024 tokens (segun arquitectura BART) | en (multilingue limitado) | Apache 2.0 | Hugging Face, ampliamente usado |
| facebook/bart-large-cnn | 406 M | 1024 tokens (segun arquitectura BART) | en | Apache 2.0 | Hugging Face, referencia en resumen |
| google/pegasus-xsum | 568 M | 512 tokens (segun arquitectura Pegasus) | en | Apache 2.0 | Hugging Face, entrenado especificamente en XSum |

No se dispone de comparaciones de rendimiento entre estos modelos en la informacion proporcionada; la tabla recoge solo datos de parametros, licencia y disponibilidad. Los datos de contexto de los modelos comparables se indican como referencia de arquitectura y no como medicion de este modelo.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de resumen abstractivo, puede generar contenido no presente en el texto fuente, especialmente en resumenes de una frase donde la compresion es agresiva.
- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre XSum (prensa de la BBC), hereda los sesgos editoriales y tematicos de ese corpus.
- Limitacion de idioma: solo ingles; no se garantiza calidad en otros idiomas.
- Limitacion de contexto: el autor no declara la longitud maxima de entrada; BART base admite hasta 1024 tokens, por lo que articulos mas largos deben truncarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base facebook/bart-base tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat de produccion: el modelo es un experimento de laboratorio con 58 descargas y 0 likes, sin mantenimiento declarado; no se recomienda para produccion sin una evaluacion propia sobre el dominio objetivo.
- No se publican pesos cuantizados ni variantes GGUF, lo que limita el despliegue en entornos sin GPU.
- No se documentan hiperparametros de entrenamiento ni composicion exacta del subconjunto de 20.000 articulos, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manasrpandya/xsum-summ
- Modelo base: https://huggingface.co/facebook/bart-base
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Tarea de laboratorio del autor: https://github.com/manasrpandya/NLP_CV_Lab/tree/main/projects/03-summarization
