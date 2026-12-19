# aadityabuilds/nanochat-d12-ve-atlantic-cc-s42

## Resumen

nanochat-d12-ve-atlantic-cc-s42 es un modelo de lenguaje base de 12 capas desarrollado por el usuario aadityabuilds dentro del proyecto nanochat, una implementación minimalista de transformers para experimentos de entrenamiento desde cero. El modelo incorpora value embeddings indexados por token (VE), una técnica de interpretabilidad que asocia representaciones vectoriales a cada token del vocabulario, y se ha entrenado sobre el corpus Atlantic-CC como parte de un estudio de ablación de datos de preentrenamiento.

La relevancia de este modelo es metodológica más que de producto: junto con sus variantes entrenadas sobre ClimbMix y DCLM, permite verificar si los resultados de interpretabilidad obtenidos con value embeddings se mantienen independientemente del corpus de preentrenamiento. Con 12 capas, dimensión de modelo 768, 6 cabezas de atención y una longitud de secuencia de 2048 tokens, el modelo se entrenó durante 2205 pasos (1.16B tokens) en una única GPU H100 de 80 GB.

No está pensado como modelo de producción, sino como artefacto de investigación reproducible: incluye 9 checkpoints (cada 250 pasos más el final), hashes de ficheros y el código del entrenador empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (nanochat), 12 capas, d_model 768, 6 cabezas, ventana SSSL |
| Parametros totales | no disponible (el repo ocupa 8.4 GB, incluyendo 9 checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (corpus en inglés procedente de Common Crawl) |
| Licencia | other (dataset-terms); pesos liberados para investigación, datos sujetos a los términos de Common Crawl |
| Formato de pesos | no disponible (checkpoints de nanochat; el repo pesa 8.4 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat: un transformer decoder-only de 12 capas con d_model de 768, 6 cabezas de atención y un patrón de ventana de atención SSSL sobre una longitud de secuencia de 2048 tokens. La innovación principal son los value embeddings (VE) completos indexados por token, que se añaden a la arquitectura base para estudiar su comportamiento interpretativo. El tokenizador es el BPE de nanochat de 32.768 tokens (photonmz/nanochat-ve), incluido en el repositorio.

El entrenamiento se realizó desde cero durante 2205 pasos con un tamaño de lote de 524.288 tokens por paso, totalizando 1.16B tokens (ratio parámetros:datos de 10.5 según la model card). Se usó una única H100 de 80 GB HBM3, con `torch.compile` desactivado y empaquetado BOS-aligned best-fit. Los datos provienen del dataset commoncrawl/atlantic-cc-400m-1x-v1.0 (commit `d3dbe522ca2989a9373a005e93734196e3f3a5cc`), con documentos mezclados en shards parquet fijos y el último shard reservado para validación. La pérdida de validación final fue de 0.9972 bits por byte (bpb), descendiendo desde 1.2953 bpb en el paso 250. No se menciona RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Generación de texto autoregresiva en inglés (corpus de preentrenamiento en inglés).
- Modelo base sin ajuste instruccional: no se documenta soporte de chat ni de seguimiento de instrucciones.
- Capacidad de interpretabilidad mediante value embeddings indexados por token, objeto principal del estudio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (los idiomas soportados figuran como no disponibles).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en interpretabilidad de transformers: el modelo permite analizar cómo los value embeddings indexados por token se comportan tras 1.16B tokens de preentrenamiento, comparando los resultados con las variantes entrenadas sobre ClimbMix y DCLM.
- Ablación de datos de preentrenamiento: al mantener arquitectura y receta idénticas y variar solo el corpus (Atlantic-CC, ClimbMix, DCLM), sirve para aislar el efecto del dataset en métricas de validación y en propiedades interpretativas.
- Reproducción de experimentos de entrenamiento: el repositorio incluye el código del entrenador (train-src.tar.gz con sha256), hashes en SHA256SUMS y 9 checkpoints, lo que permite reproducir la curva de entrenamiento paso a paso.
- Estudio de dinámica de entrenamiento: los checkpoints cada 250 pasos permiten trazar la evolución de la pérdida de validación (de 1.2953 a 0.9972 bpb) y correlacionarla con cambios internos del modelo.
- Docencia y prototipado de arquitecturas: al ser un modelo de 12 capas y d_model 768 entrenado en una sola H100, es adecuado como banco de pruebas para experimentos académicos de bajo coste.
- Validación de pipelines de carga de checkpoints nanochat: el modelo se carga con `checkpoint_manager.load_model` de la build VE-study, por lo que sirve para verificar la integración de herramientas de gestión de checkpoints del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de validación en bits por byte (bpb) a lo largo del entrenamiento:

| Paso | Val bpb |
|---|---|
| 250 | 1.2953 |
| 500 | 1.1747 |
| 750 | 1.1300 |
| 1000 | 1.0962 |
| 1250 | 1.0690 |
| 1500 | 1.0456 |
| 1750 | 1.0249 |
| 2000 | 1.0074 |
| 2205 | 0.9972 |

## Requisitos de hardware

- Entrenamiento: 1x H100 80 GB HBM3 (según la model card).
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 8.4 GB, pero incluye 9 checkpoints y el tokenizador, por lo que el tamaño de un checkpoint individual no se especifica.
- GPU recomendadas: no disponible; el único hardware documentado es la H100 de 80 GB usada para entrenar.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la build VE-study de nanochat (`checkpoint_manager.load_model`, tag `abl_atlantic_d12_ve_s42`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-d12-ve-atlantic-cc-s42 | no disponible (12 capas, d_model 768) | 2048 | val bpb 0.9972 | other (dataset-terms) | Hugging Face |
| Variantes VE sobre ClimbMix y DCLM | misma arquitectura | 2048 | no disponible | other | mencionadas en la model card, sin enlace |
| nanochat base (sin VE) | misma arquitectura | 2048 | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del propio estudio de ablación, ya que la información proporcionada no incluye modelos externos comparables ni sus métricas.

## Limitaciones y advertencias

- Modelo base sin ajuste instruccional: no está alineado para conversación ni para seguir instrucciones del usuario.
- Riesgo de alucinación: inherente a un modelo de 1.16B tokens de entrenamiento y sin post-entrenamiento; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no se documentan, pero el corpus subyacente es Common Crawl, con los sesgos típicos de datos web.
- Limitaciones de idioma: el corpus es de Common Crawl en inglés y los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: los pesos se liberan para investigación; los datos de entrenamiento están sujetos a los términos de uso de Common Crawl y deben consultarse antes de cualquier redistribución.
- Caveat de producción: el modelo se distribuye como artefacto de investigación con checkpoints intermedios y estado del optimizador solo en el paso final; no hay garantías de estabilidad ni soporte.
- Contexto limitado a 2048 tokens, insuficiente para tareas que requieran ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d12-ve-atlantic-cc-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/commoncrawl/atlantic-cc-400m-1x-v1.0
- Tokenizador: https://huggingface.co/photonmz/nanochat-ve
- Términos de licencia de datos: https://huggingface.co/datasets/commoncrawl/atlantic-cc-400m-1x-v1.0
