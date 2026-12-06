# apabiekun/ohun-stt-v1

## Resumen

Ohùn v1 (ohun-stt-v1) es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el autor apabiekun dentro del proyecto Ohùn, orientado a dos lenguas nigerianas: yoruba (`yo`) y pidgin nigeriano (`pcm`). Se trata de un fine-tuning de `openai/whisper-small`, un transformer encoder-decoder de 241,7 millones de parametros, y resuelve el problema de la baja cobertura de estas lenguas en los sistemas ASR generalistas: Whisper en su version turbo obtiene un WER del 48,4 % en pidgin nigeriano, frente al 21,1 % de este modelo.

El modelo se publica como una version temprana del proyecto, con un reparto asimetrico de calidad: el pidgin nigeriano esta en un nivel utilizable en produccion (15,4 % de WER en el conjunto WaZoBiaSpeech depurado), mientras que el yoruba se presenta explicitamente como una preview (45,8 % de WER en FLEURS, 38,9 % sin tonos). El autor remite a Ohùn v2, basado en whisper-large-v3-turbo, para un rendimiento superior en yoruba.

La relevancia actual del modelo reside en su tamano contenido (241,7 M de parametros, 2,2 GB de repositorio), que permite inferencia en GPU de consumo, y en su licencia CC BY-SA 4.0, que autoriza uso comercial con atribucion y compartir-al-igual. Es un modelo de un solo proposito: transcripcion de audio, sin capacidades multimodales ni de generacion de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), fine-tuning de `openai/whisper-small` |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (limite nativo de Whisper; el pipeline trocea audios largos con `chunk_length_s=30`) |
| Tipos de cuantizacion | no disponible (el repositorio incluye pesos safetensors y ONNX; no se documentan variantes GGUF ni cuantizaciones INT8/INT4) |
| Idiomas soportados | yoruba (`yo`) y pidgin nigeriano (`pcm`); el pidgin se invoca con el token de ingles de Whisper (`language="en"`) |
| Licencia | CC BY-SA 4.0 (pesos); modelo base Whisper-small bajo Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `openai/whisper-small`, la variante de 241,7 M de parametros de la familia Whisper de OpenAI. Whisper emplea una arquitectura encoder-decoder con atencion estandar (no dispone de attention linear ni de decodificacion especulativa), procesa audio a 16 kHz mono y trabaja sobre ventanas de 30 segundos. El pipeline de Hugging Face se encarga del remuestreo y del troceado de audios mas largos.

El entrenamiento consistio en 4.000 pasos con lotes de 16 clips (mitad yoruba, mitad pidgin), tasa de aprendizaje 1e-5, ejecutado en dos GPU Kaggle T4 durante 5,7 horas. Los datos provienen de cuatro conjuntos: WaZoBiaSpeech (split de entrenamiento en pidgin), Nigerian Pidgin ASR 1.0 (split de entrenamiento), FLEURS `yo_ng` (solo clips con marcas de tono) y BibleTTS (split de entrenamiento en yoruba). El unico preprocesado aplicado fue la seleccion de clips y la normalizacion del texto a Unicode NFC, conservando marcas de tono y puntos suscritos del yoruba. Se excluyeron deliberadamente los clips de yoruba sin marcas de tono para evitar que el modelo aprendiera a omitirlos. No se documenta uso de RLHF ni DPO; es un fine-tuning supervisado clasico sobre datos etiquetados.

## Capacidades

- Transcripcion de voz a texto en yoruba y en pidgin nigeriano, con deteccion de idioma mediante el parametro `language` del pipeline.
- Procesamiento de audio de 16 kHz mono; el pipeline de transformers remuestrea automaticamente ficheros de otras frecuencias.
- Manejo de audios de duracion superior a 30 segundos mediante troceado (`chunk_length_s=30`), con la salvedad de que el scoring original cortaba clips largos y el autor corrigio los resultados el 2026-11-26.
- Preservacion parcial de marcas de tono y puntos suscritos en yoruba (aunque con errores frecuentes, segun el propio autor).
- Salida de texto en minusculas normalizado por Unicode NFC.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio de salida ni modo de razonamiento extendido. Es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de contenido audiovisual en pidgin nigeriano: el modelo puede procesar entrevistas, podcasts o videos de YouTube en pidgin con un WER del 21,1 % en el conjunto de test publico, suficiente para generar subtitulos que requieran una revision ligera posterior.
- Subtitulado automatico de reuniones y llamadas en pidgin: con 15,4 % de WER en el conjunto WaZoBiaSpeech depurado, es adecuado para generar actas o resumenes de conversaciones de negocio en Nigeria, siempre que el audio sea limpio (no se ha probado en llamadas telefonicas ruidosas).
- Investigacion linguistica sobre yoruba: pese a su caracter de preview, permite transcribir corpus de habla leida y comparar con MMS-1B o N-ATLaS, sirviendo como linea base reproducible en estudios de ASR de bajos recursos.
- Digitalizacion de archivos de audio en yoruba con habla leida: el modelo se entreno mayoritariamente con habla leida (BibleTTS, FLEURS), por lo que es mas fiable en locucion y lectura que en conversacion espontanea.
- Prototipado rapido en aplicaciones moviles o edge: con 241,7 M de parametros y pesos ONNX, puede desplegarse en entornos con recursos limitados para demos de transcripcion en pidgin.
- Evaluacion comparativa de modelos ASR para lenguas nigerianas: el modelo publica resultados en tres conjuntos de test con protocolo documentado (incluida la deduplicacion de WaZoBiaSpeech), lo que lo convierte en una referencia util para benchmarking.
- Generacion de datos etiquetados para entrenar modelos mayores: las transcripciones de pidgin de calidad aceptable pueden servir como pseudo-etiquetas para aumentar corpus antes de un fine-tuning de mayor escala.

## Benchmarks y rendimiento

Resultados de WER (menor es mejor) publicados por el autor. El WER de yoruba conserva marcas de tono y puntos suscritos; entre parentesis se indica el WER sin tonos cuando esta disponible.

| Conjunto de test | Ohùn v1 | Whisper-turbo | MMS-1B (Meta) | N-ATLaS Yoruba (NCAIR) |
|---|---|---|---|---|
| Pidgin, nigerian-pidgin-1.0 test (892 clips) | 21,1 % | 48,4 % | 47,3 % | no evaluado |
| Pidgin, WaZoBiaSpeech dev_test deduplicado (70 clips) | 15,4 % | no disponible (retirado hasta re-scoring) | 39,8 % | no evaluado |
| Yoruba, FLEURS yo_ng test (831 clips) | 45,8 % (38,9 % sin tonos) | 102,8 % | 45,4 % (33,5 %) | 58,4 % |

Notas del autor: MMS-1B tiene licencia solo para uso no comercial. El resultado de Whisper-turbo en WaZoBiaSpeech se retiro porque el scoring original truncaba clips a 30 segundos; el mismo problema afectaba a Ohùn v1 y, corregido, su puntuacion paso de 36,2 % a 15,4 %. Los resultados de FLEURS y nigerian-pidgin-1.0 variaron 0,1 puntos o menos. El conjunto WaZoBiaSpeech se deduplico porque el 81 % de las frases del shard 0 de dev_test tambien aparecen en el split de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los 241,7 M de parametros, mas overhead de activaciones y del pipeline de audio; en la practica, 2-3 GB son suficientes.
- VRAM estimada en FP16: en torno a 0,5 GB de pesos mas overhead; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o GPU de datacenter (T4, A10, A100, H100) para procesamiento por lotes. El propio autor entreno en dos Kaggle T4.
- Cabe en GPU consumer: si, sin problema, incluidas GTX 1650 o superiores con 4 GB de VRAM.
- Opciones de despliegue: `transformers` pipeline (documentado en la model card), ONNX Runtime (hay pesos ONNX en el repositorio), y servidores compatibles con endpoints de Hugging Face. No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI, que en general no estan orientados a Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento en 2x T4 durante 5,7 horas para 4.000 pasos da una idea del orden de magnitud del coste computacional, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER pidgin (nigerian-pidgin-1.0) | WER yoruba (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ohùn v1 | 241,7 M | 30 s por ventana | 21,1 % | 45,8 % (38,9 % sin tonos) | CC BY-SA 4.0 | Hugging Face |
| Whisper-turbo (OpenAI) | no disponible en la informacion | 30 s por ventana | 48,4 % | 102,8 % | MIT (modelo original) | Hugging Face |
| MMS-1B (Meta) | 1.000 M (aprox.) | no disponible | 47,3 % | 45,4 % (33,5 % sin tonos) | no comercial | Hugging Face |
| N-ATLaS Yoruba (NCAIR) | no disponible | no disponible | no evaluado | 58,4 % | no disponible | no disponible |

Ohùn v1 es claramente superior en pidgin nigeriano frente a Whisper-turbo y MMS-1B, y competitivo en yoruba con MMS-1B (aunque MMS-1B gana sin tonos y tiene mejor WER con tonos en 0,4 puntos). Frente a N-ATLaS Yoruba, Ohùn v1 mejora el WER en 12,6 puntos. La ventaja de licencia (CC BY-SA 4.0 permite uso comercial, frente a la restriccion no comercial de MMS) es un factor diferencial relevante.

## Limitaciones y advertencias

- Las marcas de tono del yoruba suelen ser incorrectas o faltar, y los nombres propios salen distorsionados; el autor lo advierte explicitamente.
- Los numeros en pidgin se transcriben como palabras homofonas ("4 goals" se convierte en "for goals").
- Los datos de entrenamiento en yoruba son mayoritariamente habla leida, con una sobrerrepresentacion de un unico hablante leyendo la Biblia (BibleTTS), por lo que el habla conversacional cotidiana es mas dificil.
- No se ha evaluado en llamadas telefonicas ruidosas, voces infantiles ni code-switching intensivo con ingles.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en silencios o audio ininteligible, aunque el autor no lo documenta explicitamente.
- Restricciones de licencia: CC BY-SA 4.0 permite uso comercial con atribucion a Ohùn y a los conjuntos de datos, y obliga a compartir las adaptaciones bajo la misma licencia. WaZoBiaSpeech prohibe el uso de sus datos para text-to-speech o clonacion de voz; este modelo es solo ASR, pero los derivados deben respetar esa restriccion.
- El modelo es una version temprana ("v1") y el propio autor recomienda Ohùn v2 para yoruba; no debe considerarse un modelo maduro para produccion en yoruba.
- El scoring original truncaba audios de mas de 30 segundos, lo que inflaba el WER; los resultados publicados el 2026-11-26 estan corregidos, pero conviene verificar la version de la model card al citar cifras.
- El conjunto WaZoBiaSpeech presenta fuga de datos entre train y dev_test (81 % de frases repetidas en el shard 0), y nigerian-pidgin-1.0 probablemente comparte hablantes entre splits, lo que puede sobreestimar el rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apabiekun/ohun-stt-v1
- Ohùn v2 (whisper-large-v3-turbo): https://huggingface.co/apabiekun/ohun-stt-v2
- Demo Space: https://huggingface.co/spaces/apabiekun/ohun
- Modelo base Whisper-small: https://huggingface.co/openai/whisper-small
- Dataset WaZoBiaSpeech: https://huggingface.co/datasets/Africanvoice/naija_african_voices
- Dataset Nigerian Pidgin ASR 1.0: https://huggingface.co/datasets/asr-nigerian-pidgin/nigerian-pidgin-1.0
- Paper de Nigerian Pidgin ASR: https://arxiv.org/abs/2010.11123
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset BibleTTS (OpenSLR 129): https://www.openslr.org/129/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
