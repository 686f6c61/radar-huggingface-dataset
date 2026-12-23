# IA0x00/codesage-embed-jina-v2-6l

## Resumen

`codesage-embed-jina-v2-6l` es un modelo de embeddings de código de 6 capas y 104 millones de parámetros, desarrollado por IA0x00 para búsqueda semántica de código dentro de la herramienta CodeSage. Se trata de un destilado del modelo `IA0x00/codesage-embed-jina-v2-12l` (12 capas, 161M de parámetros), a su vez derivado de `jinaai/jina-embeddings-v2-base-code`. El objetivo es reducir el coste de indexación de repositorios manteniendo prácticamente idéntica la calidad de recuperación.

El modelo se distribuye exclusivamente en formato ONNX (fp32 y fp16 para CUDA) y produce vectores de 768 dimensiones con pooling por media y normalización L2. En las mediciones publicadas por el autor, indexar un proyecto completo con `codesage index` tarda aproximadamente un 40 % menos que con el modelo de 12 capas, sin diferencias estadísticamente significativas en recall@10, MRR ni en la tasa de acierto del archivo correcto en primera posición.

Su relevancia práctica radica en que permite desplegar búsqueda semántica de código en GPU de consumo o incluso en entornos con recursos limitados, con una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 6 capas (destilado por selección de capas de un modelo de 12 capas) |
| Parametros totales | 104M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (truncado por CodeSage) |
| Tipos de cuantizacion | fp32 (ONNX) y fp16 (ONNX CUDA) |
| Idiomas soportados | No disponible (modelo orientado a código fuente; el tokenizer se hereda del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` fp32, 415 MB; `onnx/model_cuda_fp16.onnx` fp16, 207 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 6 capas que se obtiene seleccionando las capas 0, 1, 3, 6, 9 y 11 del modelo de 12 capas `codesage-embed-jina-v2-12l`. El grafo ONNX fp16 para CUDA contiene 6 nodos `MultiHeadAttention`, 6 `BiasSplitGelu` y 12 `SkipLayerNormalization`, con backbone en fp16 y pooling y normalización en fp32. Las entradas son `input_ids` y `attention_mask` (int64) y la salida son vectores de forma `[batch, 768]` con pooling por media y normalización L2.

El entrenamiento es una destilación sin etiquetas de relevancia: la función de pérdida es la distancia coseno entre los vectores del modelo de 6 capas y los del modelo de 12 capas, evaluada a 768, 384 y 256 dimensiones. Se utilizaron 193.843 fragmentos de código de 24 repositorios públicos junto con las consultas de búsqueda escritas para ellos, con aproximadamente cinco pasadas (un millón de fragmentos en total). Ocho repositorios adicionales se reservaron únicamente para elegir qué capas conservar. La fidelidad numérica respecto al modelo PyTorch original es alta: sobre 30 textos, el coseno mínimo fue de 0,9999999 en fp32 y de 0,9999994 en fp16.

## Capacidades

- Generación de embeddings de código para búsqueda semántica (pipeline `feature-extraction`).
- Recuperación de archivos y fragmentos de código relevantes a partir de consultas en lenguaje natural.
- Indexación de repositorios completos mediante `codesage index`, con cabecera `# <file_path>` en cada fragmento y truncado a 1.024 tokens.
- Consultas sin prefijo especial.
- Vectores de 768 dimensiones normalizados L2, aptos para similitud coseno y bases vectoriales.
- Compatibilidad con dos grafos ONNX: fp32 portable y fp16 para el execution provider CUDA de ONNX Runtime.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo puramente de embeddings.

## Casos de uso

- Búsqueda semántica en repositorios propios: indexar el código con `codesage index` y recuperar archivos relevantes para consultas en lenguaje natural, aprovechando que el modelo reproduce los resultados del de 12 capas con un 40 % menos de tiempo de indexación.
- Asistentes de desarrollo integrados en el IDE: alimentar un índice vectorial local para sugerir archivos y fragmentos durante la edición, con latencia baja en GPU de consumo (21,5 s para 16.449 fragmentos en una RTX 4080 Laptop).
- Revisión de código asistida: localizar implementaciones existentes de una función o patrón antes de proponer cambios, reduciendo duplicación en bases de código grandes.
- Documentación y onboarding de equipos: responder preguntas del tipo "dónde se gestiona la autenticación" devolviendo los archivos candidatos para que el desarrollador los inspeccione.
- Construcción de pipelines RAG sobre código: usar los embeddings como etapa de recuperación previa a un reranker (por ejemplo, `codesage-reranker-minilm-l6-header` o `codesage-reranker-modernbert-l22-header`) y a un LLM generador.
- Detección de código duplicado o similar: comparar embeddings de fragmentos entre repositorios para identificar clones o implementaciones equivalentes.
- Despliegue en entornos con recursos limitados: al ser un ONNX de 207 MB en fp16, puede ejecutarse en servidores sin GPU dedicada o en GPU de gama media, manteniendo la calidad de recuperación del modelo grande.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en CodeSage sobre 752 consultas en 16 repositorios públicos (dos por cada uno de C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript), ninguno presente en los datos de entrenamiento:

| Embedder | Reranker | recall@10 | MRR | Archivo correcto primero |
|---|---|---:|---:|---:|
| 12 capas | `codesage-reranker-minilm-l6-header` | 0,869 | 0,734 | 64,9 % |
| Este modelo | `codesage-reranker-minilm-l6-header` | 0,872 | 0,731 | 64,5 % |
| 12 capas | `codesage-reranker-modernbert-l22-header` | 0,887 | 0,769 | 68,6 % |
| Este modelo | `codesage-reranker-modernbert-l22-header` | 0,887 | 0,762 | 67,6 % |

Con el reranker MiniLM, los intervalos de confianza al 95 % de la diferencia incluyen cero en las tres métricas: recall@10 +0,003 [-0,011, +0,017], MRR -0,004 [-0,011, +0,004] y archivo correcto primero -0,4 puntos [-1,3, +0,5]. Sin reranker, sobre 160 consultas de ajuste en ocho repositorios públicos adicionales, el recall@10 fue de 0,807 frente a 0,820 y el MRR de 0,627 frente a 0,632.

Tiempo de indexación completa con `codesage index` en una NVIDIA L4 (media de dos ejecuciones):

| Proyecto | 12 capas | Este modelo |
|---|---:|---:|
| traefik/traefik | 41,6 s | 23,9 s |
| nushell/nushell | 55,2 s | 32,5 s |
| codeigniter4/CodeIgniter4 | 27,9 s | 16,8 s |

En una RTX 4080 Laptop GPU, los 16.449 fragmentos de nushell se procesaron en 21,5 s.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4 GB para el grafo fp32 (415 MB) y 0,2 GB para el fp16 (207 MB), más el overhead de activaciones y del batch, que no se detalla en la información disponible.
- GPU recomendadas: NVIDIA L4 (referencia de los benchmarks de indexación) y RTX 4080 Laptop (referencia de throughput). Cualquier GPU con soporte del execution provider CUDA de ONNX Runtime es apta para el grafo fp16.
- Cabe en GPU de consumo: sí, el grafo fp16 de 207 MB es holgadamente compatible con GPU consumer; también puede ejecutarse en CPU con el grafo fp32.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integrado en CodeSage mediante la sección `[embedding]` con `model = "IA0x00/codesage-embed-jina-v2-6l"` y `device = "gpu"`. No se documentan otros runtimes (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: 23,9 s para traefik/traefik, 32,5 s para nushell/nushell y 16,8 s para CodeIgniter4 en NVIDIA L4; 21,5 s para 16.449 fragmentos de nushell en RTX 4080 Laptop GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Licencia | Formato | Rendimiento en búsqueda de código |
|---|---|---|---|---|---|---|
| `IA0x00/codesage-embed-jina-v2-6l` (este) | 104M | 6 | 1.024 tokens | Apache 2.0 | ONNX fp32/fp16 | recall@10 0,872 con reranker MiniLM |
| `IA0x00/codesage-embed-jina-v2-12l` | 161M | 12 | 1.024 tokens | No disponible | No disponible | recall@10 0,869 con reranker MiniLM |
| `jinaai/jina-embeddings-v2-base-code` | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo de 6 capas iguala en la práctica al de 12 capas del que destila, con un 40 % menos de tiempo de indexación y aproximadamente un 35 % menos de parámetros.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto, no razona y no responde preguntas directamente.
- El contexto está limitado a 1.024 tokens por fragmento; archivos o funciones más largos se truncan.
- Los resultados de recuperación se han medido en repositorios públicos de ocho lenguajes (C, C++, Go, JavaScript, PHP, Python, Rust y TypeScript); el comportamiento en otros lenguajes o en código propietario no está documentado.
- Sin reranker, la calidad cae de forma apreciable (recall@10 de 0,807 frente a 0,872 con reranker MiniLM), por lo que en producción conviene combinar el embedder con un reranker.
- El modelo se entrenó con pérdida de destilación sin etiquetas de relevancia, por lo que hereda los sesgos y limitaciones del modelo de 12 capas y, en última instancia, de `jina-embeddings-v2-base-code`.
- No se han publicado evaluaciones de sesgo, robustez ante código ofuscado o comportamiento multilingüe en lenguaje natural.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (24 repositorios públicos) deben revisarse si se requiere trazabilidad completa de licencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IA0x00/codesage-embed-jina-v2-6l
- Modelo base (12 capas): https://huggingface.co/IA0x00/codesage-embed-jina-v2-12l
- Modelo original Jina: https://huggingface.co/jinaai/jina-embeddings-v2-base-code
- Repositorio CodeSage: https://github.com/iliaal/codesage
