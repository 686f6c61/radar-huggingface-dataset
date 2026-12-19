# IFM/K2-Horizon-MoVA-36B-A4B-FP8

## Resumen

K2-Horizon-MoVA-36B-A4B-FP8 es la versión cuantizada a FP8 del modelo K2-Horizon-MoVA-36B-A4B, desarrollado por IFM. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con una innovación propia denominada Mixture-of-Values attention (MoVA), que almacena 36.200 millones de parámetros (37.444.792.020 contando embeddings de entrada y cabeza LM) y activa aproximadamente 4.000 millones por token. Esta variante FP8 cuantiza únicamente las capas lineales de expertos enrutados (routed experts) de las capas 3 a 47 del transformer, manteniendo el resto de tensores en BF16.

El modelo destaca por ofrecer resultados de nivel frontera con solo 4B de parámetros activos y una ventana de contexto nativa de 512K tokens (524.288), lo que lo sitúa como una opción eficiente para cargas de trabajo agénticas y de razonamiento con contextos muy largos. La cuantización FP8 reduce la huella de memoria y acelera la inferencia en hardware compatible con FP8, manteniendo un rendimiento cercano al modelo original en BF16 según las evaluaciones del autor.

La relevancia actual del modelo radica en su combinación de licencia Apache 2.0, pesos abiertos, datos de entrenamiento y código de entrenamiento públicos, y checkpoints intermedios que se liberarán para estudiar la evolución de capacidades a lo largo del entrenamiento. El repositorio ocupa 48,4 GB y se distribuye en formato safetensors para la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Mixture-of-Values attention (MoVA) |
| Parámetros totales | 36,2B (sin embeddings ni LM head); 37.444.792.020 con ellos |
| Parámetros activos | ~4B por token |
| Longitud de contexto | 524.288 tokens (512K) nativo |
| Tipos de cuantización | FP8 E4M3FN estático en pesos (escala FP32 por bloque 128x128); activaciones FP8 dinámicas (escala por grupo 1x128); resto de tensores en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | transformers |
| Tamaño del repositorio | 48,4 GB |
| Modelo base | IFM/K2-Horizon-MoVA-36B-A4B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con Mixture-of-Values attention (MoVA), una variante de atención que combina mecanismos de mezcla de valores. La cuantización FP8 afecta exclusivamente a las capas lineales de los expertos enrutados en las capas 3 a 47: los pesos se almacenan en FP8 E4M3FN estático con una escala FP32 por cada bloque de 128x128, y las activaciones se cuantizan dinámicamente en FP8 con una escala por grupo de 1x128 a lo largo de la dimensión de canales de entrada. El resto de tensores del modelo original (atención, expertos compartidos, routers, las tres primeras capas densas, expertos de valor de MoVA, normalizaciones, embeddings y lm_head) se mantienen en BF16.

El entrenamiento se realizó sobre los datasets IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors, según los metadatos del repositorio. La ventana de contexto se extendió a 512K durante la fase de midtraining, y todos los checkpoints desde el final de esa fase soportan dicha longitud. El autor indica que los datos, la receta de entrenamiento y el código de entrenamiento son públicos (con DATA_NAVIGATOR en GitHub), y que se liberarán checkpoints intermedios para estudiar la evolución de capacidades. No se dispone de información detallada sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y resolución de problemas, con resultados destacados en benchmarks agénticos y de razonamiento según el autor.
- Generación de código y razonamiento sobre código (dataset Code-Reasoning).
- Razonamiento matemático (dataset Math-Reasoning).
- Contexto largo nativo de 512K tokens, adecuado para tareas que requieren manejar documentos extensos o historiales largos.
- Comportamiento agéntico y razonamiento multi-paso (según los benchmarks reportados por el autor).
- No se menciona soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 512K tokens de contexto, el modelo puede procesar libros completos, bases de código o expedientes legales en una sola pasada sin necesidad de fragmentación ni recuperación externa.
- Asistentes de programación en producción: su entrenamiento con Code-Reasoning y su bajo número de parámetros activos (4B) permiten desplegarlo en pipelines de generación y revisión de código con coste de inferencia contenido.
- Razonamiento matemático asistido: útil para resolución de problemas paso a paso y verificación de cálculos en entornos educativos o de análisis financiero.
- Agentes autónomos multi-paso: el modelo está orientado a cargas agénticas y puede encadenar razonamientos sobre contextos largos, aunque el soporte de tool calling no está confirmado en la documentación disponible.
- Investigación sobre entrenamiento de modelos: al liberarse datos, receta, código y checkpoints intermedios, es adecuado para estudiar la evolución de capacidades durante el entrenamiento.
- Despliegue con eficiencia de memoria: la versión FP8 reduce la huella de memoria frente al BF16, lo que facilita servir el modelo en infraestructura con GPUs compatibles con FP8 y con tensor parallelism TP=1 o TP=2 (el tamaño intermedio de los expertos enrutados, 768, es divisible en bloques de cuantización de 128).
- Evaluación comparativa de modelos MoE: como referencia open-weight con licencia Apache 2.0 para comparar frente a otros MoE de tamaño similar.

## Benchmarks y rendimiento

El autor publica una tabla comparativa frente a modelos open-weight (Nemotron 3 Ultra, Nemotron 3 Super, G9v3-39A5B, Qwen3.6-35B-A3B, Muse Glimmer-30B, Gemma 4 31B-it) y modelos cerrados frontera. Sin embargo, en la información proporcionada solo aparece la fila de número de parámetros (36B para K2-Horizon-MoVA-36B-A4B) y el resto de valores numéricos de la tabla no están disponibles en el texto extraído.

| Modelo | Parámetros |
|---|---|
| K2-Horizon-MoVA-36B-A4B | 36B |
| Nemotron 3 Ultra | no disponible |
| Nemotron 3 Super | no disponible |
| G9v3-39A5B | no disponible |
| Qwen3.6-35B-A3B | no disponible |
| Muse Glimmer-30B | no disponible |
| Gemma 4 31B-it | no disponible |

No se han publicado en la información disponible los valores numéricos de MMLU, HumanEval, GSM8K u otros benchmarks. El autor afirma que el modelo supera a modelos densos open-weight de aproximadamente 30B y a MoE de hasta 15 veces su número total de parámetros en benchmarks agénticos y de razonamiento, y que compite con modelos cerrados frontera, pero sin cifras concretas en el material disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 48,4 GB en FP8, por lo que se necesita al menos ~50 GB de VRAM para cargar los pesos completos en una sola GPU; con cuantizaciones adicionales (no documentadas en la información disponible) podría reducirse.
- GPU recomendadas: GPUs con soporte nativo FP8, como H100 o A100 (con kernels compatibles). El autor recomienda tensor parallelism TP=1 o TP=2 porque el tamaño intermedio de los expertos enrutados (768) es divisible en bloques de cuantización de 128.
- GPU de consumo: no cabe en GPUs de consumo estándar (RTX 4090 con 24 GB) en FP8 completo; requeriría cuantizaciones más agresivas no documentadas en la información disponible.
- Opciones de despliegue: transformers (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la versión FP8 permite inferencia más rápida en hardware compatible con FP8, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-MoVA-36B-A4B-FP8 | 36B totales / ~4B activos | 512K | Apache 2.0 | Pesos abiertos en Hugging Face |
| Nemotron 3 Ultra | no disponible | no disponible | no disponible | no disponible |
| Nemotron 3 Super | no disponible | no disponible | no disponible | no disponible |
| G9v3-39A5B | no disponible | no disponible | no disponible | no disponible |
| Qwen3.6-35B-A3B | no disponible (nombre sugiere 35B/A3B) | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | no disponible (nombre sugiere 30B) | no disponible | no disponible | no disponible |
| Gemma 4 31B-it | no disponible (nombre sugiere 31B) | no disponible | no disponible | no disponible |

Los modelos comparables aparecen en la tabla de benchmarks del autor, pero no se dispone de sus especificaciones detalladas (contexto, licencia, parámetros activos) en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés según los metadatos; no hay soporte multilingüe documentado.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero al ser un modelo entrenado principalmente con datos en inglés, es probable que herede sesgos de esos corpus.
- Alucinación: no se proporcionan tasas de alucinación ni evaluaciones de fidelidad; como todo modelo generativo, existe riesgo de alucinación, especialmente en contextos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning, IFM/Pretrain-Behaviors) si se redistribuye el modelo o se usa en productos.
- Cuantización FP8: solo las capas de expertos enrutados están en FP8; el resto en BF16, por lo que el ahorro de memoria es parcial y el modelo sigue requiriendo ~50 GB de VRAM.
- Tensor parallelism: el autor recomienda TP=1 o TP=2; otros valores de TP pueden no ser compatibles con los bloques de cuantización de 128.
- Contexto largo: aunque soporta 512K tokens, no se documenta el rendimiento efectivo en el extremo de la ventana ni el coste computacional asociado.
- Soporte de tool calling y agentes: no confirmado explícitamente en la documentación disponible, aunque el modelo se evalúa en benchmarks agénticos.
- Checkpoints intermedios y código de entrenamiento: anunciados como futuros, no disponibles todavía en el momento de la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-FP8
- Modelo base: https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B
- Colección de datos de entrenamiento: https://huggingface.co/collections/IFM/k2-horizon-training-data
- DATA_NAVIGATOR (GitHub): https://github.com/ifm-ai/DATA_NAVIGATOR
- Paper (arXiv:2611.21003): https://arxiv.org/abs/2611.21003
