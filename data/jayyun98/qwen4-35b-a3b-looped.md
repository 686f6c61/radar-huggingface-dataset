# jayyun98/Qwen4-35B-A3B-Looped

## Resumen

Qwen4-35B-A3B-Looped es un adaptador experimental publicado por el usuario jayyun98 sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo entrenado de forma independiente, sino de una superposición de recurrencia (recurrence overlay) de 22 MiB que modifica el grafo de ejecución del modelo base para que las capas 12 a 27 (indexadas desde cero) se ejecuten dos veces compartiendo pesos, con cachés de atención y recurrentes independientes. El resto de capas se ejecuta una sola vez. La única contribución no nula en la inicialización es el carry al inicio de la segunda pasada, y el autor declara explícitamente que no se realizó ningún fine-tuning sobre el adaptador liberado.

El objetivo del proyecto es explorar la técnica de profundidad recurrente (recurrent-depth) en Apple Silicon mediante el framework MLX, comparando el comportamiento del modelo con una pasada estándar frente a dos pasadas sobre las mismas capas. Es, por tanto, una pieza de investigación reproducible más que un modelo listo para producción: requiere un runner propio (`run.py`), un checkpoint MLX fijado por versión y una GPU unificada de Apple con memoria suficiente.

La relevancia actual es doble: por un lado, demuestra un patrón de bajo coste (22 MiB) para experimentar con recurrencia sobre modelos MoE de gran tamaño sin reentrenar; por otro, sirve como caso de estudio de los límites de esta técnica, ya que el propio autor reconoce que la mejora observada en su piloto no es concluyente. El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros totales y 3B activos, con licencia Apache 2.0, y las conversiones MLX provienen de `mlx-community`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B) con superposición de recurrencia: capas 12-27 ejecutadas dos veces con pesos compartidos |
| Parámetros totales | 35B (modelo base) |
| Parámetros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3-bit, 4-bit y 6-bit (checkpoints MLX fijados); overlay en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (overlay); MIT para el código del runner |
| Formato de pesos | safetensors (overlay `adapter.safetensors`); checkpoints MLX del base |

## Arquitectura y entrenamiento

El adaptador no entrena pesos nuevos: es una superposición de recurrencia que reutiliza los pesos del modelo base. Las capas 12 a 27 (16 capas) se ejecutan dos veces con pesos compartidos, manteniendo cachés de atención y recurrentes independientes entre pasadas. Las capas 0-11 y 28 en adelante se ejecutan una sola vez. En la inicialización, la única señal no nula es el carry al comienzo de la segunda pasada, lo que significa que el comportamiento inicial de la segunda pasada está dominado por el estado propagado de la primera, no por pesos ajustados.

No se realizó fine-tuning sobre el adaptador liberado, ni RLHF, ni DPO. El autor no documenta el volumen de tokens de entrenamiento porque no hay entrenamiento: el modelo base conserva su entrenamiento original, no detallado en la información disponible. La innovación técnica es el runtime de bucle sobre MLX, adaptado de LoopedQwen Next y de la implementación de Qwen4 en MLX LM (PR #2140). El runner usa decodificación greedy y permite alternar entre una pasada (ruta estándar) y dos pasadas (ruta con bucle) sobre el mismo checkpoint base.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen4-35B-A3B, con la ruta de dos pasadas como variante experimental.
- Resolución de problemas matemáticos y de código, evaluada de forma piloto en GSM8K y MBPP.
- Ejecución en Apple Silicon mediante MLX, con checkpoints de 3, 4 y 6 bits.
- Conmutación entre una y dos pasadas mediante el flag `--passes`, útil para experimentos controlados.
- Control de esfuerzo de razonamiento mediante `--reasoning-effort` (el ejemplo de la model card usa `off`).
- No implementa visión, audio, MTP nativo ni serving en otros runtimes.
- No soporta tool calling, function calling ni agentes multi-paso de forma nativa en esta superposición.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre profundidad recurrente: comparar la ruta de una pasada frente a la de dos pasadas sobre el mismo checkpoint MLX para medir el efecto del bucle en tareas concretas, con el runner incluido y decodificación greedy para reproducibilidad.
- Experimentos de eficiencia en Apple Silicon: evaluar el coste en tiempo de prefill y generación de duplicar 16 capas, usando los tiempos reportados (2,63 s vs 5,60 s en MBPP; 7,66 s vs 14,31 s en GSM8K) como referencia de partida.
- Validación de técnicas de bajo coste: estudiar si una superposición de 22 MiB puede modificar el comportamiento de un MoE de 35B sin reentrenar, como paso previo a decidir si merece la pena un fine-tuning real.
- Docencia y divulgación: ilustrar cómo se implementa un bucle de capas con cachés independientes en MLX y qué implicaciones tiene sobre el grafo de ejecución.
- Reproducción de resultados: replicar el piloto de 16 prompts por tarea en un M5 Pro con 64 GiB para verificar la diferencia de un ítem en GSM8K reportada por el autor.
- Pruebas de integración de runtimes: usar el runner como banco de pruebas para portar el bucle a otros backends (vLLM, llama.cpp) que hoy no implementan las pasadas extra ni las cachés separadas.

## Benchmarks y rendimiento

Piloto 4-bit del autor: evaluación pareada de una sola ejecución sobre 16 prompts retenidos por tarea, con tiempos que incluyen prefill y generación.

| Configuración | MBPP correctos | Tiempo medio MBPP | GSM8K correctos | Tiempo medio GSM8K |
|---|---:|---:|---:|---:|
| Stock, una pasada | 12/16 | 2,63 s | 13/16 | 7,66 s |
| Sin entrenar, dos pasadas | 12/16 | 5,60 s | 14/16 | 14,31 s |

El autor advierte que el bucle resolvió un ítem matemático adicional en este subconjunto y fue más lento en ambas tareas, y que la muestra no establece una mejora general de precisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint 4-bit ocupa 31,26 GB en shards; el 3-bit, 24,32 GB; el 6-bit, 45,14 GB. La generación necesita memoria adicional para cachés y activaciones.
- Hardware verificado: Apple M5 Pro con 64 GiB de memoria unificada para el base 4-bit. El 3-bit y el 6-bit solo se validaron con un runtime Qwen4 pequeño, no con el modelo completo.
- GPU consumer: no aplica en el sentido habitual; requiere Apple Silicon con memoria unificada suficiente. No hay soporte documentado para GPU NVIDIA.
- Despliegue: exclusivamente mediante el runner `run.py` incluido, con Python 3.12, `huggingface-hub==1.33.0` y las dependencias de `requirements.txt`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Formatos: GGUF, FP8 y otros formatos no implementan las pasadas extra ni las cachés separadas; requerirían un port del runtime y validación independiente.
- Latencia: según el piloto, una pasada tarda 2,63 s en MBPP y 7,66 s en GSM8K; dos pasadas, 5,60 s y 14,31 s respectivamente (tiempos medios por prompt, incluido prefill).
- Disco: opción `--low-disk ./staging` para preparar y eliminar shards durante la carga, a costa de volver a descargarlos en la siguiente ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Looped | 35B totales / 3B activos | no disponible | MoE con bucle de 16 capas (experimental, sin entrenar) | Apache 2.0 (overlay) + MIT (código) | Hugging Face, solo MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | MoE transformer estándar | Apache 2.0 | Hugging Face, múltiples runtimes |
| Conversiones mlx-community Qwen4-35B-A3B 3/4/6-bit | 35B totales / 3B activos | no disponible | MoE estándar cuantizado para MLX | Apache 2.0 | Hugging Face, MLX |
| LoopedQwen Next (referencia de diseño) | no disponible | no disponible | Bucle de capas sobre Qwen | no disponible | GitHub |

La comparación relevante es contra el propio modelo base sin bucle: misma geometría, mismo tokenizador y mismos nombres de tensores indexados, con la diferencia de ejecutar 16 capas dos veces. No se dispone de datos para comparar con otros modelos de la misma categoría en benchmarks estándar.

## Limitaciones y advertencias

- El adaptador no está entrenado: la segunda pasada no aporta pesos ajustados y su única contribución inicial es el carry de estado, por lo que no cabe esperar mejoras sistemáticas.
- El piloto del autor es de 16 prompts por tarea y una sola ejecución; no es estadísticamente concluyente y el propio autor lo señala.
- La ruta de dos pasadas es más lenta en ambas tareas medidas (aproximadamente el doble de tiempo medio).
- Solo funciona en Apple Silicon con MLX y mediante el runner incluido; no hay soporte para GGUF, FP8, vLLM, llama.cpp, Ollama ni TGI.
- No implementa visión, audio, MTP nativo ni serving en otros runtimes.
- El 3-bit y el 6-bit no se validaron con el modelo completo, solo con un runtime Qwen4 pequeño.
- La longitud de contexto, los idiomas soportados y los sesgos del modelo base no se detallan en la información disponible; deben consultarse en la model card de Qwen/Qwen4-35B-A3B.
- Riesgo de alucinación: inherente al modelo base y no mitigado por el adaptador; la decodificación greedy del runner no incorpora mecanismos de verificación.
- Licencia: Apache 2.0 para el overlay y MIT para el código, compatible con uso comercial, pero el uso en producción del bucle requeriría validación propia y un port del runtime.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jayyun98/Qwen4-35B-A3B-Looped
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint MLX 3-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text/tree/4516e87f30a760cf71d80a71b3f36fbdd866242a
- Checkpoint MLX 4-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text/tree/a273992c21ffb7ce7fdfd67c360a6497d5bb364f
- Checkpoint MLX 6-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit-text/tree/fecea25b27ab18ee40217e20f1e5277ec10cf472
- Implementación Qwen4 en MLX LM (PR #2140): https://github.com/ml-explore/mlx-lm/pull/2140
- LoopedQwen Next (referencia de diseño): https://github.com/jasontitus/loopedqwen-next
