# kiel2/kiel-3.8-Omni

## Resumen

kiel-3.8-Omni es un checkpoint multimodal de extremo a extremo publicado por kiel2 sobre la arquitectura Mixture-of-Experts Qwen3-Omni-30B-A3B-Instruct, complementado con un router propio (`KielOmniSDXLRouter`, en `kiel_router.py`) y un pipeline SDXL integrado para generacion de imagenes. Procesa entradas de texto, imagen, audio y video, y produce respuestas en texto y voz natural mediante la arquitectura Thinker-Talker heredada del modelo base.

El modelo se distribuye en `bfloat16` repartido en 48 shards `.safetensors` de aproximadamente 1,5 GB cada uno (189,2 GB de repositorio completo), con unos 35.259.818.545 parametros totales en los metadatos del Hub. Su rasgo diferencial es el enrutado de peticiones: cuando la salida del modelo contiene la etiqueta `<route:image_gen>`, `extract_image_route()` intercepta la peticion y la despacha a la pipeline SDXL local, mientras que el resto de respuestas se devuelven como texto.

Es relevante ahora por dos motivos: combina comprension omni-modal y sintesis de voz con generacion de imagen en un unico checkpoint autocontenido, y lo hace con un troceado de pesos pensado para entornos con memoria o disco limitados. La cobertura declarada abarca 119 idiomas de texto, 19 idiomas de entrada de voz y 10 de salida de voz. La ficha de Hugging Face muestra 147 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) Thinker-Talker; tag de libreria `qwen3_omni_moe`; pipeline `any-to-any` |
| Parametros totales | 35.259.818.545 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura 30B-A3B del modelo base indica 30B totales y 3B activos, sin confirmacion explicita del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`; el repositorio incluye tag `onnx`) |
| Idiomas soportados | 119 idiomas de texto, 19 de entrada de voz y 10 de salida de voz (ingles, chino, frances, aleman, ruso, italiano, espanol, portugues, japones, coreano para salida) |
| Licencia | `other` en la model card, con `license_name: apache-2.0`; los metadatos del Hub la listan como `apache-2.0` |
| Formato de pesos | 48 shards `safetensors` en `bfloat16` de ~1,5 GB con `model.safetensors.index.json`; SDXL integrado en `fp16`; tag `onnx` |

## Arquitectura y entrenamiento

El checkpoint reutiliza el backbone omni-modal Thinker-Talker de Qwen3-Omni-30B-A3B-Instruct: un MoE de la familia Qwen3 que procesa texto, imagen, audio y video, y que emite respuestas de texto junto con sintesis de voz. Sobre ese backbone, el autor aniade dos componentes: `KielOmniSDXLRouter` en `kiel_router.py`, que analiza las salidas del modelo en busca de la etiqueta `<route:image_gen>` mediante `extract_image_route()` y desvia esas peticiones a la generacion de imagen, y el directorio `sdxl/`, que contiene una `StableDiffusionXLPipeline` en `fp16` para la sintesis text-to-image.

El repositorio incluye ademas los ficheros de preprocesado y tokenizacion propios de un modelo multimodal: `config.json`, `generation_config.json`, `preprocessor_config.json`, `tokenizer_config.json` y `chat_template.json`, que cubren plantillas de chat, extraccion de caracteristicas de audio y preprocesado de fotogramas de imagen y video. Los pesos se han repacking en 48 shards de aproximadamente 1,5 GB para facilitar la descarga y el streaming en entornos con disco o memoria restringidos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; el autor describe el resultado como un checkpoint de routing construido sobre el modelo base.

## Capacidades

- Comprension y generacion multimodal de extremo a extremo: entrada de texto, imagen, audio y video, con salida en texto y voz natural.
- Sintesis de voz en 10 idiomas declarados (ingles, chino, frances, aleman, ruso, italiano, espanol, portugues, japones y coreano).
- Reconocimiento automatico del habla multilingue y de formato largo, con 19 idiomas de entrada de voz (incluidos arabe, urdu, cantonés, malayo, indonesio, turco y vietnamita, entre otros).
- Traduccion de voz a texto y de voz a voz entre los idiomas soportados.
- Analisis de audio no verbal: musica (estilo, genero, instrumentacion y ritmo), efectos de sonido, audio ambiental y captioning detallado de clips.
- Analisis conjunto de audio superpuesto, con voz, musica y sonido de fondo simultaneos.
- OCR sobre documentos y escenas complejas, object grounding y localizacion espacial en imagenes, y respuesta a preguntas visuales.
- Razonamiento visual con problemas matematicos sobre imagen (cookbook de image math).
- Routing de intencion hacia generacion de imagen: deteccion de la etiqueta `<route:image_gen>` y despacho a SDXL integrado.
- Cobertura multilingue de texto en 119 idiomas.
- Compatibilidad con endpoints declarada en los tags del Hub (`endpoints_compatible`).

## Casos de uso

- Atencion al cliente con voz: el checkpoint acepta audio entrante, realiza ASR, genera la respuesta en texto y la sintetiza en voz, todo dentro de una misma inferencia; el router evita que las peticiones de voz se contaminen con peticiones de imagen.
- Traduccion de reuniones y llamadas: la combinacion de speech-to-text y speech-to-speech en 10 idiomas de salida permite montar un flujo de traduccion simultanea en una sola llamada al modelo, sin orquestar modelos separados.
- Analisis de contenido audiovisual: captions detallados de clips, identificacion de efectos de sonido y analisis de musica instrumental para catalogacion de archivos o moderacion de contenido.
- Digitalizacion de documentos con OCR: extraccion de texto estructurado y grounding de regiones en documentos y capturas de pantalla, usando el mismo modelo que luego puede responder preguntas sobre el documento.
- Asistente creativo unificado: el modelo razona sobre una imagen de entrada, decide si el usuario necesita una nueva ilustracion y, en ese caso, emite la etiqueta de ruta que dispara SDXL, de modo que un unico sistema cubre dialogo, vision y generacion de imagen.
- Investigacion sobre routing multimodal: `extract_image_route()` y `KielOmniSDXLRouter` ofrecen un patron replicable para enrutar intenciones dentro de un modelo omni-modal, util para quienes estudian agentes con herramientas integradas.
- Despliegue en entornos con disco limitado: el troceado en 48 ficheros de ~1,5 GB permite descarga progresiva y streaming de pesos, algo relevante en nodos de inferencia con almacenamiento restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, 35,26 mil millones de parametros en `bfloat16` ocupan unos 70,5 GB en pesos mas los overheads de activaciones; el tag `onnx` del repositorio sugiere que existen o se contemplan variantes cuantizadas, pero no se especifican.
- GPU recomendadas: no disponibles. No se indican modelos concretos ni configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible. Con 35,26B parametros y pesos `bfloat16` publicados, no cabe en una GPU de consumo sin cuantizacion adicional; no se documenta ninguna ruta de cuantizacion en el repositorio.
- Opciones de despliegue: la libreria es `transformers` y los tags del Hub incluyen `endpoints_compatible`. El uso de vLLM, llama.cpp, Ollama o TGI no esta documentado para este checkpoint.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio ocupa 189,2 GB, por lo que conviene planificar el espacio en disco antes de descargar; el router y la pipeline SDXL suponen un consumo adicional sobre el backbone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kiel-3.8-Omni | 35.259.818.545 (MoE) | no disponible | `other` con `license_name: apache-2.0` | Hugging Face, 147 descargas |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30B-A3B (MoE) | no disponible | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Alternativas omni-modales de similar tamano | no disponible | no disponible | no disponible | no disponible |

El unico comparable identificable en la informacion proporcionada es el modelo base Qwen3-Omni-30B-A3B-Instruct, del que kiel-3.8-Omni hereda arquitectura y capacidades y al que anade el router SDXL y el repacking de pesos. No se dispone de datos de rendimiento de ninguno de los dos que permitan comparar calidad.

## Limitaciones y advertencias

- Licencia ambigua: la model card declara `license: other` con `license_name: apache-2.0`, mientras que los metadatos del Hub listan `apache-2.0`. Conviene verificar los terminos aplicables antes de un uso comercial o de redistribuir pesos derivados.
- Es un checkpoint derivado, no un entrenamiento independiente: los pesos son un repacking del modelo base Qwen3-Omni-30B-A3B-Instruct; el autor no documenta tokens de entrenamiento, datasets ni ajustes de alineacion propios.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion, ni para texto ni para transcripciones de audio o descripciones de imagen.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad o de sesgo en la informacion disponible.
- Dependencia del router: el comportamiento de generacion de imagen depende de que el modelo emita literalmente la etiqueta `<route:image_gen>`; su ausencia o malformacion cambia el flujo de forma no determinista.
- Idiomas: pese a declarar 119 idiomas de texto, la entrada de voz se limita a 19 idiomas y la salida de voz a 10, de modo que la interaccion hablada en otros idiomas no es posible.
- Contexto: no se especifica la longitud de ventana; no debe asumirse un valor concreto para disenos que dependan de contexto largo.
- Coste de despliegue: 189,2 GB de repositorio y pesos en `bfloat16`, lo que excluye su ejecucion en equipos de desarrollo convencionales sin infraestructura adicional.
- Popularidad y validacion: 147 descargas y 0 likes en el Hub; no hay evidencia publica de uso en produccion ni resultados de benchmarks que avalen las capacidades declaradas.
- Contenido de la model card incompleto: la informacion proporcionada se corta en la seccion de casos de uso visuales, por lo que pueden existir detalles adicionales no recogidos aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiel2/kiel-3.8-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Repositorio Qwen3-Omni (cookbooks de audio, vision y video): https://github.com/QwenLM/Qwen3-Omni
- Cookbook de reconocimiento de voz: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/speech_recognition.ipynb
- Cookbook de traduccion de voz: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/speech_translation.ipynb
- Cookbook de analisis musical: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/music_analysis.ipynb
- Cookbook de analisis de sonido: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/sound_analysis.ipynb
- Cookbook de captioning de audio: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/audio_caption.ipynb
- Cookbook de analisis de audio mixto: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/mixed_audio_analysis.ipynb
- Cookbook de OCR: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/ocr.ipynb
- Cookbook de object grounding: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/object_grounding.ipynb
- Cookbook de pregunta-respuesta sobre imagen: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/image_question.ipynb
