# Horizon-Labs/multilingual-embedding-base

## Resumen

Horizon-Labs/multilingual-embedding-base es un modelo de embeddings multilingues de 308 millones de parametros disenado para tareas de similitud oracional y recuperacion de informacion. Se obtiene por destilacion de BAAI/bge-m3 (568M) sobre la arquitectura mmBERT-base de la Universidad Johns Hopkins, y produce vectores densos de 1024 dimensiones en el mismo espacio vectorial que bge-m3.

Su relevancia principal es que permite reutilizar indices ya construidos con bge-m3 mientras se reduce a la mitad el tamano del modelo y se acelera la codificacion de consultas, incluso en CPU o en el navegador mediante transformers.js. Cubre alrededor de 90 idiomas, utiliza licencia Apache-2.0 y se distribuye con pesos safetensors, ONNX y una version cuantizada int8 de 642 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base, familia ModernBERT) |
| Parametros totales | 306.939.648 (308M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (`onnx/model_quantized.onnx`, 642 MB), q8 para transformers.js, fp32 |
| Idiomas soportados | ~90 (en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, bg, sv, da, no, fi, hu, el, tr, ar, he, fa, ur, hi, bn, ta, te, mr, zh, ja, ko, vi, th, id, ms, sw, af, am, hy, az, eu, ka, kk, km, entre otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimension del embedding | 1024 (L2-normalizado) |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamano del repositorio | 3.1 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT adaptado a multilingue por la Universidad Johns Hopkins, y se destila a partir de BAAI/bge-m3 como profesor. El resultado es un encoder de 308M de parametros que genera embeddings densos de 1024 dimensiones en el espacio vectorial de bge-m3, lo que permite mezclar consultas codificadas con este modelo con pasajes ya indexados por bge-m3.

Los datos de entrenamiento provienen de HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb. La model card menciona que el entrenamiento incluye destilacion desde bge-m3, pero el detalle completo del proceso (numero de tokens, composicion del dataset, metodos de alineacion) no esta disponible en la informacion proporcionada. La model card reporta una auditoria de solapamiento train/test de noviembre de 2026 sobre 3.301 items de evaluacion, con un 0,1% de solapamiento (2 items) y ningun caso casi literal.

## Capacidades

- Generacion de embeddings de frases y pasajes en unos 90 idiomas.
- Similitud semantica y busqueda semantica (pipeline sentence-similarity).
- Recuperacion aumentada por generacion (RAG) sobre corpus multilingues.
- Reutilizacion directa de indices bge-m3 existentes: las consultas codificadas con este modelo son compatibles con vectores de pasaje de bge-m3.
- Normalizacion L2 integrada: la similitud coseno equivale al producto escalar; no requiere prefijos de consulta o pasaje.
- Ejecucion en CPU y en navegador mediante ONNX y transformers.js.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes ni generacion de texto (es un modelo de extraccion de caracteristicas, no generativo).

## Casos de uso

- Busqueda semantica multilingue: indexar documentos en cualquiera de los ~90 idiomas soportados y recuperar por similitud coseno de vectores de 1024 dimensiones.
- Migracion con coste reducido de indices bge-m3: si ya hay un indice generado con BAAI/bge-m3, se puede codificar unicamente las consultas con este modelo y mantener los pasajes existentes, con una perdida minima (nDCG@10 de 0,817 frente a 0,821).
- RAG en aplicaciones web del lado del cliente: con ONNX int8 (642 MB) y transformers.js, se puede generar embeddings de consulta directamente en el navegador sin servidor.
- Agrupamiento y deduplicacion de documentos multilingues: los vectores normalizados permiten clustering por similitud coseno sobre corpus con contenido en varios idiomas.
- Sistemas de recomendacion o re-ranking: dado un conjunto de candidatos, ordenarlos por similitud semantica con la consulta, con rendimiento medido en los benchmarks de la model card.
- Moderacion o clasificacion por similitud: comparar textos entrantes contra un conjunto de referencia de casos conocidos usando productos escalares.
- Codificacion de consultas en entornos con recursos limitados: en despliegues donde el presupuesto de CPU o memoria impide ejecutar bge-m3 (568M), este modelo ofrece la mitad de tamano con resultados cercanos.

## Benchmarks y rendimiento

Resultados de nDCG@10 para re-ranking sobre listas de candidatos (MTEB; MIRACL con 60 consultas y 100 candidatos por idioma; Wikipedia con 60 consultas y 9 candidatos por idioma):

| Modelo | MIRACL (18 idiomas) | Wikipedia (16 idiomas) | Otros (6 conjuntos) | Media | Nota |
|---|---|---|---|---|---|
| Este modelo (308M) | 0,753 | 0,934 | 0,777 | 0,821 | consultas y pasajes con este modelo |
| Este modelo -> indice bge-m3 (308M) | 0,742 | 0,934 | 0,774 | 0,817 | consultas con este modelo, pasajes con bge-m3 |
| Horizon-Labs/multilingual-embedding-small (141M) | 0,750 | 0,935 | 0,768 | 0,818 | |
| BAAI/bge-m3 (568M) | 0,797 | 0,927 | 0,788 | 0,837 | profesor |
| intfloat/multilingual-e5-small (118M) | 0,721 | 0,915 | 0,776 | 0,804 | |
| intfloat/multilingual-e5-base (278M) | 0,736 | 0,918 | 0,775 | 0,810 | |
| paraphrase-multilingual-MiniLM-L12-v2 (118M) | 0,387 | 0,837 | 0,687 | 0,637 | |
| all-MiniLM-L6-v2 (23M) | 0,172 | 0,720 | 0,621 | 0,504 | ingles |

La media sobre dos semillas de entrenamiento es de 0,822 para este modelo con embeddings propios y 0,816 frente a un indice bge-m3. Se trata de un test de re-ranking sobre listas de candidatos dadas, no de recuperacion sobre corpus completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 308M de parametros en fp32 son aproximadamente 1,2 GB de pesos; en int8 (ONNX cuantizado de 642 MB) se reduce a menos de 1 GB.
- GPU recomendadas: al ser un encoder de 308M, cabe en GPUs consumer como RTX 4090, RTX 3090 o inferiores; tambien funciona en CPU.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo y la disponibilidad de un ONNX int8 de 642 MB.
- Opciones de despliegue: sentence-transformers (Python), ONNX Runtime, transformers.js (navegador), text-embeddings-inference, endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. La model card destaca la codificacion barata de consultas en CPU o navegador como ventaja principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media nDCG@10 (re-ranking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-embedding-base | 308M | no disponible | 0,821 (0,817 contra indice bge-m3) | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| BAAI/bge-m3 | 568M | no disponible | 0,837 | MIT (segun modelo original; no disponible en esta ficha) | Hugging Face |
| Horizon-Labs/multilingual-embedding-small | 141M | no disponible | 0,818 | Apache-2.0 | Hugging Face |
| intfloat/multilingual-e5-base | 278M | no disponible | 0,810 | MIT (segun modelo original; no disponible en esta ficha) | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La evaluacion publicada es de re-ranking sobre listas de candidatos conocidas, no de recuperacion sobre corpus completos; el rendimiento en busqueda real puede diferir.
- La longitud de contexto no esta documentada en la informacion disponible; textos largos pueden truncarse.
- Compatibilidad con indices bge-m3 limitada a vectores densos normalizados de 1024 dimensiones; no cubre los modos sparse o multi-vector de bge-m3.
- Aunque la licencia es Apache-2.0, conviene revisar si el modelo derivado de mmBERT-base hereda alguna restriccion adicional del modelo base.
- Como todo modelo de embeddings, puede reflejar sesgos presentes en los corpus de entrenamiento (fineweb-2 y fineweb) y en la destilacion desde bge-m3.
- El modelo tiene pocas descargas (180) y ningun like en el momento de la consulta, lo que indica una adopcion limitada; conviene validar en el caso de uso concreto antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-embedding-base
- Modelo pequeno: https://huggingface.co/Horizon-Labs/multilingual-embedding-small
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Profesor bge-m3: https://huggingface.co/BAAI/bge-m3
- Leaderboard de re-ranking multilingue: https://huggingface.co/spaces/Horizon-Labs/multilingual-retrieval-leaderboard
- Repositorio con codigo de auditoria: https://github.com/horizon-ai-labs/agent-io-guards
