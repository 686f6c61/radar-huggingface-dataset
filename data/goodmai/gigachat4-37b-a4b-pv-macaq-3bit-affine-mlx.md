# goodmai/GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX

## Resumen

GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX es una cuantización en formato MLX del modelo GigaChat4-37B-A4B en precisión bf16, publicada por el usuario goodmai en Hugging Face. El modelo base es un MoE (Mixture of Experts) de 37 000 millones de parámetros totales y 4 000 millones de parámetros activos, desarrollado por ai-sage, orientado a ejecución en hardware Apple Silicon mediante la librería MLX.

La cuantización emplea una técnica propia denominada PV-MACaQ, que combina rotación Walsh-Hadamard por bloques de 64, normalización previa con `pre_scale = std^0.5`, barrido de umbrales MSE, pulido V-step de ±1 y reajuste por mínimos cuadrados del `pre_scale`. El resultado es un esquema híbrido con expertos enrutados a 3 bits (media de 4,21 bits por peso), capas densas, GDN y expertos compartidos a 4 bits, y embeddings y LM head a 6 bits afines.

El interés del repositorio radica en que propone una estrategia de despliegue por niveles de memoria (desde 24 GB hasta 128 GB) con streaming de expertos desde SSD y MTP, lo que permite ejecutar un MoE de 37B en equipos con memoria unificada limitada. La licencia heredada del modelo base es Noncommercial License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas densas, GDN y expertos compartidos; formato MLX |
| Parametros totales | 37B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 4B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit enrutado (4,21 bpw medio), 4-bit en densas/GDN/shared expert, 6-bit affine en embed y LM head; niveles 2-bit, 3-bit y 4-bit según tier |
| Idiomas soportados | no disponible |
| Licencia | Noncommercial License 1.0 (heredada de ai-sage/GigaChat4-37B-A4B-bf16) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base GigaChat4-37B-A4B es un transformer de tipo Mixture of Experts con 37B parámetros totales y 4B activos por token. La model card de la cuantización menciona explícitamente capas densas, capas GDN (probablemente Gated DeltaNet) y expertos compartidos, lo que sugiere una arquitectura híbrida con atención lineal o recurrente además de atención clásica. No se proporcionan detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable está en la cuantización PV-MACaQ: rotación Walsh-Hadamard por bloques de 64 para redistribuir la energía de los pesos, normalización previa con `pre_scale = std^0.5` para igualar medias, barrido de umbrales de recorte por error cuadrático medio, pulido V-step de ±1 y reajuste por mínimos cuadrados del `pre_scale`. El autor reporta una SQNR media de 19,85 dB frente a 18,68 dB de una cuantización affine RTN ingenua. Los expertos enrutados se cuantizan a 3 bits (media de 4,21 bpw), mientras que capas densas, GDN y expertos compartidos usan 4 bits y los embeddings y LM head usan 6 bits afines con grupo 64.

## Capacidades

- Generación de texto y razonamiento en el modelo base GigaChat4-37B-A4B.
- Capacidad de código y matemáticas inherente al modelo base (no detallada en la model card).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidad especial: el repositorio incluye soporte para MTP (Multi-Token Prediction) en los tiers de 64 GB o superiores, y streaming de expertos desde SSD con PLE Disk en tiers de 24 GB y 36-48 GB.
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Ejecución local en Mac con memoria unificada de 24 GB: el tier de 24 GB usa streaming de expertos desde SSD y PLE Disk con expertos enrutados a 2 bits, permitiendo ejecutar un MoE de 37B en un equipo con 14,0 GiB de working set.
- Ejecución en Mac Studio o MacBook Pro de 64 GB: el tier de 64 GB mantiene residente el modelo en Q2 con MTP, con un working set de 44,8 GiB, adecuado para asistentes de código y generación de texto en local.
- Despliegue en Mac con 96 GB: el tier de 96 GB usa IQ3 o PV-3bit residente con MTP (67,2 GiB), ofreciendo mayor fidelidad que el tier Q2 para tareas de razonamiento.
- Despliegue en Mac con 128 GB: el tier de 128 GB usa 4-bit residente con MTP (89,6 GiB), la configuración de mayor calidad de la familia PV-MACaQ.
- Investigación sobre cuantización de MoE: el repositorio documenta la técnica PV-MACaQ con métricas SQNR comparadas frente a affine RTN, útil como referencia reproducible para estudiar cuantización extrema de expertos.
- Evaluación de streaming de expertos desde SSD: los tiers de 24 GB y 36-48 GB sirven para validar pipelines de expert streaming con PLE Disk en entornos con memoria limitada.
- Prototipado de inferencia con MTP en MLX: los tiers de 64 GB o superiores permiten probar decodificación con Multi-Token Prediction en el stack MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la SQNR media de la cuantización: 19,85 dB para PV-MACaQ frente a 18,68 dB para affine RTN ingenua.

## Requisitos de hardware

- Working set objetivo según tier: 14,0 GiB (tier 24 GB, 2-bit enrutado con SSD streaming y PLE Disk), 27-36 GiB (tier 36-48 GB, 2-bit con SSD streaming y PLE Disk), 44,8 GiB (tier 64 GB, Q2 residente con MTP), 67,2 GiB (tier 96 GB, IQ3/PV-3bit residente con MTP), 89,6 GiB (tier 128 GB, 4-bit residente con MTP).
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 24, 36-48, 64, 96 o 128 GB según el tier. No se mencionan GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en consumer GPU: el formato MLX está orientado a Apple Silicon; no se indica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: librería MLX (library_name: mlx). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Tamaño del repositorio: 18,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX (este) | 37B totales / 4B activos (no verificado) | no disponible | Noncommercial License 1.0 | Hugging Face, MLX |
| ai-sage/GigaChat4-37B-A4B-bf16 | 37B totales / 4B activos | no disponible | Noncommercial License 1.0 | Hugging Face, bf16 |
| Otras cuantizaciones MLX de GigaChat4-37B-A4B | 37B totales / 4B activos | no disponible | Noncommercial License 1.0 | no disponible |

La comparativa se limita al modelo base en bf16 y a la propia cuantización, ya que no se dispone de información sobre otras alternativas comparables en la búsqueda proporcionada.

## Limitaciones y advertencias

- Licencia Noncommercial License 1.0 heredada del modelo base: restringe el uso comercial. Es imprescindible revisar `LICENSE.txt` antes de cualquier despliegue en producción.
- El recuento de parámetros (37B totales, 4B activos) proviene del nombre del modelo y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La cuantización a 3 bits en expertos enrutados (4,21 bpw medio) y 2 bits en tiers bajos introduce degradación de calidad frente a bf16, aunque el autor reporta SQNR superior a affine RTN.
- Los tiers de 24 GB y 36-48 GB dependen de streaming de expertos desde SSD y PLE Disk: el rendimiento real dependerá de la velocidad del almacenamiento y puede ser sensible a la latencia de disco.
- No se dispone de información sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinación específicos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La fecha de creación (2026-12-15) es posterior a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX
- Modelo base: ai-sage/GigaChat4-37B-A4B-bf16 (referenciado en la model card; no se proporciona URL directa en la información disponible)
