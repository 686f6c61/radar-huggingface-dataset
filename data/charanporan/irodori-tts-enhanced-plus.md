# charanporan/Irodori-TTS-Enhanced-Plus

## Resumen

Irodori-TTS Enhanced Plus es un paquete de interfaz web (WebUI) de codigo fuente abierto, desarrollado por el usuario Charanporan, que envuelve y amplia el motor de sintesis de voz Irodori-TTS de Aratako. No se trata de un modelo de pesos nuevo, sino de una capa de orquestacion en Gradio que gestiona la inferencia de las variantes oficiales v4.1-Small, MeanFlow de 4 pasos y v4-Large, todas ellas en japones y orientadas a clonacion de voz. La version documentada es la v0.4.1-stable, publicada el 20 de noviembre de 2026.

El paquete anade funciones que el repositorio original no ofrece: generacion por lotes de hasta 20 lineas con fusion de audio y control de silencios en milisegundos, fundido coseno al final de cada frase para evitar cortes abruptos, recorte de amplitud con umbral y margen, y un asistente de emociones basado en emojis que puede conectarse a la API de Gemini o a un Ollama local. Tambien incorpora un estudio independiente de Speaker Inversion en el puerto 7861 para crear embeddings de voz propios a partir de muestras de audio.

La relevancia de este proyecto reside en su enfoque practico: convierte un motor TTS de investigacion en un entorno de produccion local para GPUs NVIDIA de consumo, con separacion de modulos, gestion de configuracion en dos capas (valores por defecto y valores guardados) y liberacion explicita de VRAM mediante subprocesos. La licencia es MIT tanto para el codigo como para los pesos base, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete WebUI sobre motores TTS Irodori-TTS; no se detalla la arquitectura interna del modelo de sintesis) |
| Parametros totales | No disponible (depende de la variante base: v4.1-Small, MeanFlow 4step o v4-Large) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el limite practico es de 20 lineas por lote en la WebUI) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | No disponible (los pesos se descargan automaticamente desde el repositorio oficial en el primer arranque; el paquete distribuido es codigo fuente Python y CSS) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos propios: es un paquete de codigo que descarga los pesos de Aratako/Irodori-TTS en el primer inicio. La arquitectura de sintesis subyacente corresponde a la familia Irodori-TTS v4, con dos modos de inferencia: el modo estandar de 40 pasos y el modo MeanFlow de 4 pasos, que reduce el coste computacional a decimas de segundo por generacion. La WebUI esta dividida en modulos independientes: `gradio_app_enhance.py` como orquestador, `config_manager.py` para la gestion de configuracion en JSON con separacion entre valores de fabrica y valores de trabajo, `audio_processor.py` para el procesado de audio (padding, fusion, fundido coseno, recorte de amplitud) y `llm_client.py` para la integracion con Gemini y Ollama.

El entrenamiento del modelo base no se detalla en la informacion disponible. El componente de Speaker Inversion si documenta su propio pipeline: transcripcion con `litagin/anime-whisper` (con soporte para interjecciones y respiraciones, segmentacion en bloques de 30 segundos), extraccion de latentes con `DACVAECodec` y entrenamiento con `train.py` usando el fichero `configs/train_v4_small_speaker_inversion.yaml`, con estimacion de tiempo restante cada 250 pasos. Este pipeline es exclusivo de las variantes v4.1-Small y v4-Small (modelos entrenados con RF) y no es compatible con v4-Large. La innovacion tecnica mas destacable es la ejecucion de los pasos 1 y 2 en subprocesos temporales que se destruyen al terminar, liberando VRAM y RAM a nivel de sistema operativo.

## Capacidades

- Sintesis de voz en japones con clonacion de voz a partir de embeddings de hablante.
- Generacion por lotes de hasta 20 lineas de texto en una sola pasada, con fusion automatica del audio resultante.
- Control fino del audio: silencio antes, entre y despues de las lineas en milisegundos, fundido coseno al final de frase y recorte de amplitud con umbral y margen configurables.
- Asistente de emociones mediante emojis con nombre de efecto: paleta de UI que traduce la emocion a marcas en el texto, con backend seleccionable entre la API de Gemini (obtencion dinamica del modelo mas reciente) y Ollama local.
- Voice Design con cambio dinamico de emocion linea a linea.
- Prediccion automatica de duracion con escala ajustable entre 0,5 y 1,5, integrada en el modo multilinea.
- Creacion de embeddings de hablante (Speaker Inversion) mediante WebUI independiente en el puerto 7861: carga de audio en multiples formatos (WAV, FLAC y OGG de forma nativa; MP3, M4A y MP4 mediante conversion automatica con ffmpeg), transcripcion, preprocesado de latentes, entrenamiento con ETA y comparacion auditiva con cuatro presets estandar protegidos y cinco espacios personalizados.
- Soporte de dos modos de inferencia: 40 pasos para calidad estandar y MeanFlow de 4 pasos para generacion ultrarrápida.
- Gestion de configuracion con dos capas separadas (defaults y saved), restablecimiento por acordeon con confirmacion y restauracion automatica del estado de apertura de los acordeones.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente de sintesis de voz.

## Casos de uso

- Doblaje de contenido audiovisual en japones: la generacion por lotes de hasta 20 lineas con control de silencios entre frases permite ajustar el audio al ritmo de un video sin edicion manual posterior.
- Audiolibros y narracion: el modo Voice Design con cambio de emocion linea a linea permite alternar narrador y dialogos con entonaciones distintas dentro de una misma sesion.
- Creacion de voces personalizadas para personajes: el estudio de Speaker Inversion del puerto 7861 permite entrenar un embedding a partir de muestras de audio y exportarlo a `models/speakers/` con nombre propio, reutilizable en la WebUI de inferencia del puerto 7860.
- Prototipado rapido de locuciones: el modo MeanFlow de 4 pasos genera audio en decimas de segundo, lo que permite iterar sobre variantes de texto y emocion en tiempo real.
- Asistencia a la accesibilidad: conversion de texto a voz japonesa con control de duracion (escala de 0,5 a 1,5) para adaptar la velocidad de lectura a distintos usuarios.
- Generacion de voces para videojuegos y mods: la clonacion de voz con embeddings permite asignar voces consistentes a multiples personajes y regenerar lineas de dialogo sin volver a grabar.
- Integracion en pipelines de produccion local: la separacion modular del codigo y la gestion de configuracion en JSON facilitan la automatizacion del flujo de sintesis en entornos con GPU NVIDIA de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa es la latencia del modo MeanFlow de 4 pasos, que el autor describe como de "decimas de segundo" por generacion, sin cifras exactas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica; el proyecto esta disenado para GPUs NVIDIA RTX, incluida la gama de consumo.
- GPU recomendadas: NVIDIA RTX (la documentacion menciona explicitamente entornos RTX); no se especifican modelos concretos como A100, H100 o RTX 4090.
- El estudio de Speaker Inversion libera VRAM y RAM de forma explicita al terminar cada subproceso, lo que reduce el pico de memoria en GPUs con poca VRAM.
- Opciones de despliegue: WebUI propia basada en Gradio en el puerto 7860 (inferencia) y 7861 (Speaker Inversion); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para el motor TTS (Ollama solo se usa como backend opcional del asistente de emociones).
- Lanzadores incluidos: `run_speaker_inversion_webui.bat` para el estudio de embeddings, con cache relativa fija en `hf_cache` y `.tmp`.
- Latencia y throughput: el modo MeanFlow de 4 pasos se situa en decimas de segundo por generacion segun el autor; el modo estandar de 40 pasos no tiene cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Modos de inferencia | Clonacion de voz | Licencia | Interfaz |
|---|---|---|---|---|---|---|
| Irodori-TTS Enhanced Plus (este) | Paquete WebUI sobre Irodori-TTS v4 | Japones | 40 pasos y MeanFlow 4 pasos | Si, con estudio dedicado | MIT | Gradio con UI extendida |
| Aratako/Irodori-TTS (original) | Motor TTS | Japones | 40 pasos y MeanFlow 4 pasos | Si, por CLI o UI basica | No disponible en la informacion | Gradio estandar |
| Primera generacion de scripts de mejora | Script comunitario sobre Irodori-TTS v3 | Japones | 40 pasos fijos | No | No disponible en la informacion | Gradio estandar |

La comparativa se limita a las variantes de la propia familia Irodori-TTS porque la informacion proporcionada no incluye datos de otros motores TTS comparables.

## Limitaciones y advertencias

- Solo soporta japones; no se documenta soporte multilingue.
- El paquete no incluye pesos: depende de la descarga automatica desde el repositorio oficial de Aratako en el primer arranque, lo que exige conectividad y espacio en disco.
- El estudio de Speaker Inversion es incompatible con v4-Large; solo funciona con v4.1-Small y v4-Small (modelos entrenados con RF).
- El asistente de emociones requiere una clave de API de Gemini o una instancia local de Ollama; sin ellas, la paleta de emociones queda inoperativa.
- Riesgo de alucinacion no aplicable al ser un modelo TTS, pero la calidad de la clonacion depende de la cantidad y limpieza de las muestras de audio aportadas.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La licencia MIT cubre el codigo del paquete; conviene verificar la licencia de los pesos base de Aratako antes de un uso comercial.
- El proyecto esta en version estable v0.4.1 pero con historial corto (creado el 14 de noviembre de 2026 y actualizado el 20 de noviembre de 2026), por lo que la madurez en produccion es baja.

## Enlaces

- Hugging Face: https://huggingface.co/charanporan/Irodori-TTS-Enhanced-Plus
- Repositorio GitHub: https://github.com/fxty2006/Irodori-TTS-Enhanced-Plus
- Modelo base v4.1-Small: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Repositorio original de Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Documentacion de Speaker Inversion: README_speaker_inversion.md (incluido en el repositorio)
