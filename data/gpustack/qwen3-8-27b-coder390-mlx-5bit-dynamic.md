# gpustack/Qwen3.8-27B-Coder390-MLX-5bit-dynamic

## Resumen

gpustack/Qwen3.8-27B-Coder390-MLX-5bit-dynamic es una cuantización dinámica de 5 bits calibrada con AWQ del modelo nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2, un modelo multimodal de 27.356 millones de parámetros orientado a código, razonamiento y comprensión de imágenes. Lo desarrolla gpustack como artefacto nativo para Apple Silicon, empaquetado para las librerías mlx-lm, mlx-vlm y mlx-dspark, con el objetivo de hacer viable en equipos Mac la inferencia de un modelo de este tamaño sin renunciar al torre de visión ni a la decodificación especulativa.

La pieza central es la estrategia de cuantización mixta: no se aplica un único ancho de bits, sino que las capas críticas (embeddings, lm_head, proyecciones de atención y módulos GDN) se mantienen en 8 bits, mientras que las proyecciones MLP interiores y algunas proyecciones de atención lineal bajan a 5 bits, y las partes sensibles (normalizaciones RMSNorm, parámetros de estado, convoluciones y todo el codificador visual) se preservan en BF16. El resultado son aproximadamente 19,80 GiB de pesos repartidos en cuatro shards, con un calibrado AWQ offline sobre 256 muestras.

Es relevante ahora porque demuestra una vía práctica de cuantización mixta consciente de la arquitectura para modelos multimodales grandes en el ecosistema MLX, incluyendo un borrador especulativo DFlash2-FP8 empaquetado que permite acelerar la generación en hardware Apple. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque el modelo original arrastra un linaje de ajustes muy específico que conviene auditar antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención lineal (GDN) y torre de visión; base Qwen3.5 (tag qwen3_5) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine mixta: 8 bits (Q8G64), 6 bits (Q6G64), 5 bits (Q5G64), BF16 preservado; group_size = 64; calibración AWQ |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, ~19,80 GiB; incluye speculator/ DFlash2-FP8 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer multimodal con atención lineal de tipo GDN (gated delta network, por las referencias a `linear_attn` y `A_log`, `dt_bias`, `conv1d`), combinada con atención estándar (`self_attn.{q,k,v,o}_proj`) y una torre de visión (`model.visual.*`). El nombre del modelo base sugiere un pipeline de ajuste con SFT, RLOO (variante de RLHF) y decodificación especulativa MTP/DFlash2. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset.

La aportación de esta ficha es la cuantización: calibración AWQ offline sobre 256 muestras con `seq_len = 1024` procedentes de bartowski-v3, con 128 de 128 grupos RMSNorm calibrados y sin operaciones extra en tiempo de ejecución. La asignación de precisión es por módulo: 162 módulos en 8 bits (embeddings, lm_head, proyecciones de atención y `linear_attn.in_proj_a/b`), 54 en 6 bits (proyecciones de salida de atención lineal y primeras/últimas capas MLP), 282 en 5 bits (MLP interiores y `linear_attn.in_proj_{qkv,z}`) y 686 tensores en BF16 (codificador visual, RMSNorm, `A_log`, `dt_bias`, `conv1d.weight`). Se incluye además un borrador especulativo DFlash2-FP8 para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento eficiente (el nombre del modelo base incluye "EfficientThink", con etiquetas think).
- Generación y comprensión de código (orientación "Coder390").
- Comprensión de imágenes y texto-a-texto multimodal (pipeline image-text-to-text, torre de visión preservada en BF16).
- Decodificación especulativa mediante el drafter DFlash2-FP8 empaquetado.
- Inferencia nativa en Apple Silicon vía mlx-lm, mlx-vlm y mlx-dspark.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: usar mlx-lm para autocompletado y generación de funciones (por ejemplo, fusionar slices ordenados en Rust) aprovechando el empaquetado MLX y los pesos de ~19,80 GiB que caben en memoria unificada de equipos Apple de gama alta.
- Análisis de capturas y diagramas técnicos: con mlx-vlm el modelo puede recibir una imagen y una pregunta y describir o razonar sobre ella, útil para revisar interfaces, diagramas de arquitectura o errores en pantalla.
- Revisión de código con contexto visual: combinar una captura de un fallo de CI con el código fuente para diagnosticar el problema, aprovechando la naturaleza multimodal.
- Prototipado de agentes de razonamiento en estación de trabajo: el modo de pensamiento eficiente y el drafter especulativo permiten iterar rápido en local sin depender de la nube.
- Generación acelerada en Mac mediante decodificación especulativa: usar el speculator DFlash2-FP8 con mlx-dspark para reducir la latencia en tareas de generación larga.
- Evaluación de cuantización mixta: servir como referencia para medir el impacto de la cuantización AWQ por módulo en calidad de código y visión frente al modelo BF16 original.
- Despliegue en entornos de desarrollo con requisitos de privacidad: al ejecutarse en local, evita enviar código propietario a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~19,80 GiB de pesos, más overhead de KV cache y activaciones; se recomienda un mínimo de 32 GB de memoria unificada y 48-64 GB para contexto largo.
- Hardware objetivo: Apple Silicon (series M1/M2/M3/M4 Pro, Max y Ultra). No está pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo Apple de gama alta (M-series Max/Ultra); en modelos con 16 GB no es viable.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (multimodal), mlx-dspark (decodificación especulativa con el drafter incluido).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gpustack/Qwen3.8-27B-Coder390-MLX-5bit-dynamic | 27,36 B | no disponible | MLX safetensors 5-bit mixto | Apache-2.0 | Cuantización para Apple Silicon con visión BF16 |
| Modelo base (nerkyor/Qwen3.8-27B-...) | 27,36 B | no disponible | BF16 | Apache-2.0 | Referencia sin cuantizar; mayor huella de memoria |
| Otras cuantizaciones del mismo base | 27,36 B | no disponible | GGUF/AWQ (según disponibilidad) | Apache-2.0 | No verificadas en la información disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon mediante MLX; no es compatible con CUDA, vLLM, TGI ni llama.cpp.
- La cuantización de 5 bits en módulos MLP puede degradar ligeramente la calidad frente al BF16 original; no se han publicado evaluaciones que lo cuantifiquen.
- El modelo base tiene un linaje de ajustes muy específico y poco documentado (SFT, RLOO, MTP, DFlash2); conviene auditar su comportamiento antes de producción.
- Riesgo de alucinación inherente a modelos de razonamiento y código; verificar salidas en contextos críticos.
- Idiomas soportados y longitud de contexto no documentados; no asumir cobertura multilingüe amplia.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse también la licencia y condiciones del modelo base.
- El drafter especulativo DFlash2-FP8 añade complejidad operativa y debe validarse su coherencia con los pesos cuantizados.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Qwen3.8-27B-Coder390-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
