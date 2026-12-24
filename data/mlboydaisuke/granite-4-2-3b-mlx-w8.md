# mlboydaisuke/granite-4.2-3b-MLX-w8

## Resumen

`mlboydaisuke/granite-4.2-3b-MLX-w8` es una cuantizacion de 8 bits en formato MLX del modelo `ibm-granite/granite-4.2-3b` de IBM. El autor, mlboydaisuke, la genera para poder comparar runtimes sobre el mismo modelo en el benchmark [edge-llm-bench](https://github.com/john-rocky/edge-llm-bench), con la condicion de que cada runtime almacene cada grupo de pesos al mismo numero de bits. No es un modelo entrenado desde cero: es un artefacto derivado del checkpoint original de IBM.

La ficha se centra en el artefacto publicado en Hugging Face. La arquitectura interna, el dataset de entrenamiento y las capacidades heredan del modelo base `ibm-granite/granite-4.2-3b`, pero la model card del repositorio cuantizado no los detalla. El repositorio ocupa 4,1 GB y se ejecuta con `mlx-lm` en Apple silicon (probado con `mlx-lm 0.32.2` en un Apple M4 Max). La licencia declarada es Apache 2.0.

La relevancia practica es acotada pero concreta: es una version de 8 bits por capa (grupo de 32) que iguala los anchos de cuantizacion de `granite-4.2-3b_int8.litertlm` y de `granite-4.2-3b-Q8_0.gguf`, lo que permite hacer comparativas de latencia y throughput entre MLX, LiteRT y llama.cpp sin sesgo por precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card del cuantizado (hereda la del modelo base `ibm-granite/granite-4.2-3b`) |
| Parametros totales | no verificado (el recuento del repositorio esta sin verificar; el nombre indica 3B pero no se debe inferir tamano de pesos a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (cuantizacion afin, `q_bits=8`, `group_size=32`); capas lineales del cuerpo, token embedding y output head a 8 bits; 81 tensores pequenos como las normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

Datos adicionales del repositorio: tamano 4,1 GB, creado el 20-12-2026, actualizado el 23-12-2026, 44 descargas, 0 likes, pipeline `text-generation`, revision del checkpoint base `4e9c275e232f10211ec88644d106a1f6a1b60e06`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento. Lo unico verificable es el procedimiento de conversion: se descarga `ibm-granite/granite-4.2-3b` en la revision `4e9c275e232f10211ec88644d106a1f6a1b60e06` con `snapshot_download` y se pasa a `mlx_lm.convert` con `quantize=True`, `q_bits=8` y `q_group_size=32`. El predicado de cuantizacion solo aplica a los modulos que exponen `to_quantized`, por lo que las capas lineales, el embedding de tokens y la cabeza de salida quedan a 8 bits, mientras que 81 tensores pequenos (normas, entre otros) se mantienen en bfloat16.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas del modelo base. La model card si menciona una opcion de plantilla de chat con `enable_thinking` desactivada por defecto en el ejemplo de ejecucion, lo que implica que el modelo base admite un modo de razonamiento configurable; el cuantizado no altera esa capacidad.

## Capacidades

- Generacion de texto en modo conversacional, segun los tags y el pipeline `text-generation`.
- Modo de razonamiento configurable: el ejemplo oficial usa `--chat-template-config '{"enable_thinking": false}'`, lo que indica la existencia de un parametro de plantilla de chat para activar o desactivar el razonamiento del modelo base.
- Cualquier otra capacidad (codigo, matematicas, tool calling, agentes, vision, audio, multilingue) no esta documentada en el repositorio cuantizado; deben consultarse en la model card de `ibm-granite/granite-4.2-3b`.

## Casos de uso

- Benchmarking de runtimes en Apple silicon: el proposito declarado del artefacto es alimentar `edge-llm-bench`, comparando MLX con LiteRT y llama.cpp usando el mismo numero de bits por grupo de pesos. Se usa ejecutando el modelo con `mlx-lm` y registrando latencia y throughput por runtime.
- Prototipado local en Mac: permite probar el comportamiento de Granite 4.2 3B en un Apple M4 Max sin GPU dedicada, usando `mlx_lm.generate` con prompts y `max_tokens` acotados.
- Validacion de plantillas de chat: el parametro `enable_thinking` permite comparar respuestas con y sin razonamiento explicito, util para detectar si el cuantizado degrada el modo de razonamiento respecto al modelo original.
- Aplicaciones de escritorio y CLI con inferencia local: el modelo se integra en herramientas tipo asistente de terminal o editor local que corren en Apple silicon, con el requisito de instalar `mlx-lm==0.32.2` y un prompt de chat adecuado.
- Servicios de generacion de texto de bajo trafico: con 4,1 GB de repositorio y ejecucion en memoria unificada, es viable para demos y entornos de desarrollo, aunque no se documentan cifras de throughput.
- Reproduccion de evaluaciones de cuantizacion: su configuracion identica en bits a `granite-4.2-3b_int8.litertlm` y a `granite-4.2-3b-Q8_0.gguf` permite aislar diferencias de calidad o rendimiento atribuibles al runtime y no a la precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El tag `benchmark` del repositorio se refiere al uso del modelo en el benchmark `edge-llm-bench`, no a resultados de evaluacion publicados.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 4,1 GB; no hay mediciones publicadas de memoria en ejecucion por parte del autor. En Apple silicon se usa memoria unificada.
- GPU recomendadas: Apple silicon con soporte de mlx-lm; el autor ha probado en un Apple M4 Max con `mlx-lm 0.32.2`.
- Consumer GPU: el formato es MLX y esta orientado a Apple silicon; en GPUs NVIDIA o AMD no se ha documentado soporte para esta carpeta. El tamaño de 4,1 GB lo situa en el rango de GPUs de consumo, pero la ejecucion con MLX no esta documentada fuera de Apple.
- Despliegue: `mlx-lm` (version probada 0.32.2). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI con este artefacto concreto.
- Latencia y throughput: no disponibles. El objetivo del artefacto es precisamente medirlos en `edge-llm-bench`, pero los resultados no figuran en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Formato | Precision | Tamano del repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mlboydaisuke/granite-4.2-3b-MLX-w8` | MLX safetensors | 8 bits, grupo 32 (normas en bf16) | 4,1 GB | Apache 2.0 | Hugging Face, ejecucion con mlx-lm |
| `litert-community/granite-4.2-3b` (`granite-4.2-3b_int8.litertlm`) | `.litertlm` | 8 bits (mismos anchos por grupo) | no disponible | no disponible | Hugging Face |
| `ibm-granite/granite-4.2-3b-GGUF` (`granite-4.2-3b-Q8_0.gguf`) | GGUF | 8 bits (mismos anchos por grupo) | no disponible | no disponible | Hugging Face |
| `ibm-granite/granite-4.2-3b` | safetensors | original, sin cuantizar | no disponible | Apache 2.0 segun su README | Hugging Face |

La comparacion en rendimiento no esta disponible, porque el benchmark que motivan estos tres artefactos no publica resultados en la informacion accesible.

## Limitaciones y advertencias

- El repositorio solo documenta la conversion; no aporta evaluacion de calidad del cuantizado frente al modelo original en bfloat16. Conviene validar tareas concretas antes de produccion.
- El recuento de parametros del repositorio esta sin verificar; no debe usarse el numero del nombre (`3b`) para calcular memoria o inferir tamano de pesos de forma fiable.
- El registro de licencia de Hugging Face indica `apache-2.0`, pero la propia model card advierte que el repositorio de origen no tenia archivo de licencia en la revision `4e9c275e232f10211ec88644d106a1f6a1b60e06`; la declaracion de Apache 2.0 proviene del texto del README de origen. Conviene revisar la licencia del modelo base antes de uso comercial.
- Uso limitado a entornos Apple con `mlx-lm`: es la unica libreria y plataforma documentadas; no hay instrucciones para CUDA, servidores x86 con GPU ni para despliegues con vLLM o TGI.
- No se documentan idiomas soportados, ni sesgos, ni riesgo de alucinacion, ni limites de contexto. La ficha no puede cuantificarlos.
- No hay tests de estabilidad ni de degradacion por cuantizacion en el modo de razonamiento (`enable_thinking`).
- Repositorio de terceros con 44 descargas y 0 likes: bajisimo respaldo comunitario. Para un caso de uso serio es preferible partir del modelo base oficial de IBM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/granite-4.2-3b-MLX-w8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Modelo base en GGUF: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
- Variante LiteRT: https://huggingface.co/litert-community/granite-4.2-3b
- Benchmark edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Licencia en el repositorio: https://huggingface.co/mlboydaisuke/granite-4.2-3b-MLX-w8/blob/main/LICENSE
