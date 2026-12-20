# g-oQ/Muse-Glimmer-1.5-30B-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-oQ4e es una cuantización mixta del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario g-oQ mediante la herramienta oQ (oMLX v0.8.7) del proyecto jundot/omlx. El checkpoint está en formato MLX, pensado para ejecutarse en hardware de Apple Silicon (frameworks MLX), y combina capas cuantizadas en 4, 5 y 6 bits con un pequeño porcentaje de pesos en BF16 sin cuantizar.

El modelo base es multimodal: el checkpoint contiene 27.855B parámetros lógicos en el componente de lenguaje y 1.922B en el componente de visión, para un total de 29.777B parámetros lógicos. La cuantización no es uniforme: el 70.019% de los pesos queda en 4 bits (grupo 64), el 18.983% en 5 bits, el 4.539% en 6 bits y el 6.459% en BF16, lo que da una media efectiva de 5.523 bits por peso y un tamaño de almacenamiento de 19.147 GiB (20.558 GB).

Su relevancia es práctica: permite ejecutar un modelo de casi 30B parámetros con componente de visión en equipos con memoria unificada de Apple Silicon, reduciendo el espacio de pesos de ~60 GB en BF16 a ~20 GB con una pérdida de precisión controlada por capas. La ficha se limita a los datos publicados en el repositorio; la model card no documenta arquitectura, entrenamiento, benchmarks ni licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo declara library_name: mlx y la familia muse_glimmer; no se detalla si es transformer, MoE o híbrida) |
| Parametros totales | 29.777B lógicos (27.855B lenguaje + 1.922B visión) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64 (70.019% de pesos), affine 5-bit grupo 64 (18.983%), affine 6-bit grupo 64 (4.539%), BF16 (6.459%); media efectiva 5.523 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (tag mlx, librería mlx) |
| Tamano del repo | 20.6 GB (20.558 GB / 19.147 GiB de almacenamiento de pesos) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Version de cuantizacion | oMLX v0.8.7 (re-cuantizado el 2026-12-20) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento. Los únicos datos técnicos disponibles son los de la cuantización: el checkpoint se generó con oQ (oMLX v0.8.7), una herramienta de cuantización de precisión mixta para MLX, y se organiza en dos componentes separados, lenguaje (27.855B parámetros lógicos, 16.715 GB / 15.567 GiB) y visión (1.922B parámetros lógicos, 3.844 GB / 3.580 GiB).

La innovación técnica destacable es el reparto no uniforme de precisión: la mayor parte de los pesos (20.849B, 70.019%) se almacena en affine 4-bit con grupo de 64, mientras que 5.652B pasan a 5 bits y 1.352B a 6 bits, y 1.923B se mantienen en BF16. Esta asignación selectiva de bits por tensor es típica de esquemas de cuantización mixta que preservan en mayor precisión las capas más sensibles (por ejemplo, embeddings, cabezas de salida o proyecciones críticas) y comprimen más el resto. El resultado es un checkpoint de 19.147 GiB con 5.523 bits/peso efectivos, frente a los ~59.5 GB que ocuparían los 29.777B parámetros en BF16. No se documenta número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de ajuste.

## Capacidades

- Generación de texto: el componente de lenguaje de 27.855B parámetros lógicos está presente en el checkpoint.
- Procesamiento de visión: el checkpoint incluye un componente de visión de 1.922B parámetros lógicos, por lo que el modelo base es multimodal imagen-texto.
- Razonamiento, código y matemáticas: no disponible; la model card no detalla capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Audio: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint está en formato MLX y ocupa 19.147 GiB, por lo que puede cargarse en equipos con memoria unificada de 32 GB o superior (dejando margen para KV cache y activaciones) usando la librería mlx o mlx-lm. Es el caso de uso principal dado el formato del repo.
- Asistente multimodal de escritorio: al incluir un componente de visión de 1.922B parámetros, el modelo puede emplearse para describir imágenes, extraer texto de capturas o responder preguntas sobre documentos escaneados en flujos locales sin conexión a la nube.
- Prototipado de aplicaciones de visión y lenguaje en investigación: permite validar pipelines imagen-texto en un portátil Apple sin depender de GPUs dedicadas, con un coste de memoria de ~20 GB.
- Evaluación comparativa de cuantización: el reparto detallado de bits por tensor (4/5/6 bits y BF16) lo convierte en un punto de referencia útil para medir la degradación de calidad frente al modelo base en BF16 en tareas de lenguaje y visión.
- Procesamiento por lotes en estaciones de trabajo Mac: con 27.855B parámetros de lenguaje, es adecuado para tareas de resumen, clasificación y generación de texto en entornos donde no hay acceso a GPUs NVIDIA.
- Servicio de inferencia interno en Mac Studio: mediante mlx-lm.server o integraciones MLX equivalentes, puede exponerse una API local para equipos de desarrollo que necesiten un modelo multimodal privado sin salida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de compresión (bits por peso y tamaño de almacenamiento), no evaluaciones de calidad (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: ~19.147 GiB solo para los pesos; con KV cache y activaciones, se recomienda un mínimo de 24 GB de memoria unificada y, de forma cómoda, 32 GB o más.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M1, M2, M3 y M4, con preferencia por variantes Pro/Max/Ultra por su mayor ancho de banda de memoria). No es un checkpoint para GPUs NVIDIA en su formato actual.
- ¿Cabe en GPU consumer? En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no se puede cargar directamente en MLX; requeriría reconvertir a GGUF/safetensors estándar y volver a cuantizar. En Apple Silicon, sí cabe en equipos con 32 GB o más de memoria unificada.
- Opciones de despliegue: mlx y mlx-lm (librería declarada en el repo), mlx-lm.server para exponer una API compatible con OpenAI. No se distribuye en GGUF, por lo que llama.cpp, Ollama y vLLM no son aplicables sin conversión previa.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4e | 29.777B lógicos (5.523 bits/peso efectivos) | no disponible | MLX safetensors, ~19.1 GiB | no disponible | Cuantización mixta 4/5/6 bits + BF16; multimodal |
| Muse-Glimmer-1.5-30B (base) | 29.777B lógicos | no disponible | BF16, ~59.5 GB estimados a partir de los parámetros | no disponible | Referencia sin cuantizar del mismo modelo |
| Alternativas de ~30B en MLX | no disponible | no disponible | MLX | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con modelos de la misma categoría; la model card no incluye benchmarks ni referencias a alternativas.

## Limitaciones y advertencias

- La cuantización mixta a 5.523 bits/peso efectivos introduce pérdida de precisión frente al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa degradación.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-20, por lo que no hay evidencia comunitaria de calidad ni de estabilidad.
- La licencia no está declarada en el repo; antes de cualquier uso comercial es necesario consultar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B.
- No se declaran idiomas soportados ni longitud de contexto; no se debe asumir cobertura multilingüe ni ventanas largas sin verificar la model card del modelo base.
- El formato es exclusivamente MLX: no es directamente utilizable en ecosistemas NVIDIA, vLLM, TGI, llama.cpp u Ollama sin conversión y recuantización.
- La model card advierte de que el checkpoint se recuantizó el 2026-12-20 con oMLX v0.8.7 y pide volver a descargar copias anteriores; versiones previas pueden diferir en el reparto de bits.
- Riesgo de alucinación y sesgos: no disponible; no hay documentación al respecto en la información proporcionada.
- El recuento de parámetros se presenta como lógico y no verificado; no debe inferirse el tamaño de los pesos ni los requisitos de VRAM a partir de él sin consultar las tablas de almacenamiento del repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/g-oQ/Muse-Glimmer-1.5-30B-oQ4e
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en el repo; no se proporciona URL directa en la información disponible)
