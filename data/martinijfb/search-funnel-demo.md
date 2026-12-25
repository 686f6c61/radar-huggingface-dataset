# martinijfb/search-funnel-demo

## Resumen

Search Funnel es un paquete de demostración publicado en Hugging Face por el usuario martinijfb que reúne el catálogo de productos y los modelos ONNX necesarios para ejecutar el comando `make demo` del repositorio github.com/martinijfb/search-funnel. No se trata de un único modelo generativo, sino de un pipeline completo de búsqueda y ranking de productos compuesto por dos modelos transformer convertidos a ONNX (un encoder bi-encoder y un cross-encoder) y dos rankers LightGBM también exportados a ONNX.

El pipeline sigue un esquema de embudo (funnel): recuperación densa con embeddings, reranking con cross-encoder y ordenación final con modelos de gradient boosting entrenados sobre el dataset ESCI (Amazon Shopping Queries Dataset). Todos los modelos están ajustados (fine-tuned) sobre ESCI, un corpus de consultas de productos en inglés estadounidense con juicios de relevancia.

Su relevancia radica en que ofrece un ejemplo reproducible y ligero (0,5 GB de repositorio) de un sistema de aprendizaje para ranking (learning-to-rank) de extremo a extremo, íntegramente en formato ONNX, con licencia Apache 2.0, lo que facilita su despliegue en entornos de producción sin dependencias de frameworks pesados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: bi-encoder (transformer) + cross-encoder (transformer) + dos rankers LightGBM; todo exportado a ONNX |
| Parámetros totales | No disponible (los componentes base: bge-small-en-v1.5 y MiniLM-L-6-v2; conteos exactos no proporcionados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No especificado; el fichero de embeddings se almacena en fp16 (`dense/emb.f16.npy`); los modelos ONNX no indican cuantización |
| Idiomas soportados | Inglés estadounidense (según el catálogo y los modelos base); no se declara soporte multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `cross_encoder.onnx`, `l1.onnx`, `l2.onnx`) y NumPy fp16 para embeddings; catálogo en Parquet |

## Arquitectura y entrenamiento

El sistema combina dos etapas neuronales y dos etapas de boosting. La recuperación densa se realiza con `BAAI/bge-small-en-v1.5` (licencia MIT) ajustado sobre ESCI, que genera embeddings para los 200.000 productos del catálogo (almacenados en `dense/emb.f16.npy` en el mismo orden que `products.parquet`). El reranking usa `cross-encoder/ms-marco-MiniLM-L-6-v2` (licencia Apache 2.0), también ajustado sobre ESCI, para puntuar pares consulta-producto. Finalmente, dos rankers LightGBM (`l1.onnx` y `l2.onnx`) convierten las puntuaciones en un orden final.

El entrenamiento se apoya en el Shopping Queries Dataset (ESCI) de Amazon Science, que contiene consultas de búsqueda con juicios de relevancia (exacta, sustituta, complementaria, irrelevante). El catálogo incluido en el repositorio son 200.000 productos en inglés de EE. UU.: todos los juzgados para una consulta de test más productos aleatorios, no el catálogo completo. No se detallan hiperparámetros, número de épocas ni composición exacta del conjunto de entrenamiento.

## Capacidades

- Recuperación densa de productos mediante embeddings generados por un bi-encoder ajustado a relevancia de búsqueda.
- Reranking de candidatos mediante cross-encoder para puntuar la relevancia consulta-producto.
- Ranking final con dos modelos LightGBM entrenados para learning-to-rank.
- Ejecución íntegra en ONNX, sin necesidad de framework de deep learning en inferencia.
- Catálogo de demostración de 200.000 productos en inglés estadounidense listo para usar.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda de productos en comercio electrónico: usar el encoder para recuperar candidatos del catálogo y el cross-encoder para reordenar los más relevantes antes de mostrar resultados.
- Integración de un pipeline de learning-to-rank en un backend existente: al estar todo en ONNX, se puede cargar en runtime ONNX sin dependencias de PyTorch o TensorFlow.
- Evaluación y experimentación con ESCI: el catálogo y los modelos permiten reproducir el `make demo` del repositorio para validar el flujo completo.
- Punto de partida para afinar (fine-tuning) modelos propios: los ficheros sirven como baseline sobre el que comparar encoders y cross-encoders ajustados a relevancia.
- Ranking por etapas en sistemas con límite de latencia: la combinación de recuperación densa rápida con reranking más costoso en un subconjunto de candidatos reduce el coste frente a puntuar todo el catálogo con el cross-encoder.
- Prototipado de motores de búsqueda para catálogos pequeños o medianos: 200.000 productos caben en memoria como embeddings fp16, lo que simplifica la búsqueda por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 0,5 GB, que incluye catálogo Parquet, embeddings fp16 y modelos ONNX.
- VRAM/RAM para inferencia: no disponible de forma explícita; los componentes base (bge-small-en-v1.5 y MiniLM-L-6-v2) son modelos pequeños de la familia MiniLM/BERT-small, aptos para ejecución en CPU.
- GPU recomendadas: no disponibles; no se indica ninguna GPU específica. Por el tamaño de los modelos base, son compatibles con GPUs de consumo (por ejemplo, RTX 3060 o superiores) y con ejecución en CPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) para los cuatro modelos; LightGBM exportado a ONNX, sin necesidad de la librería LightGBM en producción; el catálogo en Parquet puede cargarse con pandas o DuckDB.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | Search Funnel (este repo) | bge-small-en-v1.5 | cross-encoder/ms-marco-MiniLM-L-6-v2 |
|---|---|---|---|
| Tipo | Pipeline completo LTR en ONNX | Bi-encoder de recuperación | Cross-encoder de reranking |
| Licencia | Apache 2.0 | MIT | Apache 2.0 |
| Formato de pesos | ONNX | safetensors/PyTorch | safetensors/PyTorch |
| Ajuste sobre ESCI | Sí | No (es el base) | No (es el base) |
| Contexto | No disponible | No disponible en la información | No disponible en la información |

Como alternativas de la misma categoría (ranking de búsqueda de productos) no se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un paquete de demostración (demo), no un modelo listo para producción sin evaluación adicional.
- El catálogo contiene solo 200.000 productos en inglés estadounidense, no el catálogo completo de ESCI.
- Los idiomas soportados no están declarados explícitamente; los modelos base son de inglés, por lo que el rendimiento en otros idiomas no está garantizado.
- La longitud de contexto y los parámetros exactos de los modelos ONNX no están documentados en la model card.
- No se han publicado benchmarks ni métricas de latencia o calidad en la información disponible.
- Los modelos LightGBM están entrenados específicamente sobre ESCI; su generalización a otros catálogos o dominios no está validada.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar que los modelos base (MIT y Apache 2.0) mantengan sus avisos de atribución correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/martinijfb/search-funnel-demo
- Repositorio del proyecto: https://github.com/martinijfb/search-funnel
- ESCI / Shopping Queries Dataset (Amazon Science): https://github.com/amazon-science/esci-data
- Modelo base bi-encoder: https://huggingface.co/BAAI/bge-small-en-v1.5
- Modelo base cross-encoder: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
