# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX es una cuantización mixta en formato MLX del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token), publicada por el usuario Jakevin. Se trata de una variante "abliterated" o "uncensored", en la que se ha reducido la tasa de rechazos de seguridad mediante una intervención en la capa 20 con alpha 1,5 sobre los pesos BF16 originales, manteniendo la licencia Apache-2.0 del modelo base.

El modelo está optimizado para inferencia en Apple Silicon mediante la librería `mlx-lm`, con una receta de cuantización mixta denominada Speed-D3 que combina 4, 6 y 8 bits según el tipo de tensor, además de una tabla PLE de n-gramas de 20.000 millones de parámetros en 3 bits. El repositorio ocupa 29,61 GB en disco y está pensado para ejecutarse en equipos con alrededor de 30 GB de memoria unificada, como un Mac con chip M4 Pro o superior.

Su relevancia actual radica en que demuestra que una cuantización agresiva de la tabla PLE (3 bits) no degrada el conocimiento del modelo, y que técnicas de inferencia sin entrenamiento (permutación cíclica de opciones, CoT adaptativo y etiquetas think) pueden elevar sustancialmente la precisión en MMLU-570, pasando de un 78,60 % a un 87,02 % en la variante MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con Gated DeltaNet y QSA, tipo transformer híbrido |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible (smoke test verificado >2048 tokens con presupuesto QSA) |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados y compartidos), 6-bit (DeltaNet, QSA, lm_head), 8-bit (hyper-connections, embed_tokens, in_proj_a/b), 3-bit (tabla PLE de n-gramas), BF16/F32 (routers, norms, conv1d, indexer QSA) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (mixed-precision, group_size=64, mode=affine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con mecanismos de atención híbridos que incluyen Gated DeltaNet y QSA (Qwen Sparse Attention), junto con hyper-connections y una tabla PLE (Probabilistic Language Embedding) de n-gramas de 20.000 millones de parámetros. La variante publicada aquí no ha sido reentrenada: es una cuantización mixta construida directamente a partir de los pesos BF16 oficiales, con una receta de precisión diferenciada por tipo de tensor (Speed-D3) que reduce el tamaño en disco a 29,61 GB manteniendo una perplejidad de 7,5229 frente a la referencia Q8_0 (7,2751) y un KL medio de 0,1013.

La intervención "abliterated" se realizó mediante una superposición BF16 en la capa 20 con alpha 1,5, la misma que en el modelo `Jakevin/Qwen4-35B-A3B-uncensored-MLX`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. Como innovación técnica destacable, el repositorio incluye un solver adaptativo de tres engranajes (`--auto-gear`) y un bloqueo de chino tradicional (`--tw-lock`) que enmascara 27.835 tokens estrictamente simplificados, todo ello sin entrenamiento adicional.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta a preguntas de opción múltiple (MMLU-570) con precisión medida del 87,02 % en la variante MLX usando el solver adaptativo.
- Razonamiento matemático y de dominio STEM, con mejora documentada en Hard-8 STEM (62,5 % → 92,5 %).
- Modo de razonamiento extendido mediante etiquetas think, activado solo en el 6,3 % de ítems disputados por el solver adaptativo.
- Permutación cíclica de opciones de respuesta para mitigar sesgos posicionales.
- Bloqueo de chino simplificado (`--tw-lock`) con 0 % de fuga.
- No incluye visión (el modelo es text-only; existe una variante VL separada).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes multi-paso en la información disponible.

## Casos de uso

- Evaluación de modelos en MMLU y benchmarks académicos: el solver adaptativo de tres engranajes permite obtener resultados de MMLU-570 con un 87,02 % de precisión en MLX, útil para investigación comparativa de cuantizaciones sin necesidad de reentrenar.
- Investigación sobre seguridad y alineamiento: la variante abliterated con 0/32 rechazos en un spot-check de 32 prompts permite estudiar el comportamiento de modelos sin filtros de seguridad en entornos controlados de investigación.
- Inferencia local en Apple Silicon: con 29,61 GB en disco y 30,61 GB de pico de memoria MLX, es adecuado para ejecutar un MoE de 35B en un Mac con M4 Pro o superior sin GPU dedicada.
- Generación de texto en chino tradicional: el bloqueo `--tw-lock` con 0 % de fuga a simplificado lo hace adecuado para aplicaciones que requieren consistencia ortográfica en chino tradicional.
- Procesamiento de contexto largo: el smoke test verificado por encima de 2048 tokens con presupuesto QSA permite tareas de resumen y análisis de documentos medianos.
- Prototipado de pipelines de cuantización mixta: la receta Speed-D3 (4/6/8 bits por tipo de tensor) sirve como referencia reproducible para investigar el impacto de la precisión diferenciada en perplejidad y velocidad.
- Benchmarking de velocidad de decodificación: con 43,75 tok/s en decodificación y 656,11 tok/s en prefill sobre M4 Pro, es útil para comparar configuraciones de hardware y cuantización.

## Benchmarks y rendimiento

Evaluado en Apple M4 Pro con `mlx-lm` estándar sobre WikiText-2 (chunks 0-19, c=512, 5.100 tokens puntuados) frente a la referencia Q8_0 GGUF abliterada (`ppl_ref=7,2751`):

| Metrica | Valor |
|---|---|
| Tamano en disco | 29,610 GB (29.609.639.624 bytes) |
| Bytes activos por token | 2555,7 MB |
| Pico de memoria MLX | 30,61 GB |
| Tiempo de primera carga | 8,46 s |
| Perplejidad (PPL) | 7,5229 |
| KL medio vs referencia | 0,101258 |
| Same Top-1 | 86,39 % |
| Prefill (512 tokens) | 656,11 tok/s |
| Decode (128 tokens) | 43,75 tok/s |
| Smoke test contexto largo | Superado (>2048 tokens con presupuesto QSA) |

Resultados de MMLU-570 con el solver adaptativo `--auto-gear` (según la model card):

| Configuracion | Precision |
|---|---|
| GGUF v2 <16 GB, sin solver | 75,09 % |
| GGUF v2 <16 GB, permutacion 4-way | 81,23 % |
| GGUF v2 <16 GB, 3-gear completo | 88,95 % |
| MLX v2, sin solver | 78,60 % |
| MLX v2, 3-gear completo | 87,02 % |
| Hard-8 STEM (GGUF v2, 3-gear) | 57,5 % → 93,8 % |
| Hard-8 STEM (MLX v2, 3-gear) | 62,5 % → 92,5 % |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: pico de 30,61 GB de memoria MLX según medición del autor; el repositorio ocupa 29,61 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 32 GB (medido en M4 Pro). No se documentan requisitos para GPU NVIDIA o AMD en esta variante MLX.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo con 24 GB o menos en esta variante MLX; el autor ofrece variantes GGUF alternativas para <16 GB y 12 GB.
- Opciones de despliegue: `mlx-lm` (librería principal, con scripts `tw_filter/smart_mc_mlx_lm.py` incluidos). Para otras plataformas existen variantes GGUF para `llama.cpp` en el mismo ecosistema del autor.
- Latencia y throughput medidos: prefill de 656,11 tok/s y decode de 43,75 tok/s en M4 Pro; primera carga en 8,46 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX (este) | 35B totales / ~3B activos | No disponible (>2048 verificado) | PPL 7,52; MMLU-570 87,02 % con solver; 43,75 tok/s decode | Apache-2.0 | MLX, 29,61 GB |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 35B totales / ~3B activos | No disponible | PPL 7,79; 55,6 tok/s con MTP | Apache-2.0 | GGUF, 19,52 GB (+0,90 GB mmproj) |
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF | 35B totales / ~3B activos | No disponible | MMLU-570 88,95 % con solver; 62,1 tok/s con MTP adaptativo | Apache-2.0 | GGUF, 15,74 GB (+0,90 GB mmproj) |
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX | 35B totales / ~3B activos | No disponible | ~63 tok/s con MTP adaptativo | Apache-2.0 | MLX, 15,83 GB RAM (+SSD PLE) |

## Limitaciones y advertencias

- La variante está marcada como "research use only" en la model card, a pesar de la licencia Apache-2.0; conviene revisar implicaciones antes de uso comercial.
- El proceso de abliteration reduce los rechazos de seguridad (0/32 en spot-check), lo que implica un riesgo elevado de generar contenido dañino o inapropiado en producción.
- Solo soporta inglés y chino; no hay evidencia de capacidades multilingües adicionales.
- No incluye torre de visión ni MTP (multi-token prediction) en esta variante concreta; existen variantes VL y con MTP separadas.
- La longitud de contexto no está documentada explícitamente; solo se ha verificado un smoke test por encima de 2048 tokens.
- El recuento de parámetros (35B totales, ~3B activos) no está verificado y procede del nombre del modelo; no debe inferirse VRAM a partir de él.
- La perplejidad (7,5229) es ligeramente superior a la referencia Q8_0 (7,2751), lo que indica una pequeña pérdida de calidad por la cuantización mixta.
- Riesgo de alucinación no cuantificado en la información disponible.
- El solver adaptativo y el bloqueo de chino tradicional son scripts externos incluidos en el repositorio, no parte del modelo en sí; su uso requiere ejecución con `mlx-lm` estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con visión: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF v2 <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF v2 <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX v2 <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Colección Speed-D3 y Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
