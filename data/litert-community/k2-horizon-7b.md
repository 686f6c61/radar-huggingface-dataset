# litert-community/K2-Horizon-7B

## Resumen

K2-Horizon-7B es un modelo de lenguaje de 7.000 millones de parametros desarrollado originalmente por IFM. Esta ficha corresponde a la version cuantizada y empaquetada por la comunidad litert-community para LiteRT-LM, el motor de inferencia de Google para ejecucion local en dispositivos. El modelo base esta disenado para razonar antes de responder, generando una cadena de pensamiento interna antes de producir la respuesta final.

La variante LiteRT-LM permite ejecutar el modelo en local sin necesidad de servidores externos: en la GPU de un Mac con Apple silicon o en la CPU de un equipo Linux x86-64. Se distribuye en dos archivos `.litertlm`: una version int4 de 5,52 GB y una version de mayor precision de 6,66 GB. Esta empaquetacion reduce el contexto efectivo respecto al checkpoint original (4.032-4.096 tokens frente a 524.288), lo que condiciona su uso a tareas de entrada corta.

La relevancia actual del modelo reside en la combinacion de razonamiento explicito con despliegue on-device: permite ejecutar un modelo de 7B en hardware de consumo y portatil, con soporte de tool calling en CPU mediante la version int4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 7B (segun el nombre del modelo) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.032 tokens (int4) / 4.096 tokens (version completa); checkpoint original: 524.288 tokens |
| Tipos de cuantizacion | int4 (5,52 GB) y una version sin cuantizar indicada (6,66 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base IFM/K2-Horizon-7B ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO, tecnicas como decodificacion especulativa o atencion lineal). Lo que si se documenta es el mecanismo de razonamiento: el modelo "piensa antes de responder", generando pensamientos en un canal separado antes de emitir la respuesta final.

La empaquetacion LiteRT-LM convierte el checkpoint en archivos optimizados para ejecucion local. El contexto se reduce sustancialmente respecto al original (de 524.288 a 4.032-4.096 tokens), y el mecanismo de pensamiento consume parte del presupuesto de `max_output_tokens` (2.048 en el script de ejemplo), mientras que la model card del checkpoint original recomienda al menos 32.768 tokens de salida para evitar truncar el razonamiento. LiteRT-LM 0.21.0 incluye una opcion (`filter_channel_content_from_kv_cache`) para descartar pensamientos del KV cache, pero el chat template reescribe el pensamiento en turnos posteriores.

## Capacidades

- Generacion de texto y razonamiento explicito mediante pensamiento en canal separado.
- Resolucion de problemas aritmeticos sencillos con desglose del calculo.
- Soporte de tool calling (documentado en la variante int4 sobre CPU Linux).
- Conversaciones multi-turno mediante `create_conversation` de LiteRT-LM.
- Streaming de respuestas token a token.
- Seleccion de backend de ejecucion: GPU (Mac Apple silicon) o CPU (Linux x86-64).
- Capacidad de pensamiento controlable mediante `max_output_tokens` (el pensamiento consume del presupuesto de salida).
- Sin capacidades de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Asistente local de escritorio en Mac: ejecutar el modelo en la GPU del M5 Max con 81,9 tokens por segundo (variante int4) o 70,0 tokens por segundo (version completa) para consultas puntuales sin conexion a servicios en la nube.
- Calculo y razonamiento cotidiano: resolver problemas aritmeticos y rutinas como calculo de duraciones o desgloses paso a paso, mostrando el calculo intermedio.
- Prototipado on-device en Linux: desplegar en CPU x86-64 con 6,7 GB de memoria (int4) o 10,1 GB (version completa) para pruebas sin GPU dedicada.
- Tool calling en CPU Linux: automatizar llamadas a funciones externas mediante la variante int4 de 5,52 GB.
- Investigacion sobre modelos que razonan antes de responder: estudiar el canal de pensamiento separado y su gestion en el KV cache.
- Aplicaciones de chat de turno corto: conversaciones nuevas por cada tema (el pensamiento previo consume contexto si se encadenan turnos), con entradas bien por debajo de 4.096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Si que se documentan mediciones de velocidad: en la GPU de un Apple M5 Max, la variante int4 escribio 81,9 tokens de respuesta por segundo y la version completa 70,0 tokens por segundo.

## Requisitos de hardware

- GPU de Mac con Apple silicon: la variante int4 usa hasta 7,5 GB de memoria del proceso; la version completa hasta 8,1 GB.
- CPU Linux x86-64: `run.py --cpu` usa hasta 6,7 GB con int4 y hasta 10,1 GB con la version completa.
- Ninguno de los dos archivos se probo en equipos con 16 GB de memoria o menos.
- No se probaron en telefonos, Windows ni GPU bajo Linux.
- Probados en Apple M5 Max (macOS 27.3.1) y Apple M4 Max (macOS 27.0) con LiteRT-LM 0.20.0, 0.20.1 y 0.21.0; en Linux con LiteRT-LM 0.20.1 y 0.21.0.
- Despliegue: `pip install litert-lm==0.21.0 huggingface_hub` (Python 3.11 o superior; probado con 3.13 y 3.14 en Mac y 3.12 en Linux).
- Opciones de backend: `lm.Backend.GPU()` o `lm.Backend.CPU()`.
- Latencia y throughput: 81,9 tok/s (int4) y 70,0 tok/s (completa) en GPU M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-7B (LiteRT-LM int4) | 7B | 4.032 tokens | Apache 2.0 | LiteRT-LM 0.21.0, Mac GPU / Linux CPU |
| K2-Horizon-7B (LiteRT-LM completa) | 7B | 4.096 tokens | Apache 2.0 | LiteRT-LM 0.21.0, Mac GPU / Linux CPU |
| IFM/K2-Horizon-7B (checkpoint original) | 7B | 524.288 tokens | Apache 2.0 | A traves de IFM |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy reducido: 4.032-4.096 tokens compartidos entre entrada y respuesta, frente a 524.288 del checkpoint original. Una entrada de 7.514 tokens provoca `RESOURCE_EXHAUSTED` y obliga a iniciar una nueva conversacion.
- El pensamiento consume del presupuesto de `max_output_tokens` (2.048 en `run.py`), mientras que el checkpoint original recomienda al menos 32.768 tokens de salida para no truncar el razonamiento.
- En chats multi-turno, los pensamientos anteriores permanecen en el contexto y consumen ventana; hay que iniciar conversacion nueva para cada tema.
- Riesgo de alucinacion documentado: una respuesta de 3.207 caracteres sobre puentes colgantes contenia hechos incorrectos, algunos presentes tambien en el checkpoint original.
- Solo soporta ingles.
- No probado en telefonos, Windows ni GPU bajo Linux.
- El proceso consume mas memoria que el tamano del archivo: 7,5-8,1 GB en GPU M5 Max y 6,7-10,1 GB en CPU Linux.
- No hay datos sobre sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/K2-Horizon-7B
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
