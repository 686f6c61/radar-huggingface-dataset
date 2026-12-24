# ekremcet/zonos3-mini-tr

## Resumen

ZONOS3-Mini TR es un ajuste fino en turco de Zyphra/ZONOS3-Mini, publicado por ekremcet bajo licencia Apache 2.0. El modelo base combina un backbone MoE de 800 M de parametros con el tokenizador de audio ZAC-1 a 44,1 kHz y el codificador de hablante MECT. El ajuste incorpora 4,49 M de parametros adaptados mediante LoRA (r=32, alpha=64 sobre 60 proyecciones lineales del backbone y lm_head), fusionados directamente en los tensores originales en bfloat16 (backbone y cabeza) y float32 (codificador de hablante y buffers). Los pesos totales en el Hub suman 897.460.456 parametros y el repositorio ocupa 1,8 GB.

El objetivo es la sintesis de voz en turco para telefonia, tanto en llamadas limpias como degradadas. Destaca su robustez con referencias de clonacion de voz a 8 kHz con ruido de 10 dB, una tasa de error de palabra (WER) que baja del 28,83% al 11,76% frente al modelo base, y del 53,63% al 2,38% en hablantes no vistos. Tambien corrige fallos foneticos especificos del turco: geminacion, acentos circunflejos, saludos ("Alo") y expresiones horarias, reduciendo el WER en las llamadas de estres del 13,98% al 0,44%.

Es relevante ahora porque demuestra que un ajuste LoRA compacto sobre un modelo multimodal de voz puede resolver problemas concretos de produccion telefonica (ruido, 8 kHz G.711 u-law, normalizacion alfanumerica turca) manteniendo la licencia permisiva del modelo base y un formato compatible con `transformers` sin dependencias personalizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone MoE (ZONOS3-Mini) + tokenizador de audio ZAC-1 (44,1 kHz) + codificador de hablante MECT |
| Parametros totales | 897.460.456 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 para backbone y cabeza; float32 para codificador de hablante y buffers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Zyphra/ZONOS3-Mini: un backbone de mezcla de expertos (MoE) de 800 M de parametros, un tokenizador de audio ZAC-1 que opera a 44,1 kHz y un codificador de hablante MECT para la clonacion zero-shot. El ajuste se realizo con LoRA (r=32, alpha=64) sobre 60 proyecciones lineales del backbone y la `lm_head`, adaptando 4,49 M de parametros en la fase `phase3_v3/step_1000`, posteriormente fusionados en los tensores estandar del modelo base. No requiere dependencias LoRA para su carga en `transformers`.

Los datos de entrenamiento proceden de tres fuentes publicas: `atasoglu/turkish-emotional-speech-100h` (100 horas de habla emocional turca), `ysdede/commonvoice_17_tr_fixed` y `google/fleurs` para turco. La model card menciona un mecanismo de condicionamiento con dropout neutral/calm-gated durante el entrenamiento para estabilizar la frecuencia fundamental (F0) y el genero del hablante. Tambien se incluye un pre-paso de normalizacion alfanumerica via `tr_textnorm.py` para IBAN, URLs, correos y codigos mixtos. No hay informacion sobre uso de RLHF o DPO.

## Capacidades

- Generacion de voz en turco a 44,1 kHz con naturalidad y prosodia controlada.
- Clonacion de voz zero-shot, con robustez especial frente a referencias degradadas: audio de 8 kHz G.711 u-law con ruido de 10 dB, manteniendo el timbre del hablante.
- Normalizacion alfanumerica turca para IBAN (`TR` + 24 digitos), URLs, correos y codigos mixtos, preservando unidades y tokens como `2D`, `3D`, `4K`, `5G`, `MP4`, `A4`, `B12` o `COVID-19`.
- Control de condiciones acusticas: loudness (por ejemplo -15 LUFS), frecuencia maxima (`fmax`) y velocidad de habla (`speaking_rate`).
- Manejo de fonetica turca especifica: geminacion (`babaanne`), circunflejos (`halâ`), saludos (`Alo`) y expresiones horarias (`14:30'da`).
- Estabilidad de F0 y genero: rangos naturales de tono (203 Hz femenino / 143,5 Hz masculino) sin invertir el genero en referencias ruidosas.
- Capacidad de procesar texto mixto con cantidades, monedas y direcciones de correo, integrado con `zyphra_textnorm`.

## Casos de uso

- Atencion al cliente telefonica en turco: el modelo gestiona respuestas sinteticas con audio limpio a partir de entradas de 8 kHz G.711 u-law, un formato habitual en centrales telefonicas, y mantiene una tasa baja de errores (WER del 13,22% en 8 kHz frente al 17,24% del base).
- Clonacion de voz para agentes telefonicos: se puede registrar una voz propia para IVR o agentes virtuales, usando una referencia breve y ruidosa de 10 dB; con WER del 11,76% en hablantes vistos y 2,38% en no vistos, el resultado es identificable y comprensible.
- Locucion de avisos bancarios y notificaciones: la normalizacion de IBAN, importes y correos integrada (`tr_textnorm.py`) permite leer en voz alta datos sensibles de cuentas, transferencias y soporte sin errores de lectura de caracteres.
- Accesibilidad y lectura de documentos en turco: la sintesis a 44,1 kHz y el control de loudness a -15 LUFS facilitan la generacion de audiolibros, avisos o descripciones de contenido con calidad de emision.
- Sistemas de contestador y mensajeria de voz: el control de `speaking_rate` y la gestion de expresiones horarias (`14:30'da`) permiten generar mensajes temporales precisos y naturales para centralitas y calendarios por voz.
- Evaluacion y desarrollo de modelos de voz en turco: el modelo sirve como referencia reproducible para comparar sistemas ASR o TTS, ya que publica una metodologia de benchmark con Whisper large-v3-turbo y conjuntos como `mihuai/turkish-tts-eval`.
- Prototipado de doblaje o audiolibros con hablantes publicos: al soportar ref audio de baja calidad, permite incorporar voces nuevas sin grabaciones de estudio, siempre que se respeten los derechos de imagen y voz de las personas.

## Benchmarks y rendimiento

Evaluados con Whisper large-v3-turbo (`language="tr"`, `temperature=0.0`) sobre un banco de llamadas turco de 200 clips por condicion (100 prompts, 14 casos borde y 6 de estres, multiplicados por dos voces de estudio) y una comprobacion zero-shot con 28 clips por modo en hablantes no vistos.

| Escenario | Base (Zyphra/ZONOS3-Mini) | ZONOS3-Mini TR |
|---|---|---|
| Clonacion con referencia ruidosa a 10 dB (WER) | 28,83% | 11,76% (CER 6,77%) |
| Similitud de hablante (coseno, ref ruidosa 10 dB) | 0,3940 | 0,5922 |
| Hablante no visto, ref ruidosa a 10 dB (WER) | 53,63% | 2,38% |
| Telefonia 8 kHz G.711 u-law (WER) | 17,24% | 13,22% (CER 5,78%) |
| Llamada ruidosa a 15 dB (WER) | no disponible | 21,25% (22,58% con pre-paso) |
| Picos de alucinacion (WER > 1,0) | no disponible | 0 / 200 |
| Llamadas de estres (WER) | 13,98% | 0,44% |
| F0 femenina/masculina (limpio, hablante no visto) | no disponible | 208,3 Hz / 150,9 Hz |
| F0 femenina/masculina (ruidoso, hablante no visto) | no disponible | 204,4 Hz / 139,4 Hz |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks academicos generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 897 M de parametros en bfloat16, el peso ocupa aproximadamente 1,8 GB; sumando tokenizador, codificador de hablante y buffers en float32, se recomienda un minimo de 4 GB de VRAM para inferencia en precision completa.
- GPU recomendadas: cualquier GPU con al menos 4 GB, como RTX 3060, RTX 4060 o superiores. Para lotes grandes o produccion, A10, L4 o RTX 4090 permiten mayor paralelismo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (RTX 3050, RTX 4060, RTX 3060, RTX 4090). Tambien es posible ejecutarlo en CPU con cuantizacion si se dispone de conversores, aunque no se proporcionan ficheros GGUF en el repositorio.
- Opciones de despliegue: carga directa con `transformers` (formato safetensors, sin dependencias LoRA), y potencialmente `llama.cpp` u `Ollama` si se generan conversiones GGUF, o `TGI` para servidores; la model card no documenta configuraciones especificas para estos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card muestra duraciones de audio generado (por ejemplo, 3,0 s a 4,8 s por frase) pero no cifras de latencia ni de rendimiento por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento comparable | Disponibilidad |
|---|---|---|---|---|---|---|
| Zyphra/ZONOS3-Mini (base) | 800 M MoE + tokenizador/codificador | no disponible | no disponible | no disponible en la informacion | WER 28,83% en ref ruidosa 10 dB; 53,63% en hablante no visto; 17,24% en 8 kHz | Hugging Face |
| ekremcet/zonos3-mini-tr | 897,46 M totales | no disponible | tr | Apache 2.0 | WER 11,76%; 2,38%; 13,22% | Hugging Face |
| Otros TTS turcos (p. ej. Coqui XTTS-v2 o Bark) | no disponible | no disponible | multi | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta turco. Aunque el modelo base pueda ser multilingue, el ajuste esta entrenado y evaluado unicamente en turco.
- La evaluacion se realiza con Whisper large-v3-turbo como ASR, por lo que el WER depende de los errores del propio evaluador; no se reportan metricas perceptuales subjetivas (MOS).
- El modelo hereda del base posibles sesgos de los datos de entrenamiento (`commonvoice`, `fleurs`, `turkish-emotional-speech-100h`), especialmente en voces femeninas/masculinas y acentos regionales poco representados.
- Riesgo de alucinacion en entradas de audio muy ruidosas fuera de las condiciones evaluadas (por encima de 10 dB de ruido o codecs mas agresivos que G.711 u-law a 8 kHz); no hay datos de comportamiento fuera de estos rangos.
- La clonacion de voz puede usarse de forma fraudulenta; es responsabilidad del desplegador obtener consentimiento y cumplir la normativa de derechos de imagen y voz.
- Licencia Apache 2.0: uso comercial permitido, pero requiere mantener avisos de licencia y atribucion; verificar la licencia del modelo base Zyphra/ZONOS3-Mini y de los datasets utilizados.
- `tr_textnorm.py` es un pre-paso adicional; sin el, la lectura de IBAN, URLs y correos puede ser incorrecta.
- No se dispone de datos de latencia, throughput ni de comportamiento en contextos de mas de un turno (el modelo es text-to-speech, no conversacional).
- La fecha de creacion es 2026-12-24 y el modelo cuenta con 0 descargas, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/zonos3-mini-tr
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/atasoglu/turkish-emotional-speech-100h
  - https://huggingface.co/datasets/ysdede/commonvoice_17_tr_fixed
  - https://huggingface.co/datasets/google/fleurs
- Conjunto de evaluacion mencionado: `mihuai/turkish-tts-eval` (no se proporciona URL directa en la informacion)
- Script de normalizacion: https://huggingface.co/ekremcet/zonos3-mini-tr/blob/main/tr_textnorm.py
- Muestras de audio: https://huggingface.co/ekremcet/zonos3-mini-tr/tree/main/samples
