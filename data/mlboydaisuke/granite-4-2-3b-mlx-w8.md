# mlboydaisuke/granite-4.2-3b-MLX-w8

## Resumen

`mlboydaisuke/granite-4.2-3b-MLX-w8` es una cuantizacion en 8 bits del modelo IBM `granite-4.2-3b`, empaquetada en formato MLX para su ejecucion en Apple Silicon mediante `mlx-lm`. El autor, `mlboydaisuke`, la publica como artefacto de referencia para el proyecto `edge-llm-bench`, que compara runtimes solo cuando cada runtime almacena los grupos de pesos al mismo numero de bits. Por tanto, esta variante esta disenada para igualar en precision a las versiones `granite-4.2-3b_int8.litertlm` (litert-community) y `granite-4.2-3b-Q8_0.gguf` (ibm-granite), permitiendo comparaciones justas entre MLX, LiteRT y llama.cpp.

El modelo base es un transformer de 3.000 millones de parametros orientado a generacion de texto y conversacion, con soporte de modo "thinking" configurable mediante plantilla de chat. La cuantizacion aplica 8 bits con `group_size=32` a todas las capas lineales, embeddings y cabeza de salida, mientras que los tensores pequenos (81, como normas) se conservan en bfloat16. El repositorio ocupa 4,1 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada pero practica: no es un modelo nuevo, sino un empaquetado reproducible de un modelo existente para inferencia local en macOS con Apple Silicon, pensado para evaluacion comparativa de runtimes en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.2-3b`) |
| Parametros totales | 3B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afina, `group_size=32` en capas lineales, embeddings y cabeza de salida; bfloat16 en tensores pequenos (81, p. ej. normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-4.2-3b` es un transformer de 3.000 millones de parametros para generacion de texto y conversacion. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos no se han proporcionado.

La innovacion de esta variante es puramente de cuantizacion y empaquetado: se genero a partir de la revision `4e9c275e232f10211ec88644d106a1f6a1b60e06` del modelo base con `mlx-lm 0.32.2` mediante cuantizacion afina (`convert(..., quantize=True, q_bits=8, q_group_size=32)`), aplicando un predicado que cuantiza todo modulo con metodo `to_quantized`. El resultado iguala los anchos de cuantizacion de las variantes INT8 de LiteRT y Q8_0 de GGUF, lo que habilita comparaciones de rendimiento entre runtimes sin sesgo por precision. El autor indica que fue probado con `mlx-lm 0.32.2` en un Apple M4 Max.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Modo "thinking" configurable mediante la plantilla de chat (`enable_thinking`), segun el ejemplo de uso del autor.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Capacidades de codigo, matematicas, tool calling o agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en el repositorio).
- Vision o audio: no disponible.

## Casos de uso

- Evaluacion comparativa de runtimes en el borde: el proposito declarado es servir como referencia en `edge-llm-bench`, comparando MLX frente a LiteRT y llama.cpp con la misma precision de 8 bits por grupo de pesos.
- Inferencia local en macOS: ejecutar un modelo de 3B en un Mac con Apple Silicon sin GPU dedicada, usando `mlx-lm` y la ventana de contexto que soporte el modelo base.
- Prototipado de asistentes conversacionales en escritorio: el tag `conversational` y el modo thinking permiten probar flujos de chat con razonamiento opcional antes de desplegar en produccion.
- Validacion de cuantizacion: comparar la salida de esta variante w8 con la INT8 de LiteRT y la Q8_0 de GGUF para detectar divergencias introducidas por el runtime.
- Generacion de texto offline en entornos sin conexion: al ser un artefacto local de 4,1 GB, puede usarse en equipos aislados para tareas de redaccion o resumen.
- Banco de pruebas de latencia y throughput en hardware Apple: medir tokens por segundo de `mlx-lm` en M4 Max y extrapolar a otros chips de la gama M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `benchmark`, pero no aporta cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/tamano en disco: el repositorio ocupa 4,1 GB, coherente con un modelo de 3B en 8 bits mas tensores en bfloat16.
- Memoria unificada: al ser MLX, requiere un Mac con Apple Silicon; el autor lo probo en un Apple M4 Max.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para 4,1 GB de pesos mas overhead de inferencia.
- Opciones de despliegue: `mlx-lm` (version probada 0.32.2). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que usan otros formatos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| `mlboydaisuke/granite-4.2-3b-MLX-w8` | 3B | 8 bits, group_size 32 | no disponible | Apache 2.0 | MLX |
| `litert-community/granite-4.2-3b` (`_int8.litertlm`) | 3B | 8 bits | no disponible | no disponible | LiteRT |
| `ibm-granite/granite-4.2-3b-GGUF` (`Q8_0`) | 3B | 8 bits | no disponible | Apache 2.0 | llama.cpp |
| `ibm-granite/granite-4.2-3b` (original) | 3B | bfloat16/16 bits | no disponible | Apache 2.0 | multiple |

Las tres variantes cuantizadas comparten anchos de bits por grupo de pesos, por lo que son directamente comparables en rendimiento. La diferencia entre ellas es el runtime y el ecosistema de hardware objetivo.

## Limitaciones y advertencias

- Es una cuantizacion de terceros, no oficial de IBM; el autor declara que el folder difiere del modelo fuente solo en la cuantizacion.
- La model card del autor senala que el repositorio fuente no tenia archivo de licencia, aunque su README afirma "Apache 2.0 Licensed"; el autor incluye el texto estandar de Apache 2.0. Conviene verificar la licencia del modelo base antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No hay datos de idiomas soportados, contexto, sesgos ni tasas de alucinacion en la informacion disponible.
- Dependencia estricta de `mlx-lm` (probado con 0.32.2) y de hardware Apple Silicon; no es portable a CUDA sin reconversion.
- El modo thinking requiere configuracion explicita de la plantilla de chat (`enable_thinking`), segun el ejemplo del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/granite-4.2-3b-MLX-w8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Variante GGUF oficial: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
- Variante LiteRT: https://huggingface.co/litert-community/granite-4.2-3b
- Proyecto de benchmark: https://github.com/john-rocky/edge-llm-bench
