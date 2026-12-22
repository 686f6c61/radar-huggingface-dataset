# Lynxplayer/whisper-tiny

## Resumen

Whisper-tiny es la variante más pequena de la familia Whisper, un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz desarrollado por OpenAI y publicado originalmente en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Esta ficha corresponde al repositorio Lynxplayer/whisper-tiny, una copia del checkpoint oficial openai/whisper-tiny con 37,76 millones de parametros de pesos en el Hub.

El modelo resuelve el problema de transcripcion de audio a texto y traduccion de voz a otro idioma sin necesidad de fine-tuning, gracias a un entrenamiento con 680.000 horas de datos etiquetados mediante supervision debil a gran escala. Es relevante porque, pese a su tamano reducido (39 M de parametros segun la model card), mantiene soporte multilingue en mas de 90 idiomas y puede ejecutarse en hardware muy modesto, incluso en CPU.

La arquitectura es un transformer encoder-decoder (sequence-to-sequence) que procesa espectrogramas log-Mel y genera tokens de texto condicionados por tokens de contexto como el idioma y la tarea. Su licencia Apache 2.0 y su baja huella de memoria lo convierten en una opcion practica para prototipado, transcripcion en dispositivos y pipelines de ASR a gran escala con restricciones de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 37.760.640 (pesos en el Hub); la model card indica 39 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de 30 segundos en Whisper) |
| Tipos de cuantizacion | no disponible (formato original en float32/float16; cuantizacion via herramientas externas) |
| Idiomas soportados | mas de 90 idiomas, incluyendo en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, TensorFlow, JAX, safetensors |

## Arquitectura y entrenamiento

Whisper es un transformer encoder-decoder entrenado sobre 680.000 horas de audio etiquetado mediante supervision debil a gran escala. El encoder procesa espectrogramas log-Mel del audio de entrada y el decoder genera la transcripcion o traduccion token a token. La tarea se controla mediante tokens de contexto al inicio de la decodificacion: token de inicio de transcripcion, token de idioma, token de tarea (transcribe o translate) y, opcionalmente, token de marcas de tiempo.

Los checkpoints de Whisper se distribuyen en cinco configuraciones (tiny, base, small, medium y large). La variante tiny, la mas pequena, esta disponible en version solo ingles y multilingue; esta ficha corresponde a la multilingue. El entrenamiento se realizo sin fine-tuning posterior, de modo que el modelo generaliza a dominios y datasets no vistos. No se dispone de informacion detallada sobre el dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en mas de 90 idiomas, prediciendo transcripciones en el mismo idioma del audio.
- Traduccion de voz a texto a otro idioma (speech translation) mediante el token de tarea correspondiente.
- Prediccion opcional de marcas de tiempo (timestamps) en la transcripcion.
- Funcionamiento sin fine-tuning en multiples dominios y datasets.
- Procesamiento de audio en ventanas de 30 segundos mediante el WhisperProcessor (preprocesado a espectrogramas log-Mel y postprocesado de tokens a texto).
- No dispone de tool calling, capacidades de agente, vision ni audio de salida.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio en texto en mas de 90 idiomas con una ventana de 30 segundos por segmento, lo que permite transcribir grabaciones largas dividiendolas en bloques y concatenando resultados.
- Subtitulado automatico de video: la prediccion de marcas de tiempo permite generar subtitulos sincronizados para contenido en multiples idiomas, incluido castellano.
- Traduccion de voz para atencion al cliente: mediante el token de tarea translate, se puede transcribir audio en un idioma y obtener texto en otro, util para centros de contacto multilingues.
- Prototipado rapido de aplicaciones de voz: su tamano reducido (37,76 M de parametros) permite ejecutar inferencia en CPU o GPUs de gama baja, adecuado para demos y pruebas de concepto.
- Transcripcion en dispositivos con recursos limitados: al caber en memoria muy reducida, es viable integrarlo en aplicaciones de escritorio o moviles con hardware modesto.
- Pipelines de analisis de audio a gran escala: por su bajo coste computacional, se puede desplegar en lotes para transcribir grandes volumenes de audio en servidores sin GPU dedicada.
- Accesibilidad: generacion de transcripciones para contenido audiovisual dirigido a personas con discapacidad auditiva, con soporte multilingue.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Idioma | Metrica | Valor |
|---|---|---|---|
| LibriSpeech (clean), test | en | Test WER | 7,54 |
| LibriSpeech (other), test | en | Test WER | 17,15 |
| Common Voice 11.0 (hi), test | hi | Test WER | 141 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision float32 (37,76 M de parametros); aproximadamente 0,3-0,5 GB en float16. El tamano del repo es de 0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GTX 1650 e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: Transformers (PyTorch, TensorFlow, JAX), vLLM no aplica (no es un LLM), llama.cpp no aplica, Ollama no aplica; se puede servir con frameworks de ASR como faster-whisper o Whisper de OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny (esta ficha) | 37,76 M | ventana de audio de 30 s | 7,54 | Apache 2.0 | Hugging Face |
| whisper-base | 74 M | ventana de audio de 30 s | no disponible | Apache 2.0 | Hugging Face |
| whisper-small | 244 M | ventana de audio de 30 s | no disponible | Apache 2.0 | Hugging Face |
| whisper-medium | 769 M | ventana de audio de 30 s | no disponible | Apache 2.0 | Hugging Face |

La model card de Whisper documenta los tamanos de la familia (tiny 39 M, base 74 M, small 244 M, medium 769 M, large 1550 M), pero no incluye los WER de las variantes superiores en la informacion disponible. whisper-tiny es la opcion mas ligera de la familia, con menor precision pero menor coste computacional.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de texto, puede producir transcripciones plausibles pero incorrectas, especialmente en audio con ruido o idiomas de bajos recursos.
- WER elevado en idiomas no ingleses: el resultado en Common Voice 11.0 para hindi es de 141, lo que indica un rendimiento muy limitado en algunos idiomas.
- Precision inferior a variantes mayores: al ser el modelo mas pequeno de la familia, su WER en LibriSpeech other (17,15) es notablemente peor que en clean (7,54).
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el entrenamiento con supervision debil puede introducir sesgos de dominio y de idioma.
- Limitaciones de contexto: la ventana de audio estandar de Whisper es de 30 segundos; audios mas largos requieren segmentacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Caveat de produccion: los resultados de benchmarks del model-index estan marcados como no verificados; conviene validar el rendimiento en el dominio concreto antes de desplegar.
- Repositorio de terceros: esta ficha corresponde a una copia subida por el usuario Lynxplayer (27 descargas, 0 likes), no al repositorio oficial de OpenAI; se recomienda usar openai/whisper-tiny para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Lynxplayer/whisper-tiny
- Repositorio oficial en Hugging Face: https://huggingface.co/openai/whisper-tiny
- Paper: https://arxiv.org/abs/2212.04356
- Codigo original: https://github.com/openai/whisper
- Documentacion de WhisperProcessor: https://huggingface.co/docs/transformers/model_doc/whisper#transformers.WhisperProcessor
- Ejemplos de audio de la model card: https://cdn-media.huggingface.co/speech_samples/sample1.flac y https://cdn-media.huggingface.co/speech_samples/sample2.flac
