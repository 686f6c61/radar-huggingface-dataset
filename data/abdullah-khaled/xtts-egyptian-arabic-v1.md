# abdullah-khaled/xtts-egyptian-arabic-v1

## Resumen

XTTS-v2 Egyptian Arabic (Fine-tuned) es un ajuste fino del modelo de sintesis de voz Coqui XTTS-v2, adaptado especificamente al arabe egipcio (codigo de idioma `arz`, aunque la inferencia se invoca con `ar`). Lo desarrolla el usuario independiente abdullah-khaled y se publica en Hugging Face bajo la licencia Coqui Public Model License. Su proposito es mejorar la naturalidad y la pronunciacion del arabe egipcio frente al XTTS-v2 original, que fue entrenado con una cobertura limitada de dialectos arabes.

El modelo conserva la arquitectura completa de XTTS-v2: un sistema TTS autorregresivo basado en un GPT que predice tokens acusticos y un decoder vocoder para generar la onda de audio a 24 kHz. Al igual que el modelo base, admite condicionamiento por audio de referencia (voice cloning zero-shot), de modo que puede imitar el timbre de un hablante a partir de un clip limpio de entre 6 y 30 segundos.

Es relevante ahora porque el arabe egipcio es uno de los dialectos arabes con mayor volumen de contenido hablado y, sin embargo, esta mal cubierto por los TTS multilingues genericos. Este checkpoint ofrece una alternativa abierta y reproducible para investigacion en sintesis dialectal. No obstante, el autor lo marca explicitamente como experimental y restringido a uso de investigacion, sin evaluacion de robustez ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XTTS-v2 (GPT autorregresivo de tokens acusticos + decoder/vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (soporta division automatica de texto largo con `enable_text_splitting`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (arabe), arz (arabe egipcio); inferencia con codigo `ar` |
| Licencia | Coqui Public Model License (coqui-public-model-license) |
| Formato de pesos | `model.pth` (PyTorch), `config.json`, `vocab.json` |
| Frecuencia de salida | 24.000 Hz |
| Frecuencia del dataset de entrenamiento | 22.050 Hz mono |
| Framework | Coqui TTS (`XttsConfig` / `Xtts`), libreria `coqui` |
| Modelo base | coqui/XTTS-v2 |
| Tamano del repositorio | 1,7 GB |
| Condicionamiento por voz | si (audio de referencia de 6 a 30 s) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de XTTS-v2: un transformer autorregresivo tipo GPT que genera tokens discretos de audio condicionados por el texto tokenizado y por latentes de condicionamiento extraidos de un audio de referencia (`gpt_cond_latent` y `speaker_embedding`). Esos tokens se decodifican posteriormente a una forma de onda de 24 kHz. El ajuste fino se realizo sobre el checkpoint preentrenado de XTTS-v2 sin cambios estructurales, por lo que el pipeline de inferencia es identico al del modelo base.

El entrenamiento se llevo a cabo sobre el dataset `abdullah-khaled/xtts-egyptian-dataset-v2`, un corpus de un unico hablante en arabe egipcio con clips a nivel de frase de hasta 12 segundos, muestreados a 22.050 Hz en mono. Un detalle relevante para evaluar la calidad: las transcripciones fueron generadas por un LLM y no estan verificadas completamente por humanos, lo que puede introducir errores de alineacion texto-audio. La model card no documenta hiperparametros, numero de epocas, GPU utilizada ni numero de tokens de entrenamiento; esos campos quedan pendientes en la propia ficha del autor.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe egipcio a partir de texto escrito.
- Clonacion de voz zero-shot mediante audio de referencia limpio de 6 a 30 segundos.
- Condicionamiento de hablante: reproduce el timbre del clip de referencia sin reentrenamiento.
- Division automatica de texto largo (`enable_text_splitting`) para entradas de varias frases.
- Control de expresividad y estabilidad mediante parametros de decodificacion (`temperature`, `repetition_penalty`, `top_k`, `length_penalty`).
- Soporte multilingue heredado del XTTS-v2 base, aunque el ajuste fino esta orientado a arabe egipcio.
- Ejecucion en CPU y GPU (la inferencia en CPU es lenta segun la propia model card).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de sintesis de voz.

## Casos de uso

- Investigacion en sintesis de dialectos arabes: permite estudiar como se comporta un TTS multilingue tras un ajuste fino con un corpus de un solo hablante en arabe egipcio, comparando prosodia y pronunciacion frente al XTTS-v2 original.
- Generacion de audiolibros o narraciones en arabe egipcio para prototipos: con `enable_text_splitting` activado se pueden procesar parrafos largos y concatenar los fragmentos generados.
- Doblaje experimental de contenido educativo: se toma un clip del narrador como referencia y se sintetizan las locuciones nuevas manteniendo el timbre, util en demos academicas.
- Accesibilidad para hablantes de arabe egipcio: conversion de texto a voz en prototipos de lectores de pantalla o asistentes de lectura, siempre en entorno de investigacion y no en produccion.
- Creacion de datasets sinteticos de voz para experimentos de ASR: generar audio etiquetado en arabe egipcio para aumentar corpus de entrenamiento en estudios de reconocimiento de habla.
- Pruebas de voice cloning y evaluacion de similitud de hablante: usar el condicionamiento por referencia para medir la fidelidad del timbre con metricas como MOS o similitud de embeddings.
- Demos y benchmarking de TTS dialectal: comparar la calidad percibida de este checkpoint frente al XTTS-v2 base en un conjunto de frases egipcias estandarizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, similitud de hablante) ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 1,7 GB, por lo que los pesos en precision original ocupan del orden de esa cifra y la VRAM adicional depende del runtime de Coqui TTS y del tamano del lote.
- GPU recomendadas: no especificadas por el autor; cualquier GPU CUDA compatible con PyTorch y Coqui TTS deberia poder ejecutar el modelo.
- GPU de consumo: no hay confirmacion oficial, pero el tamano del checkpoint (1,7 GB) sugiere que puede caber en GPUs de consumo con suficiente VRAM; no verificado.
- Despliegue: Coqui TTS (`coqui-tts`, fork mantenido) con `XttsConfig` y `Xtts`; tambien es compatible con el paquete `TTS` original, aunque puede requerir versiones antiguas de dependencias. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; la model card solo advierte de que la inferencia en CPU es lenta y recomienda usar CUDA cuando este disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| XTTS-v2 Egyptian Arabic (este modelo) | no disponible | texto + referencia de 6-30 s | ar, arz | Coqui Public Model License | experimental, solo investigacion |
| coqui/XTTS-v2 (base) | no disponible | texto + referencia de audio | multilingue (incluye ar) | Coqui Public Model License | publico, uso general |
| Otros TTS arabes open source | no disponible | no disponible | ar | variable | no disponible |

No se dispone de datos cuantitativos de rendimiento para establecer una comparacion numerica con alternativas. La diferencia principal frente al XTTS-v2 base es el ajuste fino al dialecto egipcio y la restriccion explicita a uso de investigacion.

## Limitaciones y advertencias

- Uso restringido: el autor prohibe explicitamente el despliegue en produccion y el uso comercial, incluidos productos de pago, APIs y contenido monetizado.
- Checkpoint experimental: no ha sido evaluado en robustez, seguridad ni fiabilidad; los errores o el mal uso pueden causar dano.
- Transcripciones generadas por LLM y no verificadas por humanos: pueden degradar la alineacion texto-audio y la precision de la pronunciacion.
- Entrenado con un unico hablante: la diversidad de timbres y estilos prosodicos es limitada; la clonacion depende fuertemente de la calidad del audio de referencia.
- XTTS no tiene un codigo de idioma dedicado para egipcio; se usa `ar`, lo que puede mezclar rasgos del arabe estandar.
- Riesgo de alucinacion acustica: repeticiones, silabas alargadas o artefactos, mitigables parcialmente con `repetition_penalty` alto y `temperature` baja.
- Riesgo de uso indebido de clonacion de voz: la model card restringe la clonacion de personas sin consentimiento; conviene aplicar controles eticos y legales.
- Sin datos publicados de hiperparametros de entrenamiento, epocas ni hardware, lo que dificulta la reproducibilidad.
- Solo 62 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah-khaled/xtts-egyptian-arabic-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/abdullah-khaled/xtts-egyptian-dataset-v2
- Modelo base: https://huggingface.co/coqui/XTTS-v2
- Licencia Coqui Public Model License: https://coqui.ai/cpml
