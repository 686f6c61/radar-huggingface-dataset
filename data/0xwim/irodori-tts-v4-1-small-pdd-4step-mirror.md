# 0xwim/Irodori-TTS-v4.1-Small-PDD-4step-mirror

## Resumen

Irodori-TTS-v4.1-Small-PDD-4step-mirror es un espejo publicado por el usuario 0xwim del modelo dena-ai/Irodori-TTS-v4.1-Small-PDD-4step, una version destilada del sistema de sintesis de voz Irodori-TTS v4.1 Small de Aratako. El modelo genera audio de voz en japones a partir de texto, audio de referencia y, opcionalmente, descripciones (captions), y su rasgo diferencial es que produce la locucion en solo 4 pasos de muestreo frente a los 40 pasos del modelo original, gracias a la destilacion con Parallel Decoding Distillation (PDD).

El problema que resuelve es el coste computacional de los modelos de TTS basados en difusion y flow matching: reducir el numero de evaluaciones de la red de 40 a 4 (una reduccion de un orden de magnitud) mantiene la calidad de audio y, segun las mediciones del autor, incluso mejora la precision de lectura de kanjis japoneses. Esto lo hace adecuado para escenarios de baja latencia, como agentes conversacionales en tiempo real o generacion por lotes a gran escala.

El modelo tiene 766.175.361 parametros, un repositorio de 3,1 GB, licencia MIT y soporte exclusivo para japones. Solo se ha destilado el DiT (el backbone de difusion); los codificadores, el predictor de duracion y el codec se mantienen identicos al modelo base, por lo que acepta exactamente las mismas entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con flow matching, destilado con Parallel Decoding Distillation (PDD); codificadores, predictor de duracion y codec sin cambios respecto al modelo base |
| Parametros totales | 766.175.361 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el codigo de ejemplo carga en el dtype del modelo) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pasos de muestreo | 4 (frente a 40 del modelo original) |
| Entradas | texto, audio de referencia y captions |
| Repositorio | 3,1 GB |
| Modelo base | Aratako/Irodori-TTS-v4.1-Small |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Irodori-TTS: un DiT de flow matching que predice el campo de velocidad en el espacio latente de un codec de audio, condicionado por el texto, un audio de referencia (para clonar la voz) y captions opcionales. La innovacion de esta version es la destilacion con PDD (Parallel Decoding Distillation, arXiv:2607.26004), que entrena una capa de salida con una cabeza de velocidad por paso de muestreo: la capa `out_proj` se sustituye por una lineal de `in_features` a `STEPS * out_features`. El muestreo emplea una rejilla temporal coseno de 129 puntos (de ruido t=1 a dato t=0) submuestreada a 4 pasos, y el guidance queda destilado en los pesos, de modo que cada paso es una unica pasada forward condicional.

Solo se destilo el DiT; los codificadores, el predictor de duracion y el codec son los del modelo original, por lo que las opciones de muestreo del modelo base (numero de pasos, escalas de guidance) se ignoran. El autor publica tambien una variante de 2 pasos (dena-ai/Irodori-TTS-v4.1-Small-PDD-2step). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset de destilacion.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a partir de texto.
- Clonacion de voz mediante audio de referencia: el modelo condiciona la locucion en la voz del hablante de referencia.
- Condicionamiento por captions: permite controlar atributos de la locucion mediante descripciones textuales.
- Generacion en 4 pasos de muestreo, con guidance destilado en los pesos (una sola pasada forward condicional por paso).
- Cache KV de contexto (`build_context_kv_cache`) para reutilizar las condiciones entre pasos.
- Lectura de kanjis japoneses con una tasa de error de caracteres (CER) de 1,10 % en el benchmark de lectura de kanji Joyo, inferior a la del modelo original (1,21 %).
- No se documenta soporte de tool calling, agentes, vision, audio de entrada distinto de la referencia ni modo de razonamiento.

## Casos de uso

- Agentes conversacionales en tiempo real: con solo 4 pasos de muestreo y guidance destilado, el coste por turno de voz baja aproximadamente un orden de magnitud frente a los 40 pasos del original, lo que facilita respuestas habladas de baja latencia en bucle cerrado.
- Clonacion de voz para asistentes personalizados: el modelo acepta audio de referencia y reproduce el timbre del hablante (similitud de hablante de 0,646 medida con embeddings ECAPA), adecuado para voces de marca o avatares.
- Lectura de textos japoneses con kanjis complejos: el CER de 1,10 % en el Joyo Kanji Yomi Benchmark lo hace apto para narracion de contenidos con terminologia kanji densa (noticias, documentacion, libros).
- Generacion por lotes de audiolibros y podcasts: al requerir 4 evaluaciones de red por clip, el throughput por GPU aumenta de forma proporcional, reduciendo el coste de sintetizar grandes volumenes de texto.
- Control de estilo mediante captions: en doblaje o publicidad, las captions permiten ajustar atributos de la locucion sin reentrenar ni disponer de multiples referencias.
- Integracion en pipelines de accesibilidad: conversion de articulos o documentacion a voz en japones para lectores de pantalla o sistemas de lectura automatica, con la licencia MIT facilitando el despliegue comercial.
- Evaluacion comparativa de tecnicas de destilacion: el modelo sirve como referencia reproducible para comparar PDD frente a MeanFlow o al modelo no destilado en las mismas condiciones de benchmark.

## Benchmarks y rendimiento

Evaluacion sobre las 13.536 frases del Joyo Kanji Yomi Benchmark: Parakeet Edition, 5 lecturas por frase con audio de referencia. CER en porcentaje (menor es mejor); el resto de metricas, mayor es mejor.

| Modelo | Pasos | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS |
|---|---|---|---|---|---|---|
| Original (Aratako/Irodori-TTS-v4.1-Small) | 40 | 1,21 | 6,30 | 0,654 | 3,598 | 3,248 |
| MeanFlow (Aratako/Irodori-TTS-v4.1-Small-MF) | 4 | 1,43 | 7,04 | 0,650 | 3,480 | 3,233 |
| PDD 4-step (este modelo) | 4 | 1,10 | 5,94 | 0,646 | 3,565 | 3,245 |
| PDD 2-step (dena-ai/Irodori-TTS-v4.1-Small-PDD-2step) | 2 | 1,16 | 6,14 | 0,644 | 3,454 | 3,236 |

Metodologia: CER de las lecturas transcritas con sbintuitions/kana-whisper (sobre la frase completa y sobre el kanji objetivo); similitud de hablante como similitud coseno de embeddings ECAPA entre cada clip y las grabaciones del hablante de referencia; UTMOS y DNSMOS como predicciones automaticas de calidad (UTMOS22 strong y DNSMOS P.835 OVRL). El modelo de 4 pasos comete menos errores de lectura que el original a costa de una similitud de hablante y un UTMOS ligeramente inferiores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 766 millones de parametros, los pesos en bf16/fp16 ocupan aproximadamente 1,5 GB, a los que hay que sumar el codec, los codificadores y las activaciones del DiT.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es compatible con GPU de consumo de gama alta (por ejemplo, RTX 4090) y con GPU de datacenter (A100, H100) para servir en paralelo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM libre, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: el autor proporciona codigo de inferencia para el runtime de Irodori-TTS (paquete `irodori-tts` instalado desde el repositorio GitHub de Aratako en el commit 89f9d8fbd4d51ea019867ee1197725ede1df13c5), con sustitucion de `TextToLatentRFDiT` por una clase `PDDModel` y un muestreador `sample_pdd`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a este TTS).
- Latencia y throughput: no disponibles en cifras; la reduccion de 40 a 4 pasos implica aproximadamente 10 veces menos evaluaciones de red por clip.
- Nota de instalacion: el runtime probado fija `sentencepiece<0.2`, sin wheel para Python 3.12 o superior; el autor recomienda instalar con `uv` y sobrescribir el pin a `sentencepiece>=0.2`.

## Comparativa con modelos similares

| Modelo | Pasos | Parametros | Sentence CER | Target CER | Speaker similarity | UTMOS | DNSMOS | Licencia |
|---|---|---|---|---|---|---|---|---|
| Irodori-TTS-v4.1-Small (original) | 40 | no disponible | 1,21 | 6,30 | 0,654 | 3,598 | 3,248 | no disponible |
| Irodori-TTS-v4.1-Small-MF (MeanFlow) | 4 | no disponible | 1,43 | 7,04 | 0,650 | 3,480 | 3,233 | no disponible |
| PDD 4-step (este modelo) | 4 | 766.175.361 | 1,10 | 5,94 | 0,646 | 3,565 | 3,245 | MIT |
| PDD 2-step | 2 | no disponible | 1,16 | 6,14 | 0,644 | 3,454 | 3,236 | no disponible |

Frente a MeanFlow, ambos con 4 pasos, PDD obtiene mejor CER (1,10 frente a 1,43) y mejor UTMOS (3,565 frente a 3,480), con similitud de hablante muy similar. Frente al original de 40 pasos, gana en precision de lectura y pierde marginalmente en similitud de hablante y UTMOS. La variante de 2 pasos reduce aun mas el coste pero baja en UTMOS.

## Limitaciones y advertencias

- Solo soporta japones; no hay datos de rendimiento en otros idiomas.
- La destilacion reduce ligeramente la similitud de hablante (0,646 frente a 0,654) y el UTMOS (3,565 frente a 3,598) respecto al modelo original.
- Las opciones de muestreo del modelo base (numero de pasos, escalas de guidance) se ignoran; el guidance esta destilado en los pesos.
- El runtime upstream no soporta la capa de salida con una cabeza por paso ni el muestreador PDD; es obligatorio sustituirlos antes de cargar el modelo, lo que anade fragilidad a la integracion.
- El pin `sentencepiece<0.2` del runtime probado no tiene wheel para Python 3.12 o superior; requiere instalar con `uv` y sobrescribir el pin.
- El modelo es un espejo de terceros (0xwim) del publicado por dena-ai; sin descargas ni likes en el momento de la consulta, conviene verificar la integridad frente al repositorio original.
- Riesgo de alucinacion o errores de lectura: aunque el CER es bajo (1,10 % en frases del benchmark), existe una tasa residual de errores de lectura de kanjis (Target CER de 5,94 %).
- No se han documentado sesgos especificos ni restricciones adicionales de uso comercial; la licencia MIT permite uso comercial, pero el autor no detalla condiciones sobre el audio de referencia usado para clonacion de voz, ambito con implicaciones legales y eticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xwim/Irodori-TTS-v4.1-Small-PDD-4step-mirror
- Modelo original: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-4step
- README en japones: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-4step/blob/main/README_JA.md
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Variante MeanFlow: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Variante PDD 2-step: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-2step
- Paper de Parallel Decoding Distillation: https://arxiv.org/abs/2607.26004
- Repositorio de runtime Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Benchmark Joyo Kanji Yomi: https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
- Transcripcion kana-whisper: https://huggingface.co/sbintuitions/kana-whisper
- Embeddings ECAPA: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- SpeechMOS (UTMOS22 strong): https://github.com/tarepan/SpeechMOS
