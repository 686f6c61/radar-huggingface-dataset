# alphaedge-ai/Qwen3-Embedding-war-32768

## Resumen

Qwen3-Embedding-war-32768 es un modelo de embeddings de texto derivado de Qwen/Qwen3-Embedding-0.6B, publicado por alphaedge-ai. Se trata de una version "trimmed" (podada) del modelo original en la que se ha reducido el vocabulario del tokenizador para optimizarlo en el idioma waray (war), pasando de 151.669 tokens a 30.126 tokens. El resultado es un modelo un 20,89% mas pequeno en parametros (471.316.480 frente a 595.776.512) con una huella de memoria notablemente inferior.

El modelo conserva la arquitectura y el pipeline de sentence-transformers del original, por lo que se utiliza para generar embeddings de frases y documentos y calcular similitud semantica (pipeline sentence-similarity). Esta pensado para tareas de recuperacion y ranking en waray, y segun la model card deberia rendir de forma similar al original en ese idioma, aunque puede degradarse en otros idiomas al haberse eliminado tokens poco frecuentes en el corpus de mineria.

La relevancia actual radica en que el trimming de vocabulario permite desplegar modelos de embeddings de forma mas economica en idiomas de bajos recursos, reduciendo el tamano del repositorio a 0,9 GB y facilitando su uso en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings basado en Qwen3-Embedding-0.6B) |
| Parametros totales | 471.316.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | waray (war) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-0.6B, un modelo de embeddings de la familia Qwen3, y aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". El proceso consiste en reducir el vocabulario del tokenizador eliminando los tokens no utilizados en el idioma objetivo. Para ello se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming en waray, que contenian 28.665 tokens distintos. Todos ellos se conservaron junto con los tokens especiales del modelo, los 256 tokens base a nivel de byte y los tokens de merge BPE intermedios necesarios, dando un total de 30.126 tokens.

La reduccion del vocabulario es del 80,14% (de 151.669 a 30.126 tokens) y la reduccion de parametros del 20,89% (de 595.776.512 a 471.316.480). No se dispone de informacion sobre el numero de tokens de entrenamiento adicionales, la composicion del dataset de entrenamiento ni sobre si se aplico RLHF, DPO u otras tecnicas de ajuste. El modelo base Qwen3-Embedding se describe en el paper arXiv:2506.05176.

## Capacidades

- Generacion de embeddings de texto para consultas y documentos (encode_query y encode_document).
- Calculo de similitud semantica entre consultas y documentos para ranking.
- Recuperacion de informacion y busqueda semantica en waray.
- Uso con la libreria sentence-transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Capacidades multilingues limitadas: el modelo esta optimizado para waray y puede rendir peor en otros idiomas.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento.

## Casos de uso

- Busqueda semantica en waray: el modelo genera embeddings de consultas y documentos para construir un indice vectorial y recuperar los fragmentos mas relevantes. Es adecuado porque el vocabulario podado esta especializado en waray y reduce el coste de almacenamiento y computo.
- Sistemas de preguntas y respuestas sobre corpus en waray: se indexan documentos y se recuperan los pasajes mas similares a la pregunta del usuario antes de pasarlos a un modelo generador.
- Clasificacion y agrupacion de textos en waray: los embeddings permiten clusterizar noticias, comentarios o documentos por similitud tematica sin necesidad de etiquetas.
- Deduplicacion de contenido: se comparan embeddings de documentos para detectar duplicados o casi duplicados en un corpus en waray.
- Recomendacion de contenido: se calcula la similitud entre el perfil o la consulta del usuario y un catalogo de articulos para sugerir los mas afines.
- Filtrado de spam o moderacion: se comparan mensajes con embeddings de referencia de contenido no deseado para detectar similitud semantica.
- Construccion de RAG para idiomas de bajos recursos: al ser un modelo de 471 millones de parametros y 0,9 GB de repositorio, puede desplegarse en infraestructura modestia para pipelines de recuperacion aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 471 millones de parametros en precision completa (fp32) serian aproximadamente 1,9 GB, y en fp16/bf16 alrededor de 0,95 GB, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: no disponible; por tamano, cabe en GPU consumer como RTX 3060, RTX 4070 o RTX 4090, y en GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libre, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-war-32768 | 471.316.480 | no disponible | war | Apache 2.0 | Hugging Face (alphaedge-ai) |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | no disponible | multilingue | Apache 2.0 | Hugging Face (Qwen) |
| Otros modelos trimmed de Qwen3-Embedding | no disponible | no disponible | segun idioma | Apache 2.0 | no disponible |

El modelo comparado mas directo es su base Qwen/Qwen3-Embedding-0.6B: el trimmed tiene un 20,89% menos de parametros y un vocabulario un 80,14% menor, a cambio de perder cobertura en idiomas distintos del waray. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo esta optimizado unicamente para waray; puede rendir mal en otros idiomas porque se eliminaron tokens no frecuentes en el corpus de mineria.
- El nombre del repositorio indica 32768, pero el vocabulario real es de 30.126 tokens; hay que tenerlo en cuenta al integrarlo.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperacion depende de la similitud calculada y puede verse afectada por la poda del vocabulario.
- No se han publicado benchmarks que confirmen el rendimiento tras el trimming.
- No se dispone de informacion sobre la longitud de contexto soportada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-Embedding-0.6B.
- El modelo tiene muy pocas descargas (38) y ningun like, por lo que su validacion en produccion es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-war-32768
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Qwen3 Embedding: https://arxiv.org/abs/2506.05176
