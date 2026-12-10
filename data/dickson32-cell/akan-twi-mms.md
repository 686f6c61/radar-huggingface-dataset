# Dickson32-cell/akan-twi-mms

## Resumen

AkanTwi-MMS es un modelo de sintesis de voz (text-to-speech) para Asante Twi, una variedad de la macro-lengua akan hablada en Ghana. Lo desarrolla Abdul Rashid Dickson como un ajuste fino del checkpoint `facebook/mms-tts-aka` de Meta, empleando la arquitectura VITS (VAE condicional de una sola etapa con aprendizaje adversarial) con 83 millones de parametros y salida de audio a 16 kHz. El modelo convierte texto en forma de onda de extremo a extremo mediante un tokenizador de caracteres de 30 simbolos.

El objetivo del proyecto es cubrir la sintesis de voz en un idioma de bajos recursos como el Twi, para el que los modelos multilingues masivos ofrecen una calidad limitada. El autor entrena sobre 9,09 horas de un unico narrador profesional procedente del corpus GhanaNLP `ghana-speech`, en registro biblico, con 11.940 pasos de optimizacion en una Tesla T4. Este repositorio concreto alberga el ajuste fino original, conservado como linea base de investigacion y ablacion frente a una variante posterior con menor tasa de aprendizaje.

La relevancia del modelo es sobre todo metodologica: documenta de forma transparente un proceso de seleccion de corpus, un conjunto de evaluacion mediante ASR y una comparacion honesta que reconoce un deterioro de calidad respecto al modelo base. Para uso practico en produccion, el propio autor recomienda partir del modelo base o de la variante `akan-twi-mms-gentle`, no de este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (VAE condicional de una etapa con aprendizaje adversarial, texto a forma de onda) |
| Parametros totales | 83.013.174 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp16) |
| Idiomas soportados | Asante Twi (akan, ISO 639-3 aka) |
| Licencia | CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un modelo generativo de una sola etapa que combina un autoencoder variacional condicional con un discriminador adversarial y un predictor de duraciones, y que sintetiza la forma de onda directamente a partir del texto sin modulo acustico intermedio. Se parte del checkpoint `facebook/mms-tts-aka` (variante MMS-TTS con tokenizador de caracteres de 30 simbolos) y se ajusta con el framework `ylacombe/finetune-hf-vits` durante 30 epocas, equivalentes a 11.940 pasos, con tamano de lote 16, tasa de aprendizaje 2e-4 con decaimiento coseno y 2 por ciento de calentamiento, Adam con beta (0,8, 0,99), weight decay 0,01, fp16 y semilla 456. El entrenamiento completo consumio 4,07 horas de reloj en una Tesla T4.

Los datos provienen de un embudo de seleccion ejecutado sobre `ghananlpcommunity/ghana-speech`: de 143.383 segmentos (200,02 horas) se eliminan cabeceras de capitulo con prefijo numerico, filas de menos de tres letras, segmentos fuera de la ventana de 2 a 12 segundos y textos duplicados normalizados, quedando 60.916 filas unicas (84,95 horas). Se restringe a una unica tradicion de grabacion (un solo narrador masculino profesional) y se reservan 200 clips de evaluacion antes de fijar un presupuesto de 9,09 horas de entrenamiento (6.360 clips efectivos). No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares texto-audio. El autor documenta tambien un endurecimiento del entorno (fijado de transformers 4.49 y datasets 3.2.0, parches del cargador y del pipeline de preprocesado) como parte de la contribucion reproducible.

## Capacidades

- Sintesis de voz a partir de texto en Asante Twi, con salida mono a 16 kHz.
- Modelo de un solo hablante (narrador masculino profesional, registro biblico).
- Tokenizacion a nivel de caracter con vocabulario de 30 simbolos, adaptada a la ortografia Twi sin marcas de tono.
- Generacion de audio de extremo a extremo sin necesidad de alineamiento fonetico externo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento (thinking) ni etiquetas think.
- No tiene capacidades de vision ni de audio de entrada (solo texto a audio).
- Multilingue: no; unicamente akan/Asante Twi.

## Casos de uso

- Investigacion en TTS de bajos recursos: sirve como linea base reproducible y ablacion para comparar variantes de ajuste fino sobre MMS-TTS, con configuracion, semilla y curvas de perdida publicadas.
- Audiolibros y locucion en Twi de registro biblico: el modelo esta entrenado sobre ese dominio y un unico narrador, por lo que encaja en la lectura de textos religiosos o narrativos formales.
- Accesibilidad para hablantes de Twi: conversion de texto a voz para lectores de pantalla o interfaces de voz en comunidades con baja representacion en TTS comercial.
- Preservacion linguistica: generacion de material sonoro en akan para docencia o divulgacion, siempre con revision humana por el deterioro medido frente al modelo base.
- Prototipado de asistentes de voz en Ghana: permite validar pipelines de TTS en Twi antes de invertir en un modelo de mayor calidad o en un narrador propio.
- Evaluacion de metodologias de seleccion de corpus: el embudo documentado (filtrado por duracion, deduplicacion de texto, restriccion a un narrador) es reutilizable para otros idiomas de bajos recursos.
- No se recomienda su uso en produccion alli donde el modelo base `facebook/mms-tts-aka` ya ofrece mejor calidad segun la propia evaluacion del autor.

## Benchmarks y rendimiento

Evaluacion con 10 prompts de Twi cotidiano no vistos, semilla 33, ruido 0,667, mediante un juez ASR (Meta MMS-1b-all CTC con adaptador akan). CER y WER:

| Modelo | CER | WER |
|---|---|---|
| Base `facebook/mms-tts-aka` | 0,088 | 0,319 |
| Este ajuste fino original (ablacion) | 0,324 | 0,769 |
| Reentrenamiento suave (variante enviada) | 0,232 | 0,662 |

A ruido 1,0: base 0,107, original 0,424, suave 0,315. El control con texto desajustado arroja CER de 0,92 a 1,04, lo que indica que el juez discrimina pares coincidentes de no coincidentes. El propio autor senala que el juez desciende de la misma familia MMS que el modelo base y que su comportamiento en dominio biblico podria favorecer la fonetica del base, algo no descartado. Los numeros ASR son la capa objetiva y reproducible, no el estandar perceptivo; la comprobacion perceptual mediante panel humano ciego (MOS) queda pendiente de publicacion con el envio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (83 millones de parametros, aproximadamente 166 MB de pesos); el repo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una Tesla T4, y para inferencia basta una GTX 1650, RTX 3050 o superior.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline text-to-audio), con posibles exportaciones a ONNX; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a VITS.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo tardo 4,07 horas en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | CER (juez, ruido 0,667) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AkanTwi-MMS (este) | 83 M | Asante Twi | 0,324 | CC-BY-NC-4.0 | Hugging Face |
| `facebook/mms-tts-aka` (base) | 83 M | Asante Twi | 0,088 | CC-BY-NC-4.0 | Hugging Face |
| `Dickson32-cell/akan-twi-mms-gentle` | 83 M | Asante Twi | 0,232 | CC-BY-NC-4.0 | Hugging Face |

Las tres opciones comparten arquitectura, tamano y licencia; la diferencia esta en el ajuste fino. El modelo base es la referencia de calidad y la variante suave recupera parte del deterioro del ajuste original (39 por ciento de la regresion segun el autor). No se dispone de datos de otros TTS comparables en akan en la informacion proporcionada.

## Limitaciones y advertencias

- Peor calidad que su modelo base en el juez validado: no debe usarse donde el base sea suficiente.
- Un unico narrador masculino y dominio biblico; la generalizacion a otros registros, hablantes o dialectos del akan no esta validada.
- Posible sesgo del juez de evaluacion por pertenecer a la misma familia MMS que el modelo base, con riesgo de favorecer su fonetica.
- Riesgo de alucinacion acustica y de pronunciacion incorrecta en palabras fuera del vocabulario o en textos con marcas de tono, dado el tokenizador de caracteres sin tono.
- Licencia CC-BY-NC-4.0: prohibido el uso comercial del checkpoint, del dataset y del juez; cualquier despliegue comercial requiere otra via.
- El autor indica que no se solicito consentimiento especifico a los hablantes para uso TTS, mas alla de la licencia del corpus de GhanaNLP.
- No hay resultados de panel perceptual humano publicados en la informacion disponible; los numeros ASR no equivalen a calidad perceptiva.
- La evidencia de convergencia se reconstruyo a posteriori; no se conservo el registro original del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dickson32-cell/akan-twi-mms
- Variante suave (enviada): https://huggingface.co/Dickson32-cell/akan-twi-mms-gentle
- Modelo base: https://huggingface.co/facebook/mms-tts-aka
- Repositorio de codigo: https://github.com/Dickson32-cell/akan-tts-asante
- Dataset: https://huggingface.co/datasets/ghananlpcommunity/ghana-speech
- DOI del modelo: https://doi.org/10.57967/hf/10778
- Framework de ajuste fino: https://github.com/ylacombe/finetune-hf-vits
