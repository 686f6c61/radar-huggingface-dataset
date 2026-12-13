# johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged

## Resumen

`johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged` es un ajuste fino del modelo multimodal `google/gemma-4-E4B-it` de Google, desarrollado por el usuario `johmaru` para la competición White Circle Halo (pista `ft-gemma`). El modelo está especializado en una tarea muy concreta de ingeniería inversa: la descompilación de ensamblador x86-64 System V (generado con optimizaciones `-O1/-O2/-O3`) combinado con pseudo-C de Ghidra sin interfaz gráfica, con el objetivo de producir implementaciones en C11 limpias, sin advertencias del compilador y verificadas por ejecución.

La relevancia de este checkpoint reside en su método de entrenamiento: un GRPO offline on-policy con recompensas estrictas de tipo pass-gated, denominado por el autor "Sign-Guaranteed On-Policy Offline GRPO v2". Este enfoque garantiza matemáticamente que las candidatas que fallan reciben ventaja negativa y las que pasan completamente reciben ventaja positiva, evitando el colapso por bucle de comentarios observado en el SFT off-policy. El resultado es una mejora medible de Pass@1 sobre el modelo base en todas las suites de evaluación publicadas.

El modelo tiene 7.996.156.490 parámetros totales (formato safetensors, BF16) y se distribuye bajo los Términos de Uso de Gemma. Es un checkpoint "Thinking-OFF" que preserva el razonamiento pre-fence natural del modelo base, y el autor lo presenta como la variante rápida frente a su modelo insignia `revenant-e4b-thinking`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B), ajuste fino con LoRA fusionado |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 24.576 tokens (max_model_len usado en evaluacion) |
| Tipos de cuantizacion | BF16 (pesos publicados); GPTQ BF16 mencionado solo para el modelo insignia, no para este checkpoint |
| Idiomas soportados | en, code |
| Licencia | Gemma Terms of Use (license: other, license_name: gemma) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer multimodal de Google con capacidad image-text-to-text. Sobre esta base se aplicó un ajuste fino con LoRA (r=64, alpha=128, 7 proyecciones objetivo: q/k/v/o/gate/up/down_proj) durante 1,0 época (277 pasos) sobre una GPU H200, usando el framework Halo 1.3.0. La fusión se realizó con `merge_sft_lora.py --streaming --lora-alpha-scale 0.5`, calculando `(alpha/r) * (B @ A)` en FP32 con alpha efectivo de 64 y r=64, sobre 258/258 tensores, y convirtiendo después a BF16.

El método de entrenamiento es un GRPO offline on-policy con K=6 rollouts muestreados del modelo base a temperatura 1,0 y Thinking OFF (mediante `gemma4-text-thinking-toggle.jinja`). Las recompensas son estrictas y pass-gated: `{1.00, 0.95, 0.05, 0.00}` sobre grupos mixtos con `1 <= num_pass <= 5`, usando 369 grupos de entrenamiento y 52 de test del dataset `johmaru/gemma-decompile-halo:offline_grpo_v2`. La configuración de entrenamiento incluye `loss_type=dapo`, `advantage_method=z_norm`, `kl_beta=0.05`, `initial_min_log_prob=-0.5`, `min_log_prob=-1.8`, `learning_rate=1.5e-5` con decaimiento coseno y 8 pasos de warmup. La innovación clave es la garantía de signo en la ventaja: toda candidata fallida recibe `z_norm` estrictamente negativo y toda candidata con pass completo recibe ventaja estrictamente positiva, lo que estabiliza el aprendizaje y evita el colapso por bucle de comentarios del SFT off-policy.

## Capacidades

- Descompilación de ensamblador x86-64 System V (optimizaciones `-O1`, `-O2`, `-O3`) a C11 compilable y verificado por ejecución.
- Razonamiento sobre pseudo-C de Ghidra sin interfaz gráfica como entrada auxiliar.
- Generación de código C11 limpio, sin advertencias del compilador (`clang-18` como verificador).
- Razonamiento pre-fence natural preservado (Thinking OFF, sin etiquetas think en la salida).
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque el ajuste se centra en texto y código.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo genera trazas de razonamiento pre-fence de aproximadamente 1.800 tokens.
- Capacidades multilingües limitadas a inglés y código (según la model card).
- Modo thinking: desactivado en este checkpoint (variante Thinking-OFF).

## Casos de uso

- Descompilación asistida en ingeniería inversa: dado un listado de ensamblador x86-64 y su pseudo-C de Ghidra, el modelo genera una implementación C11 que se compila con `clang-18` y se verifica por ejecución, reduciendo el trabajo manual en análisis de binarios.
- Recuperación de código fuente aproximado: útil en auditorías de seguridad y análisis de malware donde se dispone de binarios sin símbolos y se necesita una reconstrucción funcional del código.
- Verificación automatizada de reconstrucciones: el modelo está entrenado con recompensas pass-gated, por lo que sus salidas están orientadas a pasar una verificación de compilación y ejecución, integrándose en pipelines de CI/CD con `clang` y un verificador C.
- Docencia e investigación en compiladores: permite generar pares ensamblador-C para estudiar optimizaciones `-O1/-O2/-O3` y comparar el comportamiento del compilador con la reconstrucción del modelo.
- Análisis de funciones pequeñas de un solo TU (unidad de traducción): el modelo está especializado en funciones C11 pequeñas y multi-función, adecuado para tareas de descompilación acotadas.
- Evaluación comparativa de modelos de código: sirve como referencia para medir la capacidad de descompilación de modelos Gemma 4 en benchmarks tipo Halo, con métricas de Pass@1, Perfect Clean y tasa de compilación.
- Integración en herramientas de análisis de binarios: puede conectarse vía `transformers` o vLLM (imagen `halo:vllm-0.32.0-1.3.0`) para servir inferencia a herramientas de reversing.

## Benchmarks y rendimiento

Resultados de la evaluación holdout de 3 repeticiones sobre `johmaru/gemma-decompile-eval` (96 funciones únicas, 0 solapamiento con entrenamiento, 1.440 evaluaciones, 0 errores de API/formato/truncamiento), comparados con el modelo base en el mismo job de H200 (BF16, Thinking OFF, temperatura 0,0, `max_model_len=24576`, `max_tokens=8192`, `concurrency=32`, semillas 42/43/44):

| Suite | Métrica | Base `gemma-4-E4B-it` | Este modelo | Delta |
|---|---|---:|---:|---:|
| Macro Suite (0.5/0.5) | Pass@1 | 21,45% ± 2,48% | 26,62% ± 1,62% | +5,17 pp (+24,1% rel) |
| Macro Suite (0.5/0.5) | Perfect Clean (r=1.0) | 19,91% ± 2,61% | 24,38% ± 1,74% | +4,48 pp (+22,5% rel) |
| Combined Micro (N=240) | Pass@1 | 36,39% ± 0,64% | 40,14% ± 1,05% | +3,75 pp (+10,3% rel) |
| Standard (N=216) | Pass@1 | 40,12% ± 0,27% | 43,52% ± 1,67% | +3,40 pp (O1 +4,63, O2 +1,85, O3 +3,70) |
| Hard (N=24) | Pass@1 | 2,78% ± 4,81% | 9,72% ± 4,81% | +6,94 pp (3,50x; SIMD 5,56% -> 33,33%) |
| Combined Micro (N=240) | Mean Reward | 0,7315 ± 0,0024 | 0,7410 ± 0,0156 | +0,0095 |
| Standard / Hard | Compile Rate (trade-off) | 95,52% / 77,78% | 93,67% / 69,44% | -1,85 pp / -8,33 pp |
| All Suites | Truncation Rate | 0,00% | 0,00% | 0,00 pp |

Nota del autor: las ablaciones de desarrollo de un solo disparo (`concurrency=8`, `eval_holdout.py`) registraron Base E4B en 43,98% / 8,33%, mientras que el harness oficial de 3 repeticiones (`eval_submission.py`, `concurrency=32`, mismo verificador `clang-18` y 1910,8 tokens de prompt medios) registra 40,12% ± 0,27% / 2,78% ± 4,81% debido a los desempates de 1 ULP de FlashAttention-4 BF16 con continuous batching de vLLM 0.32.0 sobre trazas de razonamiento pre-fence de ~1.800 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (7.996 millones de parámetros × 2 bytes), más overhead de contexto y KV cache; con `max_model_len=24576` y `max_tokens=8192` se recomienda al menos 24-32 GB de VRAM.
- GPU recomendadas: H200 (usada en entrenamiento y evaluación), A100 40/80 GB, H100; para el checkpoint BF16 completo se necesita una GPU con al menos 24 GB.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (por ejemplo RTX 3090/4090) para BF16 con contexto reducido; con cuantización a 8 bits o 4 bits (no publicada para este checkpoint) cabría en 12-16 GB.
- Opciones de despliegue: `transformers` (librería declarada), vLLM (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`), y fallback zero-install a `transformers` + `gcc` preinstalado en imágenes `hopper-1.3.0` sin vLLM/clang.
- Latencia y throughput: no disponibles de forma directa; la evaluación usó `concurrency=32` con vLLM 0.32.0 y FlashAttention-4 BF16, con 0% de truncamiento sobre `max_tokens=8192`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 (Standard) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged` | 7.996 M | 24.576 | 43,52% ± 1,67% | Gemma Terms of Use | Hugging Face (24 descargas) |
| `google/gemma-4-E4B-it` (base) | no disponible en la información | no disponible | 40,12% ± 0,27% | Gemma Terms of Use | Hugging Face |
| `johmaru/revenant-e4b-thinking` (insignia del autor) | no disponible en la información | no disponible | 47,38% (Standard Pass@1) | no disponible | Hugging Face |

El modelo insignia del mismo autor, `revenant-e4b-thinking`, supera a este checkpoint en Pass@1 estándar (47,38% frente a 43,52%) y en Macro Pass@1 oficial (28,55% frente a 26,62%), pero incorpora Thinking-ON y Parallel GPTQ BF16, por lo que este checkpoint se posiciona como la variante rápida Thinking-OFF.

## Limitaciones y advertencias

- El gating estricto de pass intercambia tasa de compilación bruta por ganancias de Pass@1 verificado por ejecución: -1,85 pp en Standard y -8,33 pp en Hard.
- Dips menores en las categorías `array_pointer` (-3,70 pp) y `state_machine` (-2,78 pp); `hard_jumptable_fsm` y `hard_struct_layout` permanecen en 0,00%.
- Entrenado y evaluado sobre funciones C11 sintéticas de un solo TU y multi-función pequeñas de x86-64 System V, no sobre binarios completos sin símbolos.
- Idiomas limitados a inglés y código; no se declara soporte multilingüe natural.
- Riesgo de alucinación inherente a la generación de código: las salidas deben verificarse con compilador y ejecución antes de usarse en producción.
- Licencia Gemma Terms of Use: restricciones de uso comercial según los términos de Google; revisar compatibilidad antes de desplegar en producto.
- Derivado de `google/gemma-4-E4B-it`, por lo que hereda los sesgos y limitaciones del modelo base, no detallados en la información disponible.
- No se han publicado datos de tool calling, function calling ni soporte de agentes para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo insignia del autor: https://huggingface.co/johmaru/revenant-e4b-thinking
- Writeup del autor: https://huggingface.co/spaces/johmaru/halo-gemma4-decompile-writeup
- Dataset de entrenamiento: https://huggingface.co/datasets/johmaru/gemma-decompile-halo
- Dataset de evaluación: https://huggingface.co/datasets/johmaru/gemma-decompile-eval
- Framework Halo: https://github.com/whitecircle/halo
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
