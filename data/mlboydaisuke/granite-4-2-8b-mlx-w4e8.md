# mlboydaisuke/granite-4.2-8b-MLX-w4e8

## Resumen

`granite-4.2-8b-MLX-w4e8` es una version cuantizada en formato MLX del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por el usuario mlboydaisuke. Su proposito no es ofrecer un modelo nuevo, sino servir de pieza reproducible en el banco de pruebas `edge-llm-bench`, que compara runtimes de inferencia (MLX, LiteRT-LM, llama.cpp) utilizando exactamente los mismos anchos de cuantizacion en el cuerpo del modelo, el embedding de tokens y la cabeza de salida.

La cuantizacion emplea un esquema mixto: 4 bits en todas las capas lineales del cuerpo, 8 bits en el embedding de tokens, 4 bits en la cabeza de salida y bfloat16 en los tensores pequenos (81 en total, principalmente normas). El repositorio ocupa 5,7 GB en safetensors y se carga con la libreria `mlx` (mlx-lm 0.32.2), pensada para Apple Silicon, aunque el autor reporta que tambien responde correctamente en CPU x86_64 bajo Linux.

Es relevante ahora por dos motivos: permite ejecutar un modelo de 8B parametros en Mac con memoria unificada de forma eficiente, y establece una comparacion justa entre runtimes al fijar los mismos anchos de bit por grupo, algo poco habitual en los benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de ibm-granite/granite-4.2-8b; detalles internos no disponibles en esta ficha) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en capas lineales del cuerpo y cabeza de salida, 8 bits en el embedding de tokens, bfloat16 en tensores pequenos; group_size 32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una conversion directa de `ibm-granite/granite-4.2-8b` (revision `a7042144125ce5ae64f89610e8289647fc000b9a`) realizada con `mlx_lm.convert` en su version 0.32.2, utilizando cuantizacion afin con `q_bits=4` y `q_group_size=32`, y un predicado (`quant_predicate`) que eleva a 8 bits el modulo `embed_tokens`. No se ha realizado ningun entrenamiento adicional ni ajuste fino: la unica transformacion respecto al modelo original es la cuantizacion.

La motivacion tecnica del esquema mixto es alinear los anchos de bit con los de otras distribuciones del mismo modelo: `granite-4.2-8b_int4.litertlm` de `litert-community/granite-4.2-8b` y el GGUF `granite-4.2-8b-Q4_0-emb-Q8_0.gguf` de `mlboydaisuke/edge-llm-bench-files`. Asi, las diferencias de rendimiento observadas en `edge-llm-bench` pueden atribuirse al runtime y no a una cuantizacion mas agresiva. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Ejecucion local en Apple Silicon mediante `mlx-lm`; el autor verifica funcionamiento basico tambien en CPU Linux x86_64.
- Capacidad de razonamiento y codigo heredada del modelo base: no disponible como dato verificado en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Evaluacion comparativa de runtimes: el caso de uso principal declarado es integrar este checkpoint en `edge-llm-bench` junto a las versiones LiteRT-LM y GGUF para medir latencia y throughput con anchos de bit identicos.
- Inferencia local en Mac: ejecutar un modelo de 8B en un Mac con memoria unificada usando `mlx_lm.generate`, con un consumo de disco de 5,7 GB y cuantizacion de 4/8 bits.
- Prototipado de asistentes conversacionales en escritorio: aprovechar el pipeline de text-generation para pruebas de chat local sin depender de la nube.
- Validacion de calidad tras cuantizacion: comparar las respuestas del modelo cuantizado frente al original `ibm-granite/granite-4.2-8b` para detectar degradaciones introducidas por la cuantizacion w4e8.
- Integracion en flujos de investigacion sobre cuantizacion: usar el predicado de cuantizacion publicado como referencia reproducible para generar variantes con otros anchos de bit por modulo.
- Despliegue en entornos con memoria limitada: servir el modelo en equipos donde no cabe la version en bfloat16 completa, manteniendo el embedding a 8 bits para preservar calidad en la representacion de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una comprobacion funcional: con mlx-lm 0.32.2 en CPU Linux x86_64 el modelo respondio correctamente a cuatro preguntas cortas.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma verificada; el repositorio ocupa 5,7 GB en disco y el modelo se carga completo en memoria (memoria unificada en Apple Silicon o RAM del sistema).
- GPU recomendadas: Apple Silicon (serie M) es el objetivo principal por usar MLX; el autor confirma ejecucion en CPU Linux x86_64.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente para alojar los 5,7 GB de pesos mas el overhead de inferencia; no se dispone de datos para GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx-lm` 0.32.2 (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Runtime / formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| mlboydaisuke/granite-4.2-8b-MLX-w4e8 | MLX / safetensors | Cuerpo 4 bits, embedding 8 bits, cabeza 4 bits, group_size 32 | Apache 2.0 | Hugging Face |
| litert-community/granite-4.2-8b (`granite-4.2-8b_int4.litertlm`) | LiteRT-LM | Mismos anchos que el modelo MLX segun el autor | No disponible en esta ficha | Hugging Face |
| mlboydaisuke/edge-llm-bench-files (`granite-4.2-8b-Q4_0-emb-Q8_0.gguf`) | GGUF (llama.cpp) | Q4_0 en cuerpo, Q8_0 en embedding | No disponible en esta ficha | Hugging Face |
| ibm-granite/granite-4.2-8b | Original (sin cuantizar) | bfloat16 / original | Apache 2.0 | Hugging Face |

Los tres primeros comparten exactamente los mismos anchos de cuantizacion, lo que permite comparar runtimes de forma controlada; el modelo original sirve como referencia de calidad.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: puede degradar la calidad respecto al modelo base de IBM, especialmente en tareas de razonamiento o codigo; no se han publicado mediciones de esa degradacion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar VRAM.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la informacion disponible.
- La model card advierte de que el repositorio fuente no tenia fichero de licencia; la licencia Apache 2.0 se basa en la declaracion del README de IBM y en el fichero LICENSE incluido, que contiene el texto estandar de Apache 2.0.
- El modelo esta pensado para benchmarking de runtimes; no se ha validado para uso en produccion.
- El repositorio tiene un uso muy bajo (92 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no existe ecosistema ni soporte comunitario contrastado.
- Requiere `mlx-lm` 0.32.2; versiones distintas pueden no cargar el checkpoint correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/granite-4.2-8b-MLX-w4e8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Benchmark edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Version LiteRT-LM: https://huggingface.co/litert-community/granite-4.2-8b
- Ficheros GGUF del benchmark: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Licencia: https://huggingface.co/mlboydaisuke/granite-4.2-8b-MLX-w4e8/blob/main/LICENSE
