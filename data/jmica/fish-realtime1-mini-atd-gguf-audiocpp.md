# Jmica/Fish-Realtime1-Mini-ATD-GGUF-audiocpp

## Resumen

Fish-Realtime1-Mini-ATD es un modelo de deteccion automatica de turnos de conversacion (automatic turn detection, ATD) desarrollado por Fish Audio. Su funcion es decidir, a partir del audio del interlocutor y del estado de reproduccion del asistente, cuando termina un turno de habla, cuando se produce una interrupcion y cuando hay senales de retroalimentacion (backchannels), tomando una decision cada 320 ms. Este tipo de modelo es clave en sistemas de voz en tiempo real, donde saber cuando debe callar o responder el asistente determina la naturalidad de la conversacion.

La ficha corresponde a una conversion comunitaria a formato GGUF realizada por el usuario Jmica para ejecutarse con la libreria audio.cpp. El modelo base es `fishaudio/realtime1-mini-atd` y la conversion incluye un unico archivo en precision Q8_0 de 6,38 GB. El modelo cuenta con aproximadamente 4.864 millones de parametros segun los metadatos del Hub y se distribuye bajo la Fish Audio Community License v1.1.

Su relevancia actual radica en que la deteccion de turnos es un cuello de botella clasico en agentes de voz: los enfoques basados en silencios fijos producen cortes artificiales, mientras que un modelo dedicado como este permite gestionar interrupciones y backchannels de forma mas natural en pipelines de audio en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio para deteccion de turnos; arquitectura interna no especificada en la informacion disponible) |
| Parametros totales | 4.864.492.416 (aprox. 4,86 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas con decision cada 320 ms) |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | fish-audio-community-license-v1.1 |
| Formato de pesos | GGUF (audio.cpp) |
| Modelo base | fishaudio/realtime1-mini-atd |
| Frecuencia de audio de entrada | 16 kHz mono |
| Cadencia de decision | cada 320 ms |
| Tamano del repositorio | 6,4 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion ni datos de entrenamiento). Lo que si se especifica es su proposito funcional: es un modelo de deteccion automatica de turnos que recibe audio del interlocutor a 16 kHz mono y el estado de reproduccion del asistente, y emite una decision de turno cada 320 ms. En modo streaming produce decisiones incrementales de turno.

El modelo base es `fishaudio/realtime1-mini-atd`, desarrollado por Fish Audio. La version aqui descrita es una conversion comunitaria a GGUF para audio.cpp, con relacion `quantized` respecto al modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de fin de turno (turn ending) a partir del audio del interlocutor.
- Deteccion de interrupciones (barge-in) cuando el asistente esta hablando.
- Deteccion de backchannels (senales de retroalimentacion como "si", "vale", "ajá").
- Toma de decisiones con cadencia fija de 320 ms, adecuada para tiempo real.
- Modo streaming con emisiones incrementales de decisiones de turno.
- Entrada de audio a 16 kHz mono.
- Integracion con el estado de reproduccion del asistente mediante intervalos de reproduccion (`reply_spans`).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes; el modelo es especifico de clasificacion de turnos de audio.

## Casos de uso

- Agentes de voz en tiempo real: el modelo decide cuando el usuario ha terminado de hablar para que el asistente responda, evitando cortes prematuros por silencios fijos y mejorando la fluidez del dialogo.
- Gestion de interrupciones (barge-in) en asistentes telefonicos: cuando el asistente esta hablando y el usuario lo interrumpe, el modelo detecta la interrupcion a partir del audio y del estado de reproduccion (`reply_spans`), permitiendo detener la respuesta del asistente.
- Deteccion de backchannels en conversaciones: identificar senales como "si", "vale" o "mmm" para que el asistente no las interprete erroneamente como fin de turno y no responda de forma innecesaria.
- Integracion en pipelines de audio.cpp: desplegar el modelo con la familia `fish_atd` y la tarea `turn` para clasificar archivos de audio o flujos en streaming en aplicaciones de voz.
- Sistemas de atencion al cliente automatizada: usar las decisiones de turno cada 320 ms para coordinar el turno de palabra entre cliente y bot en llamadas o chats de voz.
- Evaluacion y prototipado de agentes conversacionales: emplear el modelo para medir y mejorar la naturalidad de la alternancia de turnos en pruebas de laboratorio con audio grabado.
- Investigacion en interaccion humano-maquina: analizar patrones de interrupcion y backchannels en corpus de audio etiquetados mediante las decisiones del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 6,38 GB, por lo que se requiere al menos ese espacio en memoria (GPU o RAM) mas el overhead del runtime de audio.cpp; una estimacion razonable es de 7 a 8 GB de VRAM para ejecucion en GPU.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabria en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB, RTX 4070) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, en modelos con al menos 8 GB de VRAM para la cuantizacion Q8_0; en GPUs con menos VRAM seria necesario ejecutar en CPU o disponer de cuantizaciones menores (no publicadas en este repositorio).
- Opciones de despliegue: audio.cpp (libreria y CLI `audiocpp_cli`), con backend CUDA segun el ejemplo de la model card; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles; la cadencia de decision del modelo es de 320 ms, pero no se publican cifras de latencia ni throughput del runtime.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia, el propio modelo base `fishaudio/realtime1-mini-atd` es la alternativa directa, pero no se han facilitado datos de parametros, contexto, rendimiento ni licencia del modelo base mas alla de su identificador.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jmica/Fish-Realtime1-Mini-ATD-GGUF-audiocpp | 4.864.492.416 | no disponible | fish-audio-community-license-v1.1 | GGUF para audio.cpp |
| fishaudio/realtime1-mini-atd (base) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo es un clasificador de turnos, no un generador de texto; el riesgo de alucinacion no aplica en el sentido habitual, pero si puede producir decisiones erroneas de turno en audio ruidoso o con solapamiento de hablantes.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la entrada debe ser audio a 16 kHz mono, y no se documenta comportamiento con otras frecuencias o canales.
- Restricciones de licencia: se aplica la Fish Audio Community License v1.1; es necesario conservar el archivo NOTICE y la licencia junto con el modelo. Debe revisarse el texto completo de la licencia para uso comercial.
- Caveat para produccion: es una conversion comunitaria (no oficial) del modelo base; requiere una build de audio.cpp que incluya los loaders de Fish Realtime. Solo se publica la cuantizacion Q8_0, lo que limita el despliegue en entornos con poca memoria.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que la conversion no ha sido validada por una comunidad amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jmica/Fish-Realtime1-Mini-ATD-GGUF-audiocpp
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-atd/tree/86d58f08907d3c9f304eff936109f586516fb2d2
- Documentacion de audio.cpp para Fish Realtime: https://github.com/0xShug0/audio.cpp/blob/main/docs/community_models/fish_realtime.md
- Archivo de pesos Q8_0: https://huggingface.co/Jmica/Fish-Realtime1-Mini-ATD-GGUF-audiocpp/blob/main/Fish-Realtime1-Mini-ATD-Q8_0.gguf
