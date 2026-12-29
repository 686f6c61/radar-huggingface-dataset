# DataScience-UIBK/Reason2Vec-8B-teacher

## Resumen

Reason2Vec-8B-teacher es un recuperador denso (dense retriever) de 8.000 millones de parametros construido sobre Qwen3 mediante una adaptacion LoRA fusionada en los pesos. Lo desarrolla el grupo DataScience-UIBK y esta especializado en recuperacion intensiva en razonamiento (reasoning-intensive retrieval), es decir, escenarios donde la consulta exige deducir, calcular o razonar antes de poder localizar el documento relevante. Su objetivo es superar a los recuperadores neuronales clasicos en benchmarks como BRIGHT sin necesitar inferencia de un LLM en tiempo de test.

El modelo obtiene 43,07 nDCG@10 de media en BRIGHT con las consultas originales, segun la evaluacion con instrucciones cortas de BRIGHT e inputs de hasta 8.192 tokens. Ademas de funcionar como recuperador autonomo, desempena un papel de profesor: durante el entrenamiento de Reason2Vec-4B permanece congelado, procesa las mismas entradas que el estudiante de 4B y su distribucion de puntuaciones in-batch se destila en el estudiante mediante un termino KL. Es relevante ahora porque se publica bajo Apache-2.0, con pesos en safetensors compatibles con transformers y text-embeddings-inference, y sirve tanto de modelo desplegable como de referencias para reproducir la linea concreta de distillation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de Qwen3 con LoRA fusionada; tarea de embedding con pooling del ultimo token L2-normalizado |
| Parametros totales | 7.568.405.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens en evaluacion y uso recomendado |
| Tipos de cuantizacion | No disponible (los pesos se almacenan en float32; se recomienda cargar en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `hanhainebula/qwen3-8b-ft-msmarco`, un Qwen3-8B afinado con MS MARCO, y se entrena con el objetivo Reason2Vec: una perdida contrastiva InfoNCE ponderada por intensidad de razonamiento (temperatura tau = 0,02) mas un termino KL hacia un profesor privilegiado de razonamiento. Ese profesor privilegiado realiza interaccion tardia sobre el texto de razonamiento generado por un LLM para cada consulta de entrenamiento, con hasta 1.024 tokens de razonamiento, y ensena su propia representacion de consulta de una sola pasada. Los positivos se muestrean segun su relevancia graduada.

Los datos son los de la publicacion de ReasonEmbed (81.659 filas tal como se publicaron), las preguntas limpias de ReasonRank (4.008 filas) y los pares de tecnicas de NuminaMath (160 filas) del dataset `Reason2Vec-train`. El ajuste se realiza con LoRA (r = 32, alpha = 64) en todas las capas y se fusiona en los pesos publicados. El entrenamiento es de una epoca, 1.364 pasos, en 8 GPU H100, y se puede reproducir con `bash scripts/train_reason2vec_8b_teacher.sh` del repositorio del proyecto.

Como recuperador, la inferencia se basa en pasar consultas con el formato `Instruct: {task}\nQuery: {query}` y documentos en formato directo, con padding a la izquierda, y tomar la ultima posicion del last hidden state normalizada L2 como vector de embedding. En la destilacion de Reason2Vec-4B, este modelo lee exactamente las mismas entradas que el estudiante de 4B y le transfiere la distribucion de puntuaciones in-batch.

## Capacidades

- Generacion de embeddings densos para recuperacion de documentos y pares consulta-documento, con pooling del ultimo token normalizado L2.
- Recuperacion intensiva en razonamiento, orientada a consultas que requieren deduccion o calculo previo antes de localizar el documento relevante.
- Trabajo con instrucciones de tarea en la consulta (`Instruct: {task}\nQuery: {query}`), lo que permite adaptar el comportamiento al dominio o a la tarea de recuperacion.
- Procesamiento de entradas de hasta 8.192 tokens, compatible con documentos largos.
- Evaluado en dominios de BRIGHT: ciencias biologicas, ciencias de la Tierra, economia, psicologia, robotica, StackExchange, sostenibilidad, codigo LeetCode, Pony, AoPS, TheoQ y TheoT.
- Doble uso como profesor en destilacion de conocimiento para recuperadores mas pequenos (Reason2Vec-4B).
- Solo idioma ingles; no se documentan capacidades multilingues, de vision, audio ni de generacion de texto libre, ni tool calling o comportamiento agentico.

## Casos de uso

- Recuperacion para dominios cientificos y tecnicos: para consultas de biologia, economia, robotica o ciencias de la Tierra que requieren razonamiento previo, se indexan los documentos en bruto y se emiten consultas con la instruccion de tarea; el modelo devuelve embeddings comparables por similitud coseno.
- Busqueda de codigo sobre StackExchange y LeetCode: con 36,19 y 41,68 nDCG@10 respectivamente en esas tareas de BRIGHT, el modelo es adecuado para recuperar discusiones y soluciones a preguntas tecnicas donde la consulta describe un problema y no una coincidencia literal.
- Busqueda academica en matematicas y teoricos (AoPS, TheoQ, TheoT): los dominios de razonamiento matematico de BRIGHT obtuvieron 12,66, 40,22 y 45,00 nDCG@10; el modelo puede usarse como primera etapa de un pipeline RAG academico donde el documento relevante es un teorema o una demostracion.
- Construccion de pipelines RAG con instrucciones de tarea: el prefijo `Instruct: {task}` permite reutilizar el mismo indice para distintas tareas de recuperacion sin reentrenar, variando solo la instruccion de la consulta.
- Profesor para destilacion de recuperadores pequenos: el caso de uso previsto por los autores es congelar este modelo y usarlo para entrenar un estudiante de 4B con un termino KL sobre las distribuciones de puntuaciones in-batch, reproduciendo `scripts/train_reason2vec_4b.sh`.
- Recuperacion de documentos largos: con ventana de 8.192 tokens, puede indexar documentos extensos sin troceado agresivo, lo que es util en informes, articulacion cientifica o hilos largos de foro.
- Despliegue servido con text-embeddings-inference: el modelo esta etiquetado como compatible con TEI y con endpoints, por lo que puede desplegarse como servicio de embeddings detras de una API HTTP.

## Benchmarks y rendimiento

BRIGHT, nDCG@10 con las consultas originales (misma evaluacion que Reason2Vec-4B: evaluacion de BRIGHT de FlagEmbedding, instrucciones cortas de tarea de BRIGHT, inputs de hasta 8.192 tokens):

| Bio. | Earth. | Econ. | Psy. | Rob. | Stack. | Sus. | Leet. | Pony | AoPS | TheoQ. | TheoT. | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 67,08 | 63,40 | 37,55 | 52,16 | 37,52 | 41,87 | 41,49 | 36,19 | 41,68 | 12,66 | 40,22 | 45,00 | **43,07** |

La model card indica que esta media esta por encima de todos los recuperadores publicados que no usan ningun LLM en tiempo de test. No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se almacenan en float32 (el repositorio ocupa 30,3 GB), por lo que en esa precision se necesita del orden de 30 GB mas el espacio de activaciones. Cargando en bfloat16, como recomienda la model card, el peso requiere aproximadamente 15,1 GB y la inferencia en bfloat16 encaja comodamente en una GPU de 24 GB para lotes moderados.
- GPU recomendadas: H100 (usadas para el entrenamiento con 8 GPU) y A100 para despliegue de produccion; una RTX 4090 de 24 GB es el minimo razonable en tarjeta de consumo en bfloat16 con secuencias cortas.
- Uso con contexto de 8.192 tokens: la atencion crece con la longitud, por lo que lotes grandes con secuencias de 8.192 tokens exigen GPUs de 80 GB (A100/H100) o reduccion de batch.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090 (24 GB o mas) en bfloat16; no cabe en GPUs de 16 GB sin cuantizacion, y la model card no publica variantes cuantizadas.
- Opciones de despliegue: transformers con `AutoModel`/`AutoTokenizer`, text-embeddings-inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`), y servidores compatibles con embeddings de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT nDCG@10 medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reason2Vec-8B-teacher | 7.568.405.504 | hasta 8.192 tokens | 43,07 | Apache-2.0 | Hugging Face, safetensors, TEI |
| Reason2Vec-4B | no disponible (el nombre indica 4B) | no disponible | no disponible en esta ficha | no disponible | Hugging Face, safetensors |
| hanhainebula/qwen3-8b-ft-msmarco | base Qwen3-8B | no disponible | no disponible | no disponible | Hugging Face |
| Recuperadores densos ya publicados en BRIGHT (referencia de la model card) | variados | variados | por debajo de 43,07 | variadas | segun el modelo |

La comparativa se limita a las referencias presentes en la model card: el modelo base afinado con MS MARCO, el estudiante 4B al que ensena y los recuperadores publicados que la model card situa por debajo en BRIGHT. No hay datos de benchmarks ni de contexto para las alternativas en la informacion disponible.

## Limitaciones y advertencias

- Solo esta entrenado y evaluado en ingles; un uso en castellano u otros idiomas no esta respaldado por la model card.
- Es un modelo de embeddings, no un generador: no debe emplearse para generar respuestas de texto libre, tool calling ni tareas agenticas.
- Riesgo de alucinacion: no aplica a la generacion de texto al ser un recuperador, pero los errores de retrieval pueden propagarse a los sistemas RAG que lo utilicen aguas arriba.
- Rendimiento muy desigual por dominio en BRIGHT: AoPS obtiene 12,66 nDCG@10 frente a 67,08 en Biologia; conviene validar por dominio antes de usarlo en produccion.
- Licencia del modelo Apache-2.0, pero los datos de entrenamiento incluyen la publicacion de ReasonEmbed bajo CC BY-NC-SA 4.0 y contenido de StackExchange bajo CC BY-SA 4.0; conviene revisar las implicaciones para uso comercial y atribucion, especialmente si se redistribuyen derivados o datos de entrenamiento.
- Los pesos estan almacenados en float32 y el repositorio ocupa 30,3 GB; cargar en esa precision es ineficiente y la model card recomienda bfloat16.
- Al ser un modelo pequeno respecto a los LLM de test-time, su ventaja en BRIGHT se declara solo frente a recuperadores sin LLM en test; no se compara con enfoques que invocan un LLM en tiempo de inferencia.
- No se publican resultados de benchmarks fuera de BRIGHT ni mediciones de latencia o throughput, lo que limita la planificacion de capacidad.
- Modelo recien publicado (creado y actualizado el 2026-12-29) con 0 descargas y 0 likes: no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DataScience-UIBK/Reason2Vec-8B-teacher
- Modelo estudiante Reason2Vec-4B: https://huggingface.co/DataScience-UIBK/Reason2Vec-4B
- Repositorio de codigo: https://github.com/DataScienceUIBK/Reason2Vec
- Dataset de entrenamiento: https://huggingface.co/datasets/DataScience-UIBK/Reason2Vec-train
- Modelo base: https://huggingface.co/hanhainebula/qwen3-8b-ft-msmarco
