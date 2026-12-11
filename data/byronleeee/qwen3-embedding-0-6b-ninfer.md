# ByronLeeee/Qwen3-Embedding-0.6B-Ninfer

## Resumen

Qwen3-Embedding-0.6B-Ninfer es una conversión nativa en BF16 del modelo Qwen3-Embedding-0.6B de Alibaba Qwen, empaquetada en el formato de artefacto propietario `.ninfer` para su ejecución con el motor NInfer Extended. No se trata de un modelo nuevo ni de un fine-tuning: es una redistribución del mismo conjunto de pesos (310 tensores BF16 íntegros) con el tokenizador embebido, orientada a obtener inferencia de embeddings más rápida que la pila estándar de Transformers sobre GPU.

El modelo resuelve tareas de representación de texto: generación de embeddings densos, búsqueda semántica, recuperación de pasajes y similitud entre frases. Su relevancia es doble: por un lado, hereda la calidad del Qwen3-Embedding original, que soporta dimensiones de salida configurables (32, 128, 256, 512 y 1024); por otro, el autor publica mediciones reproducibles frente a Transformers con aceleraciones de entre el 1 % y el 41 % según GPU y lote.

El artefacto es de tamaño reducido (1,2 GB, unos 1,11 GiB de pesos en VRAM) y está pensado para entornos Linux de 64 bits con CUDA `sm_120a`, cuDNN 9 y cuBLAS. Es un proyecto de nicho, con muy poca tracción en Hugging Face (6 descargas, 0 likes), por lo que debe evaluarse más como una pieza de infraestructura que como un modelo listo para producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen3) para feature-extraction; pooling de vectores; sin fase de decodificación |
| Parametros totales | 0,6 mil millones (310 tensores BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens de capacidad total por lote en el frontend (entrada máxima verificada de 8.192 tokens) |
| Tipos de cuantizacion | BF16 nativo; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles en la model card; el conjunto de evaluación de recuperación incluye consultas en chino e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefacto `.ninfer` (1.203.049.125 bytes, BF16); no se publican safetensors ni GGUF |
| Dimensiones de salida | 32, 128, 256, 512 y 1024 |
| Modelo base | Qwen/Qwen3-Embedding-0.6B |
| Libreria de ejecucion | NInfer Extended (C++20, CMake, CUDA) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-Embedding-0.6B original: un transformer encoder de aproximadamente 0,6 mil millones de parámetros que produce representaciones densas mediante pooling sobre la secuencia de entrada. El artefacto no introduce cambios en los pesos; la conversión preserva los 310 tensores BF16 del modelo fuente y embebe el tokenizador, de modo que la inferencia no requiere descargar componentes adicionales.

El valor técnico añadido está en el motor y en el proceso de conversión, no en el entrenamiento. NInfer ejecuta el prefill completo del lenguaje y el pooling vectorial en una sola pasada, sin caché KV (no hay fase de decodificación). El frontend agrupa hasta 8 textos y 32.768 tokens sin padding por lote, y divide colecciones mayores en lotes sucesivos. El autor documenta comprobaciones de equivalencia numérica: 164 verificaciones matemáticas independientes en FP64 por GPU, correlación de Spearman de 0,9464 en 100 pares de STS-B y recuperación Top1 correcta en 8 de 8 consultas de un conjunto bilingüe chino-inglés. No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO, ya que la model card del artefacto no lo detalla.

## Capacidades

- Generación de embeddings de texto normalizados en 1024 dimensiones (y versiones reducidas de 512, 256, 128 y 32 dimensiones).
- Búsqueda semántica y recuperación de pasajes mediante similitud coseno.
- Similitud entre frases y evaluación de pares textuales (validado sobre STS-B).
- Recuperación multilingüe, con evaluación documentada en chino e inglés.
- Soporte de instrucciones de consulta mediante el parámetro `--instruction` (por ejemplo, "Given a web search query, retrieve relevant passages that answer the query"), aplicado solo a la consulta y no al documento.
- Procesamiento por lotes de hasta 8 textos y 32.768 tokens sin padding por invocación.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica sobre documentación técnica: indexar pasajes con embeddings de 1024 dimensiones y consultar con instrucción específica de recuperación; el modelo está validado para Top1 correcto en consultas bilingües.
- Motor de RAG en producción: generar vectores de documentos en lote (hasta 8 textos por pasada) y almacenarlos en una base vectorial; la ausencia de caché KV reduce la huella de memoria a unos 1,11 GiB de pesos.
- Deduplicación y clustering de contenidos: usar las dimensiones reducidas (32 o 128) para agrupar textos similares con menor coste de almacenamiento y comparación.
- Filtrado de candidatos en pipelines de moderación o recomendación: calcular similitud entre un texto entrante y un conjunto de referencias precalculadas, aprovechando el throughput medido de 49.656 a 110.912 tokens/s según GPU.
- Evaluación de similitud semántica en investigación: reproducir experimentos sobre STS-B con correlación de Spearman documentada de 0,9464, útil como baseline controlado.
- Indexación masiva en GPU consumer: desplegar sobre una RTX 5070 Ti de 16 GB para lotes de 8×512 tokens con un throughput de 71.979 tokens/s, suficiente para reindexar corpus de tamaño medio en minutos.
- Servicio de embeddings de baja latencia: con 1,98 ms por pasada de 128 tokens en RTX 6000D, adecuado para consultas interactivas en un buscador interno.

## Benchmarks y rendimiento

Rendimiento de inferencia (mediana de 30 forwards NInfer; baseline Transformers optimizado):

| GPU | Textos × tokens | TF GPU ms | NInfer GPU ms | TF token/s | NInfer token/s | Cambio |
|---|---|---|---|---|---|---|
| RTX 5070 Ti 16 GB | 1×128 | 3,266 | 2,578 | 39.196 | 49.656 | +26,69 % |
| RTX 5070 Ti 16 GB | 1×512 | 8,781 | 8,150 | 58.308 | 62.826 | +7,75 % |
| RTX 5070 Ti 16 GB | 1×2048 | 42,161 | 37,610 | 48.576 | 54.454 | +12,10 % |
| RTX 5070 Ti 16 GB | 4×128 | 7,418 | 7,340 | 69.019 | 69.753 | +1,06 % |
| RTX 5070 Ti 16 GB | 8×512 | 62,459 | 56,905 | 65.579 | 71.979 | +9,76 % |
| RTX 6000D | 1×128 | 2,797 | 1,980 | 45.763 | 64.657 | +41,29 % |
| RTX 6000D | 1×512 | 6,187 | 4,616 | 82.757 | 110.912 | +34,02 % |
| RTX 6000D | 1×2048 | 21,251 | 21,298 | 96.371 | 96.159 | −0,22 % |

Calidad y acuerdo de resultados:

| GPU | Ruta TF | Coseno medio | Spearman TF | Spearman NInfer | Top1 correcto | Acuerdo Top1 / Top3 |
|---|---|---|---|---|---|---|
| RTX 5070 Ti 16 GB | eager | 0,99980168 | 0,946255 | 0,946417 | 8/8 | 100 % / 100 % |
| RTX 5070 Ti 16 GB | compiled | 0,99979238 | 0,946207 | 0,946417 | 8/8 | 100 % / 100 % |
| RTX 6000D | eager | 0,99980005 | 0,946255 | 0,946417 | 8/8 | 100 % / 100 % |
| RTX 6000D | compiled | 0,99978163 | 0,946561 | 0,946417 | 8/8 | 100 % / 100 % |

No se han publicado resultados de benchmarks de calidad intrínseca del modelo base (MMLU, MTEB u otros) en la información disponible.

## Requisitos de hardware

- VRAM: unos 1,11 GiB de pesos BF16, más búferes de ejecución de 15,04 MiB para 4×128, 120,14 MiB para 8×512 y 0,938 GiB a capacidad total de 32K tokens; el driver CUDA y los objetos Graph añaden sobrecarga.
- GPU validadas: RTX 5070 Ti 16 GB y RTX 6000D. El build exige CUDA con soporte `sm_120a`, cuDNN 9 y cuBLAS.
- GPU consumer: sí, cabe holgadamente en cualquier GPU moderna con al menos 4-6 GB libres, incluidas RTX 4090, RTX 4080 y RTX 5070 Ti.
- Despliegue: exclusivamente mediante NInfer Extended (binario `ninfer-embed` compilado con CMake ≥3.28, Ninja y C++20). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.ninfer` no es estándar.
- Entorno: Linux de 64 bits (WSL2 en Windows), con FFmpeg, libcurl y PCRE2 como dependencias de compilación.
- Latencia y throughput: de 1,98 ms (1×128 en RTX 6000D) a 56,9 ms (8×512 en RTX 5070 Ti); throughput de 49.656 a 110.912 tokens/s según configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-Ninfer | 0,6 B | 32K (capacidad de lote) | `.ninfer` BF16 | Apache-2.0 | Optimizado para NInfer; aceleración del 1-41 % frente a Transformers |
| Qwen/Qwen3-Embedding-0.6B | 0,6 B | no disponible en esta ficha | safetensors (original) | Apache-2.0 | Modelo fuente; compatible con Transformers, vLLM y sentence-transformers |
| Alternativas de embeddings de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La comparación relevante es contra el propio modelo base: misma calidad de vectores (coseno medio ≈ 0,9998), pero el artefacto NInfer solo es ejecutable con su motor propietario, mientras que el original funciona en el ecosistema estándar.

## Limitaciones y advertencias

- Solo extracción de características: no genera texto ni admite razonamiento, tool calling ni agentes.
- Dependencia total del motor NInfer Extended: sin soporte para vLLM, llama.cpp, Ollama, TGI ni sentence-transformers; el formato `.ninfer` no es un estándar de la comunidad.
- Requisitos de compilación estrictos: CUDA `sm_120a`, cuDNN 9, C++20 y CMake ≥3.28, lo que limita su uso a GPUs recientes y entornos Linux.
- Tracción mínima: 6 descargas y 0 likes en Hugging Face; no hay evidencia de uso en producción ni auditoría externa.
- Idiomas no declarados formalmente en la model card; la evaluación multilingüe se limita a 8 consultas en chino e inglés, insuficiente para garantizar cobertura lingüística amplia.
- Riesgo de degradación en dominios especializados: al no haber fine-tuning, hereda los sesgos y limitaciones del Qwen3-Embedding original, no documentados en esta ficha.
- Las ganancias de rendimiento son modestas en lotes pequeños (+1,06 % en 4×128) y nulas en secuencias largas sobre RTX 6000D (−0,22 % en 1×2048).
- Aunque la licencia es Apache-2.0, conviene verificar la licencia y condiciones del modelo base Qwen3-Embedding-0.6B antes de un despliegue comercial.
- No se publican datos sobre alucinación, sesgos demográficos ni robustez adversarial; deben evaluarse con el propio corpus antes de producción.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/ByronLeeee/Qwen3-Embedding-0.6B-Ninfer
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Motor NInfer Extended: https://github.com/ByronLeeeee/ninfer-extended
- Guía de conversión y API del motor: https://github.com/ByronLeeeee/ninfer-extended/blob/main/docs/qwen3-embedding.md
- Dataset STS-B: https://huggingface.co/datasets/sentence-transformers/stsb
