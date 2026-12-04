# EIDORA/BERT_Base_Uncased

## Resumen

EIDORA/BERT_Base_Uncased es un paquete de inferencia en ONNX que envuelve el checkpoint original google-bert/bert-base-uncased de Google para su uso como extractor de embeddings de texto dentro de la plataforma EIDORA. No es un modelo nuevo: conserva los pesos del encoder BERT Base y anade una capa de mean pooling y normalizacion L2 en un wrapper ONNX (opset 17). El resultado es un artefacto que produce un vector de 768 dimensiones por cada fragmento de texto, pensado para explorar representaciones y comparar resultados con otros modelos dentro de la aplicacion EIDORA.

El modelo resuelve el problema de obtener embeddings de pasajes cortos en ingles de forma reproducible y ligera (unos 436 MB de grafo), con soporte declarado para CPU, CUDA y CoreML. Es relevante para desarrolladores que quieran integrar un extractor BERT clasico en pipelines de similitud o agrupamiento sin gestionar manualmente tokenizacion, pooling ni normalizacion, aunque conviene subrayar que BERT no fue entrenado para similitud semantica de frases, por lo que su uso como modelo de sentence embeddings es limitado.

La arquitectura es un transformer encoder de 12 capas y 12 cabezas de atencion, con tokenizador WordPiece de 30.522 entradas y limite de 512 tokens por elemento (510 de contenido). El paquete se publico en diciembre de 2026 bajo licencia Apache 2.0 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT Base), 12 capas, 12 cabezas de atencion |
| Parametros totales | 110 millones (BERT Base, no confirmado explicitamente en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens incluyendo `[CLS]` y `[SEP]`; hasta 510 tokens de contenido |
| Tipos de cuantizacion | no disponible (el paquete se distribuye como grafo ONNX float32) |
| Idiomas soportados | Ingles (uncased) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); tensores de entrada `input_ids` y `attention_mask` int64 `[1, 512]`, salida `embedding` float32 `[1, 768]` |
| Dimension del embedding | 768 |
| Tokenizador | WordPiece, vocabulario de 30.522 entradas |
| Pooling | Media de las representaciones de la ultima capa de tokens no padding, incluyendo tokens especiales |
| Normalizacion | L2, similitud coseno |
| Tamano del paquete | Aproximadamente 436 MB (grafo) / 437 MB (paquete) |
| Execution providers | CPU, CUDA, CoreML |
| Version del paquete | 1.1.0 |
| Version minima de EIDORA | 0.3.0 |

## Arquitectura y entrenamiento

El modelo subyacente es BERT Base Uncased, un transformer encoder bidireccional de 12 capas y 12 cabezas de atencion con 110 millones de parametros, preentrenado por Google con masked language modeling y next sentence prediction sobre BookCorpus (11.038 libros no publicados) y Wikipedia en ingles, excluyendo listas, tablas y cabeceras. La model card no especifica el dump exacto de Wikipedia ni un manifiesto completo de documentos de entrenamiento.

El paquete de EIDORA no realiza entrenamiento adicional: conserva los pesos del encoder, descarta la capa de pooling original y anade mean pooling seguido de normalizacion L2 dentro de un wrapper ONNX. La revision fuente y las sumas de comprobacion del artefacto se registran en `config.yaml`. El control ajustable expuesto es el lado de truncado (derecho por defecto, que conserva el inicio del texto; izquierdo conserva el final).

## Capacidades

- Generacion de embeddings de texto: un vector de 768 dimensiones por elemento, con normalizacion L2 para comparacion por similitud coseno.
- Procesamiento de pasajes cortos en ingles con tokenizacion WordPiece y manejo automatico de minusculas (uncased).
- Padding y truncado configurables (lado derecho o izquierdo) hasta 512 tokens.
- Ejecucion en CPU, CUDA y CoreML mediante ONNX Runtime.
- Acepta multiples formatos de entrada de texto plano (`.txt`, `.md`, `.json`, `.csv`, `.srt`, entre otros) leyendo su contenido literal.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni comportamiento agentico.
- No realiza OCR, extraccion de layout de documentos ni transcripcion de audio.

## Casos de uso

- Busqueda semantica sobre catalogos de descripciones: indexar cada descripcion como un embedding de 768 dimensiones y recuperar las mas cercanas por similitud coseno; adecuado por su bajo coste y su ejecucion en CPU.
- Agrupamiento exploratorio de pasajes: agrupar captions, fragmentos de transcripciones o entradas de documentacion para detectar patrones, asumiendo que los grupos no garantizan un tema comun.
- Deduplicacion aproximada de textos cortos: comparar embeddings normalizados para detectar pasajes casi identicos en un corpus de documentacion tecnica.
- Clasificacion downstream con embeddings congelados: usar los vectores como features de entrada para un clasificador ligero (regresion logistica, SVM) en tareas de etiquetado de textos en ingles.
- Comparacion de representaciones entre modelos: servir como linea base clasica frente a modelos de sentence similarity dentro de la propia plataforma EIDORA.
- Preprocesado de pipelines NLP en produccion: integrar el grafo ONNX en un servicio de inferencia con ONNX Runtime en CPU o CUDA para extraer features de pasajes antes de etapas posteriores.
- Analisis de similitud en documentacion y transcripciones: dividir documentos largos en pasajes de hasta 510 tokens y generar un embedding por pasaje, conservando identificadores de origen y orden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX ocupa aproximadamente 436 MB en float32; en GPU se requiere espacio adicional para activaciones, por lo que 1-2 GB de VRAM son suficientes en la practica.
- GPU recomendadas: cualquier GPU con soporte CUDA (por ejemplo, RTX 3060, RTX 4090, A100, H100); el modelo es lo bastante pequeno como para no necesitar hardware de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM; tambien funciona en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML) es el runtime declarado; el paquete esta disenado para la plataforma EIDORA (version minima 0.3.0). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EIDORA/BERT_Base_Uncased | 110 M (BERT Base) | 512 tokens | 768 | Apache 2.0 | Hugging Face (ONNX) |
| google-bert/bert-base-uncased | 110 M | 512 tokens | 768 (sin pooling incluido) | Apache 2.0 | Hugging Face (PyTorch) |
| sentence-transformers/all-MiniLM-L6-v2 | aproximadamente 22 M | 256 tokens | 384 | Apache 2.0 | Hugging Face |
| sentence-transformers/all-mpnet-base-v2 | aproximadamente 109 M | 384 tokens | 768 | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros, contexto, dimension, licencia y disponibilidad; no se dispone de datos de rendimiento comparado en la informacion proporcionada. Frente a los modelos de sentence-transformers, el paquete de EIDORA no esta entrenado para similitud semantica de frases, lo que limita su uso en tareas de recuperacion frente a alternativas especificas.

## Limitaciones y advertencias

- BERT no fue entrenado para colocar textos de significado similar cerca en el espacio de embeddings; para similitud semantica conviene un modelo entrenado especificamente para ello.
- Solo soporta ingles; para colecciones multilingues se recomienda un modelo multilingue.
- Limite estricto de 512 tokens por elemento; los textos mas largos se truncan y deben dividirse manualmente en pasajes.
- No realiza OCR, extraccion de layout ni transcripcion; el texto debe extraerse previamente.
- Los errores de OCR, la ortografia historica y los sesgos de los datos de entrenamiento (BookCorpus y Wikipedia en ingles) pueden afectar a los resultados.
- Riesgo de interpretacion erronea: los grupos en una proyeccion no establecen automaticamente un tema, significado o autoria compartidos; hay que inspeccionar los pasajes originales.
- Se rechazan textos vacios y documentos de mas de 2.000.000 de caracteres antes de la tokenizacion.
- No se ofrecen columnas de metadatos como entradas en el dialogo actual del modelo.
- Uso comercial permitido por la licencia Apache 2.0, con el texto de la licencia acompanando al paquete.
- El modelo no genera texto ni soporta tool calling, agentes o razonamiento multi-paso; cualquier expectativa en ese sentido es invalida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/BERT_Base_Uncased
- Checkpoint original: https://huggingface.co/google-bert/bert-base-uncased/tree/86b5e0934494bd15c9632b12f734a8a67f723594
- Model card original fijada: https://huggingface.co/google-bert/bert-base-uncased/blob/86b5e0934494bd15c9632b12f734a8a67f723594/README.md#training-data
- Model card de google-bert/bert-base-uncased: https://huggingface.co/google-bert/bert-base-uncased
- Sitio web de EIDORA: https://www.eidora.org/
- Paper de BERT (NAACL-HLT 2019): https://aclanthology.org/N19-1423/
- DOI del paper: 10.18653/v1/N19-1423
