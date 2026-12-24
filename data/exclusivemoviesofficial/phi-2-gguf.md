# ExclusiveMoviesOfficial/phi-2-GGUF

## Resumen

`ExclusiveMoviesOfficial/phi-2-GGUF` es un repositorio de serializaciones GGUF del modelo phi-2 de Microsoft (2.779.683.840 parámetros), pensadas para ejecutarse con llama.cpp y otras herramientas compatibles con el formato GGUF en máquinas sin framework de GPU. El autor, ExclusiveMoviesOfficial, no entrena ni ajusta nada: recodifica los pesos originales de `microsoft/phi-2` (revisión `810d367871c1d460086d9f82db8696f2e0a0fcd0`) en tres ficheros de precisión distinta.

Es relevante porque phi-2 es un transformer de ~2,7B parámetros con ventana de contexto de 2048 tokens que, en su versión original, rinde por encima de modelos mucho más grandes en razonamiento y código para su tamaño, y esta conversión permite desplegarlo en portátiles, CPU y GPUs de gama media. Ahora bien, el repositorio solo publica tres GGUF (`fp16`, `q4_0`, `q2_k`), no documenta la versión de conversor empleada y no aporta ninguna evaluación propia: cualquier cifra de calidad de phi-2 describe los pesos originales, no estos ficheros cuantizados.

El interés práctico es la disponibilidad inmediata en formatos ligeros (el `q2_k` ocupa 1,1 GB) con licencia MIT heredada del modelo base, aunque la model card contiene una contradicción sobre la titularidad de la licencia que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (phi-2, Microsoft), no disponible el detalle de capas en la informacion proporcionada |
| Parametros totales | 2.779.683.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base phi-2 usa 2048 tokens) |
| Tipos de cuantizacion | fp16, q4_0, q2_k (tres ficheros GGUF) |
| Idiomas soportados | en |
| Licencia | mit (heredada de `microsoft/phi-2`; la model card incluye una clausula contradictoria de licencia propietaria) |
| Formato de pesos | GGUF (`phi-2-fp16.gguf`, `phi-2-q4_0.gguf`, `phi-2-q2_k.gguf`) |

Ficheros publicados:

| Fichero | Bytes | SHA-256 |
|---|---|---|
| `phi-2-fp16.gguf` | 5.563.095.936 | `73bdcdb4babfd892749e597ca94c82dea33ab8f098670efb8060422884526185` |
| `phi-2-q4_0.gguf` | 1.602.468.736 | `918808ea8cbc698837a2377b6f1a64d4e588864fddb933d347c1bf41fa956ac5` |
| `phi-2-q2_k.gguf` | 1.109.719.936 | `a046f22b0a7ee27f977cb9d07841e5522d423d84617cb25808d0007118b52ac1` |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento ni ajuste alguno: es una recodificacion de los pesos de `microsoft/phi-2` a formato GGUF. La model card indica que el `fp16` es una conversion a 16 bits de los pesos fuente y que `q4_0` y `q2_k` son cuantizaciones con perdida, mas pequeñas y ejecutables en equipos mas modestos, cuyo output difiere del modelo a precision completa. No se registra que version de conversor ni que comando genero los ficheros, ni existe prueba de descarga y carga del artefacto ("not yet verified").

Respecto al entrenamiento de los pesos subyacentes, la model card declara explicitamente que no esta registrado: no indica datos de entrenamiento, numero de tokens, composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se documenta la procedencia de la exportacion del tokenizador. Cualquier innovacion tecnica del backbone debe consultarse en la documentacion original de Microsoft, no en esta ficha ni en este repositorio.

## Capacidades

- Generacion de texto autoregresiva en ingles (`pipeline_tag: text-generation`), unico idioma declarado.
- Razonamiento de sentido comun, matemáticas basicas y generacion de codigo: capacidades atribuibles a phi-2 como modelo base, no verificadas en estos ficheros GGUF.
- Ejecucion en llama.cpp y herramientas compatibles con GGUF, sin dependencias de framework de GPU.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el metadato `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado local en portatiles sin GPU: el fichero `phi-2-q2_k.gguf` (1,1 GB) permite cargar el modelo en CPU con llama.cpp o Ollama para pruebas de generacion de texto y validacion de prompts sin infraestructura de servidor.
- Demo educativa de cuantizacion: comparar las salidas de `fp16`, `q4_0` y `q2_k` sobre un mismo prompt permite ilustrar en clase o en un post la degradacion de calidad introducida por la cuantizacion, con los tres ficheros y sus hashes como referencia reproducible.
- Generacion de codigo en herramientas de escritorio: integrado en un editor o CLI local via llama.cpp, el modelo sirve para autocompletado y generacion de funciones cortas en ingles, escenario adecuado para un modelo de ~2,7B parametros con contexto de 2048 tokens.
- Clasificacion y extraccion de texto en lote: procesar ficheros de texto en ingles (resumenes, extraccion de entidades simples) en una maquina de desarrollo, aprovechando el consumo reducido del `q4_0` (1,6 GB).
- Entorno de investigacion con requisitos de formatos abiertos: el GGUF y el MIT del modelo base facilitan la inspeccion de pesos y la reproducion de experimentos en pipelines academicos que exigen formatos de peso estandarizados.
- Servidor de inferencia ligero en CPU: despliegue con llama.cpp en un contenedor para endpoints internos de baja concurrencia y tareas por lotes, donde el coste de una GPU no se justifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio declara explicitamente que no publica ninguna cifra de benchmark, precision o calidad propia y que no debe inferirse el rendimiento de los ficheros cuantizados a partir de los resultados publicados para `microsoft/phi-2`.

## Requisitos de hardware

- VRAM/RAM estimada por fichero: `phi-2-fp16.gguf` ~5,6 GB de pesos; `phi-2-q4_0.gguf` ~1,6 GB; `phi-2-q2_k.gguf` ~1,1 GB. A estas cifras hay que sumar el overhead de contexto y de la libreria de inferencia (no cuantificado en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de artefacto, el `q4_0` y el `q2_k` caben holgadamente en GPU consumer de gama media-alta y el `fp16` requiere al menos ~7-8 GB de VRAM total contando overhead; estas cifras son estimaciones de dimensionado, no datos publicados por el autor.
- Cabe en GPU consumer: si, previsiblemente en el caso de `q4_0` y `q2_k` (y en `fp16` solo en tarjetas con margen sobre 6 GB de pesos). No hay validacion por parte del autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no tienen soporte general de GGUF, por lo que no se recomienda este repositorio para esos motores.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ExclusiveMoviesOfficial/phi-2-GGUF` | 2,78B | no disponible | MIT (con clausula contradictoria) | GGUF (fp16, q4_0, q2_k) | Mirror cuantizado sin evaluacion propia; 2958 descargas, 1 like |
| `microsoft/phi-2` | 2,78B | 2048 tokens | MIT | safetensors / PyTorch | Pesos originales; referencias de calidad publicadas por Microsoft |
| Phi-3-mini (Microsoft) | ~3,8B | 4K/128K segun variante | MIT | safetensors, GGUF | sucesor de la familia; no disponible en la informacion proporcionada |
| Gemma 2 2B (Google) | ~2,6B | 8K | licencia propia de Google | safetensors, GGUF | alternativa de tamano equivalente; no disponible en la informacion proporcionada |

Nota: los datos de Phi-3-mini y Gemma 2 2B se incluyen solo como referencia de categoria y no provienen de la informacion proporcionada ni han sido verificados en esta ficha.

## Limitaciones y advertencias

- Contradiccion de licencia: la model card afirma que la licencia MIT es la upstream y que la cuantizacion no anade terminos, pero otra seccion declara que "estos pesos fueron producidos por Exclusive Movies LTD y son propietarios". En un uso comercial hay que resolver esa ambiguedad directamente con el autor o usar los pesos de `microsoft/phi-2`.
- Cuantizacion con perdida: `q4_0` y `q2_k` degradan la calidad frente a `fp16`; la model card advierte que cualquier cifra publicada de phi-2 no describe estos ficheros.
- Sin evaluacion propia: no hay benchmarks, mediciones de latencia ni pruebas de carga del artefacto ("not yet verified").
- Proveniencia opaca del proceso de conversion: no se registra la version de conversor ni el comando usado, lo que complica la reproducibilidad.
- Idioma: solo ingles (`language: en`); no hay soporte declarado de castellano.
- Alucinacion: no hay datos especificos en la informacion proporcionada; al tratarse de un modelo de 2,7B orientado a texto en ingles, el riesgo de alucinacion en tareas factuales debe asumirse y validarse externamente.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Contexto: no se documenta la ventana de contexto en este repositorio; para el modelo base se referencia 2048 tokens, por lo que no debe asumirse una ventana mayor.
- Repositorio con muy baja traccion (1 like, 2958 descargas): no hay evidencia de que los ficheros hayan sido probados por terceros.
- Limite de infraestructura: al ser GGUF, no es apto para vLLM/TGI sin conversion adicional a otro formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/phi-2-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-2
- Licencia upstream: https://huggingface.co/microsoft/phi-2/blob/main/LICENSE
- Copia byte-identica del autor: https://huggingface.co/ExclusiveMoviesOfficial/phi-2
- Revision de los pesos fuente: `810d367871c1d460086d9f82db8696f2e0a0fcd0`
