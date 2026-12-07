# ksiminyu/whisper-large-v3-finetuned-voxlingua-sw

## Resumen

Whisper large-v3 finetuned voxlingua sw es un modelo de reconocimiento automatico del habla (ASR) especializado en kiswahili (`sw`), obtenido mediante ajuste fino de `openai/whisper-large-v3` sobre el subconjunto suajili del dataset VoxLingua-107 (variante DVoice). Lo desarrolla el usuario ksiminyu y se publica bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales. El modelo resuelve el problema de la transcripcion de audio en suajili, un idioma con cobertura limitada en los sistemas ASR generalistas.

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder de tipo seq2seq con 1.543.490.560 parametros totales, entrenado originalmente por OpenAI sobre 680.000 horas de audio supervisado y con una ventana de contexto de audio de 30 segundos. El ajuste fino parte de esos pesos y adapta el modelo al dominio acustico y lexico del suajili.

Es relevante ahora porque demuestra que un ajuste fino ligero (1.500 pasos sobre apenas 10,59 horas de entrenamiento) sobre un modelo base grande puede alcanzar un WER de 0,0227 en el split de test, un resultado muy bajo para un idioma de bajos recursos. La contrapartida es que el conjunto de evaluacion procede del mismo corpus de YouTube, por lo que el rendimiento en audio telefonico o de campo puede degradarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (heredado de Whisper large-v3) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | suajili (`sw`) como idioma objetivo del ajuste fino |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Modelo base | openai/whisper-large-v3 |
| Dataset de entrenamiento | kazeric/DVoice-VoxLingua107 (subconjunto suajili) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura completa de Whisper large-v3: un encoder que procesa espectrogramas log-Mel de 80 canales y un decoder autorregresivo que genera tokens de texto, con atencion multi-cabeza estandar y normalizacion pre-LN. No se introducen modificaciones estructurales; el ajuste fino actualiza todos los pesos del modelo base.

El entrenamiento se realizo sobre el subconjunto suajili de VoxLingua-107 (DVoice), compuesto por segmentos de audio extraidos de videos de YouTube localizados con busquedas derivadas de Wikipedia en kiswahili. Los splits son: 10,59 horas de entrenamiento, 3,51 horas de desarrollo y 3,48 horas de test, con una duracion media de clip de aproximadamente 9,3 segundos. Los hiperparametros se seleccionaron mediante busqueda en rejilla con Optuna (`GridSampler`, 1.000 pasos por trial) sobre tasa de aprendizaje, weight decay, scheduler y variante de Whisper. La mejor configuracion se entreno con tasa de aprendizaje 5e-05, weight decay 0,01, scheduler lineal, batch de 32 por dispositivo, precision bf16 y AdamW (β1=0,9, β2=0,99, ε=1e-08), con early stopping (paciencia 5) sobre `eval_wer`. El entrenamiento se detuvo a los 1.500 pasos de un maximo de 10.000. El hardware utilizado fue una unica NVIDIA B300 SXM6 AC de 135 GB.

## Capacidades

- Transcripcion de voz a texto en suajili (`sw`) para audio de hasta 30 segundos por ventana, con manejo de audio mas largo mediante segmentacion.
- Reconocimiento de habla continua con puntuacion y mayusculas inferidas por el decoder.
- Capacidad multilingue residual del modelo base: al derivar de Whisper large-v3, conserva parte del conocimiento de otros idiomas, aunque el ajuste fino esta orientado a suajili.
- No soporta tool calling ni function calling: es un modelo puramente ASR, sin interfaz de instrucciones.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No tiene capacidades de vision, audio generativo ni sintesis de voz; solo transcribe audio de entrada.
- Compatible con el pipeline `automatic-speech-recognition` de Transformers y con el ecosistema de Whisper (faster-whisper, whisper.cpp mediante conversion).

## Casos de uso

- Transcripcion de reuniones y entrevistas en suajili: el modelo convierte grabaciones de hasta 30 segundos por fragmento en texto, adecuado para actas y notas en entornos corporativos de Africa Oriental.
- Subtitulado automatico de contenido audiovisual: se puede integrar en pipelines que segmentan video y generan subtitulos SRT en kiswahili, aprovechando la licencia MIT para uso comercial.
- Atencion al cliente por voz en suajili: transcripcion de llamadas grabadas para analisis de calidad y mineria de conversaciones, con la advertencia de que el audio telefonico puede degradar el WER.
- Investigacion linguistica y corpus: generacion de transcripciones para construir corpus de suajili hablado, dado el bajo WER reportado en el dominio de YouTube.
- Accesibilidad: conversion de contenido hablado en suajili a texto para personas con discapacidad auditiva.
- Archivado y busqueda de material audiovisual: indexacion de archivos de audio en suajili para busqueda por texto, desplegando el modelo en lote sobre colecciones de medios.
- Prototipado rapido de asistentes de voz: al ser un modelo de 1,5 mil millones de parametros con pesos en safetensors, se puede servir con vLLM o TGI y conectar a un LLM posterior para tareas de comprension.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER (test) | 0,0227 |
| CER (test) | 0,009 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Los valores anteriores corresponden al split de test del subconjunto suajili de VoxLingua-107 y no deben extrapolarse a otros dominios acusticos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas activaciones y cache; en la practica se recomienda al menos 6-8 GB.
- En cuantizacion a 8 bits: alrededor de 1,5-2 GB de pesos; en 4 bits, en torno a 0,8-1 GB.
- GPU recomendadas: NVIDIA A100, H100 o B300 para throughput alto en lote; RTX 4090, RTX 3090 y RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: Transformers con pipeline `automatic-speech-recognition`, faster-whisper (requiere conversion), whisper.cpp (requiere conversion a GGML), TGI y vLLM con soporte de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ksiminyu/whisper-large-v3-finetuned-voxlingua-sw | 1.543.490.560 | 30 s por ventana | suajili (objetivo) | MIT | Hugging Face, 52 descargas |
| openai/whisper-large-v3 | 1.543.490.560 | 30 s por ventana | multilingue (99 idiomas) | MIT | Hugging Face, ampliamente usado |
| openai/whisper-large-v3-turbo | no disponible en la informacion | 30 s por ventana | multilingue | MIT | Hugging Face |

La comparativa directa con otros ajustes finos de suajili no esta disponible en la informacion proporcionada. Frente a Whisper large-v3 sin ajustar, este modelo deberia mejorar el WER en suajili a costa de perder parte de la cobertura multilingue original; frente a whisper-large-v3-turbo, el modelo aqui descrito es mas pesado pero potencialmente mas preciso en el dominio especifico.

## Limitaciones y advertencias

- El conjunto de entrenamiento y evaluacion procede de YouTube; el rendimiento en audio telefonico, grabaciones de campo ruidosas o microfonos de baja calidad puede ser notablemente peor que el WER reportado.
- El WER de 0,0227 se ha medido sobre el mismo corpus de origen, por lo que existe riesgo de sobreajuste al dominio y de que no se generalice a otros registros del suajili.
- El modelo solo se ha ajustado para suajili; aunque conserva capacidades multilingues residuales, no se han validado y pueden degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo seq2seq de ASR, puede generar texto plausible que no corresponde al audio, especialmente en silencios o ruido.
- Sesgos potenciales derivados de los videos de YouTube utilizados: posible sobrerrepresentacion de determinados acentos, generos y registros.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrece ninguna garantia sobre la precision en produccion.
- No se han publicado datos de cuantizacion ni de latencia, por lo que el despliegue en produccion requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksiminyu/whisper-large-v3-finetuned-voxlingua-sw
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset: https://huggingface.co/datasets/kazeric/DVoice-VoxLingua107
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
