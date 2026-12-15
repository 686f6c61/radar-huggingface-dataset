# Mikhailo/mova-tts

## Resumen

mova-tts es un modelo de síntesis de voz (text-to-speech) en ucraniano con clonación de voz, desarrollado por Mikhailo como un fine-tune completo de neuphonic/neutts-air, un modelo de lenguaje del habla de 0,7B parámetros basado en Qwen2. El modelo genera tokens de NeuCodec a partir de fonemas IPA y es capaz de clonar una voz a partir de una grabación de referencia de entre 3 y 12 segundos. Está entrenado sobre aproximadamente 1800 horas de audio en ucraniano procedente de unas 1900 voces distintas.

La relevancia de mova-tts radica en que cubre un hueco específico: TTS de calidad con clonación de voz para ucraniano, un idioma con menos recursos que el inglés en el ecosistema open source. Además, se distribuye en formatos safetensors (para transformers) y GGUF (Q8_0 y Q4_K_M para llama.cpp), lo que permite ejecutarlo tanto en GPU como en CPU, con soporte de streaming y una latencia de primer audio de 0,11 s en una RTX 4090. La licencia Apache-2.0 facilita su uso comercial.

El modelo tiene 747.930.496 parámetros (aproximadamente 0,7B), un tamaño de repositorio de 11,6 GB y ha acumulado 2374 descargas desde su publicación en noviembre de 2026. Su pipeline es text-to-speech y su librería asociada es `mova-tts`, que incluye el front-end de texto en ucraniano (conversión de números a palabras, detección de acento y transcripción a IPA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje del habla basado en Qwen2 (speech LM), fine-tune de neuphonic/neutts-air |
| Parametros totales | 747.930.496 (~0,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q8_0 (0,8 GB), GGUF Q4_K_M (0,6 GB) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Pipeline | text-to-speech |
| Libreria | mova-tts |
| Modelo base | neuphonic/neutts-air |
| Tamano del repositorio | 11,6 GB |
| Descargas | 2374 |
| Fecha de creacion | 2026-11-21 |
| Ultima actualizacion | 2026-12-14 |

## Arquitectura y entrenamiento

mova-tts es un fine-tune completo de neuphonic/neutts-air, un modelo de lenguaje del habla de 0,7B parámetros basado en Qwen2 con licencia Apache-2.0. El modelo genera tokens de NeuCodec a partir de fonemas IPA y utiliza un formato de prompt específico: `user: Convert the text to speech:<|TEXT_PROMPT_START|>{ref IPA} {IPA}<|TEXT_PROMPT_END|>\nassistant:<|SPEECH_GENERATION_START|>{ref codes}`. El IPA debe provenir del front-end de mova-tts (ipa-uk con marcas de acento); los fonemas de eSpeak no funcionan.

El entrenamiento se realizó durante 30.000 pasos con una tasa de aprendizaje de 4e-5 sobre aproximadamente 1800 horas de habla en ucraniano procedente de unas 1900 voces: audiolibros narrados por 547 narradores (1690 h), Common Voice (49 h), pódcasts (27 h) y grabaciones de estudio (32 h), muestreados en proporciones 65/15/10/10 %. Los clips se filtraron por puntuaciones de calidad, ninguna voz supera las 10 horas y todo el audio se recodificó con NeuCodec. Para los clips de audiolibros, la referencia en el prompt de entrenamiento es otro clip del mismo narrador. Los datos de entrenamiento no se publican.

Una innovación destacable es el tratamiento del acento: las etiquetas de acento se extrajeron del propio audio, alineando el texto con el Montreal Forced Aligner y usando un detector acústico para marcar el acento que el hablante realmente utilizaba. Así, el modelo aprendió el acento hablado real y no el de diccionario. El front-end de la librería `mova-tts` realiza la conversión de números a palabras, la detección de acento con `naholos` y la transcripción a IPA, además de gestionar la decodificación en streaming con contexto izquierdo y crossfade.

## Capacidades

- Síntesis de voz en ucraniano a partir de texto, con salida a 24 kHz en float32.
- Clonación de voz a partir de una grabación de referencia de 3 a 12 segundos.
- Cuatro voces predefinidas incluidas en el paquete: `tetiana` (femenina, por defecto), `mykyta` (masculina), `oleksa` (masculina) y `lada` (femenina), tomadas de los datasets OpenTTS (Apache-2.0).
- Generación en streaming: el primer fragmento de audio se emite tras 35 códigos.
- Front-end de texto en ucraniano: conversión de números a palabras, detección de acento y transcripción a IPA.
- Transliteración de palabras en alfabeto latino por parte del front-end.
- Marcado de agua imperceptible Perth en el audio generado por defecto.
- No dispone de soporte de tool calling, agentes, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Audiolibros y narración: el modelo puede narrar textos largos en ucraniano con voces clonadas de narradores reales, aprovechando que fue entrenado con 1690 horas de audiolibros y que el streaming permite emitir audio antes de completar la síntesis.
- Atención al cliente automatizada: integrado en un sistema de respuesta por voz, el modelo puede generar respuestas habladas en ucraniano con una voz de marca clonada a partir de una grabación de 3 a 12 segundos, con latencia de primer audio de 0,11 s en GPU.
- Accesibilidad y lectura de pantalla: conversión de texto a voz para personas con discapacidad visual, usando las voces predefinidas y el front-end que convierte números y abreviaturas en palabras habladas.
- Doblaje y locución de contenido: clonación de la voz de un locutor con permiso para generar versiones en ucraniano de vídeos, pódcasts o material formativo, con la ventaja de que el modelo aprendió el acento hablado real del audio.
- Asistentes de voz embebidos: despliegue en CPU (por ejemplo, un i9-13900KF con 8 hilos, RTF 0,69) mediante los GGUF Q4_K_M o Q8_0 con llama.cpp, adecuado para dispositivos sin GPU dedicada.
- Prototipado de interfaces conversacionales: generación rápida de audio de prueba en streaming para validar flujos de diálogo antes de contratar locuciones profesionales, gracias a las cuatro voces predefinidas y a la API de Python del paquete `mova-tts`.
- Localización de contenido educativo: síntesis de material didáctico en ucraniano con voces consistentes por asignatura, usando la clonación a partir de grabaciones de referencia de cada docente.

## Benchmarks y rendimiento

La evaluación se realizó con 234 frases reservadas de Common Voice y audiolibros, con hablantes nunca vistos en entrenamiento. Cada hablante se clonó a partir de una frase distinta suya.

| Configuracion | WER | CER | UTMOS | Similitud de hablante |
|---|---:|---:|---:|---:|
| Frase completa, Q8_0 | 0,098 | 0,024 | 3,58 | 0,48 |
| Streaming, Q8_0 | 0,094 | 0,023 | 3,51 | 0,48 |
| Streaming, Q4_K_M | 0,101 | 0,026 | 3,47 | 0,48 |

Medido a través del paquete `mova-tts` con una semilla de muestreo; una sola ejecución varía aproximadamente ±0,01 en WER. El modelo anterior (etiqueta `v0.2.3`, ~1460 h, mova-tts 0.2.3) obtuvo 0,107 / 0,117 / 0,117 de WER y 3,52 / 3,45 / 3,40 de UTMOS en las mismas frases y semilla; la versión 0.1 del modelo obtuvo 0,123 / 0,136 / 0,131 de WER y 3,46 / 3,37 / 3,33 de UTMOS.

WER y CER provienen de transcripciones con Whisper large-v3. UTMOS es una puntuación predictiva de naturalidad de 1 a 5. La similitud de hablante es el coseno ECAPA frente a las grabaciones reales del hablante.

Voces predefinidas:

| Preset | Voz | UTMOS | WER |
|---|---|---:|---:|
| `tetiana` (por defecto) | femenina | 3,66 | 0,029 |
| `mykyta` | masculina | 3,70 | 0,010 |
| `oleksa` | masculina | 3,46 | 0,010 |
| `lada` | femenina | 2,47 | 0,010 |

Velocidad (streaming, front-end incluido): primer audio tras 0,11 s en una RTX 4090 (RTF 0,10) y tras 0,9 s en una CPU i9-13900KF con 8 hilos (RTF 0,69).

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 0,8 GB y el Q4_K_M 0,6 GB; el modelo en bf16 (safetensors) ronda los 1,5 GB de pesos. Con el overhead de llama.cpp, cabe holgadamente en cualquier GPU con 2 GB o más de VRAM.
- GPU recomendadas: RTX 4090 (primer audio en 0,11 s, RTF 0,10). Cualquier GPU NVIDIA con soporte CUDA es suficiente; el paquete también soporta Apple GPU y CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) gracias a los GGUF de 0,6-0,8 GB.
- Opciones de despliegue: llama.cpp (formato GGUF, opción por defecto), transformers (safetensors en bf16), y el paquete `mova-tts` que envuelve llama.cpp con el front-end de texto y la decodificación en streaming. No se menciona soporte de vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: primer audio tras 0,11 s en RTX 4090 (RTF 0,10) y tras 0,9 s en CPU i9-13900KF con 8 hilos (RTF 0,69), con streaming y front-end incluido.
- Nota de dependencias: NeuCodec es un modelo con acceso restringido (gated); hay que aceptar los términos en `neuphonic/neucodec` y `neucodec-onnx-decoder` una vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| mova-tts | ~0,7B | no disponible | ucraniano | Apache-2.0 | safetensors, GGUF | Clonación de voz, streaming, 4 voces predefinidas |
| neuphonic/neutts-air | ~0,7B | no disponible | no disponible | Apache-2.0 | no disponible | Modelo base del que deriva mova-tts; speech LM basado en Qwen |
| neuphonic/neucodec | no disponible | no disponible | no disponible | Apache-2.0 | no disponible | Codec de audio (no es un TTS completo); acceso restringido |

No se dispone de datos de benchmarks comparativos entre mova-tts y otros sistemas TTS en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad según los metadatos del Hub.

## Limitaciones y advertencias

- Solo ucraniano: el modelo no genera otros idiomas; las palabras en alfabeto latino se transliteran mediante el front-end.
- Cada toma es muestreada: en ocasiones una toma alarga una palabra o hace pausas extrañas; se recomienda regenerar con otra semilla.
- La calidad de la clonación depende de la referencia: hay que usar una grabación limpia de un solo hablante y su transcripción exacta.
- El IPA debe provenir del front-end de mova-tts (ipa-uk con marcas de acento); los fonemas de eSpeak no funcionan.
- El sampler integrado de llama-cpp-python produce un habla claramente peor con este modelo; se recomienda usar el paquete `mova-tts` sobre los logits de llama.cpp, con penalización de repetición 1.1, top-k 50, top-p 0.8, temperatura 1.0, penalización del token de fin y prohibición de emitirlo antes del 70 % de la longitud esperada.
- Riesgo de alucinación y artefactos en la síntesis: al ser un modelo generativo muestreado, puede producir tomas defectuosas; el WER de evaluación (0,094-0,101) indica que aproximadamente una de cada diez palabras puede transcribirse de forma incorrecta.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la clonación de voz debe hacerse solo con voces para las que se tenga permiso.
- El audio generado por `synthesize()` lleva por defecto la marca de agua imperceptible Perth.
- Los datos de entrenamiento no se publican, lo que limita la auditoría de sesgos y composición del dataset.
- Requiere aceptar los términos de acceso de NeuCodec (`neuphonic/neucodec` y `neucodec-onnx-decoder`), que son modelos con acceso restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mikhailo/mova-tts
- Modelo base: https://huggingface.co/neuphonic/neutts-air
- Codec NeuCodec: https://huggingface.co/neuphonic/neucodec
- Decodificador ONNX de NeuCodec: https://huggingface.co/neuphonic/neucodec-onnx-decoder
- Repositorio del paquete mova-tts: https://github.com/MykhailoMS/mova-tts
- Herramienta de detección de acento naholos: https://github.com/MykhailoMS/naholos
- Marca de agua Perth: https://github.com/resemble-ai/Perth
