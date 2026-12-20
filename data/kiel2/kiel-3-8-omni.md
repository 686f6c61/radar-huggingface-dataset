# kiel2/kiel-3.8-Omni

## Resumen

kiel-3.8-Omni es un checkpoint multimodal de tipo "any-to-any" publicado por el usuario kiel2 (marca KielTech) sobre el modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos, que procesa texto, imagen, audio y video, y que genera respuestas en texto y voz. El checkpoint anade sobre el modelo base un enrutador propio, KielOmniSDXLRouter (`kiel_router.py`), que intercepta peticiones de generacion de imagen y las despacha a un pipeline SDXL integrado en el repositorio.

El modelo se distribuye en `bfloat16` repartido en 48 ficheros `.safetensors` de aproximadamente 1,5 GB cada uno, con un total de 189,2 GB en el repositorio. El objetivo declarado es ofrecer un unico punto de entrada multimodal con enrutado interno hacia generacion de imagen, simplificando el despliegue de asistentes que combinan comprension de audio, vision y sintesis de voz.

La relevancia practica es limitada pero clara: es un envoltorio de un modelo Qwen3-Omni con una capa de enrutado SDXL, con muy pocas descargas (125) y sin likes, por lo que debe tratarse como un proyecto experimental y no como un modelo de referencia. No hay informacion publicada sobre datos de entrenamiento adicionales, benchmarks propios ni evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer tipo Thinker-Talker (base Qwen3-Omni-30B-A3B-Instruct) |
| Parametros totales | 35.259.818.545 (~35,3 mil millones, segun metadatos del Hub) |
| Parametros activos | ~3.000 millones (30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el repositorio incluye tambien ONNX y diffusers) |
| Idiomas soportados | 119 idiomas de texto, 19 idiomas de entrada de voz y 10 de salida de voz (segun la model card) |
| Licencia | apache-2.0 (etiqueta del Hub; la model card indica `license: other` con `license_name: apache-2.0`) |
| Formato de pesos | safetensors (48 shards de ~1,5 GB), ONNX, diffusers |
| Tamano del repositorio | 189,2 GB |
| Pipeline declarado | any-to-any |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Thinker-Talker de Qwen3-Omni-30B-A3B-Instruct: un backbone MoE de 30.000 millones de parametros totales con unos 3.000 millones activos por token, donde el componente Thinker realiza el razonamiento multimodal sobre texto, imagen, audio y video, y el componente Talker sintetiza la salida en voz. Sobre esa base, kiel2 anade `KielOmniSDXLRouter` en `kiel_router.py`, con una funcion `extract_image_route()` que detecta la etiqueta `<route:image_gen>` en la salida del modelo y redirige la peticion al pipeline SDXL en `fp16` incluido en la carpeta `sdxl/` del repositorio.

No se ha publicado informacion sobre el proceso de entrenamiento o ajuste del checkpoint: no hay datos sobre tokens adicionales, composicion de datasets, RLHF, DPO ni sobre si se ha realizado algun fine-tuning respecto al modelo base. Tampoco se documentan innovaciones tecnicas propias mas alla del enrutado hacia SDXL. El reparto en 48 shards de ~1,5 GB se presenta como una decision de empaquetado para facilitar la descarga y el streaming en entornos con restricciones de disco o memoria, no como una mejora arquitectonica.

## Capacidades

- Comprension multimodal nativa de texto, imagen, audio y video, con salida en texto y en voz.
- Reconocimiento automatico del habla (ASR) multilingue y de formato largo.
- Traduccion de voz a texto y de voz a voz entre los idiomas soportados.
- Analisis de musica (estilo, genero, instrumentacion, ritmo), de efectos de sonido y de audio ambiental.
- Descripcion detallada (captioning) de clips de audio y analisis de audio mezclado con voz, musica y ruido superpuestos.
- Vision por computador: OCR sobre documentos y escenas complejas, grounding de objetos y localizacion espacial, respuesta a preguntas sobre imagenes y razonamiento matematico sobre imagenes.
- Enrutado interno a generacion de imagen mediante la etiqueta `<route:image_gen>` y el pipeline SDXL integrado.
- Soporte multilingue: 119 idiomas de texto, 19 de entrada de voz y 10 de salida de voz (ingles, chino, frances, aleman, ruso, italiano, espanol, portugues, japones y coreano en salida).
- No se documenta soporte explicito de tool calling, function calling ni de razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Transcripcion y actas de reuniones: el modelo puede recibir audio de una reunion y devolver texto transcrito con resumen y acciones, aprovechando ASR multilingue y contexto de audio largo heredado de Qwen3-Omni.
- Traduccion simultanea de voz a voz: en atencion al cliente o soporte internacional, recibe audio en uno de los 19 idiomas de entrada y devuelve voz sintetizada en uno de los 10 idiomas de salida, sin pasar por un pipeline separado de ASR y TTS.
- Asistentes de accesibilidad: descripcion de imagenes y escenas para usuarios con discapacidad visual, usando las capacidades de captioning y respuesta a preguntas visuales del backbone.
- Analisis de contenido audiovisual: procesamiento de video con audio para generar descripciones, detectar objetos y transcribir dialogos en un unico modelo, util en catalogacion de archivos o moderacion de contenido.
- Generacion de ilustraciones bajo demanda: el enrutador `KielOmniSDXLRouter` permite que una conversacion de texto derive en la creacion de una imagen mediante SDXL cuando el modelo emite `<route:image_gen>`, integrable en herramientas de diseno o marketing.
- Digitalizacion de documentos con OCR: extraccion de texto estructurado de facturas, formularios o capturas, con capacidad de responder preguntas sobre el contenido extraido.
- Analisis musical y de audio ambiental: identificacion de genero, instrumentacion y efectos de sonido para plataformas de catalogacion o produccion musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas, y no se ha encontrado ningun informe independiente asociado a este checkpoint. Cualquier cifra de rendimiento deberia obtenerse ejecutando evaluaciones propias sobre el modelo base Qwen3-Omni-30B-A3B-Instruct, cuyos resultados no se han incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 70-80 GB solo para pesos (35,3 mil millones de parametros a 2 bytes por parametro), mas overhead de activaciones y del pipeline SDXL, por lo que se necesita al menos una GPU de 80 GB o reparto en multiples GPU.
- Con cuantizacion a 8 bits el modelo rondaria los 35-40 GB de pesos; a 4 bits, unos 18-20 GB, aunque no se han publicado ficheros GGUF ni versiones cuantizadas en el repositorio.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x A100 40 GB). En consumer GPU no cabe en `bfloat16`; con cuantizacion agresiva a 4 bits podria intentarse en una RTX 4090 de 24 GB, pero el enrutador SDXL y las activaciones multimodal lo hacen poco viable sin recortes adicionales.
- Opciones de despliegue: la libreria declarada es `transformers`, con artefactos ONNX y diffusers en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion de voz anadida por el componente Talker y el enrutado a SDXL incrementan la latencia frente a un modelo solo de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiel-3.8-Omni | 35,3B totales / ~3B activos (MoE) | no disponible | Texto, imagen, audio, video, voz y generacion de imagen via SDXL | apache-2.0 (segun Hub) | Hugging Face, 125 descargas |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30B totales / 3B activos (MoE) | no disponible en la informacion | Texto, imagen, audio, video, voz | no disponible en la informacion | Hugging Face, modelo base oficial |
| Alternativas omni-modales de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el propio modelo base Qwen3-Omni-30B-A3B-Instruct, del que kiel-3.8-Omni hereda todas las capacidades y al que anade el enrutador SDXL y el empaquetado en shards. No se dispone de datos para comparar con modelos omni-modales de otros fabricantes dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de terceros con 125 descargas y 0 likes; no hay evidencia de validacion independiente ni de mantenimiento continuado.
- La model card se corta en la seccion de casos de uso visuales, por lo que parte de la documentacion esta incompleta.
- La licencia presenta ambiguedad: la etiqueta del Hub indica apache-2.0, mientras que la model card declara `license: other` con `license_name: apache-2.0`; conviene verificar las condiciones reales antes de uso comercial.
- No se documentan datos de entrenamiento, ajuste fino ni evaluaciones de sesgo; el riesgo de alucinacion es el propio de un modelo multimodal de este tamano sin benchmarks publicados.
- La longitud de contexto no esta disponible, lo que dificulta planificar cargas de trabajo con entradas largas de audio o video.
- El enrutado a SDXL depende de que el modelo emita la etiqueta `<route:image_gen>`; no hay informacion sobre la fiabilidad de esa deteccion ni sobre tasas de falsos positivos.
- El tamano del repositorio (189,2 GB) y la necesidad de GPU de 80 GB o multi-GPU limitan su despliegue en entornos modestos.
- El soporte de tool calling y de razonamiento agente no esta documentado, por lo que no deberia asumirse en produccion sin pruebas previas.
- Los idiomas de salida de voz se limitan a 10, aunque el texto cubra 119 idiomas; la cobertura real de calidad por idioma no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiel2/kiel-3.8-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Repositorio Qwen3-Omni con cookbooks: https://github.com/QwenLM/Qwen3-Omni
- Cookbook de reconocimiento de voz: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/speech_recognition.ipynb
- Cookbook de traduccion de voz: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/speech_translation.ipynb
- Cookbook de analisis musical: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/music_analysis.ipynb
- Cookbook de analisis de sonido: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/sound_analysis.ipynb
- Cookbook de captioning de audio: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/audio_caption.ipynb
- Cookbook de analisis de audio mezclado: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/mixed_audio_analysis.ipynb
- Cookbook de OCR: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/ocr.ipynb
- Cookbook de object grounding: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/object_grounding.ipynb
- Cookbook de preguntas sobre imagenes: https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/image_question.ipynb
