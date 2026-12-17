# ModaLeap/Canto-0.6B

## Resumen

Canto-0.6B es un modelo compacto de recuperación de código (*code retrieval*) y reranking listwise, desarrollado por ModaLeap, afinado a partir de Qwen/Qwen3-Embedding-0.6B. Está pensado para búsqueda semántica de código a escala de repositorio, pipelines de Code RAG y despliegue local en dispositivos, con soporte bilingüe inglés-chino y representaciones alineadas entre ambos idiomas.

El modelo emplea un encoder Transformer bidireccional de 0,6B parámetros con *mean pooling* y *Late Chunking* a nivel de fichero completo, con una dimensión de embedding de 1.024 (normalizada L2) y una ventana de contexto de 8.192 tokens. Sobre esa base añade dos componentes propietarios: una expansión de consulta mediante *masked-diffusion* paralela en dos pasos (sin parámetros adicionales, usando la cabeza de vocabulario atada) para consultas técnicas en chino, y un refinador geométrico de consulta condicionado por el corpus basado en *spherical flow matching* sobre la hiperesfera unitaria.

La relevancia actual del modelo radica en que unifica recuperación densa, refinamiento de consulta y reranking listwise consciente del grafo de repositorio en un único checkpoint de 0,6B, con pesos en PyTorch (BF16) y en MLX 8-bit para Apple Silicon, y un servidor HTTP compatible con OpenAI y Voyage/Cohere incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (base Qwen3-Embedding-0.6B) con mean pooling y Late Chunking |
| Parametros totales | 640.800.087 (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 (PyTorch), 8-bit MLX (Apple Silicon) |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch BF16 ~1,33 GB; MLX 8-bit ~810 MB) |
| Dimension de embedding | 1.024 (normalizada L2) |
| Pipeline | feature-extraction |
| Libreria | mlx (con soporte PyTorch via AutoModel y SentenceTransformer) |
| Tamano del repo | 6,3 GB |

## Arquitectura y entrenamiento

El backbone es un Transformer encoder bidireccional de 0,6B parámetros derivado de Qwen/Qwen3-Embedding-0.6B, con atención bidireccional completa, *mean pooling* sobre la secuencia y *Late Chunking* a nivel de fichero completo para preservar el contexto del repositorio. El modelo produce embeddings de 1.024 dimensiones normalizados en la esfera unitaria.

Sobre el encoder se incorporan tres mecanismos diferenciados. Primero, una expansión de consulta mediante *masked-diffusion* paralela en dos pasos que sintetiza anclas de identificadores en inglés directamente desde la cabeza de vocabulario atada, con un coste de cero parámetros adicionales; según la model card, aporta +13 puntos de Top-1 y +10,6 puntos de MRR en búsqueda de código en chino sobre conjunto de evaluación retenido. Segundo, un refinador de consulta condicionado por el corpus basado en *spherical flow matching* sobre la hiperesfera S^(d-1), resuelto con un solver ODE de Heun en dos pasos en el espacio tangente, con latencia declarada de 2,8 ms en Apple M4 y menos de 2,5 ms en GPU, que además proporciona una estimación de *answerability* fuera de distribución. Tercero, un reranker listwise 2D axial consciente del grafo, que organiza los candidatos como una rejilla [K, L] en lugar de una secuencia concatenada plana, combinando atención bidireccional intra-candidato (hasta 768 tokens de consulta y 512-1.024 tokens por candidato) con atención axial cruzada sesgada por relaciones de fichero, directorio y grafo de llamadas.

El reranker separa dos cabezas: una de ranking (orden relativo invariante a escala) y otra de calibración de confianza con probabilidades absolutas en [0, 1], con un AUROC de 0,9952 declarado para detección de consultas sin respuesta. Incluye además un modo opcional de reranking adaptativo en dos etapas con salida temprana, con un 74% de salidas tempranas en etapa 1 sobre consultas sin respuesta. El modelo también está entrenado para desambiguar implementación frente a documentación y tests, priorizando código fuente ejecutable en consultas de implementación (100% de precisión Top-1 en fuente según la model card) y preservando la recuperación de documentación cuando se solicita explícitamente.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings densos de código y texto para recuperación semántica, con dimensión 1.024 normalizada.
- Recuperación de código bilingüe inglés-chino con alineación cross-lingual de representaciones.
- Expansión automática de consultas en chino mediante *masked-diffusion* paralela en dos pasos, activada con `expand_anchors="auto"`.
- Refinamiento de consulta condicionado por el corpus mediante *spherical flow matching* (menos de 2,5 ms en GPU).
- Reranking listwise 2D axial consciente del grafo de repositorio (fichero, directorio, grafo de llamadas).
- Calibración de confianza con probabilidades [0, 1] y detección de consultas sin respuesta (AUROC 0,9952).
- Reranking adaptativo en dos etapas con salida temprana (74% de salida temprana en etapa 1 sobre consultas sin respuesta).
- Desambiguación implementación versus documentación y tests.
- *Late Chunking* a nivel de fichero completo.
- Servidor HTTP local compatible con OpenAI (`/v1/embeddings`), Voyage/Cohere (`/v1/rerank`) y endpoint `/v1/late-chunks`.
- Compatibilidad con `SentenceTransformer` y con `AutoModel` de HuggingFace.
- Runtime nativo MLX 8-bit para Apple Silicon con paridad coseno de 0,9997+ frente a fp32.

## Casos de uso

- Búsqueda semántica de código a escala de repositorio: indexar todos los ficheros de un monorepo con *Late Chunking* y recuperar fragmentos relevantes para consultas en lenguaje natural en inglés o chino, gracias a la ventana de 8.192 tokens y a la alineación cross-lingual.
- Code RAG para asistentes de programación: usar el modelo como recuperador en un pipeline RAG que alimente a un LLM generador con fragmentos de código relevantes; el reranker 2D axial con atención cruzada por grafo de llamadas mejora la precisión sobre concatenación plana.
- Detección de consultas sin respuesta en producción: aprovechar la cabeza de calibración con AUROC 0,9952 para descartar consultas fuera de dominio antes de invocar al LLM generador, reduciendo costes y alucinaciones.
- Desambiguación implementación versus documentación: en consultas del tipo "cómo se implementa X", el modelo prioriza código fuente ejecutable sobre README, docs y tests, útil en pipelines de soporte a desarrolladores.
- Despliegue local en Apple Silicon: usar los pesos MLX 8-bit (~810 MB) para ejecutar búsqueda de código completamente en local en portátiles con chip M-series, sin dependencia de PyTorch ni de GPU dedicada.
- Servidor de embeddings y reranking autoalojado: desplegar `serve_canto.py` como endpoint compatible con OpenAI y Voyage/Cohere para integrarlo en herramientas internas de búsqueda de código sin infraestructura adicional.
- Búsqueda cross-lingual en equipos con documentación mixta inglés-chino: la expansión de consulta con anclas en inglés permite que consultas en chino recuperen código y documentación escritos en inglés.
- Reranking de candidatos en pipelines de CI/CD: integrar el endpoint `/v1/rerank` para reordenar resultados de búsqueda en herramientas de revisión de código o localización de fallos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona métricas internas sobre conjuntos de evaluación retenidos (por ejemplo, +13 puntos de Top-1 y +10,6 puntos de MRR en búsqueda de código en chino con expansión de consulta, AUROC 0,9952 en detección de consultas sin respuesta, 100% de precisión Top-1 en fuente para consultas de implementación y 74% de salida temprana en etapa 1), pero no se proporcionan tablas comparativas con modelos de referencia ni resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en BF16 (pesos de ~1,33 GB más activaciones y overhead de runtime); aproximadamente 1 GB en MLX 8-bit (~810 MB de pesos).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares. En Apple Silicon funciona de forma nativa con MLX 8-bit.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 30/40 series, incluso GPUs de gama baja con 4 GB o más).
- Opciones de despliegue: PyTorch con `AutoModel` y `trust_remote_code=True`, `SentenceTransformer`, MLX 8-bit en Apple Silicon, y servidor HTTP incluido (`serve_canto.py`) compatible con OpenAI y Voyage/Cohere. No se menciona soporte explícito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el refinador de consulta declara 2,8 ms en Apple M4 y menos de 2,5 ms en GPU. No se proporcionan cifras de latencia o throughput para la codificación completa ni para el reranking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canto-0.6B | ~0,6B | 8.192 tokens | 1.024 | Apache 2.0 | HuggingFace (PyTorch + MLX 8-bit) |
| Qwen/Qwen3-Embedding-0.6B (modelo base) | ~0,6B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | HuggingFace |
| Alternativas de code retrieval de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

Canto-0.6B se diferencia del modelo base Qwen3-Embedding-0.6B por añadir recuperación de código bilingüe inglés-chino, expansión de consulta por *masked-diffusion*, refinamiento geométrico condicionado por el corpus, reranking listwise 2D axial consciente del grafo y runtime MLX 8-bit. No se dispone de datos comparativos de rendimiento frente a otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen3-Embedding-0.6B, puede heredar los sesgos del modelo base y de los datos de entrenamiento.
- Riesgo de alucinación: al ser un modelo de embeddings y reranking, no genera texto, pero puede producir recuperaciones incorrectas o confianzas mal calibradas fuera del dominio de entrenamiento; la cabeza de calibración mitiga parcialmente este riesgo con una estimación de *answerability*.
- Limitaciones de contexto o idioma: ventana de 8.192 tokens; soporte declarado únicamente para inglés, chino y código. El rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft significativas; no obstante, conviene revisar las obligaciones del modelo base Qwen3-Embedding-0.6B.
- Caveats para producción: el modelo requiere `trust_remote_code=True` en HuggingFace, lo que implica ejecutar código del autor; el servidor HTTP incluido es un script único sin framework web, adecuado para uso local pero no necesariamente para producción a gran escala. El repositorio ocupa 6,3 GB, aunque los pesos activos son mucho menores. No se menciona soporte para vLLM, TGI, llama.cpp ni Ollama, lo que limita las opciones de escalado horizontal. La model card no documenta el volumen de entrenamiento ni la composición del dataset, lo que dificulta evaluar riesgos de contaminación.

## Enlaces

- Hugging Face: https://huggingface.co/ModaLeap/Canto-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper de referencia (arXiv:2506.05176): https://arxiv.org/abs/2506.05176
