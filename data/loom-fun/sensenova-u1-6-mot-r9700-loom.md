# loom-fun/SenseNova-U1.6-MoT-R9700-loom

## Resumen

SenseNova-U1.6-MoT-R9700-loom es un paquete de despliegue, no un modelo entrenado desde cero, publicado por el usuario `loom-fun` en Hugging Face. Empaqueta el checkpoint original `sensenova/SenseNova-U1.6-8B-MoT` (8.000 millones de parametros, arquitectura Mixture-of-Transformers multimodal) en el formato Loom, un runtime propietario del ecosistema `hrx-loom` orientado a GPUs AMD. El objetivo es permitir la inferencia del modelo SenseNova en hardware AMD concretamente el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201) sin recompilar ni modificar los pesos originales en safetensors.

El modelo base resuelve tareas de generacion de imagen a partir de texto, edicion de imagen guiada por instrucciones y respuesta a preguntas visuales (VQA), ademas de generacion de texto conversacional. La ficha se centra en la variante Loom, que anade presets de ejecucion cualificados con mediciones de latencia reales sobre ambas GPUs, y expone una API compatible con `/v1/images/generations` y `/v1/chat/completions`.

Es relevante ahora porque demuestra la viabilidad de ejecutar un modelo multimodal de 8B en GPUs de consumo profesional AMD (R9700 de 32 GB) y en APUs con memoria unificada (Strix Halo de 64 GB), un segmento historicamente mal cubierto por los runtimes de inferencia dominantes. El repositorio pesa 6,4 GB y acumula 329 descargas desde su creacion el 24 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal, segun el nombre del checkpoint base |
| Parametros totales | 8B (8.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete sirve pesos safetensors en BF16; los presets fijan `pool_backing` elastic o fixed, no cuantizacion explicita) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint original de 8 shards, `model-00001-of-00008.safetensors`), empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repositorio | 6,4 GB |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), AMD Radeon AI PRO R9700 (gfx1201) |
| Runtime | hrx-loom 0.3.0 (libreria `hrx-loom[hf]`) |
| APIs expuestas | `/v1/images/generations`, `/v1/chat/completions` |

## Arquitectura y entrenamiento

El checkpoint base `sensenova/SenseNova-U1.6-8B-MoT` emplea una arquitectura Mixture-of-Transformers, un diseno en el que distintos subconjuntos de parametros se especializan en modalidades o tareas (texto, vision, generacion de imagen) dentro de un mismo transformer. El nombre del checkpoint indica 8B de parametros totales, pero no se especifica en la informacion disponible cuantos estan activos por token ni la composicion exacta de los expertos.

El paquete Loom no reentrena ni hace fine-tuning: toma el checkpoint original sin modificar y genera programas `.loom` que implementan los grafos de inferencia para cada preset (generacion de imagen a 256x256 y 1024x1024, edicion de imagen a 1024x1024, chat y VQA). La innovacion tecnica destacable es el uso de matrix cores (WMMA) en la cabeza de pixeles y en la proyeccion de vision sobre la R9700: el tiempo de denoising en GPU bajo de 310,0 s a 70,0 s y el dispatch mas largo paso de 178,9 ms a 26,0 ms frente a la linea base escalar, con una PSNR RGB de 44,68 dB frente a 44,67 dB del baseline. No se detalla en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de imagen texto-a-imagen en resoluciones de 256x256 y 1024x1024.
- Edicion de imagen guiada por instrucciones con imagen de referencia de 1024x1024.
- Respuesta a preguntas visuales (VQA) mediante el preset `vqa-gfx1201-32gb`.
- Generacion de texto conversacional mediante el preset `chat-gfx1201-32gb` y el endpoint `/v1/chat/completions`.
- Soporte multilingue limitado a ingles y chino.
- Ejecucion en GPUs AMD mediante el runtime Loom, con presets cualificados por dispositivo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Generacion de ilustraciones y assets visuales en estaciones de trabajo AMD: el preset `image-1mp-gfx1201-32gb` produce imagenes de 1024x1024 en 76,1 s sobre una R9700, adecuado para flujos de diseno que ya operan en hardware AMD.
- Edicion de imagenes por instruccion en local: el preset `edit-1mp-gfx1201-32gb` acepta una imagen de referencia de 1024x1024 y una instruccion de edicion, util para retoque por lotes sin enviar imagenes a servicios en la nube.
- Prototipado de pipelines multimodal en APUs: el preset `image-256-gfx1151-64gb` permite generar imagenes de 256x256 en un Ryzen AI Max+ 395 con 64 GiB de memoria unificada, sin GPU dedicada.
- Atencion visual automatizada: el preset `vqa-gfx1201-32gb` responde preguntas sobre imagenes a traves de `/v1/chat/completions`, aplicable a clasificacion y descripcion de contenido visual.
- Asistente conversacional bilingue ingles-chino: el preset `chat-gfx1201-32gb` sirve un endpoint compatible con OpenAI para integracion en aplicaciones existentes.
- Evaluacion de hardware AMD para inferencia multimodal: las mediciones publicadas (tiempos de 76,1 s a 647,8 s segun preset y dispositivo) permiten dimensionar despliegues antes de adquirir hardware.
- Generacion de bocetos rapidos de baja resolucion: el preset `image-256-gfx1201-32gb` produce 256x256 en aproximadamente 165 s, util para iteracion temprana de conceptos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de latencia por preset:

| Preset | Salida | Guidance | Tiempo | Medicion |
|---|---:|---:|---:|---|
| `image-256-gfx1201-32gb` | 256x256 | 4 | ~165 s | Lanzamiento historico a PNG |
| `image-1mp-gfx1201-32gb` | 1024x1024 | 4 | 76,1 s | Primera peticion HTTP, perfilado nativo |
| `edit-256-gfx1201-32gb` | 256x256 | 4 | ~167 s | Lanzamiento historico a PNG |
| `edit-1mp-gfx1201-32gb` | 1024x1024 | 4 | ~378 s | Lanzamiento historico a PNG |
| `image-256-gfx1151-64gb` | 256x256 | 1 | 273,6 s | HTTP en caliente, mediana de dos |
| `image-1mp-gfx1151-64gb` | 1024x1024 | 1 | 498,2 s | HTTP en caliente, una muestra |
| `edit-1mp-gfx1151-64gb` | 1024x1024 | 1 | 647,8 s | Primera peticion HTTP, una muestra |

Todos los presets usan 50 pasos Euler y schedule shift 3. El autor advierte que no son comparaciones controladas entre dispositivos: los tiempos de la R9700 incluyen arranque de proceso en las filas historicas, mientras que la fila de 1024x1024 corresponde a la primera peticion HTTP tras el registro con perfilado nativo.

## Requisitos de hardware

- VRAM o memoria unificada: 32 GB en la Radeon AI PRO R9700 (presets `gfx1201-32gb`) y 64 GiB en el Ryzen AI Max+ 395 (presets `gfx1151-64gb`, con `--memory_bytes=68719476736`).
- GPUs soportadas: AMD Radeon AI PRO R9700 (gfx1201) y AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documenta soporte para GPUs NVIDIA ni otras AMD.
- No cabe en GPUs de consumo convencionales con menos de 32 GB de VRAM; el modelo base es de 8B pero el paquete completo ocupa 6,4 GB y los presets reservan budgets de 32 o 64 GB.
- Despliegue: exclusivamente mediante `hrx-loom[hf]==0.3.0` (`pipx install`), con `loom-fetch` para materializar presets y `loom-serve` para servir. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: de 76,1 s (1024x1024 en R9700) a 647,8 s (edicion 1024x1024 en Strix Halo), segun la tabla anterior.
- Throughput: no disponible; las mediciones son de imagen unica, no de lotes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.6-MoT-R9700-loom | 8B | no disponible | texto, imagen (generacion, edicion, VQA) | MIT | Hugging Face, runtime Loom, solo AMD |
| sensenova/SenseNova-U1.6-8B-MoT (base) | 8B | no disponible | texto, imagen | no disponible en esta ficha | Hugging Face |
| Alternativas de 8B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables de la misma categoria con datos verificables de rendimiento.

## Limitaciones y advertencias

- El paquete solo funciona en hardware AMD especifico (gfx1201 y gfx1151) y con el runtime propietario `hrx-loom`; no es portable a otros stacks de inferencia.
- Los idiomas soportados son unicamente ingles y chino; no hay soporte documentado de castellano.
- No se publican benchmarks de calidad, por lo que el rendimiento real en tareas de generacion o VQA no puede evaluarse a partir de la informacion disponible.
- Los tiempos de latencia son altos para uso interactivo: la generacion de 1024x1024 tarda 76,1 s en el mejor caso y la edicion en Strix Halo supera los 10 minutos.
- El autor advierte que las mediciones no son comparaciones controladas entre dispositivos y que varias filas son muestras unicas o tiempos historicos con arranque incluido.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada.
- La licencia MIT del paquete Loom no aclara automaticamente la licencia del checkpoint base `sensenova/SenseNova-U1.6-8B-MoT`, que no se especifica en esta ficha; conviene verificar antes de uso comercial.
- El repositorio tiene 0 likes y 329 descargas, lo que sugiere validacion comunitaria limitada.
- La model card referencia una URL de preset (`loom-fun/SenseNova-U1.6-MoT-loom`) distinta del ID del repositorio actual, lo que puede causar confusion al ejecutar los comandos de inicio rapido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/SenseNova-U1.6-MoT-R9700-loom
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Informe de mediciones (referenciado en la model card): `REPORT.md` dentro del repositorio
- Cliente de edicion (referenciado en la model card): `sensenova_u16/generation/edit.py` dentro del repositorio
