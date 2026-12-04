# drmhse/nano-edge-asr-10M

## Resumen

Nano-Edge-ASR-10M es un sistema de reconocimiento automatico del habla (ASR) de muy pequeno tamano desarrollado por el autor drmhse, disenado especificamente para despliegue en dispositivos de borde (telefonos, portatiles y hardware embebido) sin conexion a la nube ni GPU. Combina un codificador acustico FastConformer con tokenizacion BPE de 9,72 millones de parametros y un modelo auxiliar de puntuacion y capitalizacion de 0,20 millones de parametros, sumando un total de 9,92 millones. Su enfoque principal es el reconocimiento bilingue de ingles y suajili, incluyendo cambios de codigo a mitad de frase tipicos del contexto keniano (incluido el registro coloquial sheng).

El modelo resuelve un problema concreto: la mayoria de los ASR de alta calidad requieren cientos de millones o miles de millones de parametros y aceleracion por GPU, lo que los hace inviables en entornos con recursos limitados o sin conectividad. Nano-Edge-ASR-10M ofrece transcripcion con marcas de tiempo a nivel de palabra (40 ms), puntuacion y capitalizacion nativas, y un rendimiento en tiempo real de 346x sobre un solo hilo de CPU con cuantizacion INT8 (12,02 MB en ONNX).

Es relevante ahora porque demuestra que un modelo por debajo de 10 millones de parametros puede superar a Whisper large-v3-turbo (809M) en benchmarks especificos de habla keniana y acercarse a modelos de 1B en conversaciones reales, todo ello bajo licencia Apache-2.0 y con artefactos listos para produccion (ONNX INT8/FP32, checkpoint PyTorch, tokenizador y modelo de lenguaje KenLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer Pre-LN con CTC (12 bloques, d=192, ff=640, 4 cabezas, kernel=9, RoPE y SDPA fusionada) mas BiGRU para puntuacion |
| Parametros totales | 9,92 M (9.723.969 acustico + 197.191 puntuacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR por utterance, no de contexto largo) |
| Tipos de cuantizacion | INT8 (ONNX) y FP32 (ONNX y PyTorch) |
| Idiomas soportados | Ingles (incluido ingles keniano) y suajili (incluido sheng y cambios de codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8 y FP32), PyTorch (.pt), SentencePiece BPE-1024, KenLM ARPA |

## Arquitectura y entrenamiento

El nucleo acustico es un FastConformer Pre-LN de 12 bloques puros tipo Macaron Conformer con dimension oculta de 192, feed-forward de 640, 4 cabezas de atencion y kernel de convolucion de 9. La entrada son 80 bandas log-mel que pasan por un subsampling de 4x mediante convoluciones depthwise-separables (Conv2d), reduciendo la secuencia a 25 fps. Incorpora RoPE y atencion SDPA fusionada, ademas de CTC intermedio auto-condicionado en las capas 4 y 8. El vocabulario es un BPE-1024 equilibrado entre ingles y suajili/sheng. La cabeza CTC produce las transcripciones, y un modelo BiGRU de 2 capas consume los tokens BPE compartidos y las duraciones de pausa entre palabras cuantizadas para anadir puntuacion y capitalizacion.

El entrenamiento se realizo sobre 1.534 horas de datos bilingues segun el checkpoint PyTorch publicado. No se detalla en la informacion disponible la composicion exacta del dataset, el numero total de tokens ni si hubo fases de RLHF o DPO (no aplicables de forma tipica en ASR). Como innovacion destacable, el sistema incluye un modelo de lenguaje Kneser-Ney de 3-gramas bilingue (KenLM) de 138 MB para busqueda por haz con pyctcdecode, y ofrece paridad exacta entre la cuantizacion INT8 y la version FP32 en modo greedy (max_diff = 0.0000 frente a PyTorch).

## Capacidades

- Reconocimiento automatico del habla en tiempo real con marcas de tiempo a nivel de palabra y de segmento (40 ms), exportables en JSON, SRT, WebVTT y TXT.
- Transcripcion bilingue de ingles y suajili, incluyendo cambios de codigo a mitad de frase y registro sheng.
- Puntuacion y capitalizacion nativas y conscientes de las pausas, con un modelo dedicado de 0,80 MB y latencia inferior a 1 ms en CPU.
- Decodificacion greedy (CTC) y decodificacion por haz con modelo de lenguaje KenLM bilingue.
- Inferencia en CPU de un solo hilo con cuantizacion INT8, sin necesidad de GPU.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio mas alla de la transcripcion; no es un modelo generativo de texto general.

## Casos de uso

- Subtitulado offline en dispositivos moviles: el modelo genera archivos SRT y WebVTT con marcas de tiempo de 40 ms directamente en el telefono, sin conexion, gracias a sus 12 MB en INT8 y su velocidad de 346x en tiempo real sobre un hilo de CPU.
- Transcripcion de reuniones en ingles en entornos de campo: con 35,4% de WER en AMI (reuniones en campo lejano), es adecuado para actas automaticas en portatiles sin GPU donde no se puede enviar audio a la nube por privacidad.
- Atencion al cliente y centros de llamadas en Kenia: soporta cambios de codigo ingles-suajili y sheng, lo que permite transcribir conversaciones reales bilingues que otros ASR monolingues fallan en capturar.
- Accesibilidad para personas con discapacidad auditiva: la generacion de subtitulos en tiempo real con puntuacion y capitalizacion integradas facilita la lectura en pantalla en dispositivos de bajo coste.
- Investigacion de campo y recogida de datos linguisticos: el modelo permite transcribir grabaciones de suajili y sheng en portatiles o dispositivos embebidos durante el trabajo de campo, sin infraestructura cloud.
- Integracion en hardware embebido y sistemas de voz: su formato ONNX INT8 y su huella de 12 MB lo hacen viable en Raspberry Pi u otros SoC para comandos de voz y dictado local en ingles y suajili.
- Pipeline de post-procesado de audio a texto con marcas de tiempo: la salida JSON con timestamps por palabra permite alinear transcripciones con metadatos, busquedas o sistemas de analitica de audio.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, menor es mejor), evaluada con el normalizador de texto estandar de Whisper. Los valores se expresan en formato decimal segun la model card.

| Benchmark | Whisper small (244M) | Whisper large-v3-turbo (809M) | Omnilingual CTC-1B (1B) | Nano-Edge-ASR-10M (9,72M + LM) |
|---|---:|---:|---:|---:|
| LibriSpeech dev-clean / test-clean (EN) | 0,036 / — | 0,020 / — | — | 0,108 / 0,103 (CER 0,041) |
| LibriSpeech dev-other / test-other (EN) | — | — | — | 0,216 / 0,218 |
| AMI test (reuniones en campo lejano, EN) | — | — | — | 0,354 (greedy 0,417) |
| People's Speech test (ingles conversacional) | — | — | — | 0,392 (greedy 0,440) |
| FLEURS Swahili dev | 0,761 | 0,346 | — | 0,209 (CER 0,082) |
| Kenyan News held-out | 0,893 | 0,461 | — | 0,217 (CER 0,101) |
| KenSpeech dev | 0,886 | 0,450 | — | 0,311 (CER 0,134) |
| Kenyan Conv. held-out (dev) | — | — | — | 0,421 (greedy 0,483) |
| Live Conv. 1-Spk (77 s) | 1,010 | 0,533 | 0,447 | 0,438 (CER 0,219) |
| Live Far-Field 2-Spk (223 s) | — | 0,880 | 0,632 | 0,564 (CER 0,392) |

Segun la model card, el modelo supera a Whisper large-v3-turbo en todos los benchmarks kenianos evaluados (13,7 puntos en FLEURS Swahili, 24,4 en noticias kenianas, 13,9 en KenSpeech y entre 9,5 y 31,6 en conversaciones y cambios de codigo en campo lejano) y supera a Omnilingual CTC-1B en los dos conjuntos conversacionales en vivo. En ingles estandar queda por detras de Whisper small y large-v3-turbo en LibriSpeech.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo INT8 ocupa 12,02 MB y el FP32 39,2 MB, por lo que cabe en memoria de cualquier dispositivo.
- GPU recomendadas: no necesarias. Funciona en CPU de un solo hilo.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) y en hardware embebido; el despliegue objetivo es CPU.
- Opciones de despliegue: ONNX Runtime (INT8 o FP32), PyTorch (checkpoint .pt), scripts de inferencia incluidos en el repositorio; el modelo de lenguaje KenLM se usa con pyctcdecode y kenlm.
- Latencia y throughput: 0,00289 RTF (346x mas rapido que tiempo real) en un solo hilo de CPU con INT8; el modelo de puntuacion anade menos de 1 ms en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS Swahili | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Nano-Edge-ASR-10M | 9,92 M | no disponible | 0,209 | 0,103 | Apache-2.0 | Hugging Face (ONNX/PyTorch) |
| Whisper large-v3-turbo | 809 M | 30 s de audio | 0,346 | 0,020 (dev-clean) | MIT (modelo OpenAI) | Hugging Face / OpenAI |
| Whisper small | 244 M | 30 s de audio | 0,761 | 0,036 (dev-clean) | MIT (modelo OpenAI) | Hugging Face / OpenAI |
| Omnilingual CTC-1B | 1 B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa muestra el compromiso del modelo: pierde frente a Whisper en ingles estandar de lectura, pero gana ampliamente en suajili y habla keniana con una fraccion minima de los parametros y sin GPU.

## Limitaciones y advertencias

- El WER en ingles estandar (10,3% en LibriSpeech test-clean) es claramente superior al de Whisper small y large-v3-turbo; no es la mejor opcion para transcripcion de ingles de alta precision.
- El rendimiento en habla conversacional y en campo lejano es notablemente peor que en lectura (39,2% en People's Speech, 56,4% en conversacion en campo lejano a dos hablantes).
- Solo cubre ingles y suajili (incluido sheng); no soporta otros idiomas.
- No se detalla la composicion del dataset de entrenamiento ni los sesgos conocidos; al estar centrado en habla keniana, puede tener sesgos hacia ese contexto y acentos.
- Riesgo de alucinacion y errores en condiciones de ruido, acentos no vistos o audio de baja calidad, comun en modelos CTC pequenos.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias explicitas de produccion; conviene validar en el dominio objetivo.
- El modelo de lenguaje KenLM ocupa 138 MB, mucho mas que la red neuronal, lo que puede dominar el espacio en dispositivos muy restringidos si se usa decodificacion por haz.
- No es un modelo generativo: no admite instrucciones, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/drmhse/nano-edge-asr-10M
- Modelo TTS complementario: https://huggingface.co/drmhse/nano-edge-tts-standalone
- Paper tecnico: incluido en el repositorio como paper/paper.pdf (no se proporciona URL externa)
- Repositorio de codigo: incluido en el repositorio como code/ (no se proporciona URL externa)
- Cita BibTeX: chumba2026nanoedgeasr (segun la model card)
