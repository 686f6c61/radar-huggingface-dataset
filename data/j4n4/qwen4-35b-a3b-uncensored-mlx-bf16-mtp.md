# j4n4/Qwen4-35B-A3B-Uncensored-MLX-bf16-MTP

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-bf16-MTP es una conversión a formato MLX en precisión completa BF16 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen/Qwen4-35B-A3B. El autor de la conversión es j4n4, y el resultado está pensado para ejecutarse en Apple Silicon mediante la librería MLX y el runtime oMLX. Se trata de una variante "uncensored" o abliterated, es decir, con las capas de rechazo mitigadas respecto al modelo original de Qwen.

La arquitectura es un transformer de tipo mixture-of-experts (MoE) con 35.038B parámetros en el backbone lingüístico y 3B activos por token (denominación A3B). Incluye además un codificador de visión de 0.447B, una cabeza MTP (multi-token prediction) de 0.859B y una tabla de embeddings N-gram de 20.480B parámetros, lo que eleva el total lógico a 56.823B. El pipeline declarado es image-text-to-text, por lo que admite entradas multimodales.

El checkpoint es relevante para quien necesite una base MLX BF16 sin pérdida para cuantización personalizada, o para ejecutar el modelo en Macs con 96-192 GB de memoria unificada. El repo ocupa 73.4 GB y requiere trust_remote_code por los ficheros Python de tokenizador y procesador incluidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con visión, MTP y embeddings N-gram |
| Parámetros totales | 56.823B lógicos (35.038B backbone + 20.480B N-gram + 0.447B visión + 0.859B MTP) |
| Parámetros activos | 3B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint base para cuantización personalizada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, BF16) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 35.038B parámetros en el backbone y 3B activos por token. Incorpora un codificador de visión de 0.447B que habilita el pipeline image-text-to-text, una cabeza MTP de 0.859B para predicción multi-token y una tabla de embeddings N-gram de 20.480B parámetros (40.96 GB en BF16) que en oMLX puede residir en memoria o descargarse a SSD mediante la opción `qwen4_ple_ssd_offload`, mapeando solo las filas necesarias por token.

La conversión se realizó con el sanitizador canónico `qwen4_exp` de oMLX v0.8.5 usando `preserve_mtp=True`: los expertos se dividen y apilan en `switch_mlp`, las `conv1d` se transpone y se preservan los fragmentos MTP y PLE N-gram. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La variante "uncensored/abliterated" implica que el autor del modelo base aplicó técnicas de mitigación de rechazo, aunque no se detalla el método.

## Capacidades

- Generación de texto y razonamiento con arquitectura MoE de 3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión de 0.447B.
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "uncensored": menor tasa de rechazos en comparación con el modelo Qwen original.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está diseñado para ejecutarse en Macs con 96 GB o más de memoria unificada usando oMLX, con la tabla N-gram en SSD para reducir el uso de RAM a 67.69 GiB.
- Base para cuantización personalizada: al ser una conversión BF16 sin pérdida, sirve como punto de partida limpio para generar versiones de 8, 6 o 4 bits con MLX.
- Investigación sobre alineación y censura: la variante abliterated permite estudiar el comportamiento del modelo sin capas de rechazo en tareas de análisis de sesgos y seguridad.
- Prototipado multimodal: el codificador de visión permite experimentar con tareas image-text-to-text en local sin depender de APIs.
- Experimentación con decodificación especulativa: la cabeza MTP preservada permite medir ganancias de throughput en pipelines de generación.
- Evaluación de arquitecturas MoE con embeddings N-gram: útil para estudiar el impacto de la tabla PLE en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 113.65 GB (105.84 GiB) con la tabla N-gram en memoria; 72.69 GB (67.69 GiB) con SSD N-gram Offload activado.
- Hardware recomendado: Apple Silicon con 96 GB o más (con SSD N-gram Offload) o 128-192 GB o más (residente completo).
- GPU consumer (NVIDIA/AMD): no aplica directamente, ya que el formato es MLX para Apple Silicon.
- Opciones de despliegue: oMLX (runtime específico, requiere trust_remote_code), MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-bf16-MTP | 56.823B lógicos / 3B activos | no disponible | Apache 2.0 | MLX BF16 | Hugging Face (0 descargas) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B backbone / 3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B backbone / 3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |

## Limitaciones y advertencias

- Requiere trust_remote_code: el tokenizador y el procesador ejecutan ficheros Python incluidos en el repo (`tokenization_qwen4.py`, `processing_qwen4.py`, `encoding_qwen4.py`), lo que implica revisar el código antes de cargarlo en producción.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a GPUs NVIDIA o AMD sin reconversión.
- Requisito de memoria elevado: 67.69 GiB como mínimo con SSD offload, lo que excluye la mayoría de equipos de consumo.
- La variante "uncensored" puede generar contenido sensible o inapropiado; no se recomienda su uso directo en aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad en la información disponible.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Modelo con 0 descargas y 1 like: sin validación comunitaria ni reportes de calidad.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo base y de la variante abliterated debe evaluarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Qwen4-35B-A3B-Uncensored-MLX-bf16-MTP
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
