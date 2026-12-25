# ChangyuLiu/glm_loop_vision

## Resumen

`ChangyuLiu/glm_loop_vision` es un codificador de imágenes independiente extraído del modelo multimodal `zai-org/GLM-5.4`, publicado por el usuario ChangyuLiu en Hugging Face. Su función no es generar texto, sino transformar imágenes en representaciones vectoriales de parches (patch features) que después pueden alimentar a un proyector visual y, a través de él, a un modelo de lenguaje. Es, por tanto, un componente de la tubería de visión de GLM-5.4 empaquetado de forma autónoma para quienes necesitan entrenar un proyector distinto o integrar el codificador en sus propios pipelines.

El repositorio incluye la implementación de `GlmLoopVisionModel` para Transformers y su procesador de imágenes, con pesos en BF16 y un tamaño de repositorio de 1,3 GB. El codificador tiene 24 capas y opera con parches espaciales de 14 × 14 píxeles; para imágenes fijas, el procesador repite el fotograma para completar el parche temporal de dos fotogramas. La salida son características de 1024 dimensiones por parche, y el downsampler y patch merger originales se distribuyen aparte en `projector.safetensors`, que mapea cada bloque 2 × 2 de parches a un token visual de 6144 dimensiones.

Su relevancia es acotada pero clara: permite reutilizar el codificador visual de GLM-5.4 sin arrastrar el modelo completo, algo útil para experimentos de adaptación de dominio, investigación en alineamiento visión-lenguaje o despliegues donde solo se necesita extracción de características. El modelo se publica bajo la licencia GLM-5-4, con código adaptado de Transformers bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual tipo transformer (GlmLoopVisionModel), 24 capas, parches espaciales 14 × 14, parche temporal de 2 fotogramas |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de extracción de características, no de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (entrada de imagen; el modelo no procesa texto) |
| Licencia | GLM-5-4 (etiqueta `glm-5-4`, licencia `other`); código adaptado de Transformers bajo Apache 2.0 |
| Formato de pesos | safetensors (BF16), con `projector.safetensors` separado para el proyector |
| Pipeline | image-feature-extraction |
| Dimension de caracteristicas de salida | 1024 por parche (6144 tras el proyector) |
| Modelo base | zai-org/GLM-5.4 |
| Tamano del repositorio | 1,3 GB |
| Requiere codigo remoto | Si (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un codificador visual de 24 capas que procesa la imagen dividida en parches de 14 × 14 píxeles. El procesador de imágenes genera un parche temporal de dos fotogramas: para una imagen fija repite el fotograma, de modo que el codificador mantiene una interfaz temporal compatible con la del modelo original. Tras la normalización final, la salida es un tensor de características de 1024 dimensiones por parche, donde cada grupo consecutivo de cuatro características cubre un bloque espacial de 2 × 2 parches.

El repositorio separa explícitamente el codificador del proyector: `projector.safetensors` contiene el downsampler y el patch merger originales de GLM-5.4, que colapsan cada bloque de 2 × 2 parches en un token visual de 6144 dimensiones. Esta separación está pensada para que el usuario pueda entrenar un proyector propio sobre las características del codificador sin tocar los pesos del encoder. No se han publicado en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un extracto de GLM-5.4, dichos datos corresponden al modelo base y no se documentan aquí.

## Capacidades

- Extracción de características de imagen: devuelve representaciones de 1024 dimensiones por parche de 14 × 14 píxeles.
- Proyección opcional a tokens visuales de 6144 dimensiones mediante `projector.safetensors`, con reducción de 4 parches (bloque 2 × 2) por token.
- Interfaz compatible con Transformers mediante `AutoImageProcessor` y `AutoModel` con `trust_remote_code=True`.
- Soporte de entrada temporal de dos fotogramas (para imagen fija, el procesador duplica el fotograma).
- No genera texto ni procesa lenguaje natural: es exclusivamente un codificador visual.
- No dispone de tool calling, modo de razonamiento ni capacidades de agente.
- No se documentan capacidades multilingües (no aplica a un encoder de imagen).

## Casos de uso

- Entrenamiento de proyectores personalizados visión-lenguaje: el codificador se usa como extractor congelado y se entrena un proyector nuevo sobre las características de 1024 dimensiones, aprovechando que el repositorio separa explícitamente encoder y projector.
- Investigación en alineamiento visión-lenguaje: permite experimentar con distintas estrategias de fusión (MLP, cross-attention, resampler) sin cargar el modelo GLM-5.4 completo, reduciendo el coste computacional de cada iteración.
- Indexación y búsqueda de imágenes: las características por parche permiten construir índices vectoriales para recuperación visual o búsqueda por similitud, integrables en bases de datos vectoriales.
- Preprocesado para pipelines multimodales propios: si se dispone de un LLM con un proyector compatible, este encoder sustituye a la torre visual original en un despliegue modular.
- Extracción de características para clasificación y detección downstream: las representaciones por parche sirven como entrada a cabezales ligeros de clasificación, segmentación o detección entrenados con pocos datos.
- Análisis de imágenes médicas o industriales con adaptación de dominio: al poder congelar el encoder y entrenar solo el proyector o un cabezal, es viable ajustar el sistema a dominios específicos con presupuestos de cómputo reducidos.
- Prototipado de modelos de vídeo: la interfaz de parche temporal de dos fotogramas permite experimentar con entradas de vídeo corto sin reentrenar el encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta, ya que el recuento de parámetros no está verificado. El repositorio ocupa 1,3 GB en BF16, lo que sugiere que los pesos del encoder caben con holgura en GPUs de consumo, pero no se debe inferir el tamaño de pesos a partir del tamaño del repositorio.
- GPU recomendadas: no disponible. Por el tamaño del repositorio y el formato BF16, es probable que funcione en GPUs de consumo con al menos 8 GB de VRAM, aunque no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; el tamaño del repositorio (1,3 GB) es compatible con GPUs de gama media, pero falta verificación.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (PyTorch, torchvision, Pillow y safetensors como dependencias). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas. Como referencia cualitativa, el modelo es un extracto del codificador visual de `zai-org/GLM-5.4`, por lo que su comparación natural sería con el propio GLM-5.4 completo (que incluye el modelo de lenguaje) o con otros codificadores visuales independientes, pero no se han proporcionado datos de parámetros, contexto ni rendimiento de ninguno de ellos en la información disponible.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/glm_loop_vision | Encoder visual (extraído de GLM-5.4) | no disponible | no aplica | GLM-5-4 | Hugging Face |
| zai-org/GLM-5.4 | Modelo multimodal completo | no disponible | no disponible | GLM-5-4 | Hugging Face |
| Alternativas de codificadores visuales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, respuestas ni razonamiento; solo extrae características visuales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; el autor recomienda revisar el código antes de habilitarlo.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (1,3 GB) para estimar VRAM o requisitos de despliegue.
- La licencia GLM-5-4 incluye términos de Model as a Service; es necesario revisar `LICENSE` antes de cualquier uso comercial o de ofrecer el modelo como servicio.
- El código adaptado de Transformers conserva la licencia Apache 2.0 y los avisos upstream, por lo que conviven dos regímenes de licencia en el repositorio.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de idioma (no aplica al ser un encoder de imagen).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El proyector original se distribuye en un archivo separado (`projector.safetensors`) y debe cargarse con código dinámico; un uso incorrecto del orden de parches o del `grid_thw` produce características mal alineadas.
- No se documenta soporte para cuantización ni para frameworks de despliegue de alto rendimiento (vLLM, TGI, llama.cpp).

## Enlaces

- Hugging Face: https://huggingface.co/ChangyuLiu/glm_loop_vision
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia GLM-5.4: https://huggingface.co/ChangyuLiu/glm_loop_vision/blob/main/LICENSE
- Licencia Apache 2.0 del código adaptado: https://huggingface.co/ChangyuLiu/glm_loop_vision/blob/main/LICENSE-APACHE
- Proyector original: https://huggingface.co/ChangyuLiu/glm_loop_vision/blob/main/projector.safetensors
