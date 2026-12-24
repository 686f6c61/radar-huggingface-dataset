# milk-labs/skim-0.5_cohere-transcribe-2.0-nano

## Resumen

Skim 0.5 es una version cuantizada del modelo de reconocimiento de voz Cohere Transcribe 2.0 Nano, publicada bajo el identificador milk-labs/skim-0.5_cohere-transcribe-2.0-nano. Lo distribuye el colectivo milk-labs y deriva del modelo original CohereLabs/cohere-transcribe-2.0-nano, sobre el que aplica un esquema de cuantizacion int4 para reducir el peso a unos 289 MB en un unico fichero SafeTensors (o 220 MB en formato compacto).

El modelo transcribe voz en ingles y devuelve, ademas del texto, marcas temporales a nivel de palabra. El objetivo es permitir transcripcion en local, en CPU o CUDA, sin depender de servicios en la nube: la card subraya explicitamente que funciona offline y ofrece un wheel de Python (`milk_asr`) que verifica los pesos mediante hashes SHA-256 fijados.

La relevancia practica esta en el tamano: con ~456 millones de parametros y cuantizacion de 4 bits, cabe en cualquier equipo de desarrollo y permite pipelines de subtitulado, seleccion y anotacion a bajo coste, con una licencia Apache 2.0 que facilita el uso comercial. La version 0.5.5 corrige repeticiones desbocadas y elimina puntos suspensivos en las transcripciones finales, lo que reduce el WER medio sobre siete splits a 5,0364 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; se deriva de Cohere Transcribe 2.0 Nano y usa capas empaquetadas con codigo personalizado (`modeling_skim.py`) |
| Parametros totales | ~456 millones (segun la model card) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible (la card recomienda clips de 0,1 a 11 s por peticion en el modo batch; el reproductor web gestiona grabaciones de hasta 30 minutos en ventanas cortas) |
| Tipos de cuantizacion | int4 (pesos cuantizados a 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (289 MB) y formato compacto (220 MB); el wheel `milk_asr` se distribuye como `.whl` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni los datos de entrenamiento originales de Cohere Transcribe 2.0 Nano. La model card indica que el modelo emplea capas empaquetadas que requieren codigo personalizado (archivo `modeling_skim.py`) para cargarse via Transformers, por lo que no es un checkpoint estandar de `AutoModel`.

Respecto al proceso de cuantizacion, la card informa de que se aplica una cuantizacion int4 sobre el modelo base y de que el proceso no altera los dos formatos de pesos ofrecidos (SafeTensors y compacto). La version 0.5.5 se centra en ajustes de decodificacion: elimina puntos suspensivos y frases repetidas de forma desbocada en la transcripcion final, con un WER medio de 5,0364 % sobre siete splits evaluados. No se mencionan detalles sobre RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Transcripcion de voz a texto en ingles.
- Devuelve marcas temporales a nivel de palabra (`word_timestamps`).
- Generacion de subtitulos a partir de audio o video en la API hospedada.
- Ejecucion offline en CPU o CUDA; el wheel incluye un loader que descarga solo los datos del modelo y verifica integridad con hashes SHA-256.
- Inferencia por lotes: `SkimBatch` con cola en CPU (cuatro workers en fork) y ruta FP16 para Tesla T4.
- Acepta rutas locales, bytes WAV o FLAC codificados, arrays NumPy mono a 16 kHz o diccionarios con `array` y `sampling_rate`.
- Reproductor en navegador con opcion "On device" (descarga ~289 MB) y opcion alojada por ZeroGPU de Hugging Face.
- No se documentan capacidades de vision, audio generativo, agentes ni tool calling; el pipeline declarado es `automatic-speech-recognition` y tambien aparece `feature-extraction` entre las etiquetas.

## Casos de uso

- Subtitulado automatico de videos en ingles: el modelo genera marcas temporales por palabra, lo que permite producir ficheros SRT o VTT directamente a partir de la salida del transcriptor.
- Busqueda de palabras en un archivo de audio: al devolver times tamp a nivel de palabra, es posible localizar en que segundo aparece un termino concreto y saltar a esa posicion en un reproductor.
- Borradores de actas o transcripciones de reuniones en ingles: el modo batch con `SkimBatch` permite procesar lotes de 1 a 256 clips de 0,1 a 11 segundos por peticion en CPU, adecuado para grabar reunion segmentada o notas de voz.
- Inferencia en local en un portatil sin GPU: al estar cuantizado a int4 y pesar ~220-289 MB, se ejecuta en CPU sin depende de servicios cloud y sin salida de datos.
- Pipeline de anotacion o generacion de conjuntos de datos de habla: la salida con tiempos por palabra facilita la alineacion forzada y la revision manual en flujos de etiquetado.
- Integracion en aplicaciones web de transcripcion en el navegador: la card ofrece una opcion "On device" que mantiene el audio en el cliente, lo que encaja en productos con requisitos de privacidad.
- Uso via API hospedada para productos que no quieren gestionar infraestructura: la API de RapidAPI acepta audio o video y devuelve texto con marcas de tiempo o subtitulos listos, con plan gratuito de 60 minutos al mes.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks comparativos con MMLU, HumanEval, GSM8K ni similares (no aplica al ser un modelo ASR). Lo unico publicado es una metrica de calidad de transcripcion:

| Metrica | Resultado | Fuente |
|---|---|---|
| WER medio (media de 7 splits) | 5,0364 % | Model card, version 0.5.5 |
| Evaluacion complementaria | "paired seven-dataset evaluation" en `./REGRESSION.md` del repo | Model card |

No se ofrecen resultados detallados por dataset en la informacion disponible. La card tambien remite a un test de regresion de 256 clips en el repositorio de GitHub para throughput, WER y comparaciones exactas de marcas de tiempo frente a las lineas base de cada dispositivo, pero los numeros no aparecen transcritos en la ficha.

## Requisitos de hardware

- VRAM estimada: al ser un modelo int4 de ~289 MB (o 220 MB en formato compacto), el espacio de pesos es muy reducido; la card no da cifras de VRAM pico para la carga completa (por ejemplo, activaciones o buffers intermedios).
- GPU recomendadas: cualquier GPU CUDA es suficiente por peso; la card menciona una ruta FP16 especifica para Tesla T4.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU consumer dado su tamano de pesos, aunque no se publican metricas de rendimiento en modelos concretos como RTX 4090.
- Ejecucion en CPU: soportada de forma explicita; la card incluye un ejemplo de demostracion que corre en CPU y reporta marcas de tiempo concretas (por ejemplo, `The` de 0,19 a 0,28 s y `train` de 0,28 a 0,60 s).
- Opciones de despliegue:
  - Wheel `milk_asr` (Python 3.12) con CLI `milk-asr` y API Python `Skim` / `SkimBatch`.
  - Pipeline de Transformers con `trust_remote_code=True` (requiere revisar `modeling_skim.py`).
  - Ruta de batch offline en CPU y ruta FP16 en Tesla T4.
- Latencia y throughput estimados: no disponibles de forma numerica; la card remite al test de regresion de 256 clips en GitHub para medir throughput y WER comparados con las lineas base.

## Comparativa con modelos similares

La informacion proporcionada no incluye tablas comparativas con otros modelos ASR del mismo tamano. Los unicos modelos mencionados son:

| Modelo | Relacion | Parametros | Contexto | Licencia |
|---|---|---|---|---|
| CohereLabs/cohere-transcribe-2.0-nano | Modelo base | no disponible | no disponible | no disponible en la informacion |
| milk-labs/one-percent_cohere-transcribe-2.0 | Modelo hermano del mismo autor, presentado como el mas preciso | no disponible | no disponible | no disponible en la informacion |
| milk-labs/skim-0.5_cohere-transcribe-2.0-nano | Este modelo | ~456 M | no disponible | Apache 2.0 |

No hay datos de benchmark comparativos para establecer una tercera alternativa. El resto de comparativas entre modelos ASR (Whisper, Parakeet, etc.) no esta respaldado por la informacion disponible y no se incluye.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta el comportamiento en otros idiomas.
- Sesgos conocidos: no se documentan sesgos demograficos, acentos o dominios concretos en la model card.
- Riesgo de alucinacion: la propia version 0.5.5 corrige un problema de "frases repetidas desbocadas" ("runaway repeated phrases") y de puntos suspensivos en las transcripciones, lo que indica que en versiones previas existian artefactos de repeticion. Aun asi, no se dan cifras de la tasa de alucinacion.
- Limitacion de duracion: en el modo batch se recomienda procesar clips de 0,1 a 11 segundos; el reproductor web divide grabaciones largas en ventanas cortas. Para audio largo conviene segmentar.
- Requisitos de carga: la ruta de Transformers necesita `trust_remote_code=True`, lo que implica ejecutar codigo Python publicado en Hub; la card recomienda revisar `modeling_skim.py` antes de habilitarlo.
- La ruta T4 de batch requiere `g++` para las marcas de tiempo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones de atribucion y avisos; no se han encontrado clausulas adicionales, pero el uso legal debe verificar los terminos del modelo base.
- La API hospedada envia audio a los servidores del autor; la privacidad del audio depende del plan y del modo (on device vs. cloud).
- La model card no reporta limites de longitud de contexto en tokens; no se debe asumir un maximo sin consultar el codigo o la documentacion del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/milk-labs/skim
- Notebook de demostracion: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/resolve/v0.5.3/Try-Skim.ipynb
- Evaluacion de regresion (REGRESSION.md): https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/main/REGRESSION.md
- Codigo de modelo personalizado: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/v0.5.3/modeling_skim.py
- Documentacion de batch: https://huggingface.co/milk-labs/skim-0.5_cohere-transcribe-2.0-nano/blob/main/docs/batch.md
- Repositorio de benchmarks: https://github.com/milk-labs-ai/skim/tree/v0.5.4/benchmarks/skim-054
- Modelo hermano One Percent: https://huggingface.co/milk-labs/one-percent_cohere-transcribe-2.0
- Demo general: https://milklabs.dev/#try
- Politica de privacidad: https://milklabs.dev/privacy
- API hospedada (RapidAPI): https://rapidapi.com/milk-labs-milk-labs-default/api/skim-transcription
