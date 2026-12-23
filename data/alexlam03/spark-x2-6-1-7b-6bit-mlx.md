# alexLam03/Spark-X2.6-1.7B-6bit-mlx

## Resumen

Spark-X2.6-1.7B-6bit-mlx es una conversion cuantizada a 6 bits en formato MLX del modelo Spark-X2.6-1.7B, desarrollado originalmente por XHToken y adaptado por alexLam03 para su ejecucion en Apple silicon (iPhone, iPad y Mac). El modelo base es un modelo conversacional y de razonamiento de 1,7 mil millones de parametros, con soporte de modo de pensamiento (thinking), uso de herramientas (tool calling) y procesamiento de entradas largas, entrenado para ingles y chino.

La relevancia de esta variante concreta radica en su eficiencia: ocupa 1,39 GB en disco, consume 2,18 GB de memoria pico y alcanza 137 tokens por segundo en un Apple M4 Pro de 24 GB, aproximadamente el doble de velocidad que los pesos BF16 originales (66 tok/s) con una perdida de calidad marginal en tareas de matematicas y practicamente nula en seguimiento de instrucciones. Esto la convierte en una opcion practica para desplegar un modelo con capacidades de razonamiento y agentes en dispositivos con memoria limitada.

La cuantizacion fue realizada con MLX 0.32.5 directamente desde los pesos BF16, cuantizando las 169 matrices de pesos a 6 bits (afina, tamano de grupo 64), incluyendo el embedding del tokenizador y las compuertas de atencion, mientras que las capas de normalizacion conservan su precision original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.6-1.7B; detalles de capas no disponibles) |
| Parametros totales | 1,7 B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afina, tamano de grupo 64 (MLX); existe tambien build de 8 bits del mismo autor |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx-lm |

## Arquitectura y entrenamiento

La model card de esta variante no detalla la arquitectura interna del modelo base Spark-X2.6-1.7B ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: las 169 matrices de pesos del modelo BF16 original se convirtieron a 6 bits con cuantizacion afina y tamano de grupo 64 usando MLX 0.32.5, incluyendo el embedding de tokens y las compuertas de atencion; las capas de normalizacion mantienen su precision original. El tokenizador y la plantilla de chat son los del publicador original.

El modelo base incorpora un modo de razonamiento (thinking) configurable mediante el parametro `reasoning_effort` (valores "low" y "high", siendo "high" el valor por defecto) y la opcion `enable_thinking=False` para responder directamente sin razonamiento intermedio. Cuando el thinking esta activado, el texto generado antes de la etiqueta think corresponde al razonamiento interno del modelo y no a la respuesta final. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento explicito mediante modo thinking configurable (reasoning_effort: low/high) o desactivable.
- Uso de herramientas (tool calling / function calling), segun las etiquetas del modelo.
- Procesamiento de entradas largas (la model card menciona que el modelo base "lee entradas largas", aunque no se especifica la longitud de contexto).
- Seguimiento de instrucciones (evaluado con IFEval).
- Razonamiento matematico (evaluado con GSM8K).
- Ejecucion en Apple silicon mediante mlx-lm, compatible con iPhone, iPad y Mac.

## Casos de uso

- Asistente conversacional en dispositivos Apple: el modelo puede ejecutarse localmente en iPhone, iPad o Mac con poca memoria libre (2,18 GB de pico), ofreciendo un asistente privado sin conexion a la nube.
- Razonamiento matematico asistido en local: con un 72,6% en GSM8K, es adecuado para resolver problemas aritmeticos de varios pasos en aplicaciones educativas o de productividad sin depender de APIs externas.
- Agentes con tool calling en entornos de escritorio: su soporte de llamada a funciones permite integrarlo en flujos que consulten APIs locales, calendarios o bases de datos desde una app de Mac.
- Generacion de texto y resumenes en ingles y chino: util para aplicaciones bilingues de procesamiento de documentos o correo en dispositivos con recursos limitados.
- Prototipado rapido de pipelines de razonamiento: el modo thinking configurable (low/high/off) permite ajustar el equilibrio entre latencia y calidad durante el desarrollo.
- Automatizacion de tareas de seguimiento de instrucciones: con un 73,0% en IFEval, puede emplearse en tareas de extraccion estructurada o formateo de respuestas dentro de aplicaciones locales.
- Evaluacion e investigacion de cuantizacion: la comparativa publicada entre BF16, 8 bits y 6 bits lo convierte en un caso de estudio para medir el impacto de la cuantizacion en modelos pequenos.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan las tres variantes del mismo modelo, medidos en un Apple M4 Pro de 24 GB con mlx-lm 0.32.2 (prompt de 1024 tokens, 256 tokens nuevos, mediana de 3 ejecuciones; calidad evaluada con los conjuntos completos de 1.319 tareas GSM8K y 541 tareas IFEval, greedy, thinking desactivado):

| Build | Tamano | Velocidad de escritura | Memoria pico | GSM8K | IFEval |
|---|---:|---:|---:|---:|---:|
| BF16 original | 3,42 GB | 66 tok/s | 4,08 GB | 74,4% | 72,3% |
| 8 bits (MLX) | 1,81 GB | 115 tok/s | 2,60 GB | 72,8% | 73,2% |
| 6 bits (MLX) | 1,39 GB | 137 tok/s | 2,18 GB | 72,6% | 73,0% |

La velocidad de lectura del prompt es de aproximadamente 1600-1700 tok/s en todas las variantes. El autor senala que la diferencia de unos 2 puntos en matematicas respecto al original esta en el limite de deteccion estadistica del test (p = 0,07 y 0,08), y que en seguimiento de instrucciones no hay diferencia medible (p = 0,60 y 0,75). Las respuestas cortadas por el limite de tokens se cuentan como incorrectas, por lo que estas cifras deben usarse para comparar builds entre si y no frente a puntuaciones publicadas de otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 2,18 GB de memoria pico segun la medicion del autor (prompt de 1024 tokens y 256 tokens generados).
- GPU recomendadas: Apple M4 Pro de 24 GB es la plataforma de referencia medida; el formato MLX esta disenado para Apple silicon en general.
- Cabe en GPUs de consumo: si, en equipos Apple silicon (iPhone, iPad, Mac) con al menos ~2,5-3 GB de memoria libre; no es compatible con GPUs NVIDIA/AMD en su formato MLX actual.
- Opciones de despliegue: mlx-lm (verificado con 0.32.2) mediante CLI (`mlx_lm.generate`) o API de Python (`mlx_lm.load` y `mlx_lm.generate`).
- Latencia y throughput: 137 tok/s de generacion y ~1600-1700 tok/s de lectura de prompt en Apple M4 Pro de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-1.7B-6bit-mlx | 1,7 B (6 bits MLX, 1,39 GB) | No disponible | GSM8K 72,6%, IFEval 73,0% | Apache-2.0 | Hugging Face, requiere Apple silicon |
| Spark-X2.6-1.7B-8bit-mlx | 1,7 B (8 bits MLX, 1,81 GB) | No disponible | GSM8K 72,8%, IFEval 73,2% | Apache-2.0 | Hugging Face, requiere Apple silicon |
| Spark-X2.6-1.7B (BF16 original) | 1,7 B (3,42 GB) | No disponible | GSM8K 74,4%, IFEval 72,3% | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte documentado de espanol.
- La longitud de contexto no esta especificada en la informacion disponible, aunque la model card menciona capacidad de leer entradas largas.
- La cuantizacion a 6 bits introduce una perdida de aproximadamente 2 puntos en GSM8K respecto al BF16 original (72,6% frente a 74,4%), aunque el autor la considera en el limite de significacion estadistica.
- El formato MLX limita su uso a Apple silicon; no es desplegable directamente en GPUs NVIDIA/AMD ni en servidores Linux con CUDA.
- Con el modo thinking activado, el texto previo a la etiqueta think es razonamiento interno y no debe mostrarse como respuesta final; hay que procesar la salida en consecuencia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo de 1,7 B, es esperable una fiabilidad inferior a modelos de mayor tamano en tareas abiertas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el tokenizador fueron creados por XHToken y conviene conservar las atribuciones correspondientes.
- El recuento de parametros de 1,7 B procede del nombre del modelo y no ha sido verificado; no debe inferirse VRAM a partir de el, sino de la medicion de 2,18 GB de memoria pico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexLam03/Spark-X2.6-1.7B-6bit-mlx
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Build de 8 bits del mismo autor: https://huggingface.co/alexLam03/Spark-X2.6-1.7B-8bit-mlx
- Licencia: https://huggingface.co/alexLam03/Spark-X2.6-1.7B-6bit-mlx/blob/main/LICENSE
