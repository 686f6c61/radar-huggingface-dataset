# alphaedge-ai/whisper-tiny-cat-16384

## Resumen

whisper-tiny-cat-16384 es una version recortada (trimmed) del modelo de reconocimiento automatico del habla openai/whisper-tiny, publicada por alphaedge-ai. El modelo ha sido optimizado para catalan mediante reduccion del vocabulario del tokenizador: se eliminan los tokens poco o nada utilizados en ese idioma y se conservan unicamente 16.384 entradas, frente a las 51.865 del original. El resultado es un modelo un 36,08% mas pequeno en parametros (24.135.936 frente a 37.760.640) y con una huella de memoria notablemente inferior, manteniendo la arquitectura transformer encoder-decoder propia de la familia Whisper.

La relevancia de esta variante es practica: Whisper fue entrenado con un vocabulario multilingue muy amplio, lo que infla el coste de memoria del embedding y de la capa de salida cuando solo se necesita transcribir un idioma. Al recortar el vocabulario a 16.384 tokens especificos del catalan, el modelo se vuelve mas ligero y adecuado para despliegues en entornos con recursos limitados, siempre que el uso se restrinja al catalan.

El modelo conserva la licencia Apache 2.0 del original y se distribuye en formato safetensors para la libreria transformers. Es, por tanto, una opcion de bajo coste para transcripcion de audio en catalan, con las limitaciones inherentes a un modelo tiny (precision limitada en audio ruidoso o acentos marcados) y a un vocabulario recortado que degrada el rendimiento en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 24.135.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers) |
| Idiomas soportados | Catalan (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper: un transformer encoder-decoder con atencion completa, entrenado originalmente por OpenAI con supervision debil a gran escala sobre pares audio-transcripcion. El modelo base whisper-tiny dispone de unos 39 millones de parametros y procesa audio muestreado a 16 kHz en ventanas de 30 segundos, con un vocabulario multilingue de 51.865 tokens.

Esta variante no ha sido reentrenada: se ha aplicado la tecnica de trimming descrita en el blog de Hugging Face, que consiste en identificar los tokens del vocabulario efectivamente utilizados en un idioma (aqui, catalan) mediante mineria sobre un corpus de texto y eliminar el resto, reajustando las matrices de embedding y de salida. Para la mineria se emplearon 200.000 textos del dataset lbourdois/fineweb-2-trimming. El vocabulario resultante es de 16.384 tokens (reduccion del 68,41%) y el modelo final tiene 24.135.936 parametros (reduccion del 36,08%). No se documenta en la informacion disponible ningun proceso adicional de fine-tuning, RLHF o DPO sobre el modelo recortado.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en catalan.
- Traduccion de audio a texto dentro del pipeline de Whisper (tarea transcribe configurable), aunque el modelo esta optimizado para catalan.
- Procesamiento de audio a 16 kHz con ventanas de 30 segundos, con segmentacion automatica para audios mas largos.
- Integracion directa con la pipeline `automatic-speech-recognition` de transformers.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidades multilingues limitadas al catalan; el rendimiento en otros idiomas se degrada por la eliminacion de tokens.
- No incluye vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y actas en catalan: el modelo convierte grabaciones de voz en texto para generar actas o resumenes, aprovechando su bajo coste de memoria para ejecutarse en servidores modestos.
- Subtitulado automatico de contenido audiovisual en catalan: se puede integrar en un pipeline que segmenta el audio y genera subtitulos con marcas temporales, adecuado para videos de formato corto o medio.
- Atencion al cliente con voz en catalan: transcripcion de llamadas o mensajes de voz para su analisis posterior o enrutamiento, con un modelo ligero que permite despliegue en CPU o GPU de gama baja.
- Accesibilidad: conversion de notas de voz y audios a texto para personas con dificultades auditivas, en aplicaciones de movil o escritorio con recursos limitados.
- Investigacion linguistica en catalan: generacion de transcripciones a gran escala sobre corpus de audio para analisis fonetico, lexico o de discurso, con un coste computacional reducido.
- Prototipado rapido de productos de voz: al ser un modelo tiny de 24 millones de parametros, permite iterar rapidamente en entornos de desarrollo y validar flujos de ASR antes de escalar a modelos mayores.
- Transcripcion en dispositivos edge: su reducido tamano lo hace viable en dispositivos con poca memoria, como Raspberry Pi o moviles, para aplicaciones de dictado o comandos de voz en catalan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" en catalan, sin cifras de WER ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 (24,1 millones de parametros); en torno a 100-200 MB en fp16 o int8, dependiendo del backend.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: transformers (pipeline de ASR), llama.cpp no aplica (no es un modelo de lenguaje), vLLM no aplica; alternativas como faster-whisper o whisper.cpp pueden requerir conversion de pesos y no estan documentadas para esta variante.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-tiny-cat-16384 | 24.135.936 | ventana de audio de 30 s | Catalan | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 37.760.640 | ventana de audio de 30 s | Multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-base | ~74 millones | ventana de audio de 30 s | Multilingue | Apache 2.0 | Hugging Face |

Frente a whisper-tiny original, esta variante reduce parametros y vocabulario a costa de perder cobertura multilingue; frente a whisper-base, ofrece menor precision pero un tamano mucho menor. No se dispone de datos de rendimiento comparativo (WER) en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens no usados en catalan, por lo que el rendimiento en otros idiomas sera deficiente o directamente incorrecto.
- Al derivar de whisper-tiny, la precision en audio ruidoso, acentos marcados o solapamiento de hablantes es limitada en comparacion con modelos mayores.
- Riesgo de alucinacion en pasajes de silencio o audio de baja calidad, comportamiento conocido en la familia Whisper.
- Sesgos heredados del corpus de entrenamiento original de Whisper (fineweb-2 y datos de OpenAI), no documentados especificamente para esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El ejemplo de uso de la model card referencia el identificador `alphaedge-ai/whisper-tiny-cat-32768`, distinto del modelo publicado (`whisper-tiny-cat-16384`); conviene verificar el identificador correcto antes de desplegar.
- No se documentan procesos de evaluacion ni validacion sobre datos de catalan; el rendimiento real no esta cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-tiny-cat-16384
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
