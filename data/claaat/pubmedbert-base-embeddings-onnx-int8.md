# claaat/pubmedbert-base-embeddings-onnx-int8

## Resumen

`claaat/pubmedbert-base-embeddings-onnx-int8` es una version cuantizada a int8 y exportada a ONNX del modelo de embeddings `NeuML/pubmedbert-base-embeddings`, derivado de una arquitectura BERT base entrenada sobre titulos y resumenes de PubMed. Su funcion es convertir textos biomedicos en vectores de 768 dimensiones para busqueda semantica y recuperacion de informacion (RAG) sobre literatura medica en ingles.

El modelo ocupa 197 MB frente a los 438 MB de la version completa en ONNX, mantiene segun el autor al menos el 99 % de la calidad de busqueda en dos pruebas medicas y es 1,4 veces mas rapido que el fichero ONNX completo ejecutandose en un solo CPU con 12 hilos. No dispone de GPU: esta orientado explicitamente a entornos CPU, tanto en Python (Sentence Transformers, FastEmbed, LangChain, ONNX Runtime) como en JavaScript mediante transformers.js.

Su relevancia practica reside en permitir pipelines de recuperacion semantica en dominios clinicos con hardware modesto, sin dependencias de PyTorch y con una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), exportado a ONNX y cuantizado a int8 |
| Parametros totales | no disponible (el repositorio se describe por tamano: 197 MB en formato int8 ONNX; la version sin cuantizar ocupa 438 MB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado configurado en el tokenizador segun el ejemplo de la model card) |
| Tipos de cuantizacion | int8 (fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX cuantizado a int8, con `tokenizer.json`; el proyecto base esta en sentence-transformers |
| Dimension del embedding | 768 |
| Pooling | Mean pooling sobre `last_hidden_state` con mascara de atencion, seguido de normalizacion L2 |
| Modelo base | NeuML/pubmedbert-base-embeddings |
| Libreria | sentence-transformers |
| Tarea (pipeline) | sentence-similarity / feature-extraction |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 0 / 0 (a fecha de creacion del registro) |

## Arquitectura y entrenamiento

La arquitectura es la de un encoder transformer tipo BERT base, adaptado al dominio biomedico por NeuML a partir de PubMedBERT. El autor indica que la version original se entreno con titulos y resumenes de PubMed, lo que orienta las representaciones hacia vocabulario y relaciones semanticas del ambito medico. Esta version concreta no reentrena el modelo: aplica una cuantizacion a int8 y una exportacion a ONNX sobre los pesos de `NeuML/pubmedbert-base-embeddings`, con relacion declarada `base_model_relation: quantized`.

Los embeddings se obtienen por mean pooling de los estados ocultos del ultimo nivel con mascara de atencion y posterior normalizacion L2, de modo que la similitud coseno puede calcularse con un producto escalar. La model card no ofrece detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset, ni sobre el uso de tecnicas de ajuste como RLHF o DPO, por lo que esos datos se consideran no disponibles. No se emplea decodificacion especulativa ni mecanismos de atencion lineal: el modelo es un encoder estandar y no genera texto.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para similitud semantica y recuperacion.
- Busqueda semantica sobre textos biomedicos y medicos en ingles.
- Recuperacion para RAG: seleccionar fragmentos relevantes de un corpus documental antes de pasarlos a un modelo generador.
- Ejecucion en CPU sin PyTorch, mediante ONNX Runtime y `tokenizers`.
- Compatibilidad con Sentence Transformers (backend ONNX), FastEmbed, LangChain (`HuggingFaceEmbeddings`) y transformers.js en JavaScript.
- Compatibilidad declarada con Text Embeddings Inference y endpoints (tag `endpoints_compatible`).
- Sin capacidad de generacion de texto, razonamiento generativo, codigo, vision, audio, tool calling ni agentes: es un modelo exclusivamente de extraccion de caracteristicas.
- Sin capacidades multilingues: solo ingles.

## Casos de uso

- Busqueda semantica en biblioteca de articulos biomedicos: indexar titulos y resumenes de PubMed como vectores de 768 dimensiones y recuperar los documentos mas cercanos a una consulta clinica, sin necesidad de GPU.
- RAG sobre documentacion clinica interna: generar embeddings de guias de practica clinica y protocolos para que un asistente recupere los pasajes relevantes antes de responder, manteniendo el indice en un servidor CPU.
- Duplicados y relacion de documentos: detectar resumenes o articulos practicamente equivalentes comparando similitud coseno entre embeddings.
- Enrutado de consultas por especialidad: clasificar preguntas medicas hacia un conjunto de categorias previamente embebidas (cardiologia, endocrinologia, etc.) por vecino mas cercano.
- Despliegue en el navegador con transformers.js: calcular embeddings en cliente para busqueda dentro de una aplicacion web de contenido medico sin enviar textos a un servidor.
- Re-ranking ligero en pipelines de recuperacion: combinar un retriever lexico (BM25) con la similitud semantica de este modelo para mejorar la precision en corpus de baja latencia y recursos limitados.
- Agrupacion y exploracion tematica de literatura: clustering de embeddings para agrupar resumenes de articulos por tema antes de la revision manual.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB y similares). Solo declara dos metricas comparativas frente a la version ONNX completa, sin identificar los conjuntos de evaluacion:

| Metrica | Resultado declarado |
|---|---|
| Retencion de calidad de busqueda | >= 99 % en dos pruebas medicas |
| Velocidad de inferencia (CPU, 12 hilos) | 1,4x respecto al fichero ONNX completo |
| Tamano del fichero | 197 MB frente a 438 MB del original |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para ejecucion en CPU con ONNX Runtime (`CPUExecutionProvider`).
- GPU recomendadas: no disponible; no se documenta ejecucion en GPU para esta variante int8.
- Cabe en consumer: si, en cualquier CPU x86 moderna; el requisito principal es memoria RAM suficiente para el grafo ONNX y el lote de inferencia (el repositorio completo ocupa 0,2 GB).
- Latencia y throughput: el autor indica 1,4 veces mas rapido que el ONNX completo en un solo CPU con 12 hilos; no se ofrecen cifras absolutas de latencia ni de embeddings por segundo.
- Opciones de despliegue: Sentence Transformers con `backend="onnx"` (version 5.7 a <6 con `transformers<4.58`), FastEmbed con `TextEmbedding.add_custom_model`, LangChain mediante `langchain-huggingface`, ONNX Runtime puro con `onnxruntime` y `tokenizers`, transformers.js en JavaScript y Text Embeddings Inference (tag `text-embeddings-inference`).
- Requisito de red: el codigo de ejemplo recibe un tokenizador y sesion locales; el codigo remoto del repositorio no es necesario (`No remote code`).
- Aviso operativo: ONNX Runtime puede recoger telemetria de uso; la model card muestra como desactivarla con `ORT_DISABLE_TELEMETRY=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|---|
| claaat/pubmedbert-base-embeddings-onnx-int8 | no disponible | 512 tokens | 768 | ONNX int8 | Apache 2.0 | Variante CPU de este registro |
| NeuML/pubmedbert-base-embeddings | no disponible | 512 tokens | 768 | sentence-transformers (PyTorch) | no disponible | Modelo base original; 438 MB en ONNX segun el autor |
| Alternativas biomedicas tipo BioBERT / PubMedBERT en sentence-transformers | no disponible | 512 tokens | 768 | PyTorch | no disponible | No se han encontrado datos comparativos en la informacion proporcionada |

En conjunto, la variante int8 ofrece el mismo origen de representaciones que el modelo base con un tamano aproximadamente cinco veces menor que el del repositorio completo descrito por el autor y una velocidad 1,4 veces mayor en CPU.

## Limitaciones y advertencias

- Idioma: solo ingles; el rendimiento en textos en castellano queda fuera del alcance documentado y no puede asumirse.
- Contexto limitado a 512 tokens: textos mas largos se truncan, algo especialmente relevante en articulos o historiales extensos.
- Es un modelo de embeddings, no de generacion: no resume, ni responde preguntas, ni razona; solo produce vectores.
- Calidad declarada sujeta a las dos pruebas medicas del autor; no hay evaluaciones independientes ni METB publicados.
- La cuantizacion int8 introduce una perdida declarada de hasta un 1 % de calidad de busqueda; no se documenta su efecto en embeddings fuera del ambito medico en ingles.
- Sesgos: no se documentan analisis de sesgos; al derivar de literatura biomedica publicada puede heredar sesgos de la investigacion publicada y de vocabulario clinico historico.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la recuperacion puede devolver pasajes semanticamente proximos que no responden exactamente a la consulta; el umbral de similitud debe calibrarse.
- Uso comercial: permitido bajo Apache 2.0, con obligacion de conservar avisos de licencia y atribucion; no se declara ninguna restriccion adicional.
- Compatibilidad de dependencias: la model card advierte de que Sentence Transformers 6 no convive con su parte ONNX a fecha de diciembre de 2026; con la version 6 hay que usar FastEmbed o ONNX Runtime directamente.
- Modelo recien publicado con 0 descargas y 0 likes: no hay evidencia comunitaria de uso en produccion.
- Repositorio con el README truncado en la informacion disponible: el ejemplo de transformers.js aparece incompleto y no puede verificarse su codigo exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claaat/pubmedbert-base-embeddings-onnx-int8
- Modelo base: https://huggingface.co/NeuML/pubmedbert-base-embeddings
