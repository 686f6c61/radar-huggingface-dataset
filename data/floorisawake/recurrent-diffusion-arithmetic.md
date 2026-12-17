# FloorIsAwake/recurrent-diffusion-arithmetic

## Resumen

Recurrent Diffusion Arithmetic es un conjunto de checkpoints de investigación publicados por FloorIsAwake (repositorio FloorIsGround/research-papers) que acompañan al artículo *Recurrent Depth Versus Discrete Diffusion for Exact Modular Arithmetic, Long Carries, and Composed Elliptic-Curve Operations*. No es un modelo de lenguaje generalista: es una familia de modelos pequeños (entre 3,6 y 8,0 millones de parámetros) entrenados específicamente para resolver aritmética modular exacta, cadenas de acarreo adversarias y composición de operaciones sobre curvas elípticas.

La propuesta técnica combina un transformer recurrente con pesos compartidos ("looped transformer") y difusión discreta enmascarada sobre tokens de bits, con el objetivo de estudiar la generalización en longitud (extrapolación a anchos de bit `w=32` y a aritmética de 256 bits sobre secp256k1) a partir de entrenamiento únicamente en moduli primos de 8 a 16 bits. El repositorio incluye además ablaciones controladas (sin short-conv, no recurrente, con embedding de paso limitado) y semillas múltiples para separar el efecto de la arquitectura del de la inicialización.

Su relevancia es metodológica: ofrece un banco de pruebas reproducible y de bajo coste computacional para estudiar si la profundidad recurrente o la difusión discreta son el ingrediente que habilita la extrapolación exacta en tareas aritméticas, un problema abierto en el razonamiento de modelos neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con pesos compartidos (looped transformer) con preludio Gated ShortConv y bloques GatedShortConvBlock + ALiBiAttentionBlock direccional (slopes LSB/MSB/global); variantes con y sin short-conv y no recurrentes |
| Parametros totales | 3.649.664 (`Full_LoopedCarry`), 3.650.688 (`Ablation_ClampedStepEmb`), 3.841.856 (`Ablation_NoShortConv`), 7.982.912 (`Ablation_NonLooped`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la tarea opera sobre cadenas de bits de ancho variable `w`; se evalúa hasta `w=32` y 256 bits) |
| Tipos de cuantizacion | No disponible (checkpoints en BF16 para entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo aritmético, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PyTorch, `library_name: pytorch`) |

## Arquitectura y entrenamiento

El núcleo de `Full_LoopedCarry` es un `LoopedCarryDiffusion`: un preludio con `ShortConv` con puerta (`k=5`) seguido de un núcleo recurrente con pesos compartidos que alterna `GatedShortConvBlock` y `ALiBiAttentionBlock` con pendientes direccionales (LSB, MSB y global), más una residual de anclaje de bucle ("loop anchor residual") y ruido de bucle `loop_noise_std=0.02`, sin embedding de paso. Las ablaciones eliminan el short-conv (`use_short_conv=False`), descomparten los pesos en 4 núcleos de profundidad fija (`use_loop_sharing=False`, `K=4`) o añaden un `step_emb` aprendible de 4 filas con clamp `min(step, 3)`.

El entrenamiento se realizó estrictamente sobre moduli primos disjuntos de ancho de bit `W in {8, 10, 12, 14, 16}`, durante 5.500 pasos con `batch_size=256`, optimizador AdamW con `lr=8e-4` y CUDA BF16, seleccionando checkpoints únicamente sobre primos de validación (`val12`/`val16`). Se comparan tres objetivos: `diffusion_t2t` (difusión discreta enmascarada con 25% de todo-máscara y 75% con `t ~ U(0.05, 1.0)`, autocorrección de tokens visibles con `self_correct_prob=0.25` y supervisión profunda de bucle 0,3 intermedio / 0,7 final), `direct_sum` (control de entropía cruzada sobre todos los bits con entrada siempre todo-MASK, con digest inicial de parámetros y flujo de batches idénticos por arquitectura y semilla) y `mask_only` (difusión enmascarada sin corrupción de tokens visibles, `self_correct_prob=0.0`).

## Capacidades

- Aritmética modular exacta con extrapolación de ancho: `add_mod`, `sub_mod` y `dbl_add_mod`, con precisión del 100,0% en zero-shot a `w=32` con `K=6` bucles para `Full_LoopedCarry`.
- Cadenas de acarreo adversarias (`Adv w64_L48`, `K=24` en modelos con bucle o `K=4` en el no recurrente), con tasas de acierto del 48,4% en la configuración principal.
- Composición de operaciones sobre curvas elípticas: evaluación zero-shot de aritmética de 256 bits sobre secp256k1 con Jacobiano directo suministrado, con resultados entre el 33,0% y el 78,5% según semilla y objetivo.
- Difusión discreta enmascarada con autocorrección de tokens visibles (objetivo `diffusion_t2t`).
- Profundidad recurrente ajustable en inferencia mediante el número de bucles `K` (evaluado con `K=4` y `K=6`).
- No dispone de generación de lenguaje, tool calling, capacidades de agente, visión ni audio: es un modelo de dominio cerrado orientado a tareas aritméticas.

## Casos de uso

- Investigación sobre generalización en longitud: usar los checkpoints para reproducir el experimento de extrapolación de `w=8..16` a `w=32` y medir cómo varía la precisión exacta con el número de bucles `K`, comparando `Full_LoopedCarry` frente a `Ablation_NonLooped`.
- Estudio de difusión discreta frente a profundidad recurrente: los pares `diffusion_t2t`, `direct_sum` y `mask_only` con semillas 2026-2028 y digest de parámetros idéntico permiten aislar el efecto del objetivo de entrenamiento sin confundirlo con la inicialización.
- Verificación de aritmética modular en criptografía: evaluar la precisión zero-shot en operaciones de 256 bits sobre secp256k1 como paso previo al diseño de rutinas neuronales de composición de puntos en curvas elípticas.
- Análisis de robustez ante cadenas de acarreo adversarias: el conjunto `Adv w64_L48` sirve como test de estrés para medir si el modelo mantiene precisión cuando las cadenas de acarreo se construyen de forma adversarial.
- Ablaciones de componentes arquitectónicos: comparar `Full_LoopedCarry` con `Ablation_NoShortConv` y `Ablation_ClampedStepEmb` para cuantificar la contribución del short-conv direccional y del embedding de paso.
- Reproducción de resultados de artículo: el repositorio incluye una suite de reproducción en GitHub y hashes SHA-256 por checkpoint para validar la integridad de los pesos antes de ejecutar los experimentos.

## Benchmarks y rendimiento

Resultados publicados en la model card (precisión exacta; `K` indica número de bucles en inferencia):

| Modelo | Parametros | Zero-Shot `w=32` | Zero-Shot 256b secp256k1 | Adv `w64_L48` |
|---|---:|---:|---:|---:|
| `stage12_full_looped_carry` | 3.649.664 | 100,0% (K=6) | 59,2% (K=6) | 48,4% |
| `stage12_clamped_step_emb` | 3.650.688 | 100,0% (K=6) | 59,0% (K=6) | 48,4% |
| `stage12_no_short_conv` | 3.841.856 | 100,0% (K=6) | 43,0% (K=6) | 94,9% |
| `stage12_non_looped` | 7.982.912 | 100,0% (K=4) | 53,3% (K=4) | 48,4% (K=4) |
| `matched_no_short_conv_diffusion_t2t_seed2026` | 3.841.856 | 100,0% (K=6) | 50,2% (K=6) | 11,3% |
| `matched_no_short_conv_diffusion_t2t_seed2027` | 3.841.856 | 100,0% (K=6) | 59,0% (K=6) | 55,1% |
| `matched_no_short_conv_diffusion_t2t_seed2028` | 3.841.856 | 99,8% (K=6) | 36,1% (K=6) | 48,4% |
| `matched_full_looped_carry_diffusion_t2t_seed2026` | 3.649.664 | 100,0% (K=6) | 78,5% (K=6) | 48,4% |
| `matched_full_looped_carry_diffusion_t2t_seed2027` | 3.649.664 | 100,0% (K=6) | 46,7% (K=6) | 48,4% |
| `matched_full_looped_carry_diffusion_t2t_seed2028` | 3.649.664 | 100,0% (K=6) | 46,7% (K=6) | 48,4% |
| `matched_full_looped_carry_direct_sum_seed2026` | 3.649.664 | 100,0% (K=6) | 33,0% (K=6) | 48,4% |
| `matched_full_looped_carry_direct_sum_seed2027` | 3.649.664 | 100,0% (K=6) | 47,1% (K=6) | 49,2% |
| `matched_full_looped_carry_direct_sum_seed2028` | 3.649.664 | 100,0% (K=6) | 46,7% (K=6) | 48,4% |
| `matched_full_looped_carry_mask_only_seed2026` | 3.649.664 | 100,0% (K=6) | 67,6% (K=6) | 48,4% |
| `matched_no_short_conv_direct_sum_seed2026` | 3.841.856 | 100,0% (K=6) | 56,6% (K=6) | 48,4% |
| `matched_no_short_conv_direct_sum_seed2027` | 3.841.856 | 100,0% (K=6) | 58,6% (K=6) | 44,9% |
| `matched_no_short_conv_direct_sum_seed2028` | 3.841.856 | 100,0% (K=6) | 46,9% (K=6) | 34,8% |
| `matched_no_short_conv_mask_only_seed2026` | 3.841.856 | 96,5% (K=6) | 28,7% (K=6) | 14,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son las específicas del artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para los modelos de 3,6-3,8 M de parámetros y alrededor de 1 GB para la variante no recurrente de 8,0 M; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte BF16 (A100, H100, RTX 4090, RTX 3090) es sobrada; el entrenamiento se realizó en CUDA BF16 y el modelo cabe en GPUs de gama de entrada e incluso en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU o CPU para inferencia puntual.
- Opciones de despliegue: PyTorch con safetensors como vía principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y no son aplicables al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (transformers recurrentes o modelos de difusión discreta entrenados para aritmética modular exacta con extrapolación de ancho); las alternativas más cercanas serían los propios checkpoints de ablación del mismo repositorio, ya listados en la tabla de benchmarks.

## Limitaciones y advertencias

- Dominio cerrado: el modelo solo resuelve las tareas aritméticas para las que fue entrenado (`add_mod`, `sub_mod`, `dbl_add_mod`, cadenas de acarreo y composición sobre curvas elípticas); no es un modelo de propósito general.
- Alta varianza entre semillas: en la tarea de 256 bits sobre secp256k1, `Full_LoopedCarry` con `diffusion_t2t` oscila entre el 46,7% y el 78,5% según la semilla, y `Ablation_NoShortConv` entre el 36,1% y el 59,0%; no debe asumirse un rendimiento estable sin evaluar la semilla concreta.
- Precisión incompleta en las tareas más duras: incluso el mejor checkpoint se queda en el 59,2% en 256 bits secp256k1 y en el 48,4% en cadenas de acarreo adversarias `w64_L48`, por lo que no es apto para uso criptográfico real.
- Entrenamiento limitado a moduli primos de 8 a 16 bits: el rendimiento fuera de ese régimen depende por completo de la extrapolación y no está garantizado.
- Licencia no disponible: no se especifica licencia en la model card ni en los metadatos, por lo que el uso comercial queda sin marco legal explícito y requiere contactar con el autor.
- Repositorio de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Los checkpoints están pensados para reproducir el artículo; la carga requiere el código del repositorio de GitHub, no una librería estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/FloorIsAwake/recurrent-diffusion-arithmetic
- Artículo (PDF): https://github.com/FloorIsGround/research-papers/blob/main/papers/recurrent-diffusion-arithmetic/paper/main.pdf
- Código y suite de reproducción: https://github.com/FloorIsGround/research-papers/tree/main/papers/recurrent-diffusion-arithmetic
- Colección de artículos: https://github.com/FloorIsGround/research-papers
