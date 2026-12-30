# mavis-ai/Muse-G1.5-Q3T

## Resumen

Muse-G1.5-Q3T es una cuantización de derivación libre de datos (data-free) del modelo multimodal denso Muse Glimmer 1.5 30B de Meta, publicada por mavis-ai para su sistema R.E.V.I.S., un «Cognitive OS» local orientado a IA multiagente en macOS con Apple Silicon. No es un fine-tune: ningún entrenamiento se ha aplicado sobre el checkpoint base; el autor declara no tener derechos sobre el modelo subyacente y lo redistribuye bajo licencia Apache 2.0.

El checkpoint base es un transformer denso de 52 capas (39 de atención con ventana deslizante de 2.048 tokens y 13 de atención global), tamaño oculto 6656, MLP intermedio 19968, vocabulario 202.048 y longitud de contexto de 1.048.576 tokens, con entradas de texto, imagen y vídeo. La cuantización Q3T combina proyecciones MLP y puertas de salida de atención en trellis K3 (3 bits por peso), proyecciones q/o en 6 bits afines, k/v en 8 bits afines, embeddings y LM head en trellis K3, y torre de visión y normas en BF16.

La relevancia de esta ficha es acotada y muy técnica: el formato trellis (`.trellis`, `.suh`, `.svh`) exige los kernels de decodificación de Q.E.L.V.A.R.I., el motor de inferencia de R.E.V.I.S., y no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM. Además, el repositorio incluye el drafter oficial INT4-assistant para decodificación especulativa en formato MLX affine 4-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas: 39 de sliding-window attention de 2.048 tokens + 13 de atención global; hidden size 6656; MLP intermedio 19968; vocabulario 202.048) |
| Parametros totales | 30B (según el nombre del modelo base; el recuento no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Q3T: trellis K3 (3 bits, codebook MCG estilo EXL3, receta `v3-gss115`, rotación Hadamard de 128 puntos y vectores de signo por canal) en MLP, puertas de salida de atención, embeddings y LM head; affine 6 bits en q/o; affine 8 bits en k/v (grupo 64); BF16 en normas, torre de visión, adaptador y proyección; drafter en MLX affine 4 bits (grupo 64) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con tensores trellis `.trellis`, `.suh`, `.svh` y manifiestos JSON); librería `trellis` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal con 52 capas que alternan atención de ventana deslizante (ventana de 2.048 tokens, 39 capas) y atención global (13 capas). Emplea puertas de salida de atención (`self_attn.gate_proj` en las 52 capas), tamaño oculto 6656, MLP con tamaño intermedio 19968, vocabulario de 202.048 tokens con embedding y LM head no atados (untied) y una ventana de contexto de 1.048.576 tokens. La entrada admite texto, imágenes y vídeo, con torre de visión, adaptador y proyección.

El proceso de cuantización de mavis-ai es una receta fija y data-free: no se ha usado conjunto de calibración, redondeo de Hessian, matriz de importancia ni entrenamiento consciente de cuantización. Los tensores trellis (210 en total: gate/up/down de las 52 capas, puertas de salida de atención, embedding y LM head) se codifican minimizando el error cuadrático medio de los pesos rotados; las proyecciones de atención affine se obtienen con `mx.quantize` por redondeo al más cercano desde el BF16 fuente. La revisión de origen citada es `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`. Se incluye el drafter oficial INT4-assistant (1,87 GB) para decodificación especulativa. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional con contexto de 1.048.576 tokens.
- Comprensión de imágenes y vídeo (pipeline `image-text-to-text`, con torre de visión en BF16).
- Razonamiento de múltiples pasos y flujos de agentes, según el posicionamiento del autor para R.E.V.I.S. (Cognitive OS multiagente en local).
- Decodificación especulativa mediante el drafter INT4-assistant incluido en el bundle.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Asistente local multimodal en macOS con Apple Silicon: el modelo procesa texto, imágenes y vídeo sin salir del equipo gracias a los 14,59 GiB de pesos y al drafter de 1,87 GB, lo que encaja con un flujo de trabajo privado en escritorio.
- Análisis de documentos largos con imágenes: la ventana de 1.048.576 tokens permite cargar actas, informes o expedientes completos con figuras y tablas en una sola petición, sin fragmentación.
- Orquestación multiagente en R.E.V.I.S.: el modelo actúa como cerebro de un sistema cognitivo local que reparte tareas entre agentes, aprovechando el contexto extenso para mantener el estado de la conversación entre subtareas.
- Procesamiento de vídeo de vigilancia o grabaciones de reuniones: la entrada de vídeo combinada con contexto de un millón de tokens permite resumir secuencias largas y responder preguntas sobre eventos concretos.
- Generación asistida en entornos sin conexión: en escenarios de campo, sanidad o defensa donde no se admite tráfico saliente, el despliegue local en un Mac con Apple Silicon evita enviar datos a la nube.
- Investigación sobre cuantización trellis: el bundle documenta manifiestos (`q4t_manifest.json`, `q4t_sources.json`, `q4t-split-lineage.json`, `quantization_policy.json`) y sumas SHA-256, lo que permite reproducir y auditar la cuantización como caso de estudio de códecs trellis de 3 bits.
- Evaluación comparativa de formatos Q5T/Q4T/Q3T: al compartir receta y provenir del mismo checkpoint BF16, los tres formatos sirven para medir el impacto de la tasa K del trellis en la divergencia KL y en la calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la KLD de Q3T es superior (peor) que la del checkpoint oficial INT4, pero no aporta cifras concretas.

## Requisitos de hardware

- Peso total del repositorio: 17,6 GB; pesos del modelo: 15,66 GB decimales (14,59 GiB); drafter: 1,87 GB.
- VRAM/unified memory estimada: no disponible de forma oficial; el tamaño de pesos implica al menos ~15 GB de memoria unificada para el modelo y ~17 GB si se mantiene el drafter cargado, más overhead de KV cache y activaciones.
- GPU recomendadas: Apple Silicon (Mac con memoria unificada suficiente para alojar el modelo y el drafter); no se declara soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: potencialmente en equipos Apple Silicon con 24 GB o más de memoria unificada, según el autor; no hay datos oficiales de rendimiento ni de consumo por configuración.
- Opciones de despliegue: exclusivamente Q.E.L.V.A.R.I. (motor de inferencia de R.E.V.I.S.). El autor indica explícitamente que no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, por los kernels trellis propietarios.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Muse-G1.5-Q3T | 30B (nombre del base) | 1.048.576 | No disponible (KLD peor que INT4 oficial) | Apache 2.0 | Hugging Face (requiere Q.E.L.V.A.R.I.) |
| meta-models/Muse-Glimmer-1.5-30B (BF16 base) | 30B (nombre) | 1.048.576 | No disponible | Apache 2.0 | Hugging Face |
| Checkpoint oficial INT4 de Muse Glimmer 1.5 30B | 30B (nombre) | 1.048.576 | KLD inferior a Q3T según el autor | Apache 2.0 | Hugging Face / referencia del paquete R.E.V.I.S. |

## Limitaciones y advertencias

- El formato trellis (`.trellis`, `.suh`, `.svh`) solo es compatible con los kernels de Q.E.L.V.A.R.I.; cualquier otro runtime (`mlx-lm`, `mlx-vlm`, `transformers`, vLLM) no puede cargar el modelo.
- La cuantización es data-free, sin calibración: la KLD de Q3T es superior a la del checkpoint oficial INT4, por lo que la degradación de calidad es mayor.
- Es un derivado cuantizado, no un fine-tune; no se ha aplicado entrenamiento de ningún tipo y mavis-ai declara no poseer derechos sobre el modelo subyacente.
- La licencia Apache 2.0 viene acompañada de un `USAGE_POLICY.md` propio del bundle y otro del drafter; conviene revisar sus condiciones antes de uso comercial.
- El registro de parámetros no está verificado; el tamaño del repositorio (17,6 GB) no debe usarse para inferir número de parámetros ni requisitos de memoria.
- Sesgos conocidos, tasas de alucinación e idiomas soportados no están documentados.
- El modelo tiene 0 descargas y 0 likes en la fecha de publicación (2026-12-30); el soporte de la comunidad y la madurez del ecosistema son mínimos.
- El proyecto R.E.V.I.S. está orientado a macOS con Apple Silicon; no hay documentación de despliegue en otros sistemas.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Muse-G1.5-Q3T
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta en X de mavis-ai: https://x.com/mavis_ai_jp
