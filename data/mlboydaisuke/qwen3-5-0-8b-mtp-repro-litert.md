# mlboydaisuke/Qwen3.5-0.8B-MTP-repro-LiteRT

## Resumen

Qwen3.5-0.8B-MTP-repro-LiteRT es una conversión del modelo Qwen/Qwen3.5-0.8B al formato `.litertlm` para su ejecución con LiteRT-LM, el runtime de Google AI Edge orientado a inferencia en dispositivo. El autor, mlboydaisuke, no distribuye un modelo nuevo: publica un artefacto de prueba que reutiliza la cabeza de predicción multi-token (MTP) del propio checkpoint como drafter para la decodificación especulativa de LiteRT-LM. El resultado es un fichero de 1,47 GB con cuantización int8 que cabe en dispositivos de gama media.

El modelo base es un transformer híbrido de 0,8 mil millones de parámetros con capas Gated DeltaNet, según los tags de la model card. La relevancia de esta ficha es doble: por un lado documenta un caso real de decodificación especulativa en el edge con un drafter integrado; por otro, el autor lo etiqueta explícitamente como fichero de prueba, no como release, y detalla varios fallos del runtime que condicionan su uso en producción.

La model card se centra en el problema del token de parada en conversaciones multi-turno (issue #3439 de LiteRT-LM), cerrado el 2 de diciembre de 2026 con la versión 0.20.0 del runtime. No se publican datos de entrenamiento, idiomas soportados ni resultados de benchmarks del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet (según tags); decodificación especulativa con cabeza MTP |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (fichero `Qwen3.5-0.8B_mtp_drafter_int8.litertlm`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors |
| Tamano del fichero | 1,47 GB |
| Tamano del repo | 2,9 GB |
| Runtime requerido | litert-lm 0.20.0 (Python 3.10 o superior) |
| Backend verificado | CPU únicamente |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida que combina atención con capas Gated DeltaNet, una variante de atención lineal con estado recurrente que reduce el coste de memoria del KV cache en secuencias largas. Esta conversión no reentrena ni modifica los pesos: transforma el checkpoint a formato LiteRT-LM y añade la cabeza de predicción multi-token del propio modelo como drafter para la decodificación especulativa. El drafter propone varios tokens por paso y el modelo principal los verifica en paralelo, lo que en teoría reduce el número de pasos de decodificación.

La receta de conversión es abierta y está publicada en el repositorio hf-to-litertlm, directorio `mtp_work`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La plantilla de chat es ChatML con el modo de razonamiento (thinking) desactivado y sin sección de herramientas.

## Capacidades

- Generación de texto conversacional multi-turno, con respuestas cortas verificadas en las pruebas del autor (por ejemplo, "MANGO", "KIWI").
- Aritmética simple: el modelo respondió correctamente 391 a "What is 17 times 23?" en 6 de 7 ejecuciones sobre CPU.
- Decodificación especulativa con drafter MTP integrado, activable mediante el flag `--speculative-decoding on`.
- Ejecución en dispositivo (on-device) con backend CPU en teléfonos de 8 GB.
- No soporta tool calling ni function calling: la plantilla ChatML no incluye sección de herramientas.
- No se documentan capacidades de visión, audio, agentes ni multilingüismo.
- Modo thinking desactivado en la plantilla de chat.

## Casos de uso

- Evaluación de decodificación especulativa en el edge: el fichero sirve para medir si el drafter MTP acelera la generación en CPU comparando con el flag desactivado, usando el script `stop_token_probe_3439.py` incluido en el repo.
- Pruebas de regresión de runtimes LiteRT-LM: permite reproducir el issue #3439 y verificar que la versión 0.20.0 commit-ea correctamente el token de parada en conversaciones de cinco turnos.
- Prototipos de asistentes conversacionales offline en Android o iOS: con 1,47 GB en int8 y backend CPU, el modelo cabe en dispositivos de 8 GB para respuestas cortas sin conectividad.
- Validación de conversión de checkpoints: sirve como referencia para comprobar que la receta `mtp_work` produce artefactos funcionales a partir de un modelo Hugging Face.
- Respuestas factuales breves en local: preguntas de un solo turno con contexto corto, donde el modelo evita el problema del token de parada descrito para versiones anteriores del runtime.
- Docencia e investigación sobre atención lineal: el modelo permite estudiar el comportamiento de capas Gated DeltaNet en un tamaño de 0,8B ejecutable en portátil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente conteos de tokens de una prueba cualitativa de cinco turnos sobre Mac CPU con litert-lm 0.19.2:

| Modo | Turno 1 (decode_committed / prefill / token_count) | Turno 2 | Turno 3 | Turno 4 | Turno 5 |
|---|---|---|---|---|---|
| Speculative off | 3 / 21 / 24 | 3 / 21 / 48 | 3 / 30 / 81 | 3 / 18 / 102 | 3 / 21 / 126 |
| Speculative on | 2 / 21 / 23 | 2 / 21 / 46 | 2 / 30 / 78 | 1 / 18 / 97 | 1 / 21 / 119 |

Con decodificación especulativa activada se commitea un token menos por turno, y en los turnos 4 y 5 la respuesta se trunca a "M". El autor indica que con litert-lm 0.20.0 los recuentos coinciden con la decodificación especulativa activada y desactivada, pero no aporta cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero int8 ocupa 1,47 GB; se recomienda al menos 2 GB libres para el runtime y el estado de conversación.
- GPU recomendadas: no verificadas. El backend GPU de litert-lm en Mac (WebGPU) no pudo crear el motor de este fichero a través de la API de Python. Tampoco están verificadas las GPU de iOS ni las de Android (Adreno o Mali).
- Cabe en GPU de consumo: no confirmado. El único backend que ha ejecutado el fichero es CPU.
- Dispositivos objetivo: teléfonos de 8 GB con backend CPU, según la recomendación del autor.
- Opciones de despliegue: LiteRT-LM 0.20.0 con Python 3.10 o superior, mediante el comando `litert-lm run` y los flags `--backend cpu` y `--speculative-decoding on`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MTP-repro-LiteRT | 0,8B | No disponible | `.litertlm` / litert-lm 0.20.0 | Apache 2.0 | Fichero de prueba con drafter MTP; solo CPU verificado |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | safetensors / transformers | Apache 2.0 | Modelo base original, sin cuantizar ni adaptar a edge |
| WeVisOne-VL-2B | 2B | No disponible | LiteRT-LM | No disponible | Usado por el autor para medir el efecto del token de parada en versiones antiguas del runtime |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible | LiteRT-LM | No disponible | Segunda referencia del autor para el mismo efecto de token de parada |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- El autor declara explícitamente que es un fichero de prueba, no un release. No debe tratarse como un artefacto estable para producción.
- Con litert-lm 0.16.0, 0.16.1, 0.19.1 y 0.19.2 y decodificación especulativa activada, el runtime no commitea el token de parada al historial, lo que produce respuestas erróneas o truncadas a partir del segundo turno. Es obligatorio usar la versión 0.20.0.
- En versiones antiguas del runtime (0.16.0, 0.18.1, 0.19.1), con decodificación especulativa desactivada, el token de parada del turno anterior se inserta en el KV cache con embedding cero, alterando respuestas posteriores. El efecto se midió en otros modelos, no en este fichero.
- Un solo Engine por conversación: en litert-lm 0.18.0, reutilizar un Engine ya usado produjo una respuesta incorrecta (491 en lugar de 391) en una de dos ejecuciones. La corrección está en 0.20.0, pero no se ha probado este fichero con un Engine compartido en esa versión.
- Tras un fallo por exceso de longitud de contexto, es necesario iniciar una conversación nueva.
- El backend GPU no está verificado en ninguna plataforma (Mac WebGPU, iOS, Android Adreno/Mali). Tampoco se ha medido si el fichero de caché del programa GPU crece con cada creación de motor.
- Sin soporte de tool calling: la plantilla ChatML no incluye sección de herramientas.
- Riesgo de repetición: en una de siete ejecuciones sobre CPU con litert-lm 0.18.0, el modelo se repitió hasta alcanzar el límite de 400 tokens.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe. La licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas del artefacto desaconsejan ese uso sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.5-0.8B-MTP-repro-LiteRT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Versión anterior de la model card con mediciones de velocidad: https://huggingface.co/mlboydaisuke/Qwen3.5-0.8B-MTP-repro-LiteRT/blob/f88fee5fc3abc2d15870e4eaf940860fc2d92998/README.md
- Receta de conversión hf-to-litertlm (mtp_work): https://github.com/john-rocky/hf-to-litertlm/tree/main/mtp_work
- Issue LiteRT-LM #3439 (token de parada): https://github.com/google-ai-edge/LiteRT-LM/issues/3439
- Issue LiteRT-LM #3165 (reutilización de Engine): https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Release LiteRT-LM v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Commit e1f86b05 (nueva secuencia desde estado cero): https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
