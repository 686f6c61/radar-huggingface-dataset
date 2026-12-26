# IA0x00/codesage-embed-jina-v2-6l

## Resumen

`codesage-embed-jina-v2-6l` es un modelo de embeddings para busqueda semantica de codigo desarrollado por IA0x00, pensado como destilacion ligera del modelo `IA0x00/codesage-embed-jina-v2-12l` (161M de parametros, derivado a su vez de `jinaai/jina-embeddings-v2-base-code`). La variante de 6 capas conserva 104M de parametros y genera vectores L2-normalizados de 768 dimensiones mediante mean pooling, con un grafo ONNX en fp32 y otro en fp16 para el execution provider CUDA de ONNX Runtime.

Su proposito practico es reducir el coste de indexado de proyectos en la herramienta CodeSage: segun las mediciones del autor, indexa un proyecto en aproximadamente el 60% del tiempo que necesita el modelo de 12 capas, con una calidad de recuperacion equivalente en recall@10 y ligeramente inferior en MRR y en la tasa de aparicion del archivo correcto en primera posicion. Es relevante porque demuestra una tecnica de destilacion por coseno sin etiquetas de relevancia que permite comprimir modelos de embeddings de codigo manteniendo el comportamiento en busqueda semantica.

El modelo se publica el 23 de diciembre de 2026 bajo licencia Apache 2.0, con pesos en ONNX y sin datos de idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas derivado de jina-embeddings-v2-base-code (base del modelo de 12 capas) |
| Parametros totales | 104M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (entradas truncadas por CodeSage) |
| Tipos de cuantizacion | fp32 (grafo ONNX portable) y fp16 (grafo ONNX para CUDA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` de 415 MB y `onnx/model_cuda_fp16.onnx` de 207 MB), mas `tokenizer.json` |

Especificaciones adicionales: dimension de embedding de 768, pooling por media con normalizacion L2 por defecto, entradas `input_ids` y `attention_mask` de tipo int64, salida `[batch, 768]`, grafo fp16 con 6 `MultiHeadAttention`, 6 `BiasSplitGelu`, 12 `SkipLayerNormalization` y backbone en fp16 con pooling y normalizacion en fp32.

## Arquitectura y entrenamiento

El modelo parte de las capas 0, 1, 3, 6, 9 y 11 del modelo de 12 capas `IA0x00/codesage-embed-jina-v2-12l` y se entrena para reproducir sus vectores. La funcion de perdida es la distancia coseno entre las salidas del modelo pequeno y las del modelo grande evaluada en 768, 384 y 256 dimensiones, sin necesidad de etiquetas de relevancia. Este esquema de destilacion multiescala permite conservar tanto la representacion final como las estructuras intermedias del embedding profesor.

El corpus de entrenamiento consta de 193.843 fragmentos de codigo procedentes de 24 repositorios publicos junto con las consultas de busqueda escritas para esos fragmentos; se realizan aproximadamente cinco pasadas, lo que supone alrededor de un millon de fragmentos procesados en total. Los repositorios de entrenamiento incluyen apache/brpc, astral-sh/ruff, babel/babel, caddyserver/caddy, cakephp/cakephp, eslint/eslint, etcd-io/etcd, facebook/folly, facebook/zstd, filamentphp/filament, nats-io/nats-server, nginx/nginx, prettier/prettier, prisma/prisma, pytest-dev/pytest, qdrant/qdrant, sqlalchemy/sqlalchemy, sveltejs/svelte, swoole/swoole-src, symfony/http-foundation, Textualize/rich, tokio-rs/tracing, valkey-io/valkey y vitejs/vite. Ocho repositorios adicionales (clap-rs/clap, doctrine/dbal, gofiber/fiber, google/flatbuffers, kysely-org/kysely, nodejs/undici, phpredis/phpredis y scrapy/scrapy) se usaron unicamente para seleccionar las capas.

La fidelidad numerica frente al modelo de PyTorch sobre 30 textos es alta: el coseno minimo observado fue de 0,9999999 en fp32 y de 0,9999994 en fp16. El script de exportacion `bench/embedder_distill/export_jina_onnx.py` del repositorio CodeSage genera ambos grafos desde los pesos de PyTorch.

## Capacidades

- Extraccion de caracteristicas: genera embeddings densos de 768 dimensiones con pooling por media y normalizacion L2 a partir de `input_ids` y `attention_mask`.
- Busqueda semantica de codigo: comparable al modelo de 12 capas en recuperacion de archivos relevantes (recall@10, MRR y aciertos en primera posicion) cuando se evalua dentro del pipeline de CodeSage con rerankers MiniLM y ModernBERT.
- Indexado de proyectos completos: procesa repositorios divididos en fragmentos con cabecera `# <file_path>`, truncando cada entrada a 1.024 tokens; las consultas no requieren prefijo.
- Compatibilidad con ONNX Runtime en CPU (grafo fp32) y GPU CUDA (grafo fp16).
- No dispone de generacion de texto, razonamiento, tool calling, soporte de agentes ni capacidades multimodales, al tratarse de un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en repositorios propios: indexar el codigo con `codesage index` usando este modelo como embedder y recuperar fragmentos relevantes para consultas en lenguaje natural, con una reduccion de aproximadamente el 40% en el tiempo de indexado frente al modelo de 12 capas.
- Integracion en herramientas de desarrollo tipo IDE o plugin de editor: servir embeddings locales en ONNX Runtime, en CPU o CUDA, para autocompletado contextual o busqueda de archivos por descripcion funcional.
- Indexado incremental de proyectos grandes: al ser un grafo ONNX de 415 MB en fp32 y 207 MB en fp16, es viable cargarlo en memoria junto al proceso de indexado y reindexar solo los fragmentos modificados.
- Reranking en pipelines de recuperacion en dos etapas: usar los embeddings para una primera fase de recuperacion y combinar con los rerankers de CodeSage (`codesage-reranker-minilm-l6-header` o `codesage-reranker-modernbert-l22-header`), escenario en el que el autor reporta recall@10 de 0,872 y 0,887 respectivamente.
- Clasificacion o agrupacion de fragmentos de codigo por similitud coseno, por ejemplo para detectar duplicados o construir clusters tematicos en un monorepo, aprovechando la normalizacion L2 de la salida.
- Evaluacion comparativa de politicas de indexado: el modelo permite medir el equilibrio entre calidad de recuperacion y tiempo de indexado en prototipos de busqueda interna, siempre que se valide con las consultas reales del proyecto.
- Despliegue en entornos sin GPU: gracias al grafo fp32 portable es posible ejecutar la inferencia en CPU con ONNX Runtime en portatiles o servidores sin acelerador.

## Benchmarks y rendimiento

Evaluacion en CodeSage sobre 752 consultas en 16 repositorios publicos (dos por cada uno de C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript), ninguno presente en los datos de entrenamiento:

| Embedder | Reranker | recall@10 | MRR | Archivo correcto primero |
|---|---|---:|---:|---:|
| 12 capas | `codesage-reranker-minilm-l6-header` | 0,869 | 0,734 | 64,9% |
| este modelo (6 capas) | `codesage-reranker-minilm-l6-header` | 0,872 | 0,731 | 64,5% |
| 12 capas | `codesage-reranker-modernbert-l22-header` | 0,887 | 0,769 | 68,6% |
| este modelo (6 capas) | `codesage-reranker-modernbert-l22-header` | 0,887 | 0,762 | 67,6% |

Con el reranker MiniLM, los intervalos de confianza al 95% de la diferencia sobre repositorios incluyen cero en las tres metricas: recall@10 +0,003 [-0,011, +0,017], MRR -0,004 [-0,011, +0,004] y archivo correcto primero -0,4 puntos [-1,3, +0,5]. Con el reranker ModernBERT: recall@10 0,000 [-0,013, +0,014], MRR -0,007 [-0,016, +0,003] y archivo correcto primero -1,1 puntos [-2,1, 0,0].

En proyectos de mayor tamano el comportamiento es desigual: en php-src (41.197 fragmentos), con el reranker ModernBERT y 297 consultas, recall@10 paso de 0,774 a 0,780; en una aplicacion PHP de mas de 40.000 fragmentos cayo de 0,754 a 0,654 (38 consultas: 5 peores y ninguna mejor), causa desconocida segun el autor. Sin reranker, sobre 160 consultas de ajuste en ocho repositorios publicos adicionales, recall@10 fue 0,807 frente a 0,820 y MRR 0,627 frente a 0,632.

Tiempos de indexado con `codesage index` en una NVIDIA L4 (media de dos ejecuciones):

| Proyecto | 12 capas | este modelo |
|---|---:|---:|
| traefik/traefik | 41,6 s | 23,9 s |
| nushell/nushell | 55,2 s | 32,5 s |
| codeigniter4/CodeIgniter4 | 27,9 s | 16,8 s |

En una RTX 4080 Laptop GPU, los 16.449 fragmentos de nushell se procesaron en 21,5 s.

## Requisitos de hardware

- VRAM estimada: alrededor de 415 MB para el grafo fp32 y aproximadamente 207 MB para el grafo fp16, mas el consumo de ONNX Runtime y el tamanio de lote; no se proporcionan cifras exactas de VRAM pico.
- GPU recomendadas: NVIDIA L4 y RTX 4080 Laptop GPU son las plataformas donde el autor ha medido el rendimiento; sirve cualquier GPU compatible con el execution provider CUDA de ONNX Runtime con soporte fp16.
- GPU de consumo: si cabe en GPU de consumo; se ha validado en RTX 4080 Laptop GPU y, por tamanio, es compatible con GPUs con al menos 1 GB de VRAM disponible.
- Despliegue: ONNX Runtime en CPU con `onnx/model.onnx` y en GPU CUDA con `onnx/model_cuda_fp16.onnx`; la integracion documentada es a traves de CodeSage, configurando `model = "IA0x00/codesage-embed-jina-v2-6l"` y `device = "gpu"` en la seccion `[embedding]`. No se documentan otros runtimes como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: indexado completo de traefik/traefik en 23,9 s, nushell/nushell en 32,5 s y CodeIgniter4 en 16,8 s sobre NVIDIA L4; 16.449 fragmentos de nushell en 21,5 s sobre RTX 4080 Laptop GPU. No se publican cifras de latencia por consulta individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall@10 (CodeSage, reranker ModernBERT) | MRR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `IA0x00/codesage-embed-jina-v2-6l` | 104M | 1.024 tokens | 0,887 | 0,762 | Apache 2.0 | ONNX en Hugging Face |
| `IA0x00/codesage-embed-jina-v2-12l` | 161M | 1.024 tokens | 0,887 | 0,769 | no disponible | Hugging Face |
| `jinaai/jina-embeddings-v2-base-code` | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `codesage-reranker-minilm-l6-header` | no disponible | no disponible | se usa como reranker en el pipeline, no como embedder | no disponible | no disponible | no disponible |
| `codesage-reranker-modernbert-l22-header` | no disponible | no disponible | se usa como reranker en el pipeline, no como embedder | no disponible | no disponible | no disponible |

La comparativa directa disponible es con el modelo profesor de 12 capas: mismo recall@10 (0,887 frente a 0,887), MRR ligeramente inferior (0,762 frente a 0,769) y tasa de archivo correcto primero inferior (67,6% frente a 68,6%), a cambio de un tiempo de indexado aproximadamente un 40% menor. No se han facilitado datos de rendimiento de los rerankers ni de `jinaai/jina-embeddings-v2-base-code` como modelos independientes.

## Limitaciones y advertencias

- Riesgo de degradacion en proyectos grandes: en una aplicacion PHP de mas de 40.000 fragmentos el recall@10 cayo de 0,754 a 0,654 frente al modelo de 12 capas (38 consultas, 5 peores, ninguna mejor), con causa desconocida; el autor recomienda comparar ambos modelos con las consultas propias antes de usar la variante de 6 capas en proyectos grandes.
- Evaluacion limitada: los resultados publicados se basan en 752 consultas sobre 16 repositorios de entre 8 lenguajes y en 160 consultas adicionales de ajuste; no hay datos de rendimiento fuera de ese conjunto ni en lenguajes distintos de los evaluados (C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript).
- Contexto truncado a 1.024 tokens: los fragmentos que superen esa longitud se recortan, lo que puede perder informacion en archivos con funciones o clases extensas.
- Formato de entrada especifico: las consultas y los fragmentos deben prepararse segun las convenciones de CodeSage (cabecera `# <file_path>` en los fragmentos, sin prefijo en las consultas); usar otro formato puede degradar la calidad.
- Idiomas soportados: no declarados en la ficha del modelo, por lo que no hay garantia documental de cobertura multilingue mas alla del codigo fuente de los lenguajes evaluados.
- Sin capacidades generativas: el modelo no puede responder preguntas ni razonar; solo produce vectores, y requiere un sistema de recuperacion o un reranker adicional para completar la busqueda.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y aviso de licencia; aun asi debe revisarse la licencia del modelo base `jinaai/jina-embeddings-v2-base-code` antes de un despliegue comercial.
- Sesgos y alucinacion: no hay informacion sobre sesgos evaluados; al tratarse de un modelo de embeddings, el riesgo de alucinacion se traslada al sistema que interprete los resultados de la busqueda.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IA0x00/codesage-embed-jina-v2-6l
- Modelo base (12 capas): https://huggingface.co/IA0x00/codesage-embed-jina-v2-12l
- Modelo original de embeddings de codigo de Jina: https://huggingface.co/jinaai/jina-embeddings-v2-base-code
- Repositorio CodeSage: https://github.com/iliaal/codesage
