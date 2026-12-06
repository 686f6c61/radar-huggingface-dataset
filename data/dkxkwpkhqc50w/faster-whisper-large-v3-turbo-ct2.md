# dkXKwPKhQc50W/faster-whisper-large-v3-turbo-ct2

## Resumen

Este repositorio contiene la conversion del modelo Whisper large-v3 turbo (procedente de `deepdml/whisper-large-v3-turbo`, a su vez derivado de `openai/whisper-large-v3-turbo`) al formato CTranslate2. Se trata de un modelo de reconocimiento automatico del habla (ASR) optimizado para inferencia eficiente mediante la libreria CTranslate2 y su ecosistema, principalmente faster-whisper. El autor del repositorio es el usuario de Hugging Face `dkXKwPKhQc50W`, y la conversion se realizo con cuantizacion float16.

La relevancia de esta ficha radica en que Whisper large-v3 turbo es la variante destilada del decodificador de Whisper large-v3, que reduce los parametros del decodificador de 32 a 4 capas, manteniendo el encoder intacto. Esto permite una velocidad de inferencia notablemente superior con una perdida de precision moderada, lo que lo hace atractivo para despliegues en produccion. El formato CTranslate2 anade optimizaciones adicionales como cuantizacion int8 y ejecucion en CPU/GPU con bajo consumo de memoria.

El repositorio tiene un tamano de 1,6 GB, licencia MIT y soporta 99 idiomas, incluyendo el castellano. No obstante, la model card es escasa: se limita a describir la conversion y remite a la model card del modelo original de OpenAI para mas informacion. No se aportan datos de entrenamiento, benchmarks ni detalles arquitectonicos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), conversion a CTranslate2 |
| Parametros totales | no disponible (el modelo original Whisper large-v3 turbo tiene aproximadamente 809 M de parametros; el decodificador se reduce a 4 capas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento en Whisper) |
| Tipos de cuantizacion | float16 (pesos guardados en FP16); CTranslate2 permite cambiar el tipo en carga mediante `compute_type` (int8, int8_float16, float32, etc.) |
| Idiomas soportados | 99 idiomas, incluyendo en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su, yue |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo binario); pesos en FP16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder disenado para reconocimiento automatico del habla. La variante large-v3 turbo reduce el decodificador de 32 a 4 capas, lo que disminuye el coste computacional de la generacion autoregresiva de tokens. El encoder se mantiene intacto respecto a large-v3. Esta conversion a CTranslate2 no altera la arquitectura, solo el formato de los pesos y su representacion numerica (FP16).

No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La model card remite a la model card del modelo original de OpenAI (`openai/whisper-large-v3-turbo`) para obtener esos detalles. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia destilacion del decodificador y la optimizacion de inferencia que aporta CTranslate2.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 99 idiomas, incluyendo castellano, catalan, euskera y gallego.
- Transcripcion con marcas temporales a nivel de segmento (inicio y fin de cada segmento).
- Deteccion automatica del idioma de entrada.
- Traduccion de voz a texto en ingles (capacidad heredada de Whisper: transcribir en un idioma y traducir a ingles).
- Generacion de subtitulos y segmentacion temporal de audio.
- Procesamiento de audio de hasta 30 segundos por ventana, con concatenacion de segmentos para audios mas largos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision ni audio mas alla de la transcripcion.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar grabaciones de reuniones y generar transcripciones con marcas temporales, adecuado por su velocidad y soporte multilingue.
- Generacion de subtitulos para video: permite crear subtitulos en castellano y otros idiomas con segmentacion temporal, integrable en pipelines de postproduccion.
- Atencion al cliente basada en voz: transcripcion de llamadas en tiempo real o diferido para su analisis posterior, gracias a la baja latencia que ofrece CTranslate2.
- Archivado y busqueda de contenido audiovisual: conversion de grandes volumenes de audio a texto indexable, aprovechando la eficiencia de inferencia en CPU o GPU.
- Accesibilidad: transcripcion de contenido para personas con discapacidad auditiva, con soporte para multiples idiomas y variantes regionales.
- Analisis de encuestas o entrevistas: transcripcion de audio cualitativo para su posterior analisis de texto, con deteccion automatica de idioma.
- Traduccion de contenido hablado a ingles: uso de la capacidad de traduccion de Whisper para generar transcripciones en ingles a partir de audio en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP16 (tamano del repo); en int8 puede reducirse a menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; NVIDIA T4, RTX 3060, RTX 4090, A100, H100 son adecuadas. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050 Ti en adelante con FP16, o cualquier GPU con int8).
- Opciones de despliegue: faster-whisper (recomendado), CTranslate2 directamente, y proyectos basados en CTranslate2. No compatible de forma nativa con vLLM, llama.cpp, Ollama o TGI, ya que es un modelo ASR y no un LLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la variante turbo esta disenada para ser mas rapida que large-v3, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| faster-whisper-large-v3-turbo-ct2 (este) | ~809 M (decodificador 4 capas) | 30 s por segmento | 99 | MIT | CTranslate2 |
| Whisper large-v3 | ~1550 M | 30 s por segmento | 99 | MIT | safetensors / CTranslate2 |
| Whisper large-v3-turbo (original) | ~809 M | 30 s por segmento | 99 | MIT | safetensors |
| faster-whisper-large-v3-ct2 | ~1550 M | 30 s por segmento | 99 | MIT | CTranslate2 |

La comparativa se basa en caracteristicas conocidas de la familia Whisper; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es muy escasa y no documenta sesgos, datos de entrenamiento ni evaluacion; se desconoce el comportamiento real en dominios especificos.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto inventado en segmentos con silencio, ruido o audio de baja calidad.
- Limitacion de contexto: ventana de 30 segundos por segmento; audios mas largos requieren segmentacion y concatenacion, lo que puede introducir errores en los limites.
- Rendimiento variable segun idioma: aunque soporta 99 idiomas, la calidad es desigual; los idiomas con menos datos de entrenamiento pueden tener peor precision.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones adicionales conocidas, pero se recomienda verificar la licencia del modelo original de OpenAI.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una conversion reciente o poco validada por la comunidad; se recomienda probar antes de usar en produccion.
- No es un modelo de lenguaje general: no soporta tool calling, agentes ni razonamiento; su unico proposito es ASR y traduccion de voz a texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dkXKwPKhQc50W/faster-whisper-large-v3-turbo-ct2
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo intermedio: https://huggingface.co/deepdml/whisper-large-v3-turbo
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Repositorio faster-whisper: https://github.com/systran/faster-whisper
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
