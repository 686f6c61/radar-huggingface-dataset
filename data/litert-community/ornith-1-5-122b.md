# litert-community/Ornith-1.5-122B

## Resumen

Ornith-1.5-122B es la adaptacion al formato LiteRT-LM de Ornith-1.5-122B, un modelo de lenguaje disenado por el equipo Ornith para tareas de programacion y flujos de trabajo con agentes. La version publicada por la comunidad litert-community convierte los pesos originales a un formato cuantizado en int4 optimizado para ejecutarse en la GPU de un ordenador Mac con Apple Silicon, sin necesidad de compilar nada.

El modelo emplea una arquitectura de mezcla de expertos (MoE) de 122.000 millones de parametros totales y admite generacion de texto con modo de razonamiento explicito (etiquetas think), que puede desactivarse. En un Apple M4 Max con 40 nucleos de GPU y 128 GB de memoria unificada alcanza aproximadamente 52,92 tokens por segundo en generacion y 542,5 tokens por segundo en procesamiento de prompt, con un contexto operativo de 2.048 tokens en las mediciones publicadas (ampliable a 16.384 mediante `--max-num-tokens`).

Su relevancia radica en que demuestra que un modelo MoE de 122B puede ejecutarse localmente en hardware de consumo de gama alta (Apple Silicon de 128 GB) con un unico comando mediante LiteRT-LM 0.21.0, manteniendo un 94 % de coincidencia en la eleccion del siguiente token respecto a los pesos originales. El repositorio tiene 127 descargas y 0 likes en el momento de la consulta, y fue creado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 122B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens por defecto (ampliable a 16.384 con `--max-num-tokens 16384`); mediciones publicadas con contexto de 2.048 tokens |
| Tipos de cuantizacion | int4 (expertos cuantizados a int4); variante mixta int4 con atencion en 8 bits (`int4_att8`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (archivo LiteRT-LM de 68,0 GB); repo total de 204,0 GB |
| Modelo base | ornith-ai/Ornith-1.5-122B (revision 7681ef60) |
| Libreria | litert-lm 0.21.0 |
| Modalidad | solo texto |

## Arquitectura y entrenamiento

El modelo original Ornith-1.5-122B del equipo Ornith emplea una arquitectura de mezcla de expertos (MoE) orientada a generacion de codigo y tareas de agente. La model card de esta version cuantizada no detalla el numero de expertos, los parametros activos por token ni la composicion del conjunto de entrenamiento; todos esos datos figuran como no disponibles. Tampoco se indica si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica de esta publicacion es la conversion de los pesos a LiteRT-LM: los expertos se cuantizan a int4 y se generan dos variantes de 68,0 GB cada una. La variante `Ornith-1.5-122B_int4_gpu_v0210.litertlm` (la mas rapida) logra 52,92 tokens/s de respuesta y 542,5 tokens/s de prompt, con un 94,0 % de coincidencia en la eleccion del siguiente token frente a los pesos originales. La variante `Ornith-1.5-122B_mixed_int4_gpu_composite_v0210.litertlm`, mas proxima al original, alcanza un 95,4 % de coincidencia a 39,93 tokens/s de respuesta. Una version anterior, `Ornith-1.5-122B_int4_att8_gpu_composite_v0210.litertlm`, mantiene los mismos pesos que la rapida y respondia a 46,81 tokens/s. El modelo imprime primero su razonamiento (etiquetas think) y despues la respuesta; `--thinking=false` desactiva ese paso.

## Capacidades

- Generacion de texto con modo de razonamiento explicito (etiquetas think) desactivable.
- Programacion: la model card valida con un programa de lista de tareas de 153 lineas que se ejecuto sin errores de sintaxis.
- Razonamiento de varios pasos y respuesta a preguntas con respuesta unica (36 de 36 aciertos en 12 preguntas repetidas tres veces).
- Conversacion multi-turno y consultas con herramientas (dos preguntas que requieren una herramienta y un chat de tres turnos validados).
- Comprension de textos largos: 10 preguntas sobre textos de 1.476 a 10.105 tokens respondidas correctamente en modo sin razonamiento.
- Capacidades multilingues: no disponible.
- Vision y audio: no soportados (solo texto).
- Llamada a herramientas (tool calling): soportada segun las pruebas descritas, aunque la model card senala que no se ha verificado con un programa de agente completo encima.

## Casos de uso

- Asistencia de programacion local: el modelo puede generar funciones, scripts y programas completos (validado con un programa de 153 lineas) para desarrolladores que trabajan en Mac con 128 GB y prefieren no enviar codigo a la nube.
- Revision de textos largos: el contexto ampliable a 16.384 tokens permite analizar documentos extensos de 1.476 a 10.105 tokens, como informes o fichas tecnicas, con preguntas concretas.
- Chat interactivo en terminal: el comando de LiteRT-LM abre un chat sin `--prompt`, adecuado para sesiones de exploracion de codigo o consultas tecnicas.
- Flujos de agente de corta duracion: con tool calling y razonamiento explicito, puede guiar tareas de varios pasos como la generacion de scripts de automatizacion.
- Generacion de codigo en CI/CD: la licencia MIT y el formato autocontenido permiten integrarlo en pipelines locales de verificacion, siempre que se respete el limite de contexto o se amplie desde el inicio.
- Pruebas de investigacion sobre cuantizacion MoE: el par de variantes (rapida frente a fiel) permite medir el impacto de la cuantizacion int4 en la calidad de la eleccion del siguiente token (94,0 % frente a 95,4 %).
- Ensenanza y prototipado de modelos de razonamiento: el modo de pensamiento visible con etiquetas think ofrece un ejemplo practico de razonamiento antes de responder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones publicadas son de velocidad y fidelidad de cuantizacion:

| Metrica | `int4_gpu_v0210` (mas rapido) | `mixed_int4_gpu_composite_v0210` (mas fiel) | `int4_att8_gpu_composite_v0210` |
|---|---:|---:|---:|
| Respuesta (tokens/s) | 52,92 | 39,93 | 46,81 |
| Prompt (tokens/s) | 542,5 | 537,9 | no disponible |
| Coincidencia en el siguiente token respecto al original | 94,0 % | 95,4 % | no disponible |
| Tamano del fichero | 68,0 GB | 68,0 GB | 68,0 GB |

Las mediciones se realizaron en un Apple M4 Max (40 nucleos de GPU, 128 GB, macOS 27.0) con prompt de 1.024 tokens, respuesta de 256 tokens y contexto de 2.048 tokens. La fidelidad se calculo sobre 2.151 posiciones en las que la eleccion del modelo original es clara.

## Requisitos de hardware

- VRAM/memoria unificada: 128 GB recomendados; el modelo ocupa aproximadamente 73 GB. El resto del sistema no deberia superar los 34 GB en uso para evitar ralentizaciones graves.
- Disco: 134 GB para cualquiera de los archivos, incluidos 66 GB de cache que se escriben en el primer arranque.
- GPU recomendadas: Apple M4 Max con 40 nucleos de GPU y 128 GB (unico hardware verificado). No se ha verificado en otros ordenadores ni en GPU NVIDIA o AMD.
- GPU de consumo: no cabe en telefonos ni en GPU de escritorio convencionales; encaja en Apple Silicon de 128 GB o superiores.
- Opciones de despliegue: LiteRT-LM 0.21.0 mediante `uvx --from litert-lm==0.21.0` o `pip install litert-lm==0.21.0`; backend `--backend=gpu`. No se ha verificado `litert-lm serve` ni `--backend=cpu` (en CPU LiteRT-LM cuantiza tambien las activaciones).
- Latencia y throughput: ~52,92 tokens/s de respuesta y ~542,5 tokens/s de prompt en M4 Max; primer arranque de 93 segundos con fichero en SSD externo, 7 segundos en el segundo arranque inmediato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B (litert-community) | 122B MoE | 4.096 por defecto, 16.384 ampliable | 52,92 tok/s; 94,0 % de coincidencia | MIT | `.litertlm` 68 GB, LiteRT-LM 0.21.0, Apple M4 Max 128 GB |
| Qwen3.5-122B-A10B (litert-community) | 122B MoE, 10B activos | no disponible | Inutilizable en una de tres pruebas con 44-46 GB de memoria ocupada | no disponible | mismo formato LiteRT-LM de 68 GB, referenciado por la model card |

No hay mas modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- Conversaciones largas: prompt, razonamiento y respuesta comparten 4.096 tokens por defecto; al agotarse la respuesta se corta sin error. Para chats largos o programas hay que anadir `--max-num-tokens 16384` desde el inicio; anadirlo despues obliga a escribir otros 66 GB de cache y repetir un primer arranque lento.
- Muestreo: si se usa `--temperature`, `--top-p` o `--seed` sin `--top-k`, LiteRT-LM 0.21.0 elige siempre el token mas probable. Se recomienda anadir `--top-k 20`; para codigo preciso los autores sugieren `--temperature 0.6 --top-k 20`.
- Conversaciones clonadas: en Python, `clone()` comparte parte del estado con la conversacion original (issue #3165); conviene iniciar conversaciones nuevas.
- Token `<|endoftext|>` dentro del prompt: los ficheros lo tratan como relleno y partes del modelo lo omiten.
- Telefonos: un fichero de este tamano no cabe en la memoria de un movil.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo solo de texto y cuantizado a int4, la fidelidad respecto al original es del 94,0 %, no total.
- Uso comercial: la licencia MIT del original se mantiene; no obstante, no se repitieron las pruebas del modelo original con estos ficheros.
- No verificado: otros equipos, otras versiones de LiteRT-LM y macOS, computo concurrente en la GPU, backend CPU, `litert-lm serve`, agentes completos sobre el modelo y el paso de descarga del comando en Mac.
- Descarga: una descarga interrumpida se reinicia desde cero; el fichero parcial queda en `~/.litert-lm/downloading/`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Ornith-1.5-122B
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Revision del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B/tree/7681ef608624e7532d8164128bcffdbdbaf1b1af
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Issue #3165 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Herramienta uv: https://github.com/astral-sh/uv
- Modelo comparable referenciado (Qwen3.5-122B-A10B): https://huggingface.co/litert-community/Qwen3.5-122B-A10B
