# arbazsiddiqui/voxlock

## Resumen

VoxLock es un modelo de aislamiento de voz (voice isolation) de código abierto desarrollado por arbazsiddiqui. Su función es separar la voz del interlocutor principal (el llamante) del resto de voces presentes en una grabación o en un flujo de audio en tiempo real, de modo que el sistema de reconocimiento automático de voz (ASR) reciba únicamente la señal del hablante objetivo. A diferencia de un separador de fuentes genérico, VoxLock identifica por sí mismo al llamante a partir de una única señal de entrada: el audio de la llamada.

El modelo está basado en una arquitectura BSRNN (Band-Split RNN) ajustada a partir del extractor de hablante Wespeaker VoxCeleb ECAPA-TDNN512, con 27.258.122 parámetros, y se distribuye en formatos ONNX y safetensors, incluyendo una versión cuantizada en INT8. Su relevancia actual reside en que ofrece streaming en CPU con 24 ms de latencia algorítmica, lo que lo hace adecuado para agentes de voz, telefonía y centros de llamadas, y cuenta con integraciones directas para Pipecat y LiveKit, además de una compilación a WebAssembly.

Los resultados declarados por el autor sobre el benchmark de aislamiento de voz de Krisp (265 grabaciones reales) sitúan la tasa de error de palabra tras el aislamiento en 4,95 %, con 0,11 palabras de fondo filtradas por minuto, por delante de soluciones comerciales como Krisp VI 2.5 o ai-coustics Voice Focus 2.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BSRNN (Band-Split RNN), ajustada desde Wespeaker VoxCeleb ECAPA-TDNN512 |
| Parametros totales | 27.258.122 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming, no de texto) |
| Tipos de cuantizacion | INT8 (ONNX cuantizado), ademas de pesos en precision completa; se distribuye WebAssembly |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluida variante INT8) |

## Arquitectura y entrenamiento

VoxLock emplea una arquitectura BSRNN (Band-Split RNN) para la extraccion de hablante objetivo, construida mediante fine-tuning sobre el modelo Wespeaker/wespeaker-voxceleb-ecapa-tdnn512, que actua como representacion del hablante y permite identificar al llamante sin disponer de una grabacion de referencia por separado. La model card destaca tambien su caracter causal, necesario para el procesamiento en streaming con 24 ms de latencia algoritmica.

Los datos de entrenamiento declarados en la model card incluyen los conjuntos openslr/librispeech_asr y edinburghcstr/ami. No se detalla en la informacion disponible el numero total de horas de audio, la composicion completa del dataset ni si se aplicaron etapas de RLHF o DPO (tecnicas habituales en modelos de lenguaje, no aplicables directamente a un modelo de audio-a-audio de este tipo). La model card si indica que los resultados de AMI se midieron sobre ventanas reservadas (134 ventanas held-out) no usadas en entrenamiento, y que el punto de partida del ajuste fue el checkpoint causal de REAL-TSE.

## Capacidades

- Aislamiento de voz del llamante: extrae la voz objetivo a partir de una unica entrada de audio, sin necesidad de una muestra de referencia del hablante.
- Cancelacion y eliminacion de voces de fondo: suprime otras voces presentes en la sala antes de que lleguen al ASR.
- Extraccion de hablante objetivo (target-speaker extraction) y personalizacion de la mejora de voz.
- Procesamiento en streaming y en tiempo real, con latencia algoritmica de 24 ms.
- Inferencia en CPU mediante ONNX Runtime, incluida la variante cuantizada INT8.
- Ejecucion en navegador mediante compilacion a WebAssembly.
- Integraciones para agentes de voz con Pipecat (filtro) y LiveKit (plugin de LiveKit Agents).
- Orientado a telefonia, centros de llamadas y agentes de voz.
- Capacidades multilingues: no disponibles (el modelo esta etiquetado unicamente para ingles).

## Casos de uso

- Atencion al cliente automatizada: en un centro de llamadas, VoxLock se interpone entre la linea telefonica y el ASR para entregar solo la voz del cliente, reduciendo las transcripciones erroneas cuando el cliente habla desde un entorno con otras personas o television de fondo. Su baja latencia (24 ms) permite mantener conversaciones naturales.
- Agentes de voz en tiempo real: integrado como filtro en Pipecat o como plugin de LiveKit Agents, aisla al usuario antes de que la transcripcion llegue al LLM, lo que reduce las activaciones falsas por voces de fondo en asistentes domesticos o en movilidad.
- Telefonia y grabacion de llamadas: procesamiento en CPU sin GPU dedicada, adecuado para despliegues de bajo coste en servidores de telefonia o en el propio dispositivo, gracias a la variante ONNX INT8.
- Transcripcion de reuniones presenciales: en reuniones captadas con un microfono de auricular (caso AMI), VoxLock aisla la voz del portador del auricular frente al resto de participantes, mejorando la calidad de la transcripcion del hablante principal.
- Demos y prototipado en navegador: gracias a la build de WebAssembly, puede probarse y desplegarse en aplicaciones web sin backend de inferencia dedicado.
- Pipelines de mejora de audio para entrenamiento o evaluacion de ASR: el modelo puede usarse como etapa de preprocesado para limpiar audio ruidoso o multitono antes de alimentar modelos ASR (Parakeet, Whisper u otros).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, segun el model-index de la model card).

En el Krisp Voice Isolation Benchmark (265 grabaciones reales, transcripcion con Parakeet TDT 0.6B v2):

| Modelo | Acceso | WER (%) | Palabras de fondo filtradas/min |
|---|---|---|---|
| VoxLock | abierto | 4,95 | 0,11 |
| Krisp VI 2.5 Default | de pago | 5,30 | 1,52 |
| Krisp VI 2.5 Balanced | de pago | 5,32 | 2,02 |
| Krisp VI 2.5 HD | de pago | 5,79 | 2,74 |
| Krisp VI 2.5 Lite | de pago | 6,21 | 4,52 |
| ai-coustics Voice Focus 2.2 L | de pago | 6,84 | 0,66 |
| ai-coustics Voice Focus 2.2 S | de pago | 6,91 | 1,00 |
| Sanas Voice Isolation SE 1.0 | de pago | 9,38 | 13,76 |
| REAL-TSE causal | abierto | 9,81 | 13,73 |
| Hush | abierto | 12,09 | 19,58 |
| DeepFilterNet3 | abierto | 13,30 | 22,77 |
| TIGER | abierto | 14,72 | 37,24 |
| Sin procesado | - | 23,21 | 66,48 |
| SAM-Audio small (Meta) | abierto | 33,77 | 21,15 |
| ElevenLabs Voice Isolator (7 grabaciones) | de pago | 43,79 | 144,6 |

En AMI (reuniones reales no usadas en entrenamiento, 134 ventanas held-out, portador del auricular como llamante, transcripcion con Parakeet TDT 0.6B v3):

| Modelo | Acceso | WER (%) | Palabras de fondo filtradas/min |
|---|---|---|---|
| VoxLock | abierto | 10,12 | 2,12 |
| ai-coustics Voice Focus 2.2 S | de pago | 11,85 | 1,06 |
| ai-coustics Voice Focus 2.2 L | de pago | 12,13 | 1,72 |
| Sanas Voice Isolation SE 1.0 | de pago | 13,30 | 5,30 |
| TIGER | abierto | 22,84 | 36,85 |
| DeepFilterNet3 | abierto | 26,78 | 38,84 |
| Hush | abierto | 33,00 | 68,93 |
| Sin procesado | - | 33,03 | 78,34 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 27,26 M de parametros; en precision completa (FP32) supone aproximadamente 109 MB de pesos, y en INT8 alrededor de 27 MB, por lo que no requiere GPU dedicada.
- GPU recomendadas: ninguna en particular; el diseno esta orientado a CPU. Puede ejecutarse en cualquier GPU moderna si se desea, pero no es el escenario principal.
- GPU de consumo: cabe ampliamente en cualquier GPU de consumo (por ejemplo, RTX 3060 o RTX 4090) e incluso en dispositivos embebidos o moviles gracias a la variante WebAssembly.
- Opciones de despliegue: ONNX Runtime (incluida variante INT8), PyTorch, WebAssembly; integraciones oficiales con Pipecat y LiveKit; paquete Python en PyPI (voxlock).
- Latencia y throughput estimados: latencia algoritmica de 24 ms en streaming sobre CPU segun la model card; no se han publicado cifras de throughput (audio procesado por segundo) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Acceso | WER Krisp (%) | Palabras filtradas/min (Krisp) | Licencia | Estado |
|---|---|---|---|---|---|
| VoxLock | abierto | 4,95 | 0,11 | Apache-2.0 | disponible |
| REAL-TSE causal | abierto | 9,81 | 13,73 | no disponible | checkpoint de partida de VoxLock |
| DeepFilterNet3 | abierto | 13,30 | 22,77 | no disponible | disponible |
| TIGER | abierto | 14,72 | 37,24 | no disponible | disponible |
| SAM-Audio small (Meta) | abierto | 33,77 | 21,15 | no disponible | disponible |
| Krisp VI 2.5 (varias variantes) | de pago | 5,30-6,21 | 1,52-4,52 | comercial | disponible |
| ai-coustics Voice Focus 2.2 | de pago | 6,84-6,91 | 0,66-1,00 | comercial | disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; cabe esperar que el rendimiento dependa del idioma (solo ingles etiquetado) y de condiciones acusticas similares a las de los datos de entrenamiento (LibriSpeech y AMI).
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos de texto; el riesgo equivalente es la perdida de palabras del llamante (deletions) o la introduccion de artefactos en la voz aislada. La model card enlaza a un analisis completo de palabras perdidas, supresiones, inserciones e intervalos de confianza del 95 % en bench/results.
- Limitaciones de contexto o idioma: el modelo esta etiquetado unicamente para ingles; no se dispone de informacion sobre su comportamiento con otros idiomas. La evaluacion se realiza con transcripcion basada en modelos de habla inglesa (Parakeet).
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; debe revisarse el archivo LICENSE del repositorio para conocer los terminos exactos.
- Caveats para produccion: la latencia de 24 ms es una cifra algoritmica y no incluye el coste de I/O, codificacion de audio o red; los resultados de benchmark declarados estan marcados como no verificados en el model-index; la variante INT8 puede introducir degradacion adicional que no aparece cuantificada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/arbazsiddiqui/voxlock
- Paper: https://arxiv.org/abs/2610.40727
- Codigo: https://github.com/arbazsiddiqui/voxlock
- Paquete pip: https://pypi.org/project/voxlock/
- Demo en navegador: https://huggingface.co/spaces/arbazsiddiqui/voxlock
- Write-up del autor: https://arbazsiddiqui.me/voxlock
- Dataset Krisp Voice Isolation Benchmark: https://huggingface.co/datasets/Krisp-AI/VoiceIsolation-Benchmark-Dataset
- Modelo base: https://huggingface.co/Wespeaker/wespeaker-voxceleb-ecapa-tdnn512
