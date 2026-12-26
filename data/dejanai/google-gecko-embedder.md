# dejanai/google-gecko-embedder

## Resumen

`dejanai/google-gecko-embedder` es un paquete que redistribuye y hace ejecutable en PyTorch el modelo de embeddings de texto en dispositivo Gecko ST5-Base de Google (`gecko_desktop_gpu_20250903_st5_base_tpu.tflite`), extraido del CDN de AICore de Google. Se trata del hermano compacto, cuantizado a INT8 y pensado para ejecucion local de la familia Gecko descrita en el articulo "Gecko: Versatile Text Embeddings Distilled from Large Language Models" (arXiv:2403.20327), la misma tecnologia que alimenta los modelos comerciales `text-embedding-004`/`005` y `text-multilingual-embedding-002` de Vertex AI.

El modelo es un codificador dual basado en Sentence-T5 Base de 12 capas, con dimension oculta y de salida de 768, alrededor de 404,6 millones de parametros totales (unos 110 millones no de embedding) y un vocabulario multilingue SentencePiece de 250.100 tokens. Su interes radica en que ofrece calidad de recuperacion cercana a la API comercial de Google en un unico fichero de 193,3 MB comprimido, ejecutable sin conexion, y en que el export estatico de 256 tokens del `.tflite` puede expandirse a 512-8.192 tokens reconstruyendo el sesgo posicional relativo Toeplitz de T5.

Es relevante ahora porque demuestra que un embedder de calidad comercial puede ejecutarse en GPU de consumo o incluso en el propio dispositivo, con una tuberia de inferencia autocontenida en PyTorch que evita las limitaciones del delegate CPU de LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sentence-T5 Base (DualEncoder), 12 capas, atencion de 12 cabezas x 64 dimensiones |
| Parametros totales | ~404,6 M (~110 M no pertenecientes a embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en el export `.tflite`; reconstruible a 512-8.192+ tokens en PyTorch |
| Tipos de cuantizacion | INT8 simetrico en el `.tflite`; FP32 en ejecucion PyTorch |
| Idiomas soportados | multilingue (tokenizador SentencePiece mT5 de 250.100 tokens con byte fallback) |
| Licencia | link-attribution (https://dejan.ai/link-attribution/) |
| Formato de pesos | TFLite (FlatBuffer) + SentencePiece; runner PyTorch alternativo |

## Arquitectura y entrenamiento

El modelo emplea un backbone Sentence-T5 Base de 12 capas con atencion multi-cabeza de 12 cabezas de 64 dimensiones y sesgo posicional relativo de T5 con 32 buckets, saturado a partir de distancia absoluta 128. Las capas feed-forward usan GEGLU con proyeccion 768 -> 2048 -> 768 y escalado residual y de proyeccion de 1/128 (0,0078125). La normalizacion es Pre-norm RMSNorm, implementada en el `.tflite` mediante 25 operaciones `custom_call.RmsNorm`. El pooling agrega mediante media enmascarada seguida de una proyeccion lineal de [768, 768] y normalizacion L2, de modo que las salidas son vectores de 768 dimensiones en float32 ya normalizados.

El fichero `.tflite` contiene operaciones `custom_call.RmsNorm` compiladas para delegados GPU y TPU que el runtime CPU estandar de `ai_edge_litert` rechaza; el runner `gecko_infer.py` lee los tensores FlatBuffer directamente sin conversion de pesos, implementa la RmsNorm personalizada y conserva el escalado 1/128. Al no disponer de embeddings posicionales absolutos, el sesgo relativo Toeplitz almacenado en el tensor #39 ([1, 12, 256, 256]) puede reconstruirse para cualquier longitud, lo que permite pasar de 256 a 512, 1.024, 2.048, 4.096 y 8.192 tokens con error 0,0 en la reconstruccion a 256. Los detalles de dataset de entrenamiento, numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones normalizados L2, orientados a similitud de frases, recuperacion y busqueda semantica.
- Recuperacion de documentos monolingue y multilingue en un rango amplio de idiomas gracias al vocabulario mT5 de 250.100 tokens.
- Manejo de contextos extensos reconstruyendo el sesgo posicional relativo hasta 8.192 tokens, con recuperacion tipo needle-at-the-end del 100% (4/4) hasta 7.947 tokens segun las pruebas publicadas.
- Ejecucion en dispositivo (`on-device`) sin dependencia de API en la nube, en CUDA o CPU.
- Compatibilidad con pipelines de `sentence-transformers` y `feature-extraction`.
- Soporte de cuantizacion INT8 simetrica en el formato TFLite original.
- No dispone de vision, audio ni tool calling/function calling en la informacion disponible.
- No dispone de modo de pensamiento explicito ni etiquetas think.

## Casos de uso

- Busqueda semantica en RAG con troceado de 512 tokens: el modelo alcanza 100% de Recall@1 (4/4) en ventanas de 447 tokens con un margen medio de +0,3031, practicamente identico al de 256 tokens, lo que lo hace adecuado para indexar secciones de documentos en local.
- Recuperacion de literatura cientifica en BEIR: sobre `mteb/scifact` obtiene 88,92 NDCG@10 y 82,0% Recall@1, en linea con `text-multilingual-embedding-002` de Vertex AI (89,27 NDCG@10, 80,0% R@1), y 12 veces mas rapido (3,4 s frente a 40,7 s).
- Deduplicacion y agrupacion de documentos en pipelines de ingesta: los embeddings de 768 dimensiones y 193 MB permiten preprocesar corpus grandes en una sola GPU de consumo con coseno directo.
- Busqueda bilingue y multilingue en aplicaciones de atencion al cliente: el vocabulario mT5 y el entrenamiento multilingue dan cobertura para preguntas y respuestas en varios idiomas aunque el rendimiento en alineacion estricta sea inferior al de la API en la nube.
- Clasificacion y enrutado de tickets por similitud a centroides: el modelo puede precomputar prototipos por categoria y clasificar consultas en tiempo real, con coste de inferencia bajo.
- Busqueda de codigo en bases de conocimiento internas: aunque sin tool calling, genera embeddings comparables en tareas de Q&A de codigo segun el micro-benchmark publicado.
- Indexacion en el dispositivo de notas, chats o documentos privados sin enviar datos a un servidor, ya que el fichero INT8 de 193 MB cabe en memoria movil.

## Benchmarks y rendimiento

Los datos publicados en la model card se resumen a continuacion. La comparativa con la API en la nube corresponde a muestras oficiales de HuggingFace:

| Benchmark | Metrica | Tamano | Gecko ST5-Base local (193 MB INT8) | Vertex text-multilingual-embedding-002 |
|---|---|---:|---:|---:|
| `mteb/scifact` | NDCG@10 / R@1 | 50 consultas x 301 resumenes | 88,92 / 82,0% (3,4 s) | 89,27 / 80,0% (40,7 s) |
| `mteb/sts17-crosslingual-sts` | Spearman rho x 100 | 600 pares (120 x 5) | 48,03 (`ko-ko`: 74,07) | 82,27 |
| `mteb/tatoeba-bitext-mining` | Recall@1 | 750 pares (150 x 5) | 40,93% | 93,87% |

Escalado de contexto con needle de 17 tokens al final del documento, medido en una RTX 4090:

| Ventana | Longitud del documento | Recall@1 | Margen medio | VRAM pico (FP32) |
|---:|---:|---:|---:|---:|
| 256 | 207 tokens | 100% (4/4) | +0,3070 | no disponible |
| 512 | 447 tokens | 100% (4/4) | +0,3031 | no disponible |
| 1.024 | 927 tokens | 100% (4/4) | +0,2779 | no disponible |
| 2.048 | 1.947 tokens | 100% (4/4) | +0,2454 | no disponible |
| 4.096 | 3.927 tokens | 100% (4/4) | +0,2198 | 5,72 GB |
| 8.192 | 7.947 tokens | 100% (4/4) | +0,1901 | 19,42 GB |

En el micro-benchmark propio de 4 tareas (9 modelos), la tabla incluida en la model card queda truncada en `BAAI/bge-m3` (568 M, 1024 d, 2,27 GB), por lo que los resultados completos del modelo local en esa comparativa no estan disponibles.

## Requisitos de hardware

- VRAM estimada en FP32: 5,72 GB con ventana de 4.096 tokens y 19,42 GB con 8.192 tokens, segun las mediciones en RTX 4090.
- Con ventana de 256-2.048 tokens el consumo de VRAM no se reporta en la model card, pero por el tamano del modelo (~404,6 M parametros en FP32) deberia situarse muy por debajo de los 5 GB.
- GPU recomendadas: RTX 4090 para ventanas largas; cualquier GPU CUDA con al menos 8 GB es suficiente para ventanas de 512-2.048 tokens; A100 y H100 quedan sobredimensionadas salvo para procesamiento por lotes.
- Ejecucion en CPU: el runner PyTorch funciona en CPU, aunque no se reportan latencias concretas.
- Opciones de despliegue: `ai-edge-litert` (limitado en CPU por `custom_call.RmsNorm`), el runner `gecko_infer.py` sobre PyTorch con CUDA o CPU. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada: 3,4 s para 50 consultas x 301 resumenes en el benchmark `mteb/scifact`, frente a 40,7 s del modelo en la nube.
- Footprint: 193,3 MB comprimido (zlib) y 268,5 MB en bruto para el `.tflite` INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento scifact (NDCG@10) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gecko ST5-Base local (este) | ~404,6 M | 256 (hasta 8.192 en PyTorch) | 88,92 | link-attribution | HuggingFace, local |
| Vertex text-multilingual-embedding-002 | no disponible | no disponible | 89,27 | comercial (API) | Cloud |
| gemini-embedding-001 (768 d) | no disponible | no disponible | no disponible | comercial (API) | Cloud |
| BAAI/bge-m3 | 568 M | no disponible | no disponible | no disponible | HuggingFace |

En el micro-benchmark de la model card los embedders de Gemini ocupan las primeras posiciones con puntuacion global de 0,9549 (`gemini-embedding-001`) y 0,9440 (`gemini-embedding-2`), frente a 0,9336 del modelo de Vertex AI; los datos completos del modelo local no aparecen en el fragmento disponible.

## Limitaciones y advertencias

- En alineacion bilingue estricta el modelo queda muy por detras de la API en la nube: 40,93% frente a 93,87% de Recall@1 en `tatoeba-bitext-mining`, y 48,03 frente a 82,27 en `sts17-crosslingual-sts`. No es recomendable para mineria de traducciones o recuperacion cross-lingual de alta precision.
- La ventana de 256 tokens es un limite de exportacion, no arquitectonico; para RAG se recomiendan 512 tokens y, para secciones largas, 1.024-2.048. Pasar de 2.048 implica un salto fuerte de VRAM (19,42 GB a 8.192 tokens).
- El `.tflite` original requiere implementar manualmente `custom_call.RmsNorm` o usar el runner PyTorch incluido; el runtime CPU estandar de LiteRT lo rechaza.
- La licencia `link-attribution` no es una licencia open source estandar: exige atribucion con enlace a `https://dejan.ai/link-attribution/`, y no se detallan en la ficha las condiciones para uso comercial. Conviene revisar los terminos antes de produccion.
- El origen de los pesos es un binario extraido del CDN de AICore de Google; no esta claro que la redistribucion y transformacion a PyTorch tenga autorizacion expresa de Google, por lo que existe riesgo legal.
- Riesgo de alucinacion no aplica en el mismo sentido que en modelos generativos, pero los embeddings pueden recuperar documentos con similitud alta y contenido incorrecto; se recomienda verificar en pipelines con un modelo generativo posterior.
- No se publican datos de sesgo ni evaluaciones por idioma mas alla de los conjuntos citados.
- El repo tiene 0 descargas y 1 like en el momento de la ficha; el soporte y mantenimiento de la implementacion PyTorch no estan garantizados.
- La tabla de benchmarks propios esta truncada en la model card, por lo que no se pueden verificar las posiciones completas del modelo frente a alternativas locales.

## Enlaces

- Hugging Face: https://huggingface.co/dejanai/google-gecko-embedder
- Articulo Gecko: https://arxiv.org/abs/2403.20327
- Licencia link-attribution: https://dejan.ai/link-attribution/
