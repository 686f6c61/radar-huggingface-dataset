# meetara-lab/meetara-voxtral-mini-3b-2507-gguf

## Resumen

meeTARA Voxtral Mini 3B 2507 GGUF es un empaquetado en formato GGUF del modelo Mistral Voxtral Mini 3B 2507, un modelo abierto de comprension de audio y transcripcion de voz. Lo publica el perfil meetara-lab y se apoya en el checkpoint original de Mistral AI (`mistralai/Voxtral-Mini-3B-2507`), que se ha convertido y cuantizado sin ningun reentrenamiento ni ajuste fino por parte del autor del empaquetado.

El modelo resuelve dos tareas principales: transcripcion de audio a texto exacta (pipeline `audio-text-to-text`) y preguntas y respuestas sobre contenido de audio. Su relevancia actual radica en que permite ejecutar localmente un modelo multimodal de audio de unos 4.014 millones de parametros en maquinas con recursos modestos gracias a la cuantizacion Q4_K_M del modelo de lenguaje y a un proyector de audio Q8_0 separado.

El repositorio ocupa 3,2 GB y se distribuye bajo licencia Apache-2.0, lo que facilita su integracion en proyectos comerciales. Esta pensado para evaluacion e integracion local mediante llama.cpp, no como sustituto de los servicios Voxtral 3 de Mistral, que son productos distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de audio a texto (modelo de lenguaje + codificador de audio y proyector) |
| Parametros totales | 4.014.136.320 segun metadatos del Hub (pesos del checkpoint base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion; el ejemplo oficial usa `-c 4096` |
| Tipos de cuantizacion | Modelo de lenguaje en Q4_K_M; proyector de audio en Q8_0 (fichero `mmproj`) |
| Idiomas soportados | Aleman, espanol, frances, hindi, ingles, italiano, neerlandes y portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje y `mmproj` de audio) |

Detalle de ficheros del repositorio:

| Fichero | Funcion | Tamano |
|---|---|---|
| `meetara-voxtral-mini-3b-2507-Q4_K_M.gguf` | Modelo de lenguaje y comprension de audio | 2,47 GB |
| `mmproj-meetara-voxtral-mini-3b-2507-Q8_0.gguf` | Codificador de audio y proyector (obligatorio) | 716 MB |

## Arquitectura y entrenamiento

El checkpoint base es un modelo de audio a texto compuesto por un codificador de audio de tipo clip y un proyector que alimenta a un modelo de lenguaje de unos 3.000 millones de parametros, con una longitud total de 4.014.136.320 parametros segun los metadatos del Hub. En esta distribucion concretamente se ha convertido el checkpoint safetensors original con el conversor de Hugging Face de llama.cpp y se ha cuantizado el modelo de lenguaje a Q4_K_M con `llama-quantize`. El proyector de audio no se requantizo porque la herramienta del autor no puede recuantizar el proyector `clip` de Voxtral; en su lugar se reutiliza el fichero oficial Q8_0 de `ggml-org/Voxtral-Mini-3B-2507-GGUF`.

No se ha realizado ningun entrenamiento ni ajuste fino por parte de meeTARA sobre estos pesos. No hay informacion disponible en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original uso tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Transcripcion de audio a texto exacta en ocho idiomas (ingles, espanol, frances, portugues, hindi, aleman, neerlandes e italiano).
- Comprension de audio y respuestas a preguntas sobre contenido hablado (audio Q&A) en modo conversacional.
- Entrada multimodal: audio y texto combinados en un mismo prompt.
- Flujo conversacional y multirronda segun la etiqueta `conversational`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los metadatos del Hub).
- No sintetiza voz: no es un modelo de texto a voz.

## Casos de uso

- Transcripcion de reuniones y notas de voz: se puede pasar un fichero WAV a `llama-mtmd-cli` con el modelo Q4_K_M y el proyector Q8_0 para obtener una transcripcion exacta, ajustando `-c` al hardware disponible.
- Subtitulado y archivado de contenido multimedia local: el pipeline `audio-text-to-text` permite transcribir grabaciones sin enviar datos a la nube, algo relevante para material confidencial o sujeto a normativa de proteccion de datos.
- Preguntas y respuestas sobre grabaciones: el modelo acepta prompts en lenguaje natural sobre el audio (por ejemplo, "que se ha decidido en esta llamada") gracias a su componente de comprension y no solo de transcripcion.
- Atencion al cliente con transcripcion y analisis de llamadas: se puede integrar en el postprocesado de audio de contact center para generar resumenes y clasificar incidencias en castellano u otros idiomas soportados.
- Accesibilidad: conversion de audio a texto en herramientas locales para personas con discapacidad auditiva, ejecutable en un portatil con llama.cpp.
- Prototipado de agentes de voz: el modelo actua como etapa de reconocimiento en una arquitectura donde la salida de texto alimenta a un TTS externo (el autor indica que su ruta de voz de salida sigue siendo Piper/Edge TTS).
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de Q4_K_M frente al checkpoint safetensors original en precision y latencia en un test set propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para la distribucion Q4_K_M: aproximadamente 3,2 GB de pesos mas la cache KV y el proyector (716 MB), por lo que conviene contar con 4-6 GB de memoria libre segun la longitud de contexto elegida.
- El modelo esta cuantizado en Q4_K_M, lo que lo hace apto para GPU de consumo como RTX 3060/4060 de 8 GB o superiores, y para ejecucion en CPU.
- GPU profesionales (A100, H100) son validas pero sobredimensionadas para este tamano; su uso tendria sentido con lotes grandes.
- Opciones de despliegue: llama.cpp con `llama-mtmd-cli` y soporte de audio en Voxtral, segun el ejemplo oficial del autor; tambien es compatible al haber sido convertido con el conversor de llama.cpp.
- Latencia y throughput estimados: no disponibles.
- El autor advierte de que la ruta de audio de llama.cpp es experimental en la version que probo y recomienda validar precision, latencia, comportamiento ante interrupciones y cambio de codigo hindi-ingles en un conjunto de prueba propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara Voxtral Mini 3B 2507 GGUF (este) | 4.014.136.320 | no disponible (ejemplo oficial con -c 4096) | sin benchmarks publicados | Apache-2.0 | Hugging Face (GGUF) |
| mistralai/Voxtral-Mini-3B-2507 | ~4.000 millones | no disponible en la informacion | referencia original, sin datos aqui | Apache-2.0 | Hugging Face (safetensors) |
| ggml-org/Voxtral-Mini-3B-2507-GGUF | ~4.000 millones | no disponible en la informacion | sin benchmarks publicados en la informacion | Apache-2.0 | Hugging Face (GGUF, proyector oficial Q8_0) |

La diferencia principal entre este empaquetado y el de ggml-org es que aqui el modelo de lenguaje se recuantiza a Q4_K_M mientras que el proyector proviene directamente de ggml-org. No se dispone de datos de benchmarks para comparar rendimiento entre las tres distribuciones.

## Limitaciones y advertencias

- Este checkpoint es Voxtral Mini 3B 2507, no Voxtral 3; los servicios Voxtral 3 de transcripcion y TTS de Mistral son productos separados y aqui no se incluyen pesos de TTS.
- El modelo no sintetiza voz; cualquier flujo de salida de audio requiere un TTS externo como Piper o Edge TTS.
- Segun el autor, el GGUF se publica para evaluacion e integracion local y todavia no esta conectado a la tuberia de transcripcion en vivo de meeTARA.
- La ruta de audio local de llama.cpp es experimental en la version probada por el autor; conviene validar antes de produccion.
- Riesgo de alucinacion y sesgos: no se han publicado datos especificos en la informacion disponible, pero al ser un modelo generativo de audio a texto se debe prever la posibilidad de transcripciones inexactas en audio ruidoso o acentos marcados.
- Idiomas: se listan solo ocho idiomas soportados; no hay datos sobre otros.
- Licencia Apache-2.0 permite uso comercial con obligaciones de atribucion y aviso; revisar los terminos completos.
- Requiere ambos ficheros (`gguf` y `mmproj`); usar solo el modelo de lenguaje no da soporte de audio.

## Enlaces

- Repositorio del empaquetado en Hugging Face: https://huggingface.co/meetara-lab/meetara-voxtral-mini-3b-2507-gguf
- Modelo base original: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
- Fichero oficial del proyector Q8_0: https://huggingface.co/ggml-org/Voxtral-Mini-3B-2507-GGUF
