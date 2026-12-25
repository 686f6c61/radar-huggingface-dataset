# mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT es una conversion a LiteRT-LM del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, un modelo de razonamiento ligero de 4B de parametros destilado de DeepSeek-V4-Pro en modo Max Effect segun la model card original. La conversion la mantiene el usuario mlboydaisuke y esta pensada para inferencia on-device en edge: moviles Android, Mac con Apple Silicon y otros entornos donde LiteRT-LM ofrezca backend GPU o CPU. El repositorio contiene unicamente la parte de texto del checkpoint original, por lo que no admite entrada de imagenes.

La arquitectura del modelo base es hibrida e incluye modulos Gated DeltaNet (segun los tags del repo), y el modelo piensa antes de responder por defecto, emitiendo razonamiento dentro de etiquetas think que la CLI de LiteRT-LM delimitа con `[thought]` y `[/thought]`. El contexto maximo de los ficheros exportados es de 4.096 tokens. La relevancia practica reside en que permite ejecutar un modelo de razonamiento de 4B en hardware de consumo y movil con cuantizacion int8, algo poco comun en la categoria.

El repo incluye dos ficheros `.litertlm` de pesos mayoritariamente int8 (unos 4,37 GB cada uno), diferenciados por la version de LiteRT-LM que los ejecuta: `_v0200` para LiteRT-LM 0.20.0 y `_v0190` para LiteRT-LM 0.19.x. Se distribuye bajo licencia Apache 2.0 y acumula 330 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida, con modulos Gated DeltaNet (tag `gated-deltanet`, tag `hybrid`, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Int8 (pesos mayoritariamente int8 en los dos `.litertlm`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), dos variantes: `_v0200` (4.367.990.784 bytes) y `_v0190` (4.367.794.176 bytes) |

## Arquitectura y entrenamiento

El modelo base, Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, se describe en su model card como un modelo de razonamiento ligero de 4B destilado de DeepSeek-V4-Pro en modo Max Effect. Los tags del repositorio de conversion apuntan a una arquitectura hibrida (`hybrid`) con modulos Gated DeltaNet (`gated-deltanet`) y componentes asociados a la familia Qwen 3.5 (`qwen3_5`), una combinacion que suele emplear capas de atencion con estado recurrente para reducir coste de decodificacion en secuencias largas. No hay informacion publicada sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO ni sobre innovaciones adicionales del proceso de destilacion.

La conversion a LiteRT-LM se realizo con `litert-torch` y conserva unicamente la parte de texto del checkpoint original. Los dos ficheros exportados contienen pesos en int8 y se diferencian por la version del runtime: `_v0200` esta pensado para LiteRT-LM 0.20.0 y `_v0190` para LiteRT-LM 0.19.x. La model card advierte de una incompatibilidad conocida: el fichero `_v0190` mantiene el estado de convolucion corta en formato channels-first (`[1, 8192, 3]`), que el backend GPU de LiteRT-LM 0.20.0 rechaza, por lo que en esa version debe usarse `_v0200`.

## Capacidades

- Generacion de texto con modo de razonamiento activado por defecto: el modelo emite un bloque de pensamiento antes de la respuesta final.
- Razonamiento de multiples pasos dentro de la ventana de 4.096 tokens.
- El modelo base se presenta como un modelo de razonamiento destilado; no hay datos publicados sobre rendimiento en codigo, matematicas o tareas especificas.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo no esta cumplimentado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Entrada de imagenes: no soportada (los ficheros contienen solo la parte de texto).
- Ejecucion en backend GPU y CPU de LiteRT-LM, en Android y macOS.

## Casos de uso

- Asistentes on-device en movil Android: integracion en aplicaciones tipo Google AI Edge Gallery para consultas de razonamiento locales sin conexion, aprovechando el backend GPU en dispositivos con 16 GB de RAM como el Pixel 11 Pro.
- Privacidad en el dispositivo: procesamiento de preguntas sensibles (datos financieros, medicos o personales) sin enviar informacion a servidores externos, gracias a que el modelo se ejecuta completamente en local.
- Automatizacion de consultas cortas en escritorio Mac: uso desde linea de comandos con `litert-lm run` para tareas de pregunta-respuesta acotadas, como calculos de precio unitario o consultas factuales, donde el modelo demostro respuestas correctas en las pruebas del autor.
- Prototipado rapido de aplicaciones de razonamiento: evaluacion de un modelo de 4B con modo de pensamiento en Mac o Android antes de decidir un despliegue mayor, con un unico fichero de 4,37 GB.
- Educacion y tutoria offline: explicaciones paso a paso generadas localmente en dispositivos sin conectividad, con el bloque de razonamiento visible para el usuario.
- Investigacion en inferencia edge: banco de pruebas para medir latencia, consumo de memoria y calidad de decodificacion de modelos hibridos int8 en moviles y Apple Silicon, con la salvedad de que el autor no ha publicado benchmarks de velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados por el autor son de velocidad de decodificacion: 9,16 tokens por segundo en la CPU de un Galaxy S26 (SM-S942Q, Android 16) con el fichero `_v0190` y LiteRT-LM 0.19.0 compilado para Android. La velocidad y el uso de memoria en Pixel 11 Pro y en Mac M4 Max no han sido medidas por el autor.

## Requisitos de hardware

- Tamano de pesos: 4,37 GB por fichero (int8), por lo que se recomienda al menos 8 GB de RAM o VRAM disponibles en el dispositivo.
- Dispositivos verificados por el autor: Mac con Apple M4 Max (backend GPU y CPU), Pixel 11 Pro con 16 GB (backend GPU en Google AI Edge Gallery 1.0.24 y via LiteRT-LM Android v0.19.0), Galaxy S26 (backend CPU).
- GPU de escritorio (A100, H100, RTX 4090): no disponible; el repo esta orientado a LiteRT-LM y no documenta ejecucion en CUDA.
- Compatibilidad consumer: encaja en moviles de gama alta con 16 GB y en Mac con Apple Silicon; no hay datos para GPUs de consumo con CUDA.
- Opciones de despliegue: LiteRT-LM (CLI via `uvx --from litert-lm==0.20.0` o `0.19.2`, backend GPU o CPU), Google AI Edge Gallery en Android, y el binario `litert_lm_main` compilado para Android.
- Restricciones de version: `_v0200` solo con LiteRT-LM 0.20.0; `_v0190` con LiteRT-LM 0.19.0 a 0.19.2 en GPU y 0.19.x en CPU. En LiteRT-LM 0.18.1 el backend GPU de Mac produjo una salida degenerada.
- Python requerido: 3.10 o superior para la CLI de LiteRT-LM.
- Latencia y throughput: 9,16 tok/s en CPU de Galaxy S26 con `_v0190`; resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT | 4B | 4.096 | `.litertlm` int8 | Apache 2.0 | Hugging Face (330 descargas) | Conversion LiteRT-LM, solo texto, modo de razonamiento |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | 4B | No disponible | Checkpoint original | No disponible en la informacion proporcionada | Hugging Face | Modelo base del que deriva la conversion; incluye parte multimodal segun la model card de la conversion |
| Alternativas de 4B on-device (p. ej. familias Llama 3.2 3B, Qwen 2.5/3 4B en GGUF) | 3B-4B | Variable | GGUF, safetensors | Variable | Amplia | No evaluadas en esta ficha; no hay datos comparativos publicados en la informacion disponible |

No hay comparativas de rendimiento publicadas entre este modelo y alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre sesgos del modelo base ni de la destilacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; en pruebas del autor la salida del bloque de razonamiento termina en ocasiones en tokens anomalos como `Paris.cw`, que provienen del modelo base y no de la conversion.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- El modelo no acepta imagenes: solo se ha exportado la parte de texto del checkpoint original.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; no obstante, no hay informacion sobre los terminos de los datos de entrenamiento del modelo base.
- Fragilidad de versiones del runtime: mezclar fichero y version de LiteRT-LM provoca errores o salidas degeneradas; `_v0190` falla en GPU con LiteRT-LM 0.20.0 y `_v0200` no se ha probado en 0.19.x.
- Modo de razonamiento activado por defecto: consume tokens de pensamiento antes de cada respuesta y aumenta la latencia; no hay documentacion sobre como desactivarlo en LiteRT-LM.
- Repositorio con 0 likes y 330 descargas: soporte comunitario minimo y sin benchmarks de velocidad o memoria publicados salvo la cifra de 9,16 tok/s en Galaxy S26.
- En algunos fallos la CLI `litert-lm run` imprime "An error occurred" y termina con codigo de salida 0, lo que puede dificultar la deteccion de errores en scripts.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT
- Fichero `_v0200`: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT/blob/main/DeepSeek-V4-Pro-Qwen3.5-4B_int8_gpu_composite_v0200.litertlm
- Fichero `_v0190`: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT/blob/main/DeepSeek-V4-Pro-Qwen3.5-4B_int8_gpu_composite_v0190.litertlm
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Commit de referencia del build Android: https://github.com/google-ai-edge/LiteRT-LM/commit/771b06e1a2c7f70a399a718599109facf37e38fd
- PR relevante de LiteRT sobre estado channels-last: https://github.com/google-ai-edge/LiteRT/pull/11565
- Utilidad uv: https://github.com/astral-sh/uv
