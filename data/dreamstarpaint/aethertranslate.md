# DreamStarPaint/AetherTranslate

## Resumen

AetherTranslate es un repositorio publicado por el usuario DreamStarPaint que agrupa dos componentes de madurez muy distinta bajo el objetivo comun de convertir voz en texto entre idiomas. Por un lado, una demo web de reconocimiento automatico del habla (ASR) lista para ejecutar, con backend FastAPI y frontend Vue 3, que carga Whisper `base` de OpenAI a traves de `faster-whisper` (CTranslate2 en `int8`) y transcribe audio en 99 idiomas con deteccion automatica de idioma y modo opcional de traduccion al ingles. Por otro, codigo de investigacion de una red neuronal de matriz fisica (PMNN) que sustituye la atencion Transformer por un campo de osciladores con bloqueo de fase de Kuramoto y las capas FFN por operadores de resonancia y onda estacionaria, junto con un mecanismo de enrutamiento por condicion para dirigir la generacion hacia un idioma destino.

El valor practico inmediato del repositorio esta en la demo de ASR, que es autocontenida (incluye los pesos de Whisper `base` en formato CTranslate2) y no requiere descargar modelos ni PyTorch. El valor diferencial es la parte de investigacion sobre traduccion de voz condicionada por idioma, liberada como codigo, checkpoints de adaptadores y documentacion en chino. El propio autor advierte de que no ha entrenado un modelo ASR nuevo y de que el pipeline de traduccion PMNN no es un traductor plenamente entrenado.

El repositorio ocupa aproximadamente 0,1 GB, se publica bajo licencia MIT y no declara metadatos de idiomas ni pipeline en la ficha de Hugging Face. La relevancia actual reside en que combina una aplicacion util y desplegable con un experimento arquitectonico poco convencional (osciladores en lugar de atencion) que puede interesar a investigadores de arquitecturas alternativas al Transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Demo ASR: Whisper `base` (Transformer encoder-decoder) ejecutado con CTranslate2. Investigacion: PMNN (Physical Matrix Neural Network), con campo de osciladores de Kuramoto en lugar de atencion y operadores de resonancia en lugar de FFN |
| Parametros totales | No disponible en la informacion proporcionada (Whisper `base` tiene aproximadamente 74 millones de parametros, dato estandar del modelo de OpenAI, no publicado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper `base` trabaja con ventanas de audio de 30 segundos, dato estandar del modelo, no indicado en la ficha) |
| Tipos de cuantizacion | `int8` en CPU e `int8_float16` en CUDA (CTranslate2) |
| Idiomas soportados | 99 idiomas en la demo ASR (conjunto de Whisper), con deteccion automatica de idioma |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`models/asr-whisper-base`); checkpoints de adaptadores PMNN en `.pt` (`mapper_ckpt_v2.pt`, `mapper_ckpt_v3.pt`) |

## Arquitectura y entrenamiento

La demo de reconocimiento del habla no entrena ningun modelo: reutiliza Whisper `base` de OpenAI (licencia MIT) convertido a CTranslate2 y empaquetado en el repositorio. El backend FastAPI normaliza cualquier formato de audio con `ffmpeg` del sistema antes de la inferencia, selecciona `int8_float16` si hay CUDA disponible y cae a `int8` en CPU. La API expone `/api/transcribe` con parametros `language` y `task` (`transcribe` o `translate`), y el frontend Vue 3 (con `dist/` precompilado) permite grabar desde microfono o subir ficheros.

La contribucion de investigacion es la PMNN: un modelo que reemplaza la atencion por un campo de osciladores con bloqueo de fase de Kuramoto y las capas feed-forward por operadores de resonancia, onda estacionaria y campo temporal. Sobre esa base se anade un mecanismo de enrutamiento por condicion que orienta la generacion hacia un idioma destino concreto. El pipeline incluye modulos de configuracion, mapeo de audio a osciladores, puente y banco de condiciones, scripts de inferencia, entrenamiento y diagnostico, y checkpoints de adaptadores entrenados. El autor indica que la ejecucion completa requiere el backbone `AetherMind-V6`, que no forma parte de la informacion disponible. No se detallan volumenes de datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en 99 idiomas con deteccion automatica del idioma y probabilidad de idioma asociada.
- Traduccion de audio al ingles mediante el modo `task=translate` de Whisper.
- Grabacion desde microfono en el navegador, subida de ficheros y arrastrar y soltar.
- Ingesta agnostica de formato: webm, ogg, mp4, opus, wav, mp3, flac y m4a, normalizados con `ffmpeg`.
- Aceleracion por GPU cuando hay CUDA, con respaldo automatico en CPU.
- API HTTP (`/api/transcribe`) con respuesta JSON que incluye texto, idioma detectado, probabilidad, duracion y linea temporal por segmentos.
- Enrutamiento por condicion hacia un idioma destino en el pipeline de investigacion PMNN (no plenamente entrenado).
- No se documentan capacidades de tool calling, uso de agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y notas de voz: la demo permite grabar directamente desde el navegador o subir ficheros y obtener transcripciones con marcas temporales por segmento, util para actas y busqueda posterior.
- Subtitulado rapido de contenido audiovisual: el endpoint `/api/transcribe` devuelve una linea temporal por segmento que puede convertirse en subtitulos, y el modo `translate` genera versiones en ingles de audio en otros idiomas.
- Prototipado de asistentes de voz: el backend FastAPI con CORS y frontend precompilado sirve como base para integrar reconocimiento de voz en aplicaciones internas sin depender de servicios en la nube.
- Investigacion en arquitecturas alternativas al Transformer: los modulos PMNN, los checkpoints de adaptadores y los informes de diagnostico permiten reproducir y extender el experimento de osciladores de Kuramoto aplicado a traduccion de voz.
- Procesamiento por lotes de archivos de audio en servidor: al usar CTranslate2 en `int8`, el despliegue en CPU es viable para colas de transcripcion de bajo coste, y en GPU con `int8_float16` para mayor rendimiento.
- Evaluacion de tecnicas de condicionamiento de idioma: el banco de condiciones y el enrutamiento por condicion sirven para estudiar como dirigir la salida hacia un idioma objetivo en tareas de traduccion de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; Whisper `base` en CTranslate2 `int8`/`int8_float16` es un modelo pequeno (repo de 0,1 GB) y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; cualquier GPU con CUDA compatible con CTranslate2 permite usar `int8_float16`, con respaldo automatico en CPU.
- Cabe en GPU de consumo: si, al tratarse de Whisper `base` cuantizado; no se indican modelos concretos.
- Opciones de despliegue: servidor FastAPI con Uvicorn incluido en el repositorio; el motor es `faster-whisper` (CTranslate2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.10 o superior y `ffmpeg` en el `PATH`; PyTorch solo es necesario para el pipeline PMNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherTranslate (demo ASR) | Whisper `base` (~74 M, dato estandar no publicado en la ficha) | No disponible | No disponible | MIT | Repositorio Hugging Face con pesos incluidos |
| Whisper `base` de OpenAI | ~74 M (dato estandar) | Ventanas de 30 s (dato estandar) | No disponible en la ficha | MIT | Publico en OpenAI y Hugging Face |
| faster-whisper | Depende del modelo Whisper cargado | Depende del modelo | No disponible | MIT | Publico en GitHub y PyPI |
| Pipeline PMNN de AetherTranslate | No disponible | No disponible | No disponible | MIT | Codigo y adaptadores; requiere backbone `AetherMind-V6` |

La comparativa se limita a senalar que la demo no aporta un modelo nuevo, sino un envoltorio de despliegue sobre Whisper `base` mediante `faster-whisper`. No hay datos de rendimiento para comparar con otras alternativas.

## Limitaciones y advertencias

- El autor declara explicitamente que no ha entrenado un modelo ASR nuevo: la demo usa Whisper `base` de OpenAI.
- El pipeline PMNN de traduccion de voz es codigo de investigacion y no un traductor plenamente entrenado; el propio autor pide leer la seccion de limitaciones antes de esperar traducciones fluidas.
- La ejecucion completa del pipeline PMNN requiere el backbone `AetherMind-V6`, no incluido en la informacion disponible.
- La licencia MIT cubre el repositorio, pero conviene verificar las condiciones de los componentes de terceros (Whisper, CTranslate2, `faster-whisper`).
- La grabacion desde microfono solo funciona en contexto seguro: `http://127.0.0.1:8000` es valido, pero una IP de red local no lo es salvo con HTTPS.
- La documentacion de investigacion esta en chino, lo que puede limitar su uso a lectores de ese idioma.
- No se declaran sesgos conocidos ni tasas de alucinacion; al heredar Whisper `base`, la calidad en idiomas poco representados y en audio ruidoso sera limitada.
- La ficha de Hugging Face no declara pipeline, idiomas ni licencia en sus metadatos, aunque el README indica MIT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DreamStarPaint/AetherTranslate
- Whisper de OpenAI: https://github.com/openai/whisper
- faster-whisper: https://github.com/SYSTRAN/faster-whisper (referenciado como `faster-whisper` en la ficha; URL no incluida en la informacion proporcionada)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
