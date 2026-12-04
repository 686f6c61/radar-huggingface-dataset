# EIDORA/Word2Vec_Wiki2021_300D

## Resumen

Word2Vec Wiki2021 300D es un modelo de embeddings estaticos de palabras y frases entrenado sobre la Wikipedia en ingles descargada en diciembre de 2021. Lo publica EIDORA como parte de su zoo de modelos en formato ONNX, a partir del checkpoint original de Simon Hengchen alojado en Zenodo. No es un transformer generativo: es una tabla de consulta (lookup) de vectores de 300 dimensiones que representa palabras y n-gramas de hasta cuatro terminos con vectores fijos, sin atencion ni contexto dinamico.

El modelo resuelve el problema de obtener representaciones vectoriales rapidas y deterministas para tareas de similitud textual clasica, recuperacion de informacion o comparacion con modelos contextuales. EIDORA anade una capa de preprocesado y pooling: tokeniza el texto con un tokenizer WordLevel de 829.482 entradas, promedia los vectores de las palabras reconocidas y normaliza en L2 el resultado, devolviendo un unico vector de 300 dimensiones por documento de hasta 512 tokens.

Su relevancia actual es principalmente comparativa y didactica: sirve como linea base para contrastar representaciones estaticas frente a GloVe y frente a modelos contextuales modernos. La limitacion estructural es importante: el orden de las palabras y el significado contextual no se preservan, y los pasajes con vocabulario totalmente desconocido devuelven un vector cero sin similitud coseno definida. El modelo solo admite ingles y no realiza entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Word2Vec skip-gram estatico (lookup de vectores) |
| Parametros totales | no disponible (vocabulario empaquetado de 829.482 entradas; grafo de aproximadamente 995 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por elemento; sin tokens especiales |
| Tipos de cuantizacion | no disponible (formato ONNX float32) |
| Idiomas soportados | ingles (uncased) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17); paquete de aproximadamente 1019 MB |

## Arquitectura y entrenamiento

La arquitectura es un Word2Vec skip-gram clasico entrenado con Gensim sobre la Wikipedia en ingles de diciembre de 2021. El corpus se paso a minusculas y se generaron n-gramas de hasta cuatro palabras. La variante de 300 dimensiones usa frecuencia minima 50, ventana de contexto 5 y cinco epocas de entrenamiento. El autor del release original advierte que el corpus no esta curado y puede codificar sesgos sociales.

EIDORA no reentrena la red: utiliza los vectores de lookup preentrenados y anade su propio pipeline. El tokenizer es WordLevel con 829.482 entradas empaquetadas, sin tokens especiales y con conversion a minusculas. La preparacion aplica padding y truncado a la derecha por defecto (el lado de truncado es configurable). El pooling es la media de los vectores de palabras reconocidas, excluyendo padding y palabras desconocidas, seguida de normalizacion L2 para vectores no nulos. Las frases explicitas separadas por guion bajo pueden coincidir con el vocabulario empaquetado, pero no se realiza fusion automatica de frases. La entrada son dos tensores int64 de forma [1, 512] (`input_ids` y `attention_mask`) y la salida es un tensor float32 de forma [1, 300] llamado `embedding`. Los execution providers declarados son CUDA, CPU y CoreML.

## Capacidades

- Generacion de embeddings de texto: un vector de 300 dimensiones por documento o pasaje.
- Representacion de palabras y frases mediante n-gramas de hasta cuatro terminos presentes en el vocabulario.
- Similitud coseno entre textos no nulos tras normalizacion L2.
- Procesamiento por lotes de ficheros de texto en multiples extensiones (.txt, .md, .json, .csv, .html, entre otras).
- Ejecucion en ONNX Runtime con soporte declarado para CUDA, CPU y CoreML.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- No soporta generacion de texto: es exclusivamente un extractor de caracteristicas.

## Casos de uso

- Linea base en evaluacion de embeddings: comparar la calidad de representaciones estaticas frente a GloVe y modelos contextuales en tareas de similitud semantica, usando el mismo conjunto de pasajes y midiendo correlacion con juicios humanos.
- Busqueda lexica y recuperacion de documentos: indexar pasajes de hasta 512 tokens y recuperar los mas similares por coseno en corpus ingleses con vocabulario recurrente, con latencia muy baja al ser un lookup.
- Deduplicacion y agrupamiento de textos cortos: agrupar descripciones o titulos por similitud vectorial para detectar duplicados o near-duplicates en catalogos y bases de datos documentales.
- Clasificacion de texto con modelos clasicos: usar los vectores de 300 dimensiones como caracteristicas de entrada para regresores logisticos o SVM en tareas de moderacion o etiquetado tematico.
- Analisis historico de vocabulario: estudiar la evolucion de terminos en textos en ingles con grafias historicas, asumiendo que las variantes no reconocidas se excluyen de la media.
- Prototipado rapido en entornos sin GPU: desplegar el modelo en CPU o CoreML para pruebas de concepto de similitud textual antes de invertir en modelos contextuales mas costosos.
- Comparacion de pasajes en pipelines de documentacion: representar fragmentos de manuales o articulos y ordenar resultados por relevancia en un buscador interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX ocupa aproximadamente 995 MB y el paquete completo 1019 MB; en float32 la huella en memoria ronda 1 GB, por lo que cabe en GPUs consumer con 2 GB o mas.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM; no requiere A100 ni H100. El modelo declara tambien ejecucion en CPU y CoreML.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CUDA, CPU, CoreML); no esta pensado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un lookup con pooling y normalizacion, la latencia deberia ser muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Word2Vec Wiki2021 300D (EIDORA) | no disponible (lookup de 829.482 entradas) | 512 tokens | Estatico, skip-gram | CC BY 4.0 | ONNX en Hugging Face |
| GloVe (referencia citada en la model card) | no disponible | no aplica | Estatico | no disponible en la informacion | no disponible en la informacion |
| Modelos contextuales (referencia generica de la model card) | no disponible | no disponible | Transformer | no disponible en la informacion | no disponible en la informacion |

La model card unicamente menciona GloVe y los modelos contextuales como terminos de comparacion cualitativa, sin aportar parametros, contexto ni resultados medidos de esas alternativas. No se dispone de datos suficientes para una comparativa cuantitativa.

## Limitaciones y advertencias

- No preserva el orden de las palabras ni el significado contextual: dos frases con las mismas palabras en orden distinto producen el mismo vector.
- No realiza fusion automatica de frases; solo coinciden frases explicitas separadas por guion bajo presentes en el vocabulario.
- Los pasajes con vocabulario enteramente desconocido devuelven un vector cero, para el que la similitud coseno no esta definida.
- Limite de 512 tokens por elemento; los documentos mas largos deben dividirse en pasajes. El truncado por defecto es por la derecha.
- Solo admite ingles; para colecciones multilingues se recomienda un modelo multilingue.
- El corpus de entrenamiento no esta curado y puede codificar sesgos sociales, segun advierte el release original.
- Las grafias historicas y los errores de OCR pueden degradar los resultados.
- No realiza OCR, extraccion de layout ni transcripcion de audio; el texto debe extraerse previamente.
- La licencia CC BY 4.0 exige atribucion: acreditar a Simon Hengchen, enlazar la licencia e identificar la adaptacion ONNX al redistribuir.
- El modelo no genera texto ni soporta agentes, tool calling o razonamiento multi-paso; su uso en produccion debe limitarse a extraccion de caracteristicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/Word2Vec_Wiki2021_300D
- Checkpoint original en Zenodo: https://zenodo.org/records/6542975
- DOI de referencia: https://doi.org/10.5281/zenodo.6542975
- Web de EIDORA: https://www.eidora.org/
