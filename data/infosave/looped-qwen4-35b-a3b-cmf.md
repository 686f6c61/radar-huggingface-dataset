# infosave/Looped-Qwen4-35B-A3B-cmf

## Resumen

Looped-Qwen4-35B-A3B-cmf es un adaptador de profundidad recurrente (recurrent-depth adapter) para el modelo Qwen4-35B-A3B, empaquetado en formato CMF para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de ML. El adaptador hace que las dieciséis capas centrales del transformer (capas 12 a 27 de 40) se ejecuten dos o tres veces por token, mientras un módulo entrenado de pequeñas dimensiones transporta el estado de una pasada a la siguiente. Los pesos originales del modelo base no se modifican.

El repositorio contiene un único archivo `.loop.cmf` de 54 MB con los tensores del adaptador en f32, independiente de la cuantización del modelo. Se coloca junto al archivo CMF del modelo base (`qwen4-35b-a3b-q4tp.cmf`) y se activa con el flag `--loops 2` o `--loops 3`. El modelo base Qwen4-35B-A3B es un MoE de 35 000 millones de parámetros totales y 3 000 millones activos, con soporte para inglés, ruso y chino.

La relevancia de esta variante reside en que mejora la verosimilitud de las trazas de razonamiento sin reentrenar el modelo completo: según las mediciones del autor en una NVIDIA L4 (24 GB), una segunda pasada reduce la log-verosimilitud negativa por token un 5,9 % en 156 trazas de razonamiento (GSM8K y HumanEvalFix, 73 939 tokens), con una mejora del 16,6 % en las trazas de GSM8K. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de profundidad recurrente (looped transformer); capas 0-11 una vez, 12-27 por pasada, 28-39 una vez |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); adaptador: 54 MB en f32 |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4tp, q8_2f, q2tp (archivos CMF del modelo base); el adaptador se mantiene siempre en f32 |
| Idiomas soportados | en, ru, zh |
| Licencia | MIT |
| Formato de pesos | CMF (archivo `.loop.cmf` de 54 415 360 bytes); el checkpoint original del adaptador es `ckpt_best.safetensors` |
| Motor de inferencia | cortiq 0.9.32 o superior (Rust; CUDA, Vulkan, DX12, Metal) |
| Modo de bucle | `--loops 1` (modelo plano), `--loops 2` (medido), `--loops 3` (profundidad de entrenamiento, por defecto) |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre el modelo base: las capas 0 a 11 se ejecutan una sola vez, las capas 12 a 27 se ejecutan una vez por pasada (dos o tres pasadas por token) y las capas 28 a 39 se ejecutan una vez. En cada pasada adicional, antes de la capa 12, el estado que entró en la primera pasada se desplaza hacia la salida de la pasada anterior y se corrige mediante una proyección de rango 128 de ambos. Además, antes de las capas 15, 19, 23 y 27 de las pasadas adicionales se suma al estado una proyección de rango 128 de la salida de la pasada previa. Los pesos de las capas son siempre los del modelo original; los factores LoRA del checkpoint publicado están a cero.

El adaptador se entrenó para tres pasadas (`--loops 3`), aunque las mediciones publicadas se realizaron con dos pasadas (`--loops 2`), que obtiene la misma verosimilitud con un cuarto menos de velocidad de decodificación. Cada pasada mantiene su propia caché de atención y su propio estado DeltaNet (`--kv-cache per_loop`), tal como se entrenó el adaptador; la opción `--kv-cache last_loop` mantiene un único conjunto. El adaptador también interactúa con la cabeza de borrador del modelo (`.mtp.cmf`): una pasada en bucle verifica los borradores generados por decodificación especulativa. El adaptador fue generado con `cortiq convert --loop-sidecar` a partir del checkpoint `ckpt_best.safetensors` de la revisión `7b08957d` del repositorio `sliderforthewin/Looped-Qwen4-35B-A3B`.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activado por defecto.
- Razonamiento matemático (evaluado en tareas GSM8K) y corrección de código (evaluado en HumanEvalFix).
- Profundidad de cómputo configurable por token: 1, 2 o 3 pasadas sobre las capas centrales.
- Decodificación especulativa mediante la cabeza `.mtp.cmf` del modelo base, con verificación en cada pasada en bucle.
- API compatible con OpenAI a través de `cortiq serve`, con el número de pasadas fijado al arrancar el servidor.
- Capacidades multilingües en inglés, ruso y chino.
- Ejecución en CUDA, Vulkan, DX12 y Metal sin Python ni frameworks de ML.

## Casos de uso

- Razonamiento matemático de varios pasos: el adaptador reduce la log-verosimilitud negativa un 16,6 % en las trazas de GSM8K con dos pasadas, lo que se traduce en cadenas de razonamiento más coherentes para problemas aritméticos con múltiples operaciones.
- Corrección y depuración de código: con dos pasadas se obtiene una mejora del 4,5 % en la verosimilitud de las trazas de HumanEvalFix, útil para tareas de reparación de funciones con errores.
- Servicio de generación de texto con API compatible con OpenAI: `cortiq serve` expone los endpoints estándar y permite fijar el número de pasadas al arrancar, integrándose en aplicaciones existentes que ya consumen la API de OpenAI.
- Despliegue en entornos sin Python: al ser un binario Rust con soporte CUDA, Vulkan, DX12 y Metal, encaja en contenedores mínimos o sistemas donde no se quiere instalar PyTorch.
- Evaluación de arquitecturas recurrentes en investigación: el adaptador permite comparar directamente `--loops 1`, `--loops 2` y `--loops 3` sobre el mismo modelo base y los mismos prompts, con la métrica `cortiq loglik`.
- Generación con decodificación especulativa: la cabeza `.mtp.cmf` del modelo base genera borradores que cada pasada en bucle verifica, manteniendo la corrección de la salida.
- Procesamiento de prompts largos en GPU de 24 GB: con `q4tp` y dos pasadas, el modelo lee un prompt de 5 288 tokens en 3,7 s por CUDA y decodifica a 62-85 tok/s, ocupando 21,3 GB de VRAM.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Log-verosimilitud negativa por token (1 pasada) | 0,272 | 156 trazas, 73 939 tokens, L4 24 GB, q4tp |
| Log-verosimilitud negativa por token (2 pasadas) | 0,256 | misma configuración |
| Mejora relativa en GSM8K | 16,6 % | 2 pasadas frente a 1 |
| Mejora relativa en HumanEvalFix | 4,5 % | 2 pasadas frente a 1 |
| Mejora relativa global | 5,9 % | 155 de 156 textos mejoran |
| Referencia en PyTorch (bf16) | 5,7 % | código del adaptador sobre pesos bf16 originales |
| Decodificación CUDA, 2 pasadas | 62-85 tok/s | L4 24 GB, 21,3 GB de VRAM |
| Decodificación CUDA, 1 pasada | 80-110 tok/s | misma tarjeta |
| Lectura de prompt de 5 288 tokens, CUDA, 2 pasadas | 3,7 s | misma tarjeta |
| Decodificación Vulkan, 2 pasadas | 43-53 tok/s | L4 24 GB |
| Decodificación Vulkan, 1 pasada | 52-74 tok/s | misma tarjeta |
| Lectura de prompt de 5 288 tokens, Vulkan, 2 pasadas | 12,0 s | misma tarjeta |
| Mejora con q2tp, 2 pasadas | 1,4 % | cuantización q2tp |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K en precisión) en la información disponible. El autor remite a la página del adaptador original (`sliderforthewin/Looped-Qwen4-35B-A3B`) para esas puntuaciones.

## Requisitos de hardware

- VRAM estimada: 21,3 GB con el archivo `q4tp` en una NVIDIA L4 de 24 GB, tanto con una como con dos pasadas.
- El archivo `q8_2f` no cabe en una tarjeta de 24 GB según el autor.
- GPU recomendadas: NVIDIA L4 (24 GB) es la tarjeta de referencia medida; cualquier GPU con al menos 24 GB de VRAM debería poder ejecutar `q4tp`.
- Cabe en GPU de consumo de gama alta con 24 GB (por ejemplo, RTX 4090), aunque no se han publicado mediciones en esas tarjetas.
- Opciones de despliegue: `cortiq run` y `cortiq serve` (API compatible con OpenAI), con backend CUDA (`CMF_GPU=cuda`) o Vulkan, DX12 y Metal. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 62-85 tok/s en CUDA con dos pasadas y 43-53 tok/s en Vulkan con dos pasadas sobre L4; la lectura de un prompt de 5 288 tokens tarda 3,7 s en CUDA y 12,0 s en Vulkan con dos pasadas.
- El adaptador se activa con `--loops 2` o `--loops 3`; sin flag se ejecuta a tres pasadas, la profundidad de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-cmf | 35B totales, 3B activos + adaptador de 54 MB | no disponible | Mejora de log-verosimilitud del 5,9 % con 2 pasadas (medido en L4) | MIT | CMF para cortiq |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Línea base sin bucle | no disponible | CMF y pesos originales |
| Looped-Qwen4-35B-A3B (adaptador original) | 35B totales, 3B activos + adaptador | no disponible | 5,7 % de mejora en PyTorch bf16 | no disponible | safetensors en Hugging Face |

La diferencia principal entre el adaptador CMF y el original es el formato y el motor: el CMF se ejecuta en cortiq (Rust, sin Python) y el original en PyTorch sobre pesos bf16. El rendimiento medido en ambos es muy cercano (5,9 % frente a 5,7 %).

## Limitaciones y advertencias

- La ganancia del adaptador se midió únicamente en trazas de razonamiento (GSM8K y HumanEvalFix); no hay datos de mejora en otras tareas.
- Con la cuantización `q2tp` la segunda pasada solo reduce la pérdida un 1,4 %, por lo que el beneficio del bucle es marginal en esa configuración.
- La mejora en HumanEvalFix (4,5 %) es notablemente menor que en GSM8K (16,6 %).
- El adaptador está entrenado para tres pasadas; usar dos pasadas obtiene la misma verosimilitud con mejor velocidad, pero no es la profundidad de entrenamiento.
- Cada pasada mantiene su propia caché de atención y estado DeltaNet (`--kv-cache per_loop`), lo que incrementa el consumo de memoria frente a `--kv-cache last_loop`.
- La licencia MIT permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia, no detallada en la información disponible.
- Solo se han publicado mediciones en una NVIDIA L4 de 24 GB; el rendimiento en otras GPU no está verificado.
- El adaptador requiere cortiq 0.9.32 o superior y no es compatible con motores de inferencia convencionales como vLLM o llama.cpp.
- No hay datos de sesgos, tasas de alucinación ni de calidad en idiomas distintos de inglés, ruso y chino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Looped-Qwen4-35B-A3B-cmf
- Modelo base CMF: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Adaptador original: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Repositorio del motor cortiq: https://github.com/infosave2007/cmf
- Revisión del checkpoint del adaptador: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B/tree/7b08957d6bf36562a825e3c248285c37f6c361b6
