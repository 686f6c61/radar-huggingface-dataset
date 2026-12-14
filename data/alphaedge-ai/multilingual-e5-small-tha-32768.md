# alphaedge-ai/multilingual-e5-small-tha-32768

## Resumen

multilingual-e5-small-tha-32768 es un modelo de embeddings de frases (sentence-transformers) derivado de intfloat/multilingual-e5-small, publicado por alphaedge-ai. Se trata de una version "trimmed" (podada) del modelo original en la que se ha reducido el vocabulario de 250.037 a 32.768 tokens para optimizarlo al tailandes, lo que reduce el numero de parametros un 70,91% (de 117.653.760 a 34.222.464) y el tamano del repositorio a unos 0,1 GB.

El modelo mantiene la arquitectura BERT del original y la funcionalidad de similitud semantica, pero pierde cobertura en el resto de idiomas porque los tokens poco frecuentes en tailandes fueron eliminados del vocabulario. Es relevante para despliegues de recuperacion de informacion (RAG), busqueda semantica y clustering de documentos en tailandes donde el ahorro de memoria y el coste de inferencia son criticos.

La poda se realizo mediante la tecnica de trimming descrita por Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens conservar. La licencia es MIT y el modelo se distribuye en formato safetensors compatible con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, derivado de intfloat/multilingual-e5-small) |
| Parametros totales | 34.222.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar de sentence-transformers) |
| Idiomas soportados | tailandes (th); cobertura residual en otros idiomas muy reducida por la poda de vocabulario |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embeddings | no disponible |
| Vocabulario | 32.768 tokens (frente a 250.037 del original) |
| Tamano del repositorio | 0,1 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT heredado de multilingual-e5-small, que a su vez se entrena con objetivos de contraste para generar embeddings de frases utiles en recuperacion y similitud semantica. La innovacion principal de esta variante no esta en el entrenamiento sino en la compresion: se aplica la tecnica de trimming, que elimina del vocabulario los tokens con baja frecuencia en el corpus objetivo y recorta las matrices de embedding correspondientes, reduciendo el numero de parametros sin reentrenar el resto de la red.

Para seleccionar los tokens se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming en tailandes. El resultado es un vocabulario de 32.768 tokens (reduccion del 86,89%) y un modelo un 70,91% mas pequeno. No se documentan fases adicionales de RLHF, DPO ni fine-tuning especifico mas alla del proceso de poda; el autor indica que el rendimiento deberia ser similar al original en tailandes, aunque puede degradarse en otros idiomas.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion densa.
- Codificacion separada de consultas y documentos (encode_query / encode_document) segun el esquema E5.
- Busqueda semantica y ranking de fragmentos de texto en tailandes.
- Clustering y deduplicacion de documentos en tailandes.
- Soporte de tool calling / function calling: no disponible (modelo de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas; el vocabulario podado reduce drasticamente la cobertura fuera del tailandes.
- Capacidad especial: huella de memoria reducida (~0,1 GB) que facilita el despliegue en entornos con recursos limitados.

## Casos de uso

- Recuperacion aumentada por generacion (RAG) en tailandes: el modelo indexa fragmentos de documentacion y recupera los mas relevantes para una consulta, con un coste de memoria muy inferior al del e5-small completo.
- Busqueda semantica en sitios web o aplicaciones tailandesas: permite ordenar resultados por similitud semantica en lugar de coincidencia exacta de palabras.
- Deduplicacion de corpus tailandeses: calcular embeddings de cada documento y agrupar por similitud para eliminar contenido repetido antes del entrenamiento de otros modelos.
- Clasificacion y etiquetado de tickets de soporte: agrupar consultas de clientes por tematica usando similitud de embeddings, con inferencia barata en CPU o GPU pequena.
- Moderacion de contenido: comparar mensajes entrantes con embeddings de referencia de categorias prohibidas para detectar proximidad semantica.
- Sistemas de recomendacion de articulos o productos: generar embeddings de catalogo y de historial de usuario para recuperar items afines en tailandes.
- Despliegue en edge o entornos con poca VRAM: al ocupar ~0,1 GB, puede servirse junto a otros modelos en la misma GPU o incluso en CPU con latencia aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 (~0,14 GB de pesos) y aun menor en fp16; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100); tambien viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en Raspberry Pi con cuantizacion.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag endpoints_compatible), Hugging Face Inference Endpoints, ONNX Runtime y llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (~34 M de parametros) se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-tha-32768 | 34,2 M | 32.768 | th (residual otros) | MIT | no disponible |
| intfloat/multilingual-e5-small (original) | 117,7 M | 250.037 | multilingue (incluye th) | MIT | no disponible |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingue | MIT | no disponible |
| BAAI/bge-m3 | no disponible | no disponible | multilingue | MIT | no disponible |

La ventaja del modelo podado es el ahorro de ~71% de parametros y de memoria frente al e5-small original, a cambio de perder cobertura multilingue. Frente a alternativas multilingues como bge-m3, el modelo podado es mucho mas ligero pero solo util en tailandes.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens poco frecuentes en tailandes; el rendimiento en otros idiomas puede degradarse severamente respecto al e5-small original.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings), pero la similitud semantica puede producir rankings erroneos en dominios muy especializados.
- No se han publicado benchmarks que confirmen la equivalencia de rendimiento con el original en tailandes; el autor solo afirma que "deberia" comportarse de forma similar.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minado.
- El modelo no es generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Al ser un derivado con pocas descargas (31) y sin likes, la validacion comunitaria es practicamente nula; conviene evaluarlo en el dominio concreto antes de produccion.
- No se documenta la longitud maxima de secuencia soportada, dato critico para trocear documentos en RAG.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-tha-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
