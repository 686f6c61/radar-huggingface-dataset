# jayyun98/Looped-Qwen4-35B-A3B-MLX

## Resumen

Looped-Qwen4-35B-A3B-MLX es un experimento de inferencia sobre el modelo Qwen4-35B-A3B que introduce un bucle de dos pasadas en las capas 12 a 27 (indexadas desde cero). El autor, jayyun98, publica un overlay de recurrencia de 22 MiB junto con un runner en Python que carga un checkpoint MLX del modelo base y ejecuta las capas intermedias dos veces compartiendo pesos, con cachés de atención y recurrentes independientes. No se ha realizado fine-tuning: el unico peso no nulo en la inicializacion es el carry al inicio de la segunda pasada.

El modelo no es un modelo nuevo entrenado, sino una modificacion del runtime de Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. La relevancia es experimental: explora si repetir un bloque de capas en inferencia (recurrent-depth) aporta mejoras de razonamiento sin reentrenar, y publica una evaluacion piloto honesta y de muestra pequena que no demuestra mejora general.

La publicacion esta pensada exclusivamente para Apple Silicon mediante MLX. No implementa vision, audio, MTP nativo ni serving en otros runtimes, y requiere el runner propio porque vLLM y SGLang no soportan la semantica de segunda pasada, carry de entrada y cachés independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de recurrencia en capas 12-27 (dos pasadas, pesos compartidos) |
| Parametros totales | 35.000 millones (heredados de Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones (MoE, heredado del base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit, 4-bit y 6-bit (checkpoints MLX); overlay en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (overlay y base); MIT para el codigo del runner |
| Formato de pesos | safetensors (overlay `adapter.safetensors`, 22 MiB); base en MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos. Sobre el se aplica un overlay de recurrencia: las capas 12 a 27 se ejecutan dos veces con pesos compartidos, mientras que el resto se ejecuta una sola vez. Cada pasada mantiene caches de atencion y recurrentes independientes, y la unica contribucion no nula al inicializar es el carry al comienzo de la segunda pasada.

No hubo entrenamiento ni fine-tuning del adaptador publicado. El overlay tiene 22 MiB y se distribuye como `adapter.safetensors` con SHA-256 `81d4efc1ccb19b3ae0a81e90e5505fb15d9c0daec1ee3c028dd3942cf7354b42`. El diseno del bucle esta adaptado del proyecto LoopedQwen Next y el runtime se basa en la implementacion MLX LM de Qwen4. La decodificacion del runner es greedy y por defecto usa `--passes 2`; con `--passes 1` se ejecuta la ruta estandar del base.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del base Qwen4-35B-A3B, con el bucle como posible refuerzo de razonamiento en tareas de matematicas y codigo.
- Generacion de codigo: evaluado en MBPP en el piloto del autor.
- Matematicas: evaluado en GSM8K en el piloto del autor.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: modo de razonamiento controlable con `--reasoning-effort off` en el runner; sin vision, sin audio y sin MTP nativo.
- Ejecucion en Apple Silicon mediante MLX con opcion de staging de shards para discos limitados.

## Casos de uso

- Investigacion sobre recurrent-depth: permite comparar la ruta estandar (`--passes 1`) con la de dos pasadas (`--passes 2`) sobre el mismo base y el mismo prompt, aislando el efecto del bucle sin reentrenar.
- Evaluacion de tecnicas de inferencia en Apple Silicon: sirve para medir el coste en latencia y memoria de repetir un bloque de capas en hardware unificado M-series.
- Experimentos de razonamiento matematico: el piloto sugiere una mejora marginal en GSM8K (14/16 frente a 13/16), util como hipotesis para disenos de bucle mas ambiciosos.
- Pruebas de generacion de codigo en local: con MBPP como referencia, permite validar pipelines de evaluacion en un portatil o estacion con memoria unificada de 64 GiB.
- Prototipado de runners personalizados: el codigo del runner (MIT) sirve de base para implementar la semantica de segunda pasada, carry y caches independientes en otros entornos.
- Docencia y divulgacion: ejemplo practico de como modificar el grafo de inferencia de un MoE sin tocar los pesos, con metricas reproducibles y limitaciones explicitas.

## Benchmarks y rendimiento

Evaluacion piloto del autor: 16 prompts retenidos por tarea, una sola ejecucion emparejada, tiempos con prefill y generacion incluidos.

| Configuracion | MBPP correctas | Tiempo medio MBPP | GSM8K correctas | Tiempo medio GSM8K |
|---|---:|---:|---:|---:|
| Stock, una pasada | 12/16 | 2,63 s | 13/16 | 7,66 s |
| Dos pasadas sin entrenar | 12/16 | 5,60 s | 14/16 | 14,31 s |

El bucle resolvio un item matematico adicional en este subconjunto y fue mas lento en ambas tareas. La muestra no establece una mejora general de precision. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el base 4-bit ocupa 31,26 GB en shards; la generacion necesita memoria adicional para caches y activaciones. El 3-bit ocupa 24,32 GB y el 6-bit 45,14 GB.
- Hardware verificado: el base 4-bit se valido en un Apple M5 Pro con 64 GiB de memoria unificada.
- GPU consumer: no aplica en el sentido habitual; el modelo esta disenado para Apple Silicon con MLX. No se documenta soporte en GPUs NVIDIA.
- Despliegue: exclusivamente mediante el runner `run.py` incluido; vLLM y SGLang pueden servir el Qwen4 estandar pero no esta semantica de bucle sin una implementacion propia.
- Latencia: en el piloto 4-bit, 2,63 s de media en MBPP con una pasada y 5,60 s con dos; 7,66 s y 14,31 s respectivamente en GSM8K.
- Throughput: no disponible.
- Gestion de disco: `--low-disk ./staging` permite descargar y eliminar shards durante la carga, a costa de volver a descargarlos en la siguiente ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bucle de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-MLX | 35B totales, ~3B activos | No disponible | Si (capas 12-27, dos pasadas) | Apache 2.0 / MIT | Hugging Face, solo MLX |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | No | Apache 2.0 | Hugging Face, multiplataforma |
| LoopedQwen Next | No disponible | No disponible | Si (diseno de referencia) | No disponible | GitHub |

La comparativa directa con alternativas de la misma categoria (modelos MoE de ~35B con ~3B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental sin entrenar: el unico peso no nulo en la inicializacion es el carry de la segunda pasada; no hay garantia de mejora y el piloto no la demuestra de forma general.
- Muestra de evaluacion muy pequena (16 prompts por tarea, una sola ejecucion), sin intervalos de confianza ni repeticiones.
- Solo Apple Silicon y MLX: no hay soporte para vLLM, SGLang, llama.cpp ni GPUs NVIDIA sin reimplementar la semantica del bucle.
- No implementa vision, audio ni MTP nativo.
- El 3-bit y el 6-bit solo se validaron con un runtime Qwen4 pequeno; el modelo completo solo se evaluo en 4-bit.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del base Qwen4-35B-A3B.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada.
- Uso comercial: overlay y base bajo Apache 2.0; el runner bajo MIT. Verificar las condiciones del checkpoint MLX de `mlx-community` antes de desplegar.
- El rendimiento es aproximadamente el doble de lento con dos pasadas en las tareas medidas, lo que puede no compensar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Variante con base 4-bit incluida: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint MLX 3-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text/tree/4516e87f30a760cf71d80a71b3f36fbdd866242a
- Checkpoint MLX 4-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text/tree/a273992c21ffb7ce7fdfd67c360a6497d5bb364f
- Checkpoint MLX 6-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit-text/tree/fecea25b27ab18ee40217e20f1e5277ec10cf472
- Implementacion MLX LM de Qwen4 (PR): https://github.com/ml-explore/mlx-lm/pull/2140
- Proyecto de referencia LoopedQwen Next: https://github.com/jasontitus/loopedqwen-next
