# 0xwim/Irodori-TTS-v4.1-Small-PDD-2step-mirror

## Resumen

Irodori-TTS-v4.1-Small-PDD-2step-mirror es un modelo de sintesis de voz (text-to-speech) en japones derivado de Aratako/Irodori-TTS-v4.1-Small, publicado por el usuario 0xwim en Hugging Face. Se trata de una destilacion en 2 pasos de muestreo obtenida mediante Parallel Decoding Distillation (PDD) y la tecnica pi2-Flow, partiendo de la version destilada a 4 pasos de dena-ai, con una perdida adversarial anadida. El resultado es un modelo que genera audio en solo dos pasos de denoising en lugar de los 40 del modelo original, reduciendo drasticamente el coste computacional de inferencia.

El modelo conserva sin cambios los codificadores, el predictor de duracion y el codec del modelo base; unicamente se ha destilado el DiT (Diffusion Transformer). Por tanto, acepta las mismas entradas que el original: texto, audio de referencia y captions. Con 766 millones de parametros y un repositorio de 3,1 GB, el modelo esta orientado a sintesis de voz japonesa con clonacion de voz a partir de audio de referencia.

Su relevancia radica en que demuestra que una destilacion agresiva a 2 pasos puede mantener una precision de lectura (CER) practicamente identica a la del modelo original de 40 pasos, con una similitud de hablante cercana a la version de 4 pasos, a costa de una ligera reduccion en las metricas de calidad percibida (UTMOS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con muestreo few-step por destilacion PDD; codificadores, predictor de duracion y codec heredados del modelo base |
| Parametros totales | 766.093.377 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una variante destilada del DiT de Irodori-TTS-v4.1-Small. El proceso de entrenamiento parte de la version destilada a 4 pasos (dena-ai/Irodori-TTS-v4.1-Small-PDD-4step) y aplica una segunda destilacion para seguir esas trayectorias de generacion en solo 2 pasos, siguiendo el enfoque de pi2-Flow, con una perdida adversarial adicional. La capa de salida del DiT se modifica para contener una cabeza de velocidad por paso de muestreo: `out_proj` pasa a tener `STEPS * out_features` salidas (con STEPS=2). El muestreo utiliza una rejilla temporal coseno que va del ruido (t=1) a los datos (t=0), con la guia (guidance) destilada en los propios pesos, de modo que cada paso es una unica pasada forward condicional.

Solo el DiT fue destilado; los codificadores, el predictor de duracion y el codec permanecen identicos al modelo original. El runtime oficial de Irodori-TTS (repositorio Aratako/Irodori-TTS, revision 89f9d8f) no soporta la capa de salida con una cabeza por paso ni el sampler PDD, por lo que el autor proporciona codigo para reemplazar `TextToLatentRFDiT` y el esquema de muestreo antes de cargar los pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a partir de texto.
- Clonacion de voz mediante audio de referencia (speaker similarity medida con embeddings ECAPA).
- Acepta captions adicionales junto con el texto y el audio de referencia.
- Generacion en 2 pasos de muestreo, con guia destilada en los pesos (sin necesidad de classifier-free guidance en inferencia).
- Soporte de cache KV de contexto para las condiciones (texto, hablante, caption).
- Predictor de duracion integrado para determinar la longitud del audio.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada distinto de la referencia ni modo thinking.

## Casos de uso

- Sintesis de voz para audiolibros y narracion en japones: el modelo genera audio a partir de texto con una voz clonada de referencia, y su bajo numero de pasos (2) permite procesar lotes grandes de texto con un coste de inferencia reducido.
- Clonacion de voz para doblaje y contenido multimedia: al aceptar audio de referencia, puede replicar el timbre de un hablante concreto para generar locuciones nuevas, util en produccion de video o podcast.
- Asistentes de voz y sistemas de lectura en tiempo real: la generacion en 2 pasos reduce la latencia frente al modelo original de 40 pasos, lo que lo hace adecuado para interfaces conversacionales donde el tiempo de respuesta es critico.
- Generacion de datos sinteticos de voz para entrenamiento: permite crear corpus de audio etiquetado en japones con voces controladas, util para entrenar o evaluar sistemas ASR.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual o para lectura de contenido en japones en aplicaciones moviles o de escritorio.
- Prototipado de productos TTS: al estar bajo licencia MIT y con pesos en safetensors, facilita la integracion en pipelines de investigacion y pruebas de concepto sin restricciones comerciales.
- Evaluacion de tecnicas de destilacion: sirve como referencia reproducible para comparar PDD, MeanFlow y pi2-Flow en tareas de sintesis de voz few-step.

## Benchmarks y rendimiento

Los resultados publicados por el autor se obtuvieron leyendo las 13.536 frases del Joyo Kanji Yomi Benchmark: Parakeet Edition cinco veces cada modelo, usando audio de referencia para la voz. CER en porcentaje (menor es mejor); el resto de metricas, mayor es mejor.

| Modelo | Pasos | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS |
|---|---|---|---|---|---|---|
| Original | 40 | 1,21 | 6,30 | 0,654 | 3,598 | 3,248 |
| MeanFlow | 4 | 1,43 | 7,04 | 0,650 | 3,480 | 3,233 |
| PDD 4-step | 4 | 1,10 | 5,94 | 0,646 | 3,565 | 3,245 |
| PDD 2-step (este modelo) | 2 | 1,16 | 6,14 | 0,644 | 3,454 | 3,236 |

El modelo de 2 pasos lee con una precision cercana a la del original (CER de 1,16 frente a 1,21) y su similitud de hablante (0,644) es proxima a la de la version de 4 pasos (0,646), pero su UTMOS (3,454) es inferior tanto al original como a la version de 4 pasos. Las metricas CER se calcularon transcribiendo con sbintuitions/kana-whisper; la similitud de hablante es la similitud coseno de embeddings ECAPA (speechbrain/spkrec-ecapa-voxceleb); UTMOS y DNSMOS son predicciones automaticas con UTMOS22 strong y DNSMOS P.835 OVRL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 766 millones de parametros en safetensors (3,1 GB de repositorio), la inferencia en precision completa requiere del orden de varios GB de VRAM, y en cuantizacion de 8 o 4 bits cabria en GPUs de consumo.
- GPU recomendadas: no disponible; por tamano, el modelo es compatible con GPUs de consumo como RTX 4090, asi como con A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 766 millones de parametros, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: el autor indica usar el runtime oficial de Irodori-TTS (repositorio Aratako/Irodori-TTS, revision 89f9d8f) con el codigo de reemplazo del sampler PDD y de la capa de salida; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el modelo realiza 2 pasos de muestreo frente a los 40 del original, lo que reduce el coste de inferencia, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Pasos | Parametros | Idioma | Licencia | Sentence CER | UTMOS |
|---|---|---|---|---|---|---|
| Irodori-TTS-v4.1-Small (original) | 40 | no disponible | ja | no disponible en esta ficha | 1,21 | 3,598 |
| Irodori-TTS-v4.1-Small-MF (MeanFlow) | 4 | no disponible | ja | no disponible en esta ficha | 1,43 | 3,480 |
| Irodori-TTS-v4.1-Small-PDD-4step | 4 | no disponible | ja | no disponible en esta ficha | 1,10 | 3,565 |
| PDD 2-step (este modelo) | 2 | 766.093.377 | ja | MIT | 1,16 | 3,454 |

La comparativa se limita a las variantes del mismo modelo base, que son las unicas alternativas con datos disponibles en la informacion proporcionada. No se dispone de datos de otros modelos TTS japoneses para comparar.

## Limitaciones y advertencias

- Solo soporta japones; no se documenta soporte multilingue.
- El UTMOS del modelo de 2 pasos (3,454) es inferior al del original (3,598) y al de la version de 4 pasos (3,565), lo que indica una calidad percibida algo menor.
- La similitud de hablante (0,644) es ligeramente inferior a la del original (0,654).
- El runtime oficial de Irodori-TTS no soporta la capa de salida con una cabeza por paso ni el sampler PDD; es necesario reemplazar componentes antes de cargar el modelo, y las opciones de muestreo del modelo original (numero de pasos, escalas de guia) se ignoran.
- La revision del runtime recomendada fija `sentencepiece<0.2`, que no tiene wheel para Python 3.12 o superior; el autor indica instalar con uv y sobrescribir la restriccion.
- No se dispone de informacion sobre sesgos del modelo, riesgo de alucinacion en la lectura de kanjis mas alla de las metricas CER publicadas, ni sobre el dataset de entrenamiento.
- La licencia MIT permite uso comercial, pero el modelo base y las dependencias del runtime tienen sus propias condiciones que deben verificarse.
- El modelo no tiene descargas ni likes registrados en el momento de la consulta, y fue creado en diciembre de 2026, por lo que su adopcion y soporte comunitario son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xwim/Irodori-TTS-v4.1-Small-PDD-2step-mirror
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Version PDD 4-step: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-4step
- Version MeanFlow: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Runtime Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Paper PDD: https://arxiv.org/abs/2607.26004
- Paper pi2-Flow: https://arxiv.org/abs/2612.15428
- Benchmark Joyo Kanji Yomi: https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
- Transcripcion kana-whisper: https://huggingface.co/sbintuitions/kana-whisper
- Embeddings ECAPA: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- SpeechMOS (UTMOS22 strong): https://github.com/tarepan/SpeechMOS
- README en japones: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-2step/blob/main/README_JA.md
