# Dino798/vieneu-tts-phuyen

## Resumen

VieNeu-TTS Phú Yên (xứ Nẫu) es un modelo de síntesis de voz (text-to-speech) en vietnamita que reproduce el dialecto de Phú Yên y del sur de la región central de Vietnam, conocida popularmente como "xứ Nẫu". Lo desarrolla el usuario Dino798 como un ajuste fino mediante LoRA del modelo base pnnbao-ump/VieNeu-TTS-v3-Turbo, posteriormente fusionado en los pesos originales. El modelo resuelve un problema concreto: la mayoría de sistemas TTS en vietnamita se entrenan con la norma del norte o del sur, de modo que los hablantes de dialectos centrales no encuentran una voz que refleje su forma de hablar.

La propuesta técnica es interesante porque no se limita a clonar una voz: incorpora una capa de conversión léxica que transforma el texto estándar en la forma dialectal (por ejemplo, "không" pasa a "hông" y "rồi" pasa a "rầu") antes de sintetizar el audio. El modelo se distribuye en formato ONNX int8 (184 MB) para ejecución en navegador mediante ONNX Runtime Web, además de los pesos en safetensors, con un repositorio total de 0,5 GB.

El entrenamiento se realizó exclusivamente con datos de licencia abierta (Apache-2.0 y CC-BY-4.0), con un total de 429,5 minutos de audio y aproximadamente 830 hablantes estimados. Es relevante ahora porque demuestra un flujo completo de adaptación dialectal de bajo coste sobre un TTS base, con despliegue sin servidor y trazabilidad de licencias, algo poco habitual en modelos de voz de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronales con backbone transformer y decodificador de audio MOSS-Audio-Tokenizer-Nano; ajuste LoRA fusionado |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX int8 (versión web); safetensors en precisión original |
| Idiomas soportados | vietnamita (vi), con foco en el dialecto de Phú Yên / sur central |
| Licencia | CC BY 4.0 (pesos); modelo base Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8), ficheros auxiliares .data, .f16, .f32 |

## Arquitectura y entrenamiento

El modelo parte de VieNeu-TTS-v3-Turbo y se adapta mediante LoRA, cuyos pesos se fusionan posteriormente en el modelo base. La arquitectura combina un backbone de generación (ficheros `vieneu_decode_step.onnx` y `vieneu_backbone_shared.data`), una cabeza acústica cacheada (`vieneu_acoustic_cached.onnx`), cabezas de audio (`audio_heads.onnx` con `audio_emb.f16`) y embeddings de texto (`text_emb.f32`). La decodificación del audio utiliza el tokenizador MOSS-Audio-Tokenizer-Nano de OpenMOSS-Team, bajo licencia Apache-2.0. La voz se representa mediante un vector de 192 dimensiones (`PhuYen_Ban`), sin incluir el fichero de audio original.

El entrenamiento se realizó con 429,5 minutos de audio filtrado automáticamente de dos corpus públicos: DongLaoAudio-Vi-5000h (Apache-2.0, 2500 frases, 323,68 minutos, ~693 hablantes) y LSVSC (CC-BY-4.0, 1022 frases, 105,8 minutos, ~137 hablantes). No se emplearon datos de ViMD (CC BY-NC-ND 4.0) para el entrenamiento; ese corpus solo se usó internamente para entrenar el filtro de dialecto y para la evaluación, y ni el filtro ni las frases de puntuación se incluyen en la distribución. La alineación texto-audio se apoyó en vinai/PhoWhisper-small (BSD-3-Clause). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en vietnamita con acento de Phú Yên / sur central (xứ Nẫu).
- Conversión léxica automática de texto estándar a formas dialectales antes de la síntesis ("không" a "hông", "rồi" a "rầu").
- Dos voces de referencia: masculina (`nam`) y femenina (`nữ`), según las configuraciones evaluadas.
- Ejecución en navegador sin servidor mediante ONNX Runtime Web (modelo int8 de 184 MB).
- Integración con tokenizador y G2P propios en JavaScript dentro de la aplicación web.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio de entrada.

## Casos de uso

- Locución de contenido regional: medios locales o creadores de Phú Yên pueden generar narraciones con acento auténtico a partir de texto estándar, algo que los TTS genéricos en vietnamita no ofrecen.
- Accesibilidad y lectura de textos: convertir artículos o documentos a audio con la pronunciación dialectal que el oyente reconoce como propia, mejorando la comprensión en personas mayores o con dificultades lectoras.
- Aplicaciones web sin backend: al ejecutarse en ONNX Runtime Web, permite integrar TTS en una página estática sin coste de servidor ni latencia de red, útil para demos y prototipos.
- Preservación lingüística: generar muestras de audio del dialecto xứ Nẫu para archivos sonoros, materiales didácticos o estudios sociolingüísticos.
- Doblaje y postproducción: producir pistas de voz para vídeos divulgativos o ficción ambientada en la región central de Vietnam.
- Asistentes de voz de nicho: dotar a un asistente conversacional de una voz coherente con el usuario objetivo en el sur central de Vietnam, con la advertencia de que el contexto del modelo base limita conversaciones largas.

## Benchmarks y rendimiento

Los datos disponibles corresponden a una evaluación interna con 20 frases por configuración, voz de referencia no publicada, probabilidad P(xứ Nẫu) de un clasificador de dialecto de 4 clases interno y WER/CER medidos con PhoWhisper al comparar la transcripción con la frase convertida a formas de Phú Yên.

| Configuración | Voz | Conversión | P(xứ Nẫu) | WER / CER |
|---|---|---|---:|---:|
| v2_nam_raw | masculina | ninguna | 0,974 | 0,137 / 0,065 |
| v2_nam_xunau | masculina | xunau_safe | 0,976 | 0,169 / 0,077 |
| v2_nu_raw | femenina | ninguna | 0,979 | 0,123 / 0,052 |
| v2_nu_xunau | femenina | xunau_safe | 0,982 | 0,130 / 0,054 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,5 GB y la versión ONNX int8 pesa 184 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime o PyTorch es suficiente por el tamaño reducido.
- Cabe en GPU consumer: sí, con amplio margen (RTX 3060, RTX 4090 o incluso inferencia en CPU).
- Opciones de despliegue: ONNX Runtime Web (navegador, sin servidor), ONNX Runtime nativo; no se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dino798/vieneu-tts-phuyen | TTS dialectal (LoRA fusionado) | vi (Phú Yên) | no disponible | CC BY 4.0 | Hugging Face |
| pnnbao-ump/VieNeu-TTS-v3-Turbo | TTS base | vi | no disponible | Apache-2.0 | Hugging Face |
| OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano | Tokenizador de audio | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, más allá de que el modelo aquí descrito deriva del segundo y utiliza el tercero como decodificador de audio.

## Limitaciones y advertencias

- El conjunto de entrenamiento es reducido (unos 7 horas) y fue filtrado automáticamente; pueden colarse frases de Bình Định y Khánh Hòa, ya que el vocabulario de Phú Yên y Bình Định se solapa.
- Parte del audio de LSVSC está muestreado a 16 kHz, por lo que algunas voces pueden sonar más apagadas que las de la versión a 48 kHz.
- El modelo no debe usarse para suplantar la voz de una persona concreta sin su consentimiento; la voz `PhuYen_Ban` corresponde a un hablante real que autorizó su uso público, pero solo se distribuye el vector de 192 dimensiones, no el audio.
- Riesgo de alucinación o de pronunciación incorrecta en palabras fuera del vocabulario dialectal cubierto; no se documenta una evaluación de robustez ante texto arbitrario.
- Licencia CC BY 4.0: permite uso comercial con atribución a LSVSC, DongLaoAudio-Vi-5000h, VieNeu-TTS-v3-Turbo, MOSS-Audio-Tokenizer-Nano y PhoWhisper-small, según se detalla en la model card.
- No hay datos sobre latencia, throughput ni comportamiento en producción, y el modelo no soporta otras lenguas distintas del vietnamita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dino798/vieneu-tts-phuyen
- Modelo base: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Tokenizador de audio (ONNX): https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- Corpus DongLaoAudio-Vi-5000h: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Corpus LSVSC: https://huggingface.co/datasets/doof-ferb/LSVSC
- PhoWhisper-small: https://huggingface.co/vinai/PhoWhisper-small
