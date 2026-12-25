# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit es una cuantizacion en 3 bits para MLX de Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, un modelo derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview (familia Mistral 5 Nano, en colaboracion con NVIDIA a traves de Nemotron Coalition). El modelo base fue sometido a un proceso de "abliteracion" de rechazo en dos pasadas, de modo que la variante Uncensored elimina parte de las respuestas de negativa del modelo original a cambio de una pequena perdida de rendimiento.

La arquitectura es un modelo de mezcla de expertos (MoE) con 95.2B parametros totales y 6.7B activos, ventana de contexto de 1 millon de tokens y entrada multimodal texto-imagen. Esta version concreta (subida por el usuario hletrd) pesa 48.16 GB en el repositorio, con pesos de vision mantenidos en BF16 y cuantizacion de 3 bits (3.85 bits por peso de media) para el resto, pensada para ejecutarse en Apple Silicon mediante Metal.

Su relevancia radica en que aproxima un modelo frontier MoE de 95B a un formato cuantizado de bajo peso y a una biblioteca (MLX) todavia sin soporte upstream de `mlx-lm` para `mistral_large5`, por lo que el autor incluye un cargador independiente. Es util para desarrolladores e investigadores que quieran evaluar el NemoChonk en Mac con memoria unificada y sin depender de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `mistral_large5`), multimodal texto-imagen |
| Parametros totales | 95.2B (95.2 mil millones) |
| Parametros activos | 6.7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 3-bit + 8-bit (MLX, 3.85 bpw de media); pesos de vision en BF16 |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (MLX) + `tekken.json` (tokenizer) |
| Tamano del repositorio | 48.2 GB |
| Tokenizer | n4-v6 (~262k de vocabulario) |
| Modo de razonamiento | reasoning_effort: low / high / max (por defecto high) |
| Pipeline | image-text-to-text |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts denominado Mistral 5 Nano Preview, desarrollado por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. Emplea 95.2B de parametros totales de los que solo 6.7B se activan por token, lo que permite un coste de inferencia de un modelo del orden de 7B manteniendo comportamiento de un modelo de ~95B. La model card del autor original indica soporte para 1M tokens de contexto, entrada multimodal de texto e imagen y tokenizer n4-v6 con vocabulario de ~262k.

El repositorio aqui descrito es una cuantizacion MLX 3-bit del base abliterado (`Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored`, commit `b53157c9e7`), que a su vez deriva del `mistralai/NemoChonk-Nano-95B-A7B-Preview` original con "2-pass refusal-abliterated". Es decir, se modificaron los pesos en dos pasadas para suprimir respuestas de rechazo. Los pesos de vision se dejaron en BF16. Como `mlx-lm` todavia no da soporte upstream a la arquitectura `mistral_large5`, el repositorio incluye `mlx_mistral_large5.py`, un cargador Metal independiente para Apple Silicon. Datos concretos de entrenamiento (numero de tokens, composicion del dataset, corpus, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (`reasoning_effort` = low / high / max), permitiendo intercambiar latencia y precision por peticion.
- Razonamiento de multiples pasos y cadenas largas coherentes gracias a la ventana de 1M tokens.
- Generacion de codigo y tareas de programacion (segun la model card del base).
- Matematicas (evaluado con GSM8K 5-shot; ver tabla de benchmarks).
- Vision: entrada texto-imagen con salida de texto (pipeline `image-text-to-text`).
- Multilingue en aproximadamente 50 idiomas.
- Modo de razonamiento con etiquetas think: el cierre de dicha etiqueta se usa para medir `thinking closed` en las evaluaciones del autor.
- Variante "uncensored / abliterated": menor tendencia a rechazar peticiones que el modelo original, a cambio de cierta perdida de alineamiento de seguridad.
- Compatible con instrucciones de chat mediante `ChatCompletionRequest` de `mistral-common`.

## Casos de uso

- **Asistentes conversacionales y copilots en produccion**: el modelo combina 6.7B parametros activos (coste de inferencia contenido) con calidad de 95B y 1M de contexto, adecuado para sesiones largas multiuso.
- **Procesado de documentos extensos**: libros completos, expedientes o informes tecnicos de cientos de miles de tokens caben en una sola peticion, sin necesidad de trocear con RAG, gracias a los 1M tokens de ventana.
- **Flujos agenticos de multiples pasos**: el contexto largo permite mantener historial prolongado de herramientas y estado de la tarea; el razonamiento configurable permite usar modo `low` para pasos rapidos y `high`/`max` para decisiones criticas.
- **Generacion de codigo en editor o CI**: integrable como backend de autocompletado y refactorizacion, con la ventaja de que el tokenizer n4-v6 (~262k) reduce fragmentacion en codigo.
- **Analisis de imagenes + texto en un mismo prompt**: por ejemplo, interpretar capturas de UI, diagramas o facturas y devolver texto estructurado; util en tareas de soporte a usuario o documentacion tecnica.
- **Traduccion y procesamiento multilingue**: al soportar ~50 idiomas, puede usarse en pipelines de localizacion y resumen de documentos en multiples idiomas.
- **Investigacion y experimentos en Apple Silicon**: su proposito principal en este repo es permitir a investigadores probar un MoE frontier de ~95B en Mac con Metal, sin GPU NVIDIA, usando el cargador `mlx_mistral_large5.py`.
- **Sintesis y evaluacion de prompts con comportamiento menos restrictivo**: la variante abliterated permite estudiar respuestas de modelos sin filtros de rechazo para investigacion de alineamiento o red-teaming controlado.

## Benchmarks y rendimiento

### Calidad de cuantizacion (MLX-3bit vs referencia nativa)

Evaluado contra el `mistralai/NemoChonk-Nano-95B-A7B-Preview` sin modificar sobre WikiText-2, Mistral v15 chat y texto held-out (`160x512` tokens, con el desplazamiento introducido por la abliteracion incluido):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48.16 GB | 3.85 | 0.07734 | 0.07160 | 0.06119 | 0.09922 | 89.11% | 7/7 |

### Capacidad vs base (evaluado en GGUF MXFP4_MOE con llama.cpp)

Greedy (`temperature=0`), `reasoning_effort="low"`, thinking closed (etiquetas think cerradas) y `max_length=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83.43% | 81.61% | -1.82 pp |
| GSM8K (5-shot) | Strict / Flex | 93.86% / 91.51% | 92.65% / 81.73% | -1.21 / -9.78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72.78% | 72.10% | -0.68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83.92% | 83.78% | -0.14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72.64% / 79.26% | 71.72% / 79.38% | -0.92 / +0.12 pp |

Nota: estos numeros se obtuvieron en GGUF MXFP4_MOE con llama.cpp, no directamente sobre los pesos MLX-3bit; el autor lo senala como referencia cualitativa.

## Requisitos de hardware

- **Tamano de pesos**: 48.16 GB en el repositorio (MLX 3-bit + 8-bit; vision en BF16).
- **Memoria unificada estimada para inferencia**: al menos ~50-60 GB de memoria unificada disponible en Apple Silicon (los pesos de 48.16 GB + KV cache para contextos largos; con 1M tokens la caché puede anadir decenas de GB segun la precision).
- **Equipos Apple Silicon compatibles**: Mac Studio M2 Ultra / M3 Ultra (192 GB), Mac Pro M2 Ultra (hasta 192 GB) y, con margen mas ajustado, MacBook Pro M3 Max 128 GB / M4 Max 128 GB. En equipos de 64 GB puede caber solo con contextos cortos y KV cache reducida.
- **GPU recomendada para el modelo base sin cuantizar**: 1x H100 o 1x H200 en FP8 segun la model card original; en version MXFP4 cabe en 1 GPU (H100/H200).
- **Consumer GPU NVIDIA**: el formato de este repo es MLX (Apple Metal), por lo que no se ejecuta directamente en CUDA; para RTX 4090 (24 GB) habria que usar cuantizaciones GGUF mas agresivas del modelo base, no disponibles aqui.
- **Opciones de despliegue**: este repositorio, solo MLX (via el cargador `mlx_mistral_large5.py` incluido y `mistral-common`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers upstream hasta que `mlx-lm` u otros frameworks anadan soporte a `mistral_large5`.
- **Latencia y throughput**: no disponibles (no se han publicado medidas).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original Mistral 5 Nano) | 95.2B / 6.7B | 1M tokens | Texto-imagen | Mistral 5 Ecosystem Open-Weight License | HF (Mistral AI) |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (base de este repo) | 95.2B / 6.7B | 1M tokens | Texto-imagen | Mistral 5 Ecosystem Open-Weight License | HF (Xylolabs) |
| Este repositorio (MLX-3bit) | 95.2B / 6.7B | 1M tokens | Texto-imagen | Mistral 5 Ecosystem Open-Weight License | HF (hletrd) |

Comparativas con otros modelos de la misma categoria (p.ej. Qwen3 MoE, DeepSeek-V3, Mixtral) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- **Abliteracion y seguridad**: la variante "Uncensored" fue abliterada en dos pasadas; reduce la fiabilidad de los mecanismos de rechazo del modelo original y puede producir contenido inapropiado, incluyendo material sensible o legalmente arriesgado. No se recomienda su despliegue en entornos de atencion al cliente o produccion publica sin filtros adicionales.
- **Perdida de rendimiento frente al base**: hasta -1.82 pp en MMLU y -9.78 pp en GSM8K Flex, segun los propios benchmarks del autor; el cambio no es neutro.
- **Contexto de 1M tokens**: el modelo soporta 1M, pero la evidencia de rendimiento en contextos muy largos no se ha publicado. Ademas, la KV cache a 1M tokens puede consumir decenas de GB adicionales en Apple Silicon.
- **Licencia**: Mistral 5 Ecosystem Open-Weight License (`license: other`); no es licencia Apache/MIT. Se deben revisar los terminos de uso comercial y redistribucion antes de desplegar.
- **Riesgo de alucinacion**: como cualquier LLM, puede inventar hechos, citas o codigo; no hay salvaguardas adicionales por el hecho de estar abliterado.
- **Idiomas y evaluacion multilingue**: la model card declara ~50 idiomas pero no hay evaluaciones por idioma publicadas.
- **Soporte de frameworks**: `mlx-lm` todavia no da soporte upstream a `mistral_large5`; el cargador incluido es un script independiente no versionado por MLX; cambios futuros en `mlx` o `mistral-common` podrian romper la carga.
- **Solo Apple Silicon**: el repo esta pensado para MLX; no es usable en GPU NVIDIA o AMD directamente sin reconvertir.
- **Calidad de los GGUF benchmarks**: los datos de capacidad se midieron en MXFP4_MOE GGUF, no en estos pesos MLX-3bit; puede haber discrepancias no cuantificadas.
- **Formato de chat**: requiere `mistral-common` y `tekken.json`; no hay plantilla Jinja estandar para transformers, lo que complica la integracion en pipelines habituales.
- **Recuento de parametros sin verificar**: segun la informacion del Hub, el recuento no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Modelo base (Uncensored): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base original de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Organizacion Xylolabs en Hugging Face: https://huggingface.co/Xylolabs
- Organizacion Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Repositorio de tooling Xylolabs (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero BENCHMARKS.md citado en la card: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
