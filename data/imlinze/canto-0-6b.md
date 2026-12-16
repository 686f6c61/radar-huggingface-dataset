# ImLinze/Canto-0.6B

## Resumen

Canto-0.6B es un modelo compacto de recuperación de código y reranking listwise, desarrollado por ImLinze (publicado también bajo la organización ModaLeap) y afinado a partir de Qwen/Qwen3-Embedding-0.6B. Su propósito es cubrir búsqueda semántica de código a escala de repositorio, generación aumentada por recuperación (Code RAG) y despliegue local en dispositivos, con soporte bilingüe inglés-chino y representaciones alineadas entre ambos idiomas.

Se distribuye como un único checkpoint con pesos completos para PyTorch (BF16, ~1,33 GB) y para Apple Silicon en MLX 8 bits (~810 MB), junto con un servidor HTTP compatible con las APIs de OpenAI y Voyage/Cohere. Sobre una arquitectura Transformer bidireccional de 0,6B parámetros con pooling por media y contexto de 8.192 tokens, incorpora técnicas como Late Chunking a nivel de fichero completo, expansión de consultas mediante difusión enmascarada paralela en dos pasos, refinamiento geodésico condicionado por el corpus y un reranker axial 2D con conciencia de grafo.

Su relevancia actual radica en que aborda dos problemas prácticos del Code RAG: la brecha entre consultas en lenguaje natural (especialmente en chino) y los identificadores reales del código fuente, y la desambiguación entre implementación ejecutable, documentación y tests, todo ello con una huella de memoria apta para portátiles Apple Silicon y GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (base Qwen3-Embedding-0.6B) con mean pooling y Late Chunking |
| Parametros totales | 640.800.087 (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 (PyTorch), 8-bit MLX (Apple Silicon) |
| Idiomas soportados | Inglés (en), chino (zh), código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch BF16 ~1,33 GB; MLX 8-bit ~810 MB); repositorio total 6,3 GB |
| Dimension de embedding | 1.024 (normalizado L2) |
| Pipeline | feature-extraction (embeddings y reranking) |
| Libreria | mlx (runtime Apple Silicon); compatible con transformers y SentenceTransformer |

## Arquitectura y entrenamiento

El backbone es un encoder Transformer bidireccional completo de 0,6B parámetros derivado de Qwen/Qwen3-Embedding-0.6B, con pooling por media y Late Chunking a nivel de fichero entero, lo que permite representar documentos largos sin fragmentarlos prematuramente. Para consultas técnicas no inglesas, un pase de difusión enmascarada paralela en dos pasos sintetiza anclas de identificadores en inglés deduplicadas directamente desde la cabeza de vocabulario compartida, sin parámetros adicionales; según la model card, esto aporta +13 puntos de Top-1 y +10,6 puntos de MRR en búsqueda de código en chino sobre datos reservados.

Sobre esa base se añaden dos componentes: un refinador ligero de flujo de coincidencia esférico (2,8 ms en Apple M4, menos de 2,5 ms en GPU) integrado mediante un solver ODE de Heun en dos pasos sobre la esfera unitaria, condicionado por la geometría de los candidatos recuperados y las relaciones del grafo del repositorio, que no requiere pases adicionales del backbone ni reindexado; y un reranker listwise axial 2D con conciencia de grafo que organiza los candidatos como una rejilla [K, L] en lugar de una secuencia concatenada, combinando atención bidireccional intra-candidato (hasta 768 tokens de consulta y 512-1.024 tokens por candidato) con atención axial cruzada sesgada por relaciones de fichero, directorio y grafo de llamadas. El reranker separa cabezas de ranking y de calibración de confianza, con AUROC de 0,9952 para detección de consultas sin respuesta y salida temprana adaptativa en dos etapas (74 % de salida en etapa 1 para consultas no respondibles).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings densos de código y texto con dimensión 1.024 normalizada L2.
- Recuperación semántica de código a escala de repositorio con contexto de 8.192 tokens y Late Chunking por fichero completo.
- Reranking listwise con conciencia de grafo (relaciones de fichero, directorio y grafo de llamadas).
- Expansión automática de consultas en chino mediante difusión enmascarada paralela para alinear con identificadores en inglés.
- Refinamiento de embeddings de consulta condicionado por el corpus recuperado (geodesic query refinement).
- Calibración de confianza [0, 1] con detección de consultas sin respuesta (answerability estimation).
- Reranking adaptativo en dos etapas con salida temprana.
- Desambiguación implementación frente a documentación y tests: prioriza código fuente ejecutable salvo que se pida documentación explícitamente.
- Bilingüe inglés-chino con alineación cross-lingual.
- Servidor HTTP integrado compatible con las APIs de OpenAI y Voyage/Cohere (endpoints /v1/embeddings, /v1/rerank, /v1/late-chunks).
- Compatibilidad con AutoModel, SentenceTransformer y runtime MLX 8 bits para Apple Silicon.
- No es un modelo generativo: no soporta tool calling, agentes ni generación de texto libre.

## Casos de uso

- Búsqueda semántica de código en repositorios grandes: indexar ficheros completos con Late Chunking y recuperar fragmentos relevantes para consultas en inglés o chino, usando el contexto de 8.192 tokens para capturar ficheros largos sin perder coherencia.
- Code RAG para asistentes de programación: servir embeddings y reranking a través del endpoint /v1/embeddings y /v1/rerank para alimentar pipelines de generación aumentada con contexto de código real del repositorio.
- Despliegue local en portátiles Apple Silicon: el runtime MLX 8 bits (~810 MB) permite ejecutar búsqueda y reranking en un Mac sin GPU dedicada, con paridad coseno superior a 0,9997 frente a fp32.
- Detección de consultas sin respuesta: la cabeza de calibración (AUROC 0,9952) permite filtrar preguntas que no tienen cobertura en el corpus antes de invocar un modelo generativo, reduciendo alucinaciones aguas abajo.
- Desambiguación en pipelines de documentación técnica: priorizar implementaciones sobre README y tests cuando la consulta pide código, y recuperar documentación cuando se solicita explícitamente.
- Refinamiento de consultas en chino para búsqueda cross-lingual: expandir consultas técnicas en chino con anclas de identificadores en inglés antes de la recuperación, sin coste de parámetros adicionales.
- Reranking con grafo de repositorio en herramientas de análisis estático: usar las relaciones de fichero, directorio y grafo de llamadas para ordenar candidatos en función de su contexto estructural.
- Servidor local compatible con APIs de terceros: sustituir servicios de embeddings o reranking en desarrollo mediante el servidor HTTP integrado con endpoints compatibles con OpenAI y Voyage/Cohere.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card menciona métricas internas sobre datos reservados: +13 puntos de Top-1 y +10,6 puntos de MRR en búsqueda de código en chino con expansión de anclas; AUROC de 0,9952 en detección de consultas sin respuesta; 100 % de precisión Top-1 en fuente ejecutable con 0 % de errores de ranking hacia tests o documentación en consultas EN/ZH reservadas; 2/2 Top-1 en recuperación de documentación cuando se solicita; 74 % de salida temprana en etapa 1 para consultas no respondibles; y paridad coseno superior a 0,9997 entre MLX 8 bits y fp32. No se proporcionan comparaciones numéricas frente a modelos de referencia en dichos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,33 GB en BF16 (PyTorch); ~810 MB en MLX 8 bits.
- GPUs recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para BF16; funciona en CUDA, MPS y CPU.
- Cabe en GPUs de consumo: sí, en cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) e incluso en CPU.
- Despliegue en Apple Silicon: runtime MLX 8 bits nativo, sin dependencia de PyTorch.
- Opciones de despliegue: AutoModel de transformers con trust_remote_code, SentenceTransformer, servidor HTTP integrado (serve_canto.py) compatible con OpenAI y Voyage/Cohere, y runtime MLX.
- Latencia: el refinador de consulta tarda 2,8 ms en Apple M4 y menos de 2,5 ms en GPU según la model card. No se proporcionan cifras de throughput de indexación o reranking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Notas |
|---|---|---|---|---|---|
| Canto-0.6B | ~0,6B | 8.192 | 1.024 | Apache 2.0 | Recuperación y reranking de código bilingüe EN/ZH, MLX 8 bits, refinamiento geodésico y reranker con grafo |
| Qwen3-Embedding-0.6B | ~0,6B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Modelo base del que deriva Canto; embeddings generales, sin componentes específicos de código ni reranker listwise |
| Alternativas de embeddings de código de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo de embeddings y reranking, no un generador: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Cobertura lingüística limitada a inglés, chino y código; el rendimiento en otros idiomas no está documentado.
- Las métricas declaradas en la model card se refieren a conjuntos reservados internos y no están respaldadas por benchmarks públicos comparables.
- La expansión de anclas y el refinamiento geodésico introducen pasos adicionales en el pipeline que deben integrarse correctamente en producción.
- El reranker asume disponibilidad de relaciones de grafo (fichero, directorio, grafo de llamadas); sin esa información, su ventaja frente a un reranker plano puede reducirse.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Embedding-0.6B debe verificarse por separado si se redistribuye.
- El runtime MLX 8 bits está orientado a Apple Silicon; en otras plataformas debe usarse la ruta PyTorch.
- El repositorio ocupa 6,3 GB en total, aunque los pesos individuales son mucho menores; conviene descargar solo los ficheros necesarios.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica al no ser generativo), pero la calidad de la recuperación depende de la indexación y del corpus.

## Enlaces

- Hugging Face: https://huggingface.co/ImLinze/Canto-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper referenciado en tags (arXiv:2506.05176): https://arxiv.org/abs/2506.05176
- Repositorio alternativo mencionado en la model card (ModaLeap/Canto-0.6B): https://huggingface.co/ModaLeap/Canto-0.6B
