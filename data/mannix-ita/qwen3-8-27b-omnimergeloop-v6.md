# ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6

## Resumen

Qwen3.8-27B-OmnimergeLoop-v6 es un modelo derivado de Qwen3.8-27B-Omnimerge-v6 (a su vez un merge de la familia Qwen3.5 de 27B) al que se le ha añadido un adaptador de bucle de profundidad recurrente (recurrent-depth loop adapter). Lo publica el usuario ManniX-ITA en Hugging Face bajo licencia Apache 2.0. El modelo resuelve un problema concreto: aumentar la profundidad efectiva de la red sin reentrenar los pesos base, que permanecen congelados y sin cambios respecto a Omnimerge-v6.

La innovación principal es que las capas 24 a 39 se ejecutan T veces (por defecto T=3, lo que equivale a 96 capas efectivas) a través de un adaptador con compuertas de 62,8 millones de parámetros, siguiendo la arquitectura loopedqwen. Con T=1 el modelo es exactamente Omnimerge-v6. La versión actual (11 de diciembre de 2026) reentrena el adaptador desde cero sobre el propio tráfico del modelo base, corrigiendo el primer lanzamiento, cuyo adaptador zero-shot degradaba la salida del modelo.

El modelo está pensado para sesiones agénticas largas y generación de código, donde el bucle aporta mejoras de NLL en todos los tramos de contexto (hasta más de 8k tokens). Se distribuye en safetensors (bf16) y en GGUF cuantizado con el adaptador separado, ejecutable en el motor opencoti-llamafile.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de profundidad recurrente (looped-transformer, recurrent-depth); capas 24..39 repetidas T veces |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; las evaluaciones se realizan a 16k tokens |
| Tipos de cuantizacion | bf16 (safetensors); GGUF Q4_K_M y otros tiers en el repositorio GGUF; adaptador en F32 GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (adaptador de bucle bajo licencia MIT del proyecto upstream) |
| Formato de pesos | safetensors (bf16) y GGUF; adaptador en safetensors (251 MB) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Omnimerge-v6, cuyos pesos se mantienen congelados y son byte-idénticos a los del repositorio base. Sobre ellos se aplica un adaptador de bucle de 62,8 millones de parámetros con arquitectura gated-workspace (loop config v2 de loopedqwen): núcleo en capas 24..40, rank 128 en mixer/entry, LoRA r16 en routing y salida, y LoRA coda en 12 capas. El bucle ejecuta las capas 24..39 T veces con LoopCD-Hidden (referencia `prev` por defecto, omega 0,15 con T≥3). Con T=1 la salida es bit-idéntica al modelo base.

El adaptador actual se entrenó desde cero con inicialización a cero en dos fases (primero las compuertas del bucle con el LoRA congelado, después el LoRA activo), 360 pasos a 16k de contexto sobre el corpus on-policy de Omnimerge-v6, en una RTX PRO 6000 durante unas 4,3 horas. El entrenador es el port en PyTorch de omk-model-optimizer. El adaptador anterior (upstream v3.1, entrenado sobre Qwen3.8-27B stock) se conserva como `ckpt_200.safetensors` y se comporta peor en este modelo (NLL de 0,46340 frente a 0,45352 en T=1). El modelo conserva además el soporte de MTP (NextN head) para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento configurable (la plantilla de chat incrustada pasa a esforzar por defecto a nivel medio desde el 12 de diciembre de 2026).
- Generación de código, con pruebas manuales en sesiones agénticas largas de programación.
- Capacidades de visión mediante proyector de imagen (tags `vision-Q4_K_M` en xOllama).
- Soporte de MTP: el motor auto-redacta desde la propia cabeza NextN (aceptación de borrador de ~60 % con T=3).
- Bucle de profundidad recurrente configurable (T de 1 a 8) que mejora la NLL en todos los tramos de contexto evaluados.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no documentados explícitamente en la información disponible.

## Casos de uso

- Sesiones agénticas de programación de contexto largo: el adaptador retrenado mejora la NLL en todos los tramos (0–4k: +0,01310; 4–8k: +0,01050; 8k+: +0,00711), precisamente donde viven las sesiones agénticas, y se probó manualmente en sesiones largas de código.
- Inferencia con GGUF en local: el modelo base cuantizado Q4_K_M más el adaptador F32 se ejecuta en el motor opencoti-llamafile con `--loop-passes 3`, lo que permite desplegar el bucle en hardware de consumo.
- Despliegue con Ollama extendido: los tags de xOllama (0.40.21-xollama.3 o superior) incluyen cuantización y adaptador retrenado en un solo comando, en variantes de texto y visión.
- Ajuste de profundidad efectiva por presupuesto de cómputo: T=1 devuelve el modelo base bit-idéntico, T=2 y T=3 mejoran la NLL (0,44485 y 0,44462 frente a 0,45352), permitiendo elegir el equilibrio entre latencia y calidad.
- Decodificación especulativa con MTP: la aceptación de borrador de ~60 % con T=3 acelera la generación en el motor opencoti-llamafile.
- Evaluación e investigación de arquitecturas recurrentes: el repositorio de assets incluye scripts, checkpoints, logs y evaluaciones, y el formato de adaptador es compatible (sin probar) con los plugins de vLLM y mlx-serve upstream.
- Atención al cliente o asistentes multi-turno: el bucle mantiene ganancias en tramos de 8k+, aunque la longitud máxima de contexto no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de NLL en validación held-out (154 ventanas a 16k, 607.880 tokens del propio output de Omnimerge-v6):

| Adaptador | T=1 | T=2 (ganancia) | T=3 (ganancia) | 0–4k T=2 | 4–8k T=2 | 8k+ T=2 |
|---|---|---|---|---|---|---|
| Upstream v3.1 `ckpt_200`, zero-shot | 0,45352 | 0,46340 (−0,00988) | 0,46292 (−0,00940) | −0,00797 | −0,00968 | −0,01039 |
| Retrenado sobre Omnimerge-v6 (esta versión) | 0,45352 | 0,44485 (+0,00867) | 0,44462 (+0,00890) | +0,01310 | +0,01050 | +0,00711 |

La tabla de benchmarks del modelo base se midió con el adaptador zero-shot y no se ha repetido con el retrenado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 56,1 GB (bf16). La caché KV a T=3 es ~1,5 veces la del modelo base.
- GPU recomendadas: no disponibles; el entrenamiento del adaptador se realizó en una RTX PRO 6000.
- GPU de consumo: no confirmado; el despliegue en GGUF Q4_K_M con el motor opencoti-llamafile está pensado para ejecución local, pero no se especifican modelos de GPU concretos.
- Opciones de despliegue: opencoti-llamafile (c14 r23 o superior; r29 o superior para caché KVarN cuantizada con bucle), xOllama (0.40.21-xollama.3 o superior) y Ollama stock solo con Modelfile + ADAPTER. Los plugins de vLLM y mlx-serve upstream cargan el formato del adaptador, pero no se ha probado con estos pesos.
- Latencia y throughput: no disponibles; se conoce una aceptación de borrador MTP de ~60 % con T=3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OmnimergeLoop-v6 | 27B (no verificado) + adaptador 62,8M | No disponible (eval a 16k) | NLL 0,44462 con T=3 | Apache 2.0 (+ MIT adaptador) | HF, GGUF, xOllama |
| Qwen3.8-27B-Omnimerge-v6 (base) | 27B | No disponible | NLL 0,45352 (T=1) | Apache 2.0 | HF |
| Qwen3.8-27B stock (referencia del adaptador v3.1) | 27B | No disponible | No disponible | No disponible | HF (upstream) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador zero-shot del primer lanzamiento degradaba la salida del modelo base y provocaba bucles en sesiones agénticas largas; el adaptador retrenado corrige esto, pero el antiguo sigue disponible y puede seleccionarse por error.
- La ganancia del bucle es mayor al principio del contexto y menor pasado 8k; T=3 solo mejora marginalmente a T=2.
- La tabla de benchmarks del modelo base se midió con el adaptador zero-shot y no se ha re-ejecutado con el retrenado.
- El soporte de vLLM y mlx-serve para el adaptador safetensors no está probado con estos pesos; Ollama stock no puede ejecutar el bucle.
- La longitud máxima de contexto no está documentada; las evaluaciones son a 16k.
- Los idiomas soportados no están documentados.
- El recuento de parámetros (27B) no está verificado; no se debe inferir VRAM a partir de él.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador de bucle se rige por la licencia MIT del proyecto upstream; verificar condiciones antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- GGUF: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF
- Assets (scripts, checkpoints, logs, evals): https://huggingface.co/datasets/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-assets
- Arquitectura loopedqwen: https://github.com/jasontitus/loopedqwen
- Entrenador omk-model-optimizer: https://github.com/mann1x/omk-model-optimizer
- Motor opencoti-llamafile: https://huggingface.co/ManniX-ITA/opencoti-llamafile
- xOllama: https://ollama.com/mannix/omnimergeloop-v6
