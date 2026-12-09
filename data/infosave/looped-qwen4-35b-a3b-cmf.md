# infosave/Looped-Qwen4-35B-A3B-cmf

## Resumen

Looped-Qwen4-35B-A3B-cmf es un adaptador de profundidad recurrente (recurrent-depth adapter) para el modelo Qwen4-35B-A3B, empaquetado en formato CMF para el motor de inferencia cortiq. El adaptador hace que las dieciséis capas centrales del modelo base se ejecuten dos o tres veces por token, con un pequeño módulo entrenado que transporta el estado de una pasada a la siguiente. Los pesos originales del modelo base no se modifican: el adaptador es un fichero de 54 MB que se coloca junto al fichero CMF del modelo base y se activa con el flag `--loops`.

El modelo lo publica el usuario infosave sobre el adaptador original de sliderforthewin, que a su vez se construye sobre Qwen4-35B-A3B de Qwen. La propuesta es relevante porque demuestra que se puede aumentar la capacidad de razonamiento de un MoE grande sin reentrenar sus pesos, a cambio de un coste de cómputo controlado: una segunda pasada mejora la verosimilitud del modelo sobre sus propias trazas de razonamiento y reduce la velocidad de decodificación de forma medible pero contenida.

El empaquetado en CMF está pensado para cortiq, un motor de inferencia escrito en Rust sin Python ni frameworks de ML, con soporte para CUDA, Vulkan, DX12 y Metal. Esto lo hace interesante para despliegues ligeros en hardware de consumo o estaciones con GPU única, aunque el modelo base de 35B requiere alrededor de 21 GB de VRAM en la cuantización q4tp medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de profundidad recurrente (looped-transformer); capas 12-27 repetidas por pasada |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4tp (medida), q8_2f, q2tp (ficheros CMF del modelo base); el adaptador se guarda siempre en f32 |
| Idiomas soportados | en, ru, zh |
| Licencia | MIT |
| Formato de pesos | CMF (`.loop.cmf`, sidecar de 54 415 360 bytes); adaptador derivado de `ckpt_best.safetensors` |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre el MoE Qwen4-35B-A3B. El horario de ejecución por token es: capas 0-11 una vez, capas 12-27 una vez por pasada (dos o tres pasadas), y capas 28-39 una vez. Antes de la capa 12 de la segunda y tercera pasada, el estado que entró en la primera pasada se desplaza hacia la salida de la pasada anterior y se corrige mediante una proyección de rango 128 de ambos. Además, antes de las capas 15, 19, 23 y 27 de esas pasadas se suma al estado una proyección de rango 128 de la salida de la pasada previa. Los pesos de capa del modelo son los originales en cada pasada, ya que los factores LoRA del checkpoint publicado son cero.

Cada pasada mantiene su propia caché de atención y estado DeltaNet, tal como se entrenó el adaptador (opción `--kv-cache per_loop`); existe una variante `--kv-cache last_loop` que conserva un único conjunto. El adaptador se generó con `cortiq convert --loop-sidecar` a partir de `ckpt_best.safetensors` de la revisión `7b08957d` del repositorio de sliderforthewin. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto con razonamiento explícito (modo thinking activado por defecto), que es donde se midió la mejora del adaptador.
- Resolución de problemas matemáticos de tipo GSM8K y reparación de código de tipo HumanEvalFix, según las trazas utilizadas en la evaluación.
- Decodificación especulativa: el modelo base incluye una cabeza draft (`.mtp.cmf`) que una pasada con bucle puede verificar.
- Soporte multilingüe limitado a inglés, ruso y chino según los tags del repositorio.
- Inferencia en CUDA, Vulkan, DX12 y Metal a través de cortiq, con API compatible con OpenAI en modo servidor.
- No se documentan en la información disponible capacidades de visión, audio ni tool calling específicas del adaptador.

## Casos de uso

- Razonamiento matemático con mayor verosimilitud: usar `--loops 2` en tareas de tipo GSM8K aprovecha la reducción del 16,6 % en log-verosimilitud negativa medida sobre trazas de razonamiento, lo que se traduce en respuestas más consistentes en problemas de varios pasos.
- Reparación y revisión de código: el adaptador mejora un 4,5 % la verosimilitud sobre trazas HumanEvalFix, por lo que encaja en pipelines de corrección automática de parches donde el modelo debe razonar sobre el fallo antes de proponer el arreglo.
- Despliegue en estación de trabajo con GPU única: con 21,3 GB de VRAM en una NVIDIA L4 (24 GB) y cuantización q4tp, el modelo cabe en tarjetas de gama profesional de 24 GB, lo que permite servir un MoE de 35B en local.
- Servicio de inferencia compatible con OpenAI: `cortiq serve` expone endpoints compatibles con OpenAI con el número de pasadas fijado al arrancar, útil para integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Evaluación de técnicas de profundidad recurrente: investigadores pueden comparar `--loops 1`, `--loops 2` y `--loops 3` sobre el mismo modelo base para estudiar el equilibrio entre calidad y latencia.
- Despliegue multiplataforma sin CUDA: la build sin CUDA de cortiq permite ejecutar el modelo sobre Vulkan, DX12 o Metal, útil en equipos Windows o macOS con GPU no NVIDIA.
- Prototipado de agentes con decodificación especulativa: la cabeza draft del modelo base más la verificación en pasadas con bucle permite acelerar la generación en flujos multi-step donde la latencia importa.

## Benchmarks y rendimiento

Los datos disponibles son de verosimilitud y velocidad, no de precisión en tareas. La tabla siguiente recoge las mediciones publicadas por el autor sobre una NVIDIA L4 (24 GB) con el fichero `q4tp`.

| Metrica | 1 pasada | 2 pasadas | 3 pasadas |
|---|---:|---:|---:|
| NLL/token en trazas GSM8K (59 textos, 12 393 tokens) | 0,186 | 0,155 (−16,6 %) | no disponible |
| NLL/token en trazas HumanEvalFix (97 tareas) | no disponible | −4,5 % | no disponible |
| NLL/token global (156 textos, 73 939 tokens) | 0,272 | 0,256 (−5,9 %) | no disponible |
| Decodificacion CUDA (tok/s) | 80-110 | 62-85 | no disponible (un 25 % menos que 2 pasadas) |
| Lectura de prompt de 5 288 tokens, CUDA | 2,6 s | 3,7 s | no disponible |
| Decodificacion Vulkan (tok/s) | 52-74 | 43-53 | no disponible |
| Lectura de prompt de 5 288 tokens, Vulkan | 8,4 s | 12,0 s | no disponible |

La implementación en PyTorch del adaptador sobre los pesos bf16 originales da un 5,7 % de mejora en la misma métrica, frente al 5,9 % de cortiq. En la cuantización q2tp la segunda pasada solo reduce la pérdida un 1,4 %. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K como accuracy) en la información disponible; el autor remite a la página del adaptador original.

## Requisitos de hardware

- VRAM estimada: 21,3 GB con cuantización q4tp y dos pasadas en una NVIDIA L4 de 24 GB. La variante q8_2f no cabe en esa tarjeta según el autor.
- GPU recomendadas: NVIDIA L4 (medida), tarjetas profesionales de 24 GB o más; para CUDA se requiere una GPU NVIDIA compatible.
- GPU de consumo: no se confirma que quepa en tarjetas consumer de 24 GB; el dato de 21,3 GB sugiere que una RTX 4090 de 24 GB podría albergarlo, pero no está verificado en la información disponible.
- Despliegue: cortiq 0.9.32 o superior, con builds para CUDA, Vulkan, DX12 y Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato CMF es específico de cortiq.
- Latencia y throughput: 62-85 tok/s en decodificación con dos pasadas por CUDA y 43-53 tok/s por Vulkan; la lectura de un prompt de 5 288 tokens tarda 3,7 s (CUDA) y 12,0 s (Vulkan) con dos pasadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-cmf | 35B (3B activos) | no disponible | MoE con adaptador de profundidad recurrente | MIT | CMF para cortiq |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | MoE estandar | no disponible | safetensors y CMF |
| Looped-Qwen4-35B-A3B (original) | 35B (3B activos) | no disponible | Adaptador en PyTorch | no disponible | safetensors |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. La diferencia principal frente al modelo base es la mejora de verosimilitud a costa de velocidad, y frente al adaptador original, el empaquetado en CMF para cortiq con mediciones propias en CUDA y Vulkan.

## Limitaciones y advertencias

- El adaptador no ha sido evaluado con benchmarks de precisión en tareas; solo se publican métricas de log-verosimilitud sobre trazas generadas por el propio modelo, lo que puede favorecer al adaptador.
- La mejora es específica de razonamiento: el autor indica que la ganancia se midió en reasoning y recomienda dejar el modo thinking activado.
- En cuantización q2tp la segunda pasada apenas aporta (1,4 % de reducción de pérdida), por lo que el adaptador no es útil en ese régimen.
- El formato CMF solo es compatible con cortiq; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI sin conversión, que no está documentada.
- Idiomas soportados limitados a inglés, ruso y chino; el castellano no figura entre los idiomas declarados.
- Cada pasada mantiene su propia caché de atención y estado DeltaNet, lo que incrementa el consumo de memoria frente a `--kv-cache last_loop`.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- La licencia MIT se aplica al adaptador; deben verificarse las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- El repositorio tiene 160 descargas y 3 likes en el momento de la consulta, lo que indica una validación comunitaria todavía escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Looped-Qwen4-35B-A3B-cmf
- Adaptador original: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Revision del checkpoint: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B/tree/7b08957d6bf36562a825e3c248285c37f6c361b6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero CMF del modelo base: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Endpoints del servidor: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf#server
