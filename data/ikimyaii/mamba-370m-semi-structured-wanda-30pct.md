# ikimyaii/Mamba-370M-semi-structured-Wanda-30pct

## Resumen

Mamba-370M-semi-structured-Wanda-30pct es una variante podada del modelo base state-spaces/mamba-370m-hf, publicado por el usuario ikimyaii en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado al que se le ha aplicado una poda one-shot (sin reentrenamiento posterior) del 30 % de los pesos de las capas lineales internas de los bloques, empleando el codigo oficial de Wanda (locuslab/wanda, commit 8e8fc87, rama unstructured). El modelo conserva la arquitectura Mamba original (modelo de espacio de estados selectivo, SSM) y los pesos en formato safetensors.

El objetivo es servir como linea base de referencia frente a los modelos EHWS del mismo autor, permitiendo medir el impacto de la poda semiestructurada sobre la calidad del modelo sin reentrenamiento. La poda afecta a in_proj, x_proj y out_proj de cada bloque, manteniendo densos dt_proj, conv1d, A_log, D, los embeddings y la lm_head. El resultado son 423.003.136 parametros totales en el checkpoint safetensors, con una esparsidad medida de 0,2939.

Es relevante ahora porque la poda de modelos SSM (no transformer) sigue siendo un area poco explorada: la mayoria de herramientas de poda estan disenadas para OPT o LLaMA, y este trabajo adapta el recorrido de capas para Mamba manteniendo la matematica oficial de Wanda. La degradacion de perplejidad es moderada (de 14,33 a 15,06 en WikiText-2 y de 19,40 a 20,16 en C4) y la precision zero-shot media apenas cae 0,31 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados selectivo, SSM) |
| Parametros totales | 423.003.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el autor advierte que Mamba desborda en fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mamba del checkpoint base state-spaces/mamba-370m-hf: un modelo de espacio de estados selectivo con mecanismo de seleccion dependiente de la entrada, pensado como alternativa a la atencion cuadratica de los transformers. Sobre esa base, el autor aplica una poda one-shot sin reentrenamiento: cada fila de cada capa lineal podada elimina los pesos con menor puntuacion |W| * sqrt(||X||) segun el criterio de Wanda. La calibracion se realizo con el cargador oficial, 128 secuencias de C4 de 2.048 tokens y semilla 0. Los bloques se podan en orden, calibrando cada uno sobre las salidas de los bloques ya podados anteriores, replicando el esquema de los drivers oficiales.

La innovacion tecnica principal es el recorrido de capas adaptado a Mamba: los drivers oficiales de Wanda solo soportan OPT y LLaMA, por lo que el autor escribio nuevo codigo de recorrido manteniendo intacta la matematica de poda oficial (rama unstructured, use_variant=False). La poda se ejecuto en bfloat16 y tardo 2,0 minutos en una A100 de 40 GB. Se mantienen densos dt_proj (aproximadamente el 2 % de los pesos lineales de cada bloque), conv1d, A_log, D, los embeddings y la lm_head. La esparsidad medida sobre los pesos resultantes es de 0,2939, con un reparto uniforme por fila (la fila mas densa respecto a la media es 1,00024x en el peor caso).

## Capacidades

- Generacion de texto autoregresiva mediante AutoModelForCausalLM de transformers.
- Razonamiento y modelado de lenguaje general heredado del checkpoint base Mamba-370M.
- Carga directa con transformers sin codigo adicional (el autor lo indica explicitamente).
- Inferencia en bfloat16 recomendada; fp16 no es viable por desbordamiento de Mamba.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documentan capacidades multilingues especificas.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre poda de modelos SSM: sirve como referencia cuantitativa para comparar tecnicas de poda semiestructurada frente al checkpoint denso, dado que el autor lo define explicitamente como linea base de sus modelos EHWS.
- Evaluacion de la robustez de Mamba ante compresion: permite medir la degradacion de perplejidad y precision zero-shot tras eliminar el 30 % de pesos lineales, util para decidir umbrales de poda en produccion.
- Despliegue en entornos con restricciones de memoria: el checkpoint ocupa 0,8 GB en safetensors, lo que facilita su carga en GPUs de gama media para prototipado.
- Reproduccion de experimentos de poda: el metodo, la semilla (0) y el commit de Wanda estan documentados, lo que permite replicar el pipeline con otras tasas de esparsidad.
- Benchmarking de pipelines de evaluacion para SSM: el autor emplea el protocolo de ELSA y lm-evaluation-harness, util para validar herramientas de evaluacion sobre arquitecturas no transformer.
- Estudio de eficiencia energetica y latencia: al reducir pesos lineales, sirve para analizar el impacto real de la esparsidad en el throughput de kernels Mamba (aunque la esparsidad semiestructurada requiere kernels especificos para aprovecharse).

## Benchmarks y rendimiento

Perplejidad (protocolo de evaluacion de ELSA, en bfloat16):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 14,33 | 19,40 |
| Este modelo | 15,06 | 20,16 |

Precision zero-shot (lm-evaluation-harness):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2517 | 0,2432 |
| arc_easy | 0,5484 | 0,5387 |
| boolq | 0,6150 | 0,6235 |
| hellaswag | 0,3722 | 0,3645 |
| openbookqa | 0,1960 | 0,1940 |
| rte | 0,5307 | 0,5343 |
| winogrande | 0,5588 | 0,5533 |
| Media | 0,4390 | 0,4359 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1 GB en bfloat16 para los pesos; el pico real depende de la longitud de secuencia y del estado recurrente de Mamba.
- GPU recomendadas: el autor uso una A100 de 40 GB para la poda (2,0 minutos), pero la inferencia del checkpoint podado cabe en GPUs consumer.
- Cabe en GPU consumer: si, en tarjetas con al menos 2-4 GB de VRAM libre en bfloat16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: transformers con AutoModelForCausalLM (soporte oficial indicado por el autor). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Nota: la esparsidad semiestructurada no se traduce automaticamente en aceleracion sin kernels especificos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-370M podado 30 %) | 423.003.136 | no disponible | 15,06 | no disponible | Hugging Face |
| state-spaces/mamba-370m-hf (denso) | no disponible en la informacion | no disponible | 14,33 | no disponible | Hugging Face |
| Otros modelos EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoria.

## Limitaciones y advertencias

- Modelo podado sin reentrenamiento: la calidad es inferior al checkpoint denso en la mayoria de tareas, con caidas de perplejidad de aproximadamente 0,73 en WikiText-2 y 0,76 en C4.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse en el repositorio antes de cualquier despliegue productivo.
- Idiomas no documentados: se desconoce la cobertura multilingue real.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo base de 370M, la fiabilidad factografica es limitada.
- Desbordamiento en fp16: el autor advierte que Mamba desborda en fp16, por lo que debe usarse bfloat16.
- La esparsidad semiestructurada no garantiza aceleracion en hardware estandar sin kernels especializados.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni senales de uso en produccion.
- El modelo no incluye pipeline declarado en Hugging Face, lo que limita su uso directo en la Inference API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-370M-semi-structured-Wanda-30pct
- Modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Codigo oficial de Wanda: locuslab/wanda (commit 8e8fc87)
