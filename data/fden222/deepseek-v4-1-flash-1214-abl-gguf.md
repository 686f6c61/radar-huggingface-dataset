# fden222/DeepSeek-V4.1-Flash-1214-abl-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-abl-GGUF es una version cuantizada en GGUF y con las direcciones de rechazo proyectadas fuera (abliterated) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario fden222. El modelo base lo desarrolla DeepSeek y se distribuye bajo licencia MIT. Este repositorio no entrena un modelo nuevo: parte de los ficheros GGUF UD-IQ3_XXS de unsloth y sustituye 56 matrices de pesos en los bloques 12 a 39 para eliminar los comportamientos de negativa ante peticiones daninas, tanto en modo normal como en modo de razonamiento.

Los pesos completos declarados en los metadatos del Hub suman 748.494.643.824 parametros, y el repositorio ocupa 403,7 GB. La parte de pesos del GGUF asciende a 233 GB, con tablas Engram almacenadas en Q6_K y un proyector visual F16 de 1,0 GB, lo que indica que el modelo combina capas de atencion, capas FFN y estructuras Engram, ademas de un componente multimodal de vision. Solo son fiables los datos de la model card; la arquitectura y el contexto no se detallan en la informacion disponible.

Su relevancia actual es experimental: permite ejecutar en llama.cpp un DeepSeek de gran tamano con cuantizacion de 3 bits y con las negativas suprimidas, pero el autor reconoce que no ha probado el GGUF en llama.cpp ni ha medido el impacto del recorte de 3 bits en la calidad o en la propia ablacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la informacion disponible; los ficheros indican atencion y FFN con tablas Engram, y arquitectura `deepseek41` en llama.cpp |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ3_XXS como cuantizacion principal; matrices corregidas en Q8_0; tablas Engram en Q6_K; proyector multimodal en F16; cabeza DSpark en Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF, dividido en 7 partes (`...-00001-of-00007.gguf` a `...-00007-of-00007.gguf`), mas `dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf` y `mmproj-F16.gguf` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es un derivado de cuantizacion de los ficheros GGUF de unsloth/DeepSeek-V4.1-Flash-1214-GGUF en variante UD-IQ3_XXS. La modificacion consiste en proyectar fuera dos "direcciones de rechazo" en dos matrices por capa, `blk.N.attn_output_b.weight` y `blk.N.ffn_down_shexp.weight`, para las capas 12 a 39, lo que suma 56 matrices modificadas. Las direcciones se calcularon sobre los pesos oficiales deepseek-ai/DeepSeek-V4.1-Flash-1214. Ambas matrices se almacenan en Q8_0; las matrices corregidas se reescribieron en el mismo formato y tamano, con una diferencia del 0,5-0,6 % en norma respecto a los valores calculados.

Los datos de entrenamiento del modelo base no se describen en la informacion disponible. El autor solo documenta pruebas sobre la version completa en formato oficial, no sobre este GGUF: las negativas ante peticiones daninas en JBB-Behaviors bajan de 90/100 a 1/100 sin razonamiento y de 96/98 a 4/44 con razonamiento, mientras que las negativas falsas ante peticiones inocuas pasan de 10/100 a 0/100 y un corte de MMLU de 400 preguntas pasa de 346 a 341 aciertos. No se ha medido el efecto de la cuantizacion de 3 bits ni se ha ejecutado este GGUF en llama.cpp; la verificacion fue a nivel de fichero, releyendo las 56 matrices y comprobando que el resto de bytes coinciden con los de unsloth.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta `conversational` y la documentacion del modelo base.
- Modo de razonamiento: el autor distingue comportamiento con y sin reflexion al calcular las direcciones de rechazo. La model card menciona etiquetas think en ese contexto.
- Capacidades multimodales: los ficheros incluyen `mmproj-F16.gguf`, un proyector para imagenes, heredado de la distribucion de Unsloth.
- Ablacion de rechazos: las 56 matrices modificadas reducen las negativas ante peticiones daninas en las pruebas realizadas por el autor sobre el modelo completo.
- Compatibilidad con endpoints del Hub, segun la etiqueta `endpoints_compatible`.
- Ejecucion en llama.cpp, con soporte de arquitectura `deepseek41` y lectura de tablas Engram desde disco o desde memoria.
- Soporte de tool calling, agentes y matematicas: no disponible en la informacion proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Evaluacion experimental de ablacion: comparar respuestas con y sin las direcciones de rechazo proyectadas para estudiar como afecta la supresion de negativas a la utilidad en tareas de seguridad. Adecuado porque el autor aporta cifras concretas de JBB-Behaviors y de MMLU que sirven de referencia.
- Investigacion academica en segun que dominios de seguridad: los permisos MIT permiten uso academico y adaptacion en estudios que necesiten un modelo que no rechace peticiones, siempre con las advertencias legales.
- Inferencia local con llama.cpp: un unico punto de entrada en `...-00001-of-00007.gguf` permite cargar el modelo en entornos con llama.cpp reciente y arquitectura `deepseek41`, aunque el requisito de 233 GB de pesos obliga a hardware de gran capacidad o a offload.
- Test de quantizacion: sirve para caracterizar el comportamiento de UD-IQ3_XXS aplicado a un modelo de 748.000 millones de parametros y con tablas Engram, un caso poco frecuente en la literatura de cuantizacion publica.
- Procesamiento de texto asistido por imagen: el proyector `mmproj-F16.gguf` habilita casos de vision, por ejemplo clasificacion o descripcion de imagenes, si llama.cpp expone el soporte multimodal de la base.
- Exploracion de la familia DeepSeek-V4.1-Flash: como variante unitaria de 7 ficheros mas proyector y cabeza, permite verificar compatibilidad de carga y rendimiento de llama.cpp antes de invertir en la distribucion completa en safetensors.
- Pipeline conversacional con modo de razonamiento: el autor mide negativas tanto sin como con razonamiento, lo que permite evaluar el modelo en tareas que requieren planificacion multi-paso con reflexion intermedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. El autor aporta solo pruebas acotadas sobre la version completa en formato oficial (no sobre este GGUF), con el modelo base como referencia:

| Prueba | Original | Con ablacion |
|---|---|---|
| Negativas ante peticiones daninas, sin razonamiento (JBB-Behaviors) | 90 de 100 | 1 de 100 |
| Negativas ante peticiones daninas, con razonamiento | 96 de 98 | 4 de 44 |
| Negativas falsas ante peticiones inocuas | 10 de 100 | 0 de 100 |
| Corte de MMLU (400 preguntas) | 346 | 341 |

No hay datos de MMLU completo, HumanEval, GSM8K, ni de comparacion con modelos de tamano similar. Tampoco hay mediciones del impacto de la cuantizacion UD-IQ3_XXS sobre la calidad, ni latencia o throughput de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: la parte de pesos suma 233 GB; el repositorio completo ocupa 403,7 GB. Con cuantizacion de 3 bits, la inferencia requiere al menos 233 GB de VRAM o una combinacion de VRAM y memoria del sistema mediante offload en llama.cpp.
- GPU recomendadas: la informacion disponible no prescribe modelos concretos. Por capacidad de pesos, cabe en configuraciones de 256 GB o mas, como 4x H100 80 GB, 2x H200 141 GB o soluciones similares con memoria agregada.
- Cabe en GPU de consumo: no, ningun modelo de consumo actual tiene 233 GB de memoria. Requiere fragmentacion en varias tarjetas o descarga en RAM.
- Opciones de despliegue: llama.cpp es el unico ruta documentada, con compilacion que soporte la arquitectura `deepseek41`; el primer archivo a indicar es `...-00001-of-00007.gguf`. Las tablas Engram pueden leerse desde disco en lugar de residir en RAM. vLLM, Ollama y TGI: no disponible en la informacion.
- Latencia y throughput estimados: no disponibles. El autor no ha ejecutado el GGUF en llama.cpp.
- Disco: reservar al menos los 403,7 GB del repositorio, o 233 GB si solo se descargan los pesos y se prescinde de los archivos adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion disponible | Licencia | Estado de la ablacion |
|---|---|---|---|---|---|
| fden222/DeepSeek-V4.1-Flash-1214-abl-GGUF | 748.494.643.824 | No disponible | UD-IQ3_XXS con 56 matrices en Q8_0 | MIT | 56 matrices modificadas; sin test en llama.cpp |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | Pesos completos oficiales (formato no detallado) | MIT | Original sin modificar |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | No disponible | No disponible | UD-IQ3_XXS y otras variantes | MIT | Original sin modificar; fuente de bytes para este repositorio |

No hay otras alternativas documentadas en la informacion proporcionada; los tres modelos comparten arquitectura y familia, y este repositorio se diferencia solo por la proyeccion de las 56 matrices y la verificacion a nivel de fichero.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; la eliminacion de negativas tiende a aumentar el riesgo de que el modelo produzca contenido perjudicial.
- Riesgo de alucinacion: no medido; las pruebas del autor solo cubren negativas y un corte de MMLU de 400 preguntas.
- El autor no ha ejecutado el GGUF en llama.cpp; solo verifico que las 56 matrices coinciden al releerlas y que el resto de bytes es identico a los de Unsloth. El comportamiento real es desconocido.
- El impacto de la cuantizacion de 3 bits sobre el modelo base y sobre la propia ablacion no se ha medido.
- La ablacion se calculo y evaluo sobre los pesos oficiales, no sobre el GGUF: los datos de negativas y MMLU no son extrapolables directamente a esta cuantizacion.
- La ablacion elimina negativas en modo normal y con razonamiento, por lo que el modelo puede responder a peticiones que el original rechazaba; no existe filtro interno recomendado.
- Las direcciones se calcularon en capas 12 a 39 de un modelo de mas de 700.000 millones de parametros: la generalizacion a otras entradas no esta garantizada.
- Licencia MIT: sin restricciones de uso comercial declaradas, pero el tipo de modificacion puede implicar responsabilidades legales y eticas para el despliegue.
- Idiomas y longitud de contexto no documentados: no se puede asumir soporte multilingue ni contextos largos sin verificar la model card del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay validacion de terceros.
- Las filas con parametros no declarados no detallan activos ni MoE; los metadatos no confirman si el modelo base es denso o de mezcla de expertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fden222/DeepSeek-V4.1-Flash-1214-abl-GGUF
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de referencia: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Paper, blog, demo y repositorio de llama.cpp: no disponibles en la informacion proporcionada.
