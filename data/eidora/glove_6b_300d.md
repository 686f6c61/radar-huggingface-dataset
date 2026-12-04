# EIDORA/GloVe_6B_300D

## Resumen

GloVe 6B 300D es un modelo de embeddings de texto estaticos basado en la tecnica GloVe (Global Vectors for Word Representation), publicada originalmente por Pennington, Socher y Manning en EMNLP 2014. Esta version concreta, distribuida por EIDORA bajo el identificador `EIDORA/GloVe_6B_300D`, empaqueta los vectores preentrenados originales de Stanford (`stanfordnlp/glove`, fichero `glove.6B.300d.txt`) en formato ONNX, anadiendo tokenizacion WordLevel, pooling de media y normalizacion L2 dentro del grafo.

A diferencia de los modelos transformer contemporaneos, GloVe asigna un vector fijo de 300 dimensiones a cada palabra conocida, sin atencion ni contexto. EIDORA representa un pasaje promediando los vectores de las palabras reconocidas, lo que produce un unico embedding de 300 dimensiones por documento. Esto lo convierte en una linea base clasica util para comparar representaciones de palabras con embeddings contextuales como BERT.

El modelo es relevante hoy como referencia historica y como componente ligero en pipelines donde el coste computacional es critico. Su ventana de 512 tokens, su vocabulario de 400.003 entradas y su licencia de dominio publico (PDDL 1.0) lo hacen adecuado para tareas de similitud textual de bajo coste, aunque sin capturar orden de palabras ni significados dependientes del contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GloVe (lookup estatico de vectores de palabra), exportado a ONNX |
| Parametros totales | 400.003 entradas de vocabulario x 300 dimensiones (aproximadamente 120 millones de valores float) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por elemento |
| Tipos de cuantizacion | no disponible (pesos en float32 en el grafo ONNX) |
| Idiomas soportados | ingles (uncased) |
| Licencia | PDDL 1.0 (Public Domain Dedication and License) |
| Formato de pesos | ONNX (opset 17); grafo de aproximadamente 480 MB, paquete de aproximadamente 490 MB |

## Arquitectura y entrenamiento

GloVe no es un transformer ni un modelo neuronal profundo: es un metodo de factorizacion de matrices de co-ocurrencia. Se construye una matriz de co-ocurrencias palabra-palabra sobre un corpus y se factoriza para obtener vectores densos de 300 dimensiones que codifican relaciones semanticas y sintacticas. El modelo distribuido por EIDORA no entrena nada nuevo: toma los vectores originales de Stanford y anade en ONNX el lookup de tokens, el pooling de media (excluyendo padding y palabras desconocidas) y la normalizacion L2.

Los datos de entrenamiento originales son Wikipedia en ingles (2014) y Gigaword 5, con aproximadamente seis mil millones de tokens. El tokenizador empaquetado es WordLevel con 400.003 entradas, aplica minusculizacion y no anade tokens especiales. La preparacion por defecto es padding y truncado por la derecha, sin prefijo ni sufijo automaticos. Los tensores de entrada son `input_ids` y `attention_mask` (int64, `[1, 512]`) y la salida es `embedding` (float32, `[1, 300]`). Los execution providers declarados son CUDA, CPU y CoreML, aunque su disponibilidad depende del runtime y el hardware instalados.

## Capacidades

- Generacion de embeddings de texto a nivel de pasaje: un vector de 300 dimensiones por documento.
- Similitud semantica mediante coseno (definida solo para vectores no nulos).
- Extraccion de caracteristicas (pipeline `feature-extraction`).
- Comparacion con embeddings contextuales como linea base clasica.
- Procesamiento de texto en ingles sin distincion de mayusculas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento (thinking).
- No genera texto: solo produce representaciones vectoriales.

## Casos de uso

- Linea base en evaluacion de embeddings: util para comparar el rendimiento de modelos contextuales (BERT, sentence-transformers) frente a una representacion estatica clasica en tareas de similitud y recuperacion.
- Deduplicacion y agrupamiento de catalogos: promediar vectores de descripciones cortas en ingles para agrupar productos o registros similares con coste computacional minimo.
- Busqueda semantica ligera en corpus historicos: representar pasajes cortos de texto historico y recuperar documentos por similitud coseno, aceptando la perdida de orden y contexto.
- Filtrado previo en pipelines de NLP: usar los embeddings como primera etapa de cribado antes de un modelo mas costoso, reduciendo el volumen de candidatos.
- Analisis de texto OCR: agrupar pasajes transcritos automaticamente para detectar duplicados o temas recurrentes, con la advertencia de que los errores de OCR degradan la cobertura de vocabulario.
- Despliegue en entornos con recursos limitados: al ser un grafo ONNX de unos 480 MB ejecutable en CPU, CoreML o CUDA, encaja en dispositivos sin GPU dedicada o en inferencia por lotes de bajo coste.
- Prototipado rapido de sistemas de recomendacion textual: generar representaciones de items en ingles para calcular similitudes sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el grafo ONNX ocupa aproximadamente 480 MB en float32; la inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 o superior, RTX 2060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (con execution providers CUDA, CPU o CoreML); no se distribuye en GGUF ni se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un lookup con pooling, se espera un coste muy bajo por elemento, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EIDORA/GloVe_6B_300D | 400.003 x 300 (estatico) | 512 tokens | Lookup estatico ONNX | PDDL 1.0 | Hugging Face (ONNX) |
| stanfordnlp/glove (original) | 400.000 x 300 | no aplica (palabra a palabra) | Vectores GloVe en texto | PDDL 1.0 | Sitio de Stanford / Hugging Face |
| word2vec (Google) | variable (300D tipico) | no aplica | Embeddings estaticos | Apache 2.0 (codigo) | Distribucion original |
| fastText (Facebook) | variable (300D tipico) | no aplica | Embeddings con subpalabras | MIT | Distribucion original |

La comparativa con modelos transformer contextuales (BERT, sentence-transformers) queda fuera de esta tabla por no disponer de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No captura orden de palabras ni significados dependientes del contexto: "perro muerde a hombre" y "hombre muerde a perro" producen el mismo embedding.
- Las palabras desconocidas se excluyen del promedio; un pasaje sin tokens reconocidos devuelve un vector cero, y la similitud coseno no esta definida para vectores nulos.
- Solo soporta ingles; para colecciones multilingues se recomienda un modelo multilingue.
- La ortografia historica, los errores de OCR y los sesgos de los datos de entrenamiento (Wikipedia 2014 y Gigaword 5) pueden afectar a los resultados.
- El tokenizador WordLevel no anade tokens especiales y aplica minusculizacion, lo que puede perder informacion de mayusculas y entidades.
- Limite de 512 tokens por elemento; los documentos mas largos deben dividirse en pasajes.
- No realiza OCR, extraccion de layout ni transcripcion: el texto debe extraerse previamente.
- Riesgo de alucinacion: no aplica en sentido estricto (no genera texto), pero las similitudes pueden ser enganosas y no deben interpretarse como prueba de tema, significado o autoria compartidos.
- Licencia PDDL 1.0: permite uso comercial, pero se debe conservar la atribucion a la fuente original (Pennington et al., 2014).
- El listado de execution providers declarados no garantiza que cada uno haya sido probado en todas las plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/GloVe_6B_300D
- Modelo base: https://huggingface.co/stanfordnlp/glove
- Revision fijada del checkpoint: https://huggingface.co/stanfordnlp/glove/tree/1db2080b2d94def6e5b0386a523102f9d8849e9d
- Release original de GloVe (Stanford): https://nlp.stanford.edu/projects/glove/
- Paper GloVe (EMNLP 2014): https://aclanthology.org/D14-1162/
- Web de EIDORA: https://www.eidora.org/
