# johmaru/revenant-e4b-thinking

## Resumen

Revenant-E4B-Thinking (`johmaru/revenant-e4b-thinking`) es un checkpoint de Gemma-4 E4B-it (`google/gemma-4-E4B-it`) ajustado mediante post-entrenamiento con el framework Halo 1.3.0 para una tarea muy concreta: reconstruir código C11 limpio, sin warnings y verificado en ejecución a partir de ensamblador x86-64 System V sin símbolos (`-O1/-O2/-O3`) emparejado con pseudo-C de Ghidra sin interfaz. Es un modelo de descompilación asistida, no un asistente generalista.

El modelo se entrenó con GRPO offline on-policy en modo Thinking-ON, con recompensas relativas de grupo que garantizan el signo (`r_pass > mean(r) > r_fail`) y con anclas de retención KL. Tras el entrenamiento LoRA (r=64, alpha=128 en 7 proyecciones lineales), el merge se realizó con un algoritmo de difusión de error GPTQ en BF16 que recupera actualizaciones sub-ULP que el redondeo estándar a BF16 perdería.

Es relevante en el contexto de la White Circle Halo Competition (pista `ft-gemma` y pista `modal`) y como ejemplo de pipeline completo de RLVR aplicado a una tarea de verificación mecánica: compilación con `clang-18` y ejecución. El checkpoint pesa unos 8.000 millones de parámetros y su repo ocupa 32,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma-4 E4B-it, modelo base de Google) |
| Parametros totales | 7.996.156.490 (~8,0 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; en evaluación se usó `max_model_len=24576` |
| Tipos de cuantizacion | GPTQ BF16 (merge de LoRA con difusión de error GPTQ en BF16); no se listan otras cuantizaciones |
| Idiomas soportados | en, code |
| Licencia | gemma (license: other, license_name: gemma) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se ajusta con LoRA (`lora_r: 64`, `lora_alpha: 128`) sobre 7 proyecciones lineales (`q/k/v/o/gate/up/down_proj`, 258 tensores), durante 1,0 epoch (358 pasos, `checkpoint-358`) en 1x H200. El entrenamiento usa GRPO offline on-policy en modo Thinking-ON con `loss_type: grpo` (normalización por longitud de secuencia 1/L), `kl_beta: 0.05`, `initial_min_log_prob: -0.5`, `min_log_prob: -1.8`, `learning_rate: 1.0e-5` con cosine decay y 8 pasos de warmup. La plantilla de chat forzada es `gemma4-text-thinking-on.jinja` con `force_chat_template: true`.

Los datos de entrenamiento son 529 grupos de train y 68 de test (2.864 y 373 trayectorias expandidas, sin fugas de holdout en las 96 funciones de evaluación): 410 grupos Gate-1 `K=6` mixtos on-policy Thinking-ON desde el modelo base, 57 grupos duros `K=16` de minado profundo (`pass >= 2/16` y traza limpia `<= 6.000` tokens, filtrando 297 tareas ruidosas o sin resolver) y 62 anclas `K=1` de retención KL con longitud mediana y cero warnings. Las recompensas son `{1.00, 0.98, 0.93, 0.15, 0.00}`: 1,00 para Clean Pass conciso (`<= L_med`), 0,98 para Clean Pass más largo, 0,93 para Pass con warnings de compilador, 0,15 para fallo de compilación limpio y 0,00 para fallo de compilación, crash, timeout, truncamiento o etiqueta de canal sin cerrar.

La innovación técnica destacable es el merge de LoRA en BF16 con GPTQ paralelo (`merge_lora_gptq_bf16.py --mode parallel`). El merge estándar round-to-nearest a BF16 anula el 77,92% de las actualizaciones LoRA sub-ULP en FP32 (`rms_delta = 2.22e-5` frente a ULP BF16 de `~1.2e-4`). Con 64 trayectorias de calibración Thinking-ON (`max_calib_tokens=4096`, `blocksize=128`, `damp_percent=0.01`), la difusión de error GPTQ reduce el error cuadrático proxy un 88,22% y la distorsión L2 de logits finales en 42 capas un 34,57% (`135.82 → 88.87`), exportando un checkpoint `bfloat16` estándar sin capas personalizadas ni sobrecoste de inferencia.

## Capacidades

- Descompilación de ensamblador x86-64 System V sin símbolos (`-O1/-O2/-O3`) a C11 limpio y sin warnings.
- Reconstrucción asistida a partir de pseudo-C de Ghidra sin interfaz (headless).
- Verificación de ejecución contra el binario original mediante compilación con `clang-18` y `CVerifier`.
- Modo Thinking-ON con trazas de razonamiento (etiquetas think) que el modelo emite antes de la respuesta final.
- Generación de código C11 y razonamiento de bajo nivel sobre convenciones de llamada, registros y estructura de funciones.
- Capacidad de seguir una plantilla de chat específica (`gemma4-text-thinking-on.jinja`).
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Análisis de malware y binarios sin símbolos: el modelo convierte funciones x86-64 despojadas de símbolos en C11 legible y compilable, lo que permite a analistas revisar lógica de forma más rápida que leyendo ensamblador directamente.
- Auditoría de seguridad de software propietario: a partir de un binario con `-O2`, se obtiene C11 reconstruido que se puede compilar y comparar en comportamiento con el original usando `clang-18` y el verificador de ejecución.
- Reconstrucción de código legacy perdido: cuando solo se conserva el binario, el modelo produce una base C11 que sirve como punto de partida para recuperar la funcionalidad y recompilarla.
- Investigación en descompilación asistida por LLM: el checkpoint y los datasets asociados (`johmaru/gemma-decompile-halo`, `johmaru/gemma-decompile-eval`) permiten reproducir ablaciones controladas sobre GRPO y sobre el merge GPTQ BF16.
- Evaluación comparativa de pipelines RLVR: el modelo sirve como referencia para medir el efecto de recompensas relativas de grupo con garantía de signo en tareas con verificación mecánica.
- Integración en flujos de ingeniería inversa con Ghidra: el modelo consume pseudo-C de Ghidra headless y devuelve C11 limpio, encajando en un pipeline automatizado de análisis de funciones.
- Generación de código C11 de bajo nivel: para tareas de programación de sistemas donde se requiere código compilable sin warnings, el modelo está ajustado específicamente para ese criterio de calidad.

## Benchmarks y rendimiento

Resultados oficiales con 3 repeticiones, mismo job (`HF Job 6b1d18efcc12545d656510b0`), comparados frente a `google/gemma-4-E4B-it` en modo Thinking-ON idéntico (`temperature=0.0`, `max_model_len=24576`, `max_tokens=16384`, `concurrency=96`, `seeds=[42, 43, 44]`, `clang-18` `CVerifier`, 25,03 min de reloj total) sobre `johmaru/gemma-decompile-eval` (`standard` N=216 + `hard` N=24):

| Suite | Metrica | Base gemma-4-E4B-it (Thinking-ON) | Revenant-E4B-Thinking | Delta |
|---|---|---:|---:|---:|
| Macro Suite (0,5/0,5) | Pass@1 (principal) | 26,93% ± 2,45% | 28,55% ± 3,01% | +1,62 pp (dentro de ±1 SD) |
| Macro Suite (0,5/0,5) | Perfect Clean (`r=1.0`) | 26,00% ± 2,28% | 27,31% ± 2,28% | +1,31 pp |
| Combined Micro (N=240) | Pass@1 | 38,47% ± 1,20% | 43,61% ± 3,94% | +5,14 pp (+13,4% rel) |
| Combined Micro (N=240) | Perfect Clean (`r=1.0`) | 36,81% ± 1,73% | 42,50% ± 4,10% | +5,69 pp (+15,5% rel) |

Ablación controlada del merge BF16 (mismo `checkpoint-358`, 3 repeticiones en Modal 1x H200, `c=96`): Parallel GPTQ BF16 recupera Standard Pass@1 de 42,28% (Simple BF16) a 48,15% (+5,87 pp, confirmado en 47,99% con `alpha=0.95`), Combined Micro de 39,03% a 44,72% (+5,69 pp) y Macro Pass@1 de 26,00% a 31,02% (+5,02 pp).

El checkpoint hermano Thinking-OFF (`johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged`) reporta 21,45% → 26,62% Macro Pass@1 en modo Thinking-OFF y consume ~1.800 tokens de finalización frente a ~4.600 del modo Thinking-ON.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~8.000 millones de parámetros en BF16, el peso completo ronda los 16 GB; en cuantizaciones de 8 bits o 4 bits bajaría a rangos aproximados de 8 GB y 4-5 GB respectivamente, pero el modelo se distribuye en safetensors BF16 y no se documentan variantes cuantizadas.
- GPU recomendadas: el autor reporta entrenamiento y evaluación en 1x H200; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no disponible. No se documenta ejecución en RTX 4090, 3090 u otras GPU de consumo.
- Opciones de despliegue: transformers (librería declarada en los metadatos del repo). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en evaluación se usó `concurrency=96`, `--enable-prefix-caching` y clamping dinámico de `max_tokens`; la evaluación completa de 1.440 generaciones (6 repeticiones × 240 tareas, `max_tokens=16384`, `max_model_len=24576`) se completó en 25,03 minutos (1.502 s) en 1x H200. No se reportan latencias por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Macro (Thinking-ON) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Revenant-E4B-Thinking | ~8,0 B | no disponible (evaluado a 24.576) | 28,55% ± 3,01% | gemma | Hugging Face |
| google/gemma-4-E4B-it (base) | ~8,0 B | no disponible (evaluado a 24.576) | 26,93% ± 2,45% | gemma | Hugging Face |
| johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged (Thinking-OFF) | ~8,0 B | no disponible | 26,62% (Thinking-OFF) | gemma | Hugging Face |

La comparativa se limita al modelo base y al checkpoint hermano Thinking-OFF, porque no se han proporcionado datos de otros modelos de descompilación en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo reconstruye código a partir de ensamblador y pseudo-C; puede producir C11 sintácticamente válido que no reproduzca el comportamiento del binario original. El autor mitiga esto con verificación de ejecución (`clang-18` `CVerifier`), pero el usuario debe verificar siempre el resultado.
- Limitaciones de contexto o idioma: soporta inglés y código; no se documentan otros idiomas. La ventana de contexto no está declarada en la model card; en evaluación se usó `max_model_len=24576`.
- Restricciones de licencia: la licencia es `gemma` (license: other), con términos en https://ai.google.dev/gemma/terms. Es obligatorio revisar esos términos antes de cualquier uso comercial.
- Caveat para producción: el modelo está ajustado exclusivamente a descompilación x86-64 System V a C11; no es un asistente generalista. En tareas fuera de ese dominio el rendimiento no está caracterizado.
- El modo Thinking-ON consume ~4.600 tokens de finalización por tarea frente a ~1.800 del checkpoint hermano Thinking-OFF, lo que incrementa la latencia y el coste por petición.
- La mejora en Macro Pass@1 (+1,62 pp) queda dentro de ±1 desviación estándar, por lo que la significancia estadística de esa métrica concreta es limitada; las mejoras en Combined Micro (+5,14 pp) son más consistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johmaru/revenant-e4b-thinking
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint hermano Thinking-OFF: https://huggingface.co/johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged
- Dataset de entrenamiento: https://huggingface.co/datasets/johmaru/gemma-decompile-halo
- Dataset de evaluación: https://huggingface.co/datasets/johmaru/gemma-decompile-eval
- Writeup técnico: https://huggingface.co/spaces/johmaru/halo-gemma4-decompile-writeup
- Framework Halo: https://github.com/whitecircle/halo
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
