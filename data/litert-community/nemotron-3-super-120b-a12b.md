# litert-community/Nemotron-3-Super-120B-A12B

## Resumen

Nemotron-3-Super-120B-A12B en formato LiteRT-LM es una conversion del modelo original de NVIDIA (NVIDIA-Nemotron-3-Super-120B-A12B-BF16) realizada por la comunidad litert-community. Se trata de un modelo hibrido de mezcla de expertos (MoE) con arquitectura que combina capas Mamba-2, capas de atencion y capas MoE, disenado para generacion de texto y razonamiento. El modelo original cuenta con 120.000 millones de parametros totales, de los cuales 12.000 millones estan activos por token, lo que lo situa en la categoria de modelos de gran escala con coste de inferencia contenido.

La relevancia de esta ficha concreta radica en su empaquetado: un unico fichero de 68,2 GB en formato `.litertlm` que permite ejecutar el modelo mediante el paquete PyPI LiteRT-LM 0.19.2 en CPU y GPU (WebGPU). Segun la model card, en un Apple M4 Max con 128 GB de memoria alcanza 20,86 tokens/s en GPU y 2,32 tokens/s en CPU con 8 hilos. Es, por tanto, una via de despliegue local de un modelo de 120B en hardware de escritorio de gama alta, algo poco habitual.

La conversion mantiene las 88 capas del decodificador de texto original (40 Mamba-2, 40 MoE con 512 expertos cada una y 22 activos por token, y 8 de atencion), pero limita la ventana de contexto a 4096 tokens, muy por debajo del millon de tokens que soporta el modelo fuente. El modo de razonamiento (thinking) esta activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 40 capas Mamba-2 + 40 capas MoE + 8 capas de atencion (88 capas totales) |
| Parametros totales | 120B |
| Parametros activos | 12B |
| Longitud de contexto | 4096 tokens (el modelo fuente soporta hasta 1M) |
| Tipos de cuantizacion | Mixta: expertos int4 en bloques de 128; resto de matrices, tabla de tokens y lm_head int8 por canal; routers fp32 |
| Idiomas soportados | en, fr, es, it, de, ja, zh |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | `.litertlm` (un unico fichero de 68,2 GB) |

## Arquitectura y entrenamiento

El modelo fuente es un transformer hibrido con mezcla de expertos. El decodificador de texto consta de 88 capas: 40 capas Mamba-2 (modelo de espacio de estados), 40 capas MoE con 512 expertos por capa y 22 expertos activados por token, y 8 capas de atencion. Esta combinacion busca reducir el coste computacional de la atencion en contextos largos manteniendo capacidad de modelado, mientras que la capa MoE mantiene bajo el numero de parametros activos (12B) respecto al total (120B).

La conversion a LiteRT-LM aplica una cuantizacion mixta: los expertos se cuantizan a int4 en bloques de 128, las demas matrices de pesos, la tabla de tokens y el lm_head a int8 por canal, y los routers se mantienen en fp32. No se ha convertido la cabeza de prediccion multi-token del modelo fuente. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la documentacion del modelo original de NVIDIA, no incluida en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable con `--thinking false` o `ThinkingConfig(enable_thinking=False)`).
- Razonamiento multi-paso: la salida de pensamiento se emite en un canal separado (`chunk.channels["thought"]` en Python, delimitado por `[thought]` y `[/thought]` en CLI).
- Soporte multilingue para siete idiomas: ingles, frances, espanol, italiano, aleman, japones y chino.
- Generacion de codigo y matematicas: la model card incluye un ejemplo aritmetico simple (17 + 25 = 42), sin datos de benchmarks que cuantifiquen el rendimiento en estas tareas.
- Soporte de tool calling: no verificado segun la propia model card ("Tool calls were not checked").
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Vision y audio: no disponibles en esta conversion (solo decodificador de texto).

## Casos de uso

- Inferencia local de un modelo de 120B en estaciones de trabajo Apple Silicon: con un M4 Max de 128 GB se obtienen 20,86 tokens/s en GPU, suficiente para asistentes interactivos y generacion de texto en local sin depender de la nube.
- Prototipado y evaluacion de modelos MoE hibridos: investigadores pueden estudiar el comportamiento de la combinacion Mamba-2 + MoE + atencion en un entorno de escritorio, comparando la salida con y sin modo thinking.
- Generacion de texto multilingue en siete idiomas: util para traduccion, redaccion o resumen en entornos con requisitos de privacidad donde no se quiere enviar datos a APIs externas.
- Razonamiento asistido por pasos: el canal de pensamiento separado permite auditar el proceso de razonamiento en tareas analiticas, aunque con la limitacion de contexto de 4096 tokens.
- Educacion e investigacion en arquitecturas de espacio de estados: el fichero permite experimentar con Mamba-2 a gran escala sin infraestructura de centro de datos.
- Despliegue en pipelines de generacion por lotes en CPU: con 2,32 tokens/s y 8 hilos, adecuado para tareas no interactivas de resumen o clasificacion donde la latencia no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones de velocidad de inferencia en un Apple M4 Max con 128 GB de memoria (17 de noviembre de 2026):

| Metrica | Valor |
|---|---|
| Decodificacion en GPU (WebGPU) | 20,86 tokens/s |
| Decodificacion en CPU (8 hilos) | 2,32 tokens/s |
| Memoria en CPU | ~70 GB libres (77 GB en la primera ejecucion) |
| Memoria en GPU | ~71 GB propios del proceso |
| Creacion del motor GPU | 69-79 segundos |
| Cache de primera ejecucion | 7,7 GB adicionales (total ~76 GB en disco) |

## Requisitos de hardware

- VRAM/memoria estimada: unos 70 GB de memoria libre en CPU (77 GB en la primera ejecucion por la cache); unos 71 GB propios del proceso en GPU.
- GPU recomendadas: la model card solo documenta ejecucion en Apple M4 Max con 128 GB mediante WebGPU; no se han probado GPUs NVIDIA ni AMD.
- Cabe en GPU de consumo: no en tarjetas de 24 GB o 48 GB; requiere un equipo con al menos 128 GB de memoria unificada (Apple Silicon de gama alta) o configuraciones equivalentes.
- Opciones de despliegue: paquete PyPI `litert-lm==0.19.2` (CLI y API Python), backend CPU y GPU (WebGPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 20,86 tokens/s en GPU y 2,32 tokens/s en CPU con 8 hilos (M4 Max, 128 GB). En CPU, una respuesta bloqueante esta limitada a 10 minutos, lo que equivale a unos 1400 tokens como maximo, pensamiento incluido; se recomienda usar `send_message_async`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento en benchmarks ni comparaciones con otros modelos de la misma categoria, por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- Contexto limitado a 4096 tokens, frente al millon de tokens del modelo fuente; insuficiente para documentos largos o conversaciones extensas.
- Memoria: en CPU el proceso alcanza 69 GB residentes y depende de la cache de pagina; con menos memoria libre, las respuestas pueden ralentizarse al releer el fichero del disco.
- En GPU con WebGPU debe desactivarse la cache (`--cache no` o `cache_dir=":nocache"`); se observaron respuestas distintas con cache activada en builds de prueba pequenos. Con la cache desactivada, cada proceso crea el motor de nuevo y retiene unos 71 GB.
- El estado de Mamba-2 no se reinicia entre conversaciones en un mismo Engine (issue LiteRT-LM #3165): hay que crear un Engine por conversacion.
- Si un mensaje excede la ventana de contexto, falla con `INVALID_ARGUMENT` y todas las respuestas posteriores de esa conversacion fallan con `Task failed with state: 7`; es necesario iniciar una conversacion nueva.
- El token id 0 (`<unk>`) se interpreta como padding en el prefill, lo que puede alterar la salida si aparece en el prompt.
- Tras cada respuesta con pensamiento, LiteRT-LM rebobina la cache KV y vuelve a hacer prefill del mensaje y la respuesta sin el pensamiento; no se ha medido el coste de este relleno en este fichero.
- No se ha convertido la cabeza de prediccion multi-token del modelo fuente.
- El soporte de tool calling no ha sido verificado.
- Solo se ha probado en un unico equipo (Apple M4 Max, 128 GB); no se ha probado en Macs con menos memoria ni en telefonos.
- Licencia: nvidia-nemotron-open-model-license; es necesario revisar sus terminos para uso comercial, ya que no es una licencia de codigo abierto permisiva estandar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son heredados del modelo base de NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Nemotron-3-Super-120B-A12B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Notas de conversion: https://huggingface.co/litert-community/Nemotron-3-Super-120B-A12B/blob/main/DETAILS.md#conversion-notes
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Issue LiteRT-LM #3165: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Paper (arXiv:2512.20856): https://arxiv.org/abs/2512.20856
