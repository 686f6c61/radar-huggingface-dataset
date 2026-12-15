# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX es una cuantización mixta en formato MLX del modelo Qwen4-35B-A3B (variante MoE de 35.000 millones de parámetros totales y 3.000 millones activos), desarrollada por el usuario Jakevin a partir de los pesos oficiales BF16 de Qwen y de su propia versión abliterada. El objetivo es reducir el peso en disco a 26,7 GB manteniendo una calidad cercana al original (PPL 7,79 frente a referencia 7,28) y maximizando el rendimiento en Apple Silicon mediante una receta de precisión mixta denominada Speed-D3.

El modelo incorpora además dos utilidades empaquetadas: un solucionador adaptativo de tres marchas para preguntas tipo test MMLU (`--auto-gear`) y un bloqueo de chino tradicional (`--tw-lock`) que enmascara 27.835 tokens estrictamente simplificados. Está pensado para investigación sobre modelos sin censura y para despliegue local en Macs con `mlx-lm`.

La relevancia actual radica en que demuestra que una cuantización agresiva (expertos enrutados a 4 bits, tabla PLE a 2 bits, `lm_head` a 6 bits) puede combinarse con técnicas de inferencia adaptativa para recuperar precisión sin reentrenamiento, algo útil para quienes necesitan ejecutar un MoE de 35B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Gated DeltaNet, QSA (atención con indexador) y Hyper-Connections; derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible explícitamente; se verifica decodificación con presupuesto QSA >2048 tokens |
| Tipos de cuantizacion | MLX mixta: 4-bit (expertos enrutados, DeltaNet, QSA, expertos compartidos), 6-bit (`lm_head`), 8-bit (Hyper-Connections, `in_proj_a/b`, `embed_tokens`), 2-bit (tabla PLE de 20B n-gramas), BF16/F32 (routers, normas, conv1d, indexador QSA); `group_size=64`, `mode=affine` |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer MoE con capas Gated DeltaNet (atención lineal recurrente), QSA (atención con indexador) y Hyper-Connections, más una tabla PLE (Per-Layer Embedding) de 20.000 millones de n-gramas. El autor no ha reentrenado los pesos; parte de los BF16 oficiales y aplica una cuantización mixta denominada Speed-D3 con `group_size=64` en modo affine. La abliteración se realiza con un overlay BF16 a partir de la capa L20 con alpha=1,5, el mismo usado en `Jakevin/Qwen4-35B-A3B-uncensored-MLX`.

No se dispone de información sobre el dataset de entrenamiento original de Qwen4-35B-A3B, el número de tokens ni si hubo RLHF o DPO. La innovación técnica destacable de esta ficha es la receta de cuantización (2 bits para la tabla PLE, 6 bits para `lm_head`, 8 bits para Hyper-Connections y embeddings) y las utilidades empaquetadas: el solucionador adaptativo de tres marchas, que escala preguntas inciertas a CoT corto o etiquetas think, y el bloqueo de chino tradicional.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de múltiples pasos con modo de pensamiento (etiquetas think) activable.
- Resolución de preguntas de opción múltiple mediante el solucionador adaptativo (`--auto-gear`), que combina permutación cíclica de opciones, CoT corto y razonamiento profundo en ítems inciertos.
- Cumplimiento reducido de rechazos por seguridad (1 de 32 en prueba de 32 prompts con thinking desactivado y decodificación greedy).
- Bloqueo de chino simplificado mediante `--tw-lock` (0% de fuga simplificada en la prueba del autor).
- Soporte de decodificación con presupuesto QSA para contextos superiores a 2048 tokens (verificado en smoke test).
- No incluye torre de visión ni MTP en esta variante MLX (el autor ofrece una variante VL separada).
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración (L20, alpha=1,5) comparando respuestas con la versión original, útil para equipos que analizan cómo se distribuyen los rechazos en modelos MoE.
- Evaluación de cuantizaciones en Apple Silicon: con métricas medidas (PPL 7,79; KL 0,176; top-1 83,35%) sirve como banco de pruebas reproducible para comparar recetas de cuantización mixta en chips M-series.
- Despliegue local en Macs de 32 GB o más: el peso de 26,7 GB y el pico de memoria de 27,73 GB permiten ejecutar el modelo íntegramente en memoria unificada con `mlx-lm`, sin GPU dedicada.
- Generación de texto en inglés y chino para prototipos conversacionales: la ventana de contexto verificada (>2048 tokens con presupuesto QSA) cubre diálogos multi-turno moderados.
- Resolución de exámenes tipo test en pipelines de evaluación: el script `tw_filter/smart_mc_mlx_lm.py` con `--auto-gear` enruta preguntas A/B/C/D y eleva MMLU-570 de 78,60% a 87,02% en la variante MLX v2 según el autor.
- Filtrado de variantes lingüísticas: `--tw-lock` enmascara 27.835 tokens simplificados a nivel de logits, útil para productos que requieren salida exclusivamente en chino tradicional.
- Benchmarking de inferencia: las cifras de prefill (657,31 tok/s) y decode (47,02 tok/s) en M4 Pro permiten calibrar expectativas de rendimiento antes de invertir en hardware.

## Benchmarks y rendimiento

Evaluación del autor en Apple M4 Pro con `mlx-lm` estándar sobre WikiText-2 (chunks 0-19, `c=512`, 5.100 tokens puntuados) frente a referencia GGUF Q8_0 abliterada (`ppl_ref=7,2751`):

| Metrica | Valor |
|---|---|
| Tamano en disco | 26,726 GB (26.726.497.768 bytes) |
| Bytes activos por token | 2232,6 MB |
| Pico de memoria MLX | 27,73 GB |
| Tiempo de primera carga | 7,83 s |
| PPL | 7,7882 |
| KL medio vs referencia | 0,176094 |
| Mismo Top-1 | 83,35% |
| Prefill (512 tokens) | 657,31 tok/s |
| Decode (128 tokens) | 47,02 tok/s |
| Smoke test de contexto largo | Superado (decodificación con presupuesto QSA >2048 verificada) |

Datos adicionales declarados por el autor (no medidos en esta variante MLX concreta): MMLU-570 de 78,60% a 87,02% en MLX v2 con `--auto-gear` (+8,42 pp), Hard-8 STEM de 62,5% a 92,5%; en GGUF v2 <16 GB, MMLU-570 de 75,09% a 81,23% con permutación cíclica y hasta 88,95% con escalado a CoT/think en el 6,3% de ítems disputados (p < 1e-6, McNemar exacto). Refusal spot-check: 1/32 (3,1%).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 27,73 GB de pico medido en MLX; el peso en disco es de 26,726 GB. Requiere al menos 32 GB de memoria unificada en Apple Silicon para ejecutarse sin swap.
- GPU recomendadas: Apple Silicon M-series con 32 GB o más (M4 Pro verificado por el autor). No está diseñado para GPU NVIDIA/AMD en este formato; para esas plataformas el autor publica variantes GGUF (19,52 GB, 15,74 GB, 11,03 GB).
- Cabe en GPU de consumo: en Macs de 32 GB sí; en GPUs NVIDIA de consumo no aplica este formato MLX (habría que usar las variantes GGUF del mismo autor).
- Opciones de despliegue: `mlx-lm` (librería declarada), con los scripts empaquetados `tw_filter/smart_mc_mlx_lm.py` y `tw_filter/ban_simplified_tw_token_ids.json`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput medidos: prefill 657,31 tok/s (512 tokens) y decode 47,02 tok/s (128 tokens) en M4 Pro; primera carga en 7,83 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX (esta ficha) | 35B totales / 3B activos | >2048 verificado | PPL 7,79; MMLU-570 87,02% (MLX v2 con auto-gear) | Apache-2.0 | MLX safetensors, 26,7 GB |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 35B / 3B activos | No disponible | PPL 7,79; 55,6 tok/s con MTP | Apache-2.0 | GGUF, 19,52 GB + 0,90 GB mmproj |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF | 35B / 3B activos (256E) | No disponible | MMLU-570 88,95% con auto-gear; 62,1 tok/s; refusal 0/32 | Apache-2.0 | GGUF, 15,74 GB + 0,90 GB mmproj |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF (original, sin abliterar) | 35B / 3B activos | No disponible | PPL 7,81; 55,8 tok/s con MTP | Apache-2.0 | GGUF, 19,52 GB + 0,90 GB mmproj |

No se dispone de datos comparativos frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y etiquetado como "uncensored": la reducción de rechazos (1/32 en la prueba del autor) implica que puede generar contenido sensible; el propio autor indica "research use only".
- Solo soporta inglés y chino; no hay evaluación en castellano ni en otros idiomas.
- La cuantización agresiva (2 bits en la tabla PLE, 4 bits en expertos) introduce degradación medible: PPL 7,79 frente a 7,28 de referencia y solo 83,35% de coincidencia top-1.
- El recuento de parámetros (35B totales, 3B activos) procede de la nomenclatura del modelo y está marcado como no verificado en Hugging Face; no debe usarse para inferir tamaño de pesos o VRAM.
- La licencia Apache-2.0 permite uso comercial, pero el estado abliterado y la falta de evaluaciones de seguridad formales desaconsejan su uso en producción orientada al usuario final sin filtros adicionales.
- No incluye torre de visión ni MTP en esta variante; para visión existe una variante VL separada y para MTP las variantes GGUF.
- El formato MLX limita el despliegue a hardware Apple; en otras plataformas hay que recurrir a las variantes GGUF del mismo autor.
- Los benchmarks de MMLU y Hard-8 STEM provienen del autor y se refieren a variantes v2 (GGUF/MLX) con `--auto-gear`, no a esta ficha concreta; no están replicados de forma independiente.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Variante con visión: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Colección de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
