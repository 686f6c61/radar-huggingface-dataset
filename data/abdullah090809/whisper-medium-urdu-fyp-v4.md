# abdullah090809/whisper-medium-urdu-fyp-v4

## Resumen

whisper-medium-urdu-fyp-v4 es un ajuste fino del modelo openai/whisper-medium (arquitectura transformer encoder-decoder de tipo Whisper, 763,8 millones de parametros) especializado en transcripcion automatica de voz en urdu (`language=ur`, `task=transcribe`, escritura nativa urdu). Lo desarrolla el usuario abdullah090809 como proyecto de fin de carrera (FYP) y se publica bajo licencia Apache-2.0, heredada del modelo base.

El modelo resuelve el problema de la baja cobertura del urdu en los sistemas ASR genericos: parte de Whisper medium, que ya soporta urdu de forma limitada, y lo reajusta con una mezcla de corpus publicos (Common Voice 19, FLEURS, UrduSpeech, IndicVoices, Kathbath y Humairawan/UrduSpeech) priorizando el dominio pakistani. La relevancia actual radica en que ofrece una alternativa abierta y ligera (3,1 GB de repo) para transcripcion en urdu, un idioma con recursos ASR escasos en comparacion con el ingles o el castellano.

La version publicada corresponde al checkpoint seleccionado de la etapa de pulido "V4_medium_s2_polish", elegido por WER normalizado macro sobre conjuntos de validacion (los conjuntos de test no se usaron ni para entrenamiento ni para seleccion). El modelo es de diciembre de 2026 y acumula 12 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (Whisper); clips > 30,0 s excluidos en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Urdu (`ur`) como idioma objetivo; el modelo base soporta multilingue, pero el ajuste se orienta a urdu |
| Licencia | Apache-2.0 (sujeta ademas a las licencias de los datasets de entrenamiento) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de openai/whisper-medium, un transformer encoder-decoder con atencion estandar (no lineal) y entrada de audio a 16 kHz mono. El entrenamiento se realizo en dos etapas encadenadas (V3c_main → V4_medium_s2_polish); la version publicada es el mejor checkpoint individual de la etapa 2 segun validacion: 1000 pasos con LR de 1,0e-6 en el decoder y 4,0e-7 en el encoder (multiplicador 0,4), warm-up de 100 pasos, scheduler coseno, AdamW, precision bf16, batch efectivo de 32 (16 por dispositivo × acumulacion 2) y semilla 42.

La mezcla de datos de la etapa 2 combina siete fuentes con pesos explicitos: Common Voice (28 %, 8,1 h), Common Voice dev (14 %, 4,19 h), FLEURS (10 %, 6,97 h), UrduSpeech (18 %, 23,87 h), IndicVoices (14 %, 154,5 h), Kathbath (8 %, 37,48 h) y Humairawan (8 %, 44,16 h). Se aplicaron filtros de calidad: limites de velocidad de habla por fuente, filtro de acuerdo con modelo (descarte de clips con CER > 0,5 frente a la transcripcion del modelo filtro), guardas de fuga por hash de audio y transcripcion, y separacion de hablantes completos en la validacion de Common Voice (1503 clips de 24 hablantes para validacion; 3372 clips de 48 hablantes anadidos a entrenamiento). Como regularizacion y aumento se usaron SpecAugment (mask_time_prob=0,06, mask_time_length=10), perturbacion de velocidad (0,9 y 1,1), reverberacion sintetica, babble y ruido blanco. En decodificacion se emplea greedy con `no_repeat_ngram_size=6`, limite de tokens segun duracion y una limpieza que recorta frases repetidas cuatro o mas veces a dos copias; sin esta guarda el modelo anterior (v3b) entraba en bucle en aproximadamente el 0,5 % de los clips de validacion.

## Capacidades

- Transcripcion de voz a texto en urdu con escritura nativa y etiquetas de tarea (`language=ur`, `task=transcribe`).
- Reconocimiento de habla sobre audio de 16 kHz mono, con clips de hasta 30 s por segmento.
- Manejo de habla de dominio pakistani y de varios registros (lectura, conversacional) gracias a la mezcla de corpus.
- Robustez parcial ante ruido y variaciones de velocidad por el aumento aplicado en entrenamiento (sin ablacion publicada de cada componente).
- No se documenta soporte de traduccion de voz, diarizacion de hablantes, marcas de tiempo a nivel de palabra ni tool calling.
- Capacidad multilingue limitada al modelo base; el ajuste esta orientado exclusivamente a urdu.

## Casos de uso

- Transcripcion de reuniones y entrevistas en urdu: el modelo convierte grabaciones de hasta 30 s por segmento en texto con puntuacion unificada, adecuado para actas y resumenes posteriores en entornos pakistanies.
- Subtitulado de contenido audiovisual en urdu: integrado en un pipeline que segmenta el audio y aplica el modelo por fragmentos, permite generar subtitulos para videos educativos o divulgativos.
- Atencion al cliente en urdu: transcripcion de llamadas grabadas para analisis de calidad y busqueda de texto completo, aprovechando el sesgo hacia el dominio pakistani del ajuste.
- Archivado y busqueda de material oral: conversion de colecciones de audio en urdu (entrevistas, poesia, conferencias) a texto indexable para bibliotecas digitales.
- Investigacion linguistica y sociolinguistica: generacion de transcripciones para analisis de vocabulario, velocidad de habla y variacion dialectal, con la cautela de que las transcripciones de UrduSpeech son generadas por maquina.
- Prototipado de asistentes de voz en urdu: el tamano contenido (763,8 M de parametros, repo de 3,1 GB) permite desplegarlo en una sola GPU para demos y pruebas de concepto.
- Evaluacion comparativa de ASR en urdu: sirve como linea base abierta para comparar con Whisper large-v3 o modelos comerciales en tareas de transcripcion en urdu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la seleccion se hizo por WER normalizado macro sobre validacion y que los numeros de validacion de la version anterior (v3b, 29-36 % WER) no son comparables con los de v3c por un cambio en el filtrado de la validacion, pero no incluye cifras concretas del checkpoint publicado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,5-2 GB de pesos mas overhead de activaciones y decodificacion; con cuantizacion INT8 se reduciria aproximadamente a la mitad, aunque no se documentan pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; A100, H100, L40S o RTX 4090 para lotes grandes y alto throughput.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores; tambien en GPUs de 8 GB con margen.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM no aplica de forma nativa a Whisper, faster-whisper y whisper.cpp/ggml para CPU o GPU de gama baja (requiere conversion a GGUF, no publicada), y servidores tipo TGI con soporte ASR segun version.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-urdu-fyp-v4 | 763,8 M | 30 s por segmento | Urdu (objetivo) | Apache-2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por segmento | Multilingue (99 idiomas) | Apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | 1550 M | 30 s por segmento | Multilingue (99 idiomas) | Apache-2.0 | Hugging Face |
| Modelos ASR comerciales (p. ej. Google, Azure) | no disponible | no disponible | Multilingue | Propietaria | API |

Frente a whisper-medium, este ajuste sacrifica cobertura multilingue a cambio de especializacion en urdu, con un sesgo explicito hacia el dominio pakistani. Frente a whisper-large-v3, ofrece menor coste computacional (aproximadamente la mitad de parametros) pero sin datos publicados que permitan afirmar superioridad en urdu. La comparacion cuantitativa con alternativas comerciales no esta disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion y bucles de repeticion: la model card documenta que sin la guarda de decodificacion (recorte de frases repetidas) el modelo anterior entraba en bucle en aproximadamente el 0,5 % de los clips de validacion; se recomienda mantener esa guarda y no usar beam search sin ella.
- Sesgo de dominio: el ajuste prioriza el urdu pakistani (70 % del objetivo frente a 30 % de replay indio limpio), por lo que el rendimiento en variedades indias o dialectos no representados puede degradarse.
- Calidad de etiquetas: parte de las transcripciones de UrduSpeech son generadas por maquina (Gemini 2.5 Pro) y no estan verificadas por humanos, lo que puede introducir errores sistematicos.
- Restricciones de licencia: aunque los pesos son Apache-2.0, el uso y redistribucion quedan sujetos a las licencias de los datasets (CC0-1.0, CC-BY-4.0) y a los terminos de los repositorios con acceso condicionado (IndicVoices, Kathbath, Humairawan), que exigen atribucion a AI4Bharat y aceptacion de terminos.
- Limitacion de contexto: clips superiores a 30 s se excluyeron del entrenamiento, por lo que audios largos requieren segmentacion externa y pueden sufrir perdida de contexto entre segmentos.
- Validacion no comparable: los numeros de WER de versiones anteriores no son comparables con los de v3c por cambios en el filtrado de validacion; no hay cifras publicadas del checkpoint final.
- Adopcion muy baja: 12 descargas y 0 likes, sin evaluacion independiente conocida; conviene validar el modelo en el dominio concreto antes de usarlo en produccion.
- Sin ablacion de componentes de aumento: no se puede atribuir la mejora a cada tecnica (velocidad, reverberacion, babble, ruido) de forma aislada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah090809/whisper-medium-urdu-fyp-v4
- Modelo base: https://huggingface.co/openai/whisper-medium
- Common Voice 19: https://huggingface.co/datasets/fsicoli/common_voice_19_0
- FLEURS: https://huggingface.co/datasets/google/fleurs
- UrduSpeech: https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Humairawan/UrduSpeech: https://huggingface.co/datasets/humairawan/UrduSpeech
- Paper de Whisper: https://arxiv.org/abs/2212.04356
