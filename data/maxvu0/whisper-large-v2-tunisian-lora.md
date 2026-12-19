# maxvu0/whisper-large-v2-tunisian-lora

## Resumen

`whisper-large-v2-tunisian-lora` es un adaptador LoRA publicado por el usuario maxvu0 sobre el modelo base `openai/whisper-large-v2` de OpenAI, orientado al reconocimiento automático de voz (ASR) en arabe tunecino (`aeb`) y arabe estandar (`ar`), con enfasis en situaciones de alternancia de codigo (code-switching). El adaptador se ha entrenado sobre aproximadamente 94 horas de audio del dataset LinTO de arabe tunecino (`linagora/linto-dataset-audio-ar-tn`) y se distribuye como pesos PEFT en formato safetensors, con un tamano de repositorio de 0,2 GB.

El problema que aborda es la baja cobertura del arabe tunecino en los modelos Whisper originales: segun la propia model card, el WER del modelo base en el conjunto de test de LinTO es del 83,36 % (81,01 % normalizado), mientras que el adaptador lo reduce al 32,03 % (30,82 % normalizado). Es relevante para equipos que necesitan transcripcion de voz en dialectos magrebi y no quieren reentrenar el modelo completo, ya que el adaptador se puede fusionar con el modelo base y desplegar con el pipeline estandar de Transformers.

No se dispone de informacion sobre la arquitectura interna mas alla de que hereda la de Whisper Large v2 (encoder-decoder transformer para audio) y de que el adaptador LoRA se aplica sobre las proyecciones de atencion y las capas feed-forward.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large v2 (encoder-decoder transformer para ASR) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,2 GB; el modelo base no se especifica en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`) y arabe tunecino (`aeb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/whisper-large-v2`, un modelo encoder-decoder de tipo transformer disenado para ASR y traduccion de voz. El entrenamiento se realizo con LoRA de rango 32, alpha 64 y dropout 0,05, aplicado sobre las proyecciones `q/k/v/out_proj`, `fc1` y `fc2`. Se entrenaron 10 epocas con tasa de aprendizaje 3e-4 (lineal, 50 pasos de warmup), optimizador AdamW, tamano de batch 4 con acumulacion de gradiente de 2, precision fp16 y semilla 42.

Los datos de entrenamiento provienen de aproximadamente 94 horas de audio del dataset LinTO de arabe tunecino. La model card advierte que la distribucion de dominios del conjunto de entrenamiento es desigual, lo que puede afectar al rendimiento en dominios poco representados. No se menciona el uso de RLHF, DPO ni tecnicas adicionales de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico de voz en arabe tunecino y arabe estandar.
- Manejo de alternancia de codigo (code-switching) entre dialecto tunecino y arabe estandar, segun los tags de la ficha.
- Transcripcion de audio mediante el pipeline `automatic-speech-recognition` de Transformers.
- Integracion con el ecosistema PEFT: el adaptador se puede cargar sobre el modelo base y fusionar con `merge_and_unload()`.
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en Tunez: el adaptador permite convertir grabaciones de conversaciones en dialecto tunecino a texto con un WER normalizado del 30,82 %, util para analitica de calidad y cumplimiento.
- Subtitulado de contenido audiovisual en tunecino: se puede integrar el pipeline de ASR en una cadena de postproduccion para generar subtitulos en arabe a partir de videos o podcasts.
- Analisis de encuestas y entrevistas de campo: transcripcion de audio recogido en estudios sociologicos o de mercado donde los hablantes alternan entre arabe estandar y tunecino.
- Sistemas de voz a texto para aplicaciones moviles: el adaptador se fusiona con Whisper Large v2 y se despliega como servicio de transcripcion para usuarios tunecinos.
- Generacion de datos etiquetados para entrenamiento: transcripcion masiva de audio no etiquetado para construir corpus de texto en arabe tunecino.
- Accesibilidad para personas con discapacidad auditiva: conversion de discursos y reuniones en tunecino a texto en tiempo casi real, siempre que la infraestructura de GPU lo permita.
- Moderacion de contenido en plataformas de audio: deteccion de terminos o conversaciones relevantes a partir de transcripciones en dialecto tunecino.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | WER raw (%) | WER normalizado (%) |
|---|---|---|
| Whisper Large v2 (baseline) | 83,36 | 81,01 |
| whisper-large-v2-tunisian-lora | 32,03 | 30,82 |

Conjunto de evaluacion: `linagora/linto-dataset-audio-ar-tn`, split `test`. El WER normalizado elimina diacriticos y puntuacion. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base `openai/whisper-large-v2` completo (aproximadamente 1,55 mil millones de parametros).
- VRAM estimada para inferencia en fp16: en torno a 3-4 GB para el modelo base mas el adaptador fusionado, sin contar el overhead del pipeline.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4070, RTX 4090) puede ejecutar el modelo en fp16; para despliegues en produccion se recomiendan A100, H100 o L40S.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained` y `merge_and_unload()`), pipeline de `automatic-speech-recognition`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER LinTO test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v2-tunisian-lora | Adaptador LoRA sobre Whisper Large v2 | No disponible | 32,03 raw / 30,82 normalizado | Apache 2.0 | Hugging Face |
| openai/whisper-large-v2 (baseline) | ~1,55 mil millones | No disponible | 83,36 raw / 81,01 normalizado | MIT (modelo base) | Hugging Face |
| Otros adaptadores Whisper para dialectos arabes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que la distribucion de dominios del conjunto de entrenamiento es desigual, lo que puede degradar el rendimiento en dominios subrepresentados.
- El WER del 30,82 % normalizado sigue siendo alto para muchos casos de produccion; conviene validar en el dominio concreto antes de desplegar.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El adaptador esta especializado en arabe tunecino y arabe estandar; no se garantiza su rendimiento en otros dialectos arabes ni en otros idiomas.
- No se documentan sesgos especificos, pero al tratarse de un modelo entrenado con un corpus limitado (~94 horas) es probable que presente sesgos de dominio y de hablantes.
- Riesgo de alucinacion en transcripciones de audio con ruido, acentos no representados o segmentos musicales, comportamiento comun en modelos Whisper.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse tambien la licencia del modelo base (`openai/whisper-large-v2`, MIT) y las condiciones del dataset LinTO.
- El repositorio tiene muy pocas descargas (24) y ningun like, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/maxvu0/whisper-large-v2-tunisian-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Dataset: https://huggingface.co/datasets/linagora/linto-dataset-audio-ar-tn
- DOI: https://doi.org/10.57967/hf/12404
