# ModaLeap/Canto-0.6B

## Resumen

Canto-0.6B es un modelo compacto de recuperación de código y reranking listwise desarrollado por ModaLeap, afinado a partir de Qwen3-Embedding-0.6B. Está diseñado específicamente para búsqueda semántica de código a nivel de repositorio, pipelines de Code RAG y despliegue local en dispositivos, e incluye pesos unificados tanto para PyTorch como para Apple Silicon mediante MLX en 8 bits. El modelo resuelve el problema de recuperar implementaciones reales de código fuente frente a distracciones como documentación o tests, algo crítico en asistentes de programación y sistemas de recuperación aumentada.

La arquitectura parte de un encoder bidireccional completo de 0.6B parámetros con pooling por media, entrenado con difusión discreta enmascarada, lo que le permite un contexto nativo de 8.192 tokens y la técnica de Late Chunking para archivos completos. Incorpora además un refinador de consultas basado en flujo rectificado esférico (Spherical Rectified Flow) que opera en el espacio tangente de la hiperesfera unitaria, y un mecanismo de reranking listwise de una sola pasada que comparte el mismo backbone.

Su relevancia actual radica en que ofrece un rendimiento competitivo frente a modelos mucho mayores en benchmarks de recuperación de código, con un tamaño que permite ejecución local en hardware de consumo y en Apple Silicon sin dependencia de PyTorch. La licencia Apache 2.0 facilita su adopción en entornos comerciales y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional con difusión discreta enmascarada, pooling por media y Late Chunking |
| Parametros totales | 633.159.169 (~0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 (PyTorch) y 8-bit MLX (Apple Silicon) |
| Idiomas soportados | en, zh, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch BF16 y MLX 8-bit) |
| Dimension de embedding | 1.024 (normalizado L2) |
| Tamano del paquete PyTorch | ~1,30 GB (BF16) |
| Tamano del paquete MLX | ~742 MB (8-bit) |
| Libreria | mlx |

## Arquitectura y entrenamiento

Canto-0.6B se construye sobre Qwen3-Embedding-0.6B como modelo base, al que se aplica un afinamiento específico para recuperación de código. El backbone es un encoder bidireccional completo de 0.6B parámetros con pooling por media, entrenado mediante difusión discreta enmascarada que incluye denoising de código fuente condicionado por consulta. Esta técnica habilita el contexto nativo de 8.192 tokens y permite la estrategia de Late Chunking, que procesa archivos completos sin truncar la información contextual del repositorio.

Una innovación destacable es el refinador de consultas basado en Spherical Rectified Flow: un refinador geodésico ligero que opera en el espacio tangente de la hiperesfera unitaria S^(d-1), con un solver de Heun de 2 pasos que consume aproximadamente 3,7 ms en un Apple M4. Este refinador agudiza las representaciones de consulta en tiempo de inferencia sin pasadas adicionales por el backbone ni reconstrucción del índice. El modelo también incorpora un reranking listwise de una sola pasada que atiende conjuntamente a `[Query | Candidate 1 .. K]` en un único forward bidireccional, con preservación de contexto largo cabeza-cola y gating residual consciente de cobertura. Durante el entrenamiento se distingue explícitamente entre implementaciones reales de código fuente y distracciones de documentación (`README.md`, `docs/*.md`) y tests unitarios (`tests/`), preservando la recuperación de documentación cuando se solicita explícitamente.

## Capacidades

- Recuperación semántica de código a nivel de repositorio con contexto de 8.192 tokens.
- Generación de embeddings de documentos y consultas normalizados L2 de 1.024 dimensiones.
- Reranking listwise de una sola pasada compartiendo el mismo backbone.
- Alineación entre lenguaje natural y código (NL-to-code) y continuación de código.
- Desambiguación entre código fuente, documentación y tests unitarios en consultas de implementación.
- Soporte de Late Chunking para archivos completos sin pérdida de contexto.
- Refinamiento de consultas en tiempo de inferencia mediante Spherical Rectified Flow.
- Capacidades multilingües limitadas a inglés, chino y código.
- Despliegue nativo en Apple Silicon mediante MLX 8-bit sin dependencia de PyTorch.
- No es un modelo generativo: no soporta tool calling, agentes ni generación de texto libre.

## Casos de uso

- Búsqueda semántica de código en repositorios grandes: el modelo indexa archivos completos gracias a su contexto de 8.192 tokens y Late Chunking, permitiendo localizar implementaciones concretas a partir de consultas en lenguaje natural.
- Code RAG para asistentes de programación: genera embeddings de documentos y consultas que alimentan pipelines de recuperación aumentada, con desambiguación explícita entre código fuente, documentación y tests para reducir distracciones.
- Reranking de candidatos en pipelines de recuperación: el modo listwise de una sola pasada permite que los candidatos compitan entre sí en lugar de puntuarse aisladamente, mejorando la precisión del top-k.
- Despliegue local en Apple Silicon: el paquete MLX 8-bit de ~742 MB permite ejecutar búsqueda de código en portátiles y equipos de sobremesa con chip Apple sin dependencia de PyTorch ni GPU dedicada.
- Herramientas de navegación de código en IDE: integración como motor de búsqueda semántica para saltar a implementaciones reales ignorando documentación y tests cuando la consulta pide implementación.
- Sistemas de documentación técnica interna: cuando la consulta solicita documentación explícitamente, el modelo preserva la recuperación de archivos `README.md` y `docs/*.md`, útil para portales de documentación corporativa.
- Evaluación de calidad de repositorios: análisis de qué archivos son recuperados para consultas de implementación, útil para auditar la organización y cobertura de tests de un proyecto.

## Benchmarks y rendimiento

Resultados en el leaderboard Semble 0.9.0 (63 repositorios, 19 lenguajes, 1.251 consultas, nDCG@10 ponderado por consulta):

| Rank | Metodo | Configuracion | nDCG@10 | Arch | Semantic | Symbol |
|---:|---|---|---:|---:|---:|---:|
| 1 | Canto-0.6B (`semble-auto`) | Dense + BM25 + Semble ranking | 0.8779 | 0.8067 | 0.8839 | 0.9656 |
| 2 | Canto-0.6B (`semble-semantic`) | Zero BM25 + Semble ranking | 0.8580 | 0.7772 | 0.8626 | 0.9503 |
| 3 | `semble` (hybrid oficial) | `blink-code-16M` + BM25 + ranking | 0.8500 | 0.7970 | 0.8420 | 0.9510 |
| 4 | `CodeRankEmbed` (137M) | Zero BM25 + Semble ranking | 0.8393 | no disponible | no disponible | no disponible |
| 5 | `semble BM25` | BM25 + Semble ranking | 0.8380 | 0.7940 | 0.8170 | 0.9620 |
| — | Canto-0.6B (Pure Neural End-to-End) | Zero BM25, Zero Semble ranking | 0.8270 | 0.7538 | 0.8385 | 0.9146 |
| 6 | `semble blink-code-16M` | Static 16M + Semble ranking | 0.8170 | 0.7530 | 0.8140 | 0.9290 |
| — | Canto-0.6B (Raw Dense Only) | Zero BM25, Zero ranking, Zero rerank | 0.7849 | 0.7033 | 0.7998 | 0.8592 |
| 7 | `ColGREP` (LateOn-Code-edge) | Late-interaction retrieval | 0.6930 | no disponible | no disponible | no disponible |
| 8 | `BM25 (raw)` | Baseline lexico | 0.6870 | 0.6420 | 0.6810 | 0.7480 |

En MTEB(Code, v1) con contexto oficial de 8K (12 tareas), la model card solo aporta el dato de referencia de Qwen3-Embedding-8B (8B parámetros, 32K de contexto, media nDCG@10 de 80.6). El resto de la tabla comparativa no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en BF16 para el paquete PyTorch; aproximadamente 742 MB para el paquete MLX 8-bit.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; el modelo es lo bastante pequeño para ejecutarse en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más de VRAM; también en CPU y en MPS (Metal Performance Shaders) de Apple.
- Apple Silicon: soporte nativo mediante MLX 8-bit, sin dependencia de PyTorch; el refinador de consultas consume aproximadamente 3,7 ms en un Apple M4.
- Opciones de despliegue: PyTorch con transformers y safetensors (CUDA, MPS, CPU), MLX para Apple Silicon. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada, salvo el dato del refinador de consultas (3,7 ms en M4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (Semble) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Canto-0.6B | 0.6B | 8.192 | 0.8779 (auto) / 0.8270 (neural) | Apache 2.0 | Hugging Face, MLX y PyTorch |
| CodeRankEmbed | 137M | no disponible | 0.8393 | no disponible | Hugging Face |
| blink-code-16M (semble) | 16M (estatico) | no disponible | 0.8500 (hybrid) / 0.8170 (estatico) | no disponible | Repositorio MinishLab |
| ColGREP (LateOn-Code-edge) | no disponible | no disponible | 0.6930 | no disponible | Hugging Face |
| Qwen3-Embedding-8B (referencia) | 8B | 32K | no disponible (MTEB Code 80.6) | Apache 2.0 | Hugging Face |

Canto-0.6B supera en nDCG@10 a alternativas mucho más pequeñas como blink-code-16M y CodeRankEmbed en el leaderboard Semble, y ofrece un contexto de 8K que ninguno de los modelos compactos comparados declara. Frente a Qwen3-Embedding-8B, el modelo de referencia es 13 veces mayor y con mayor contexto, pero la model card no aporta una comparación directa en la misma métrica.

## Limitaciones y advertencias

- Modelo de recuperación, no generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Idiomas limitados a inglés, chino y código; el rendimiento en otros idiomas naturales no está documentado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede recuperar fragmentos irrelevantes si la consulta es ambigua o el repositorio carece de código similar.
- La desambiguación fuente/documentación/tests está entrenada para consultas de implementación; puede degradar la recuperación de documentación en consultas mixtas.
- El contexto máximo es de 8.192 tokens; archivos o consultas más largos requieren chunking o Late Chunking, con posible pérdida de contexto global.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-Embedding-0.6B.
- El paquete MLX 8-bit introduce cuantización; la model card reporta paridad de coseno de 0.9994+ frente a fp32, pero puede haber degradación marginal en casos límite.
- No se han publicado métricas de latencia y throughput para el pipeline completo de recuperación.
- El modelo tiene 0 descargas y 4 likes en el momento de la ficha, lo que indica adopción temprana y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ModaLeap/Canto-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Leaderboard Semble (MinishLab): https://github.com/MinishLab/semble
- Paper de referencia (arxiv:2506.05176): https://arxiv.org/abs/2506.05176
