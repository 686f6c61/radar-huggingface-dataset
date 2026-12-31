# 1c99/nemotron-asr-p150

## Resumen

`1c99/nemotron-asr-p150` es un repositorio de código y artefactos de validación, no un modelo de pesos: permite ejecutar el modelo de reconocimiento automático del habla en streaming `nvidia/nemotron-3.5-asr-streaming-0.6b` (revisión `ea30d66d`) sobre una única tarjeta Tenstorrent Blackhole p150a mediante la pila TTNN/tt-metal. Lo publica el usuario 1c99 y es explícitamente no oficial: no está afiliado ni respaldado por Tenstorrent ni por NVIDIA.

El modelo subyacente es un ASR en streaming cache-aware con decodificador RNN-T y 0,6 mil millones de parámetros. La implementación divide el trabajo: en la tarjeta se ejecutan el subsampling causal, los 24 bloques conformer con sus cachés de atención y convolución, la fusión del prompt de idioma, la red de predicción LSTM y el joint RNN-T; en el host quedan el front end de audio (el extractor de características de Transformers), los argmax y el detokenizador. Soporta dos modos de lookahead: 3 (chunks de 320 ms) y 13 (chunks de 1.120 ms).

Su relevancia es acotada pero concreta: demuestra ASR en streaming de baja latencia sobre aceleradores no convencionales (Tenstorrent Blackhole) y publica resultados reproducibles de comprobaciones de idioma e inglés con FLEURS y LibriSpeech. Los pesos no se incluyen en el repositorio; el script de descarga los obtiene del repositorio de NVIDIA y verifica su sha256. La licencia del código es Apache-2.0, mientras que el modelo original se distribuye bajo OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer conformer cache-aware con decodificador RNN-T (subsampling causal, 24 bloques conformer, red de prediccion LSTM, joint RNN-T) |
| Parametros totales | 0,6 mil millones (segun nombre del modelo base `nemotron-3.5-asr-streaming-0.6b`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; en streaming opera por chunks de 320 ms (lookahead 3) y 1.120 ms (lookahead 13) |
| Tipos de cuantizacion | no disponible; las pruebas comparan fp32 y bfloat16 en CPU frente a la tarjeta |
| Idiomas soportados | no disponible de forma exhaustiva; las comprobaciones cubren ingles (LibriSpeech), coreano, japones, espanol (es_419) y aleman (FLEURS) |
| Licencia | Codigo: Apache-2.0. Modelo base: OpenMDW-1.1 |
| Formato de pesos | no disponible en el repositorio; descarga desde el repositorio de NVIDIA con verificacion sha256 |

## Arquitectura y entrenamiento

El modelo base es un ASR cache-aware en streaming: un encoder conformer con subsampling causal y 24 bloques, cada uno con caché de atención y de convolución, acoplado a un decodificador RNN-T formado por una red de predicción LSTM y un joint. El port a Tenstorrent mantiene en la tarjeta Blackhole p150a el subsampling, los bloques conformer con sus cachés, la fusión del prompt de idioma, la LSTM y el joint; el front end de audio, los argmax y la detokenización se ejecutan en el host con el extractor de características de Transformers. El procesamiento admite un único flujo de audio simultáneo, sin servidor.

Los datos de entrenamiento del modelo base no están detallados en la información disponible; la model card original de NVIDIA no se reproduce aquí. La ficha indica que FLEURS forma parte de los datos de entrenamiento del modelo, sin especificar el split. Las comprobaciones de este port usan LibriSpeech (Panayotov et al., ICASSP 2015) y FLEURS (Conneau et al., arXiv:2205.12446), ambos bajo CC BY 4.0; no se incluye audio en el repositorio, solo transcripciones de referencia en `eval/`. Partes del código están adaptadas del port de Parakeet de tt-metal, segun el fichero NOTICE.

## Capacidades

- Reconocimiento automático del habla en streaming con dos latencias configurables: lookahead 3 (320 ms por chunk) y lookahead 13 (1.120 ms por chunk).
- Deteccion y etiquetado de idioma mediante fusion del prompt de idioma dentro del modelo (las pruebas comprueban cinco filas de etiqueta de idioma).
- Decodificacion RNN-T con red de prediccion LSTM y joint, apta para inferencia causal.
- Inferencia sobre una unica tarjeta Tenstorrent Blackhole p150a usando TTNN/tt-metal.
- Ejecucion en un solo flujo de audio, sin capacidad de servidor ni peticiones concurrentes.
- Capacidades de tool calling, agentes, vision, audio general o generacion de texto: no disponibles; el pipeline es exclusivamente `automatic-speech-recognition`.
- Modo thinking: no disponible.

## Casos de uso

- Prototipado de ASR en streaming sobre hardware Tenstorrent: permite evaluar el modelo de NVIDIA en una Blackhole p150a antes de decidir una migracion de infraestructura, con chunks de 320 ms o 1.120 ms segun la latencia objetivo.
- Investigacion en aceleradores no GPU: sirve como referencia reproducible para medir el reparto de trabajo entre tarjeta (conformer, LSTM, joint) y host (front end, argmax, detokenizador) en cargas de audio continuo.
- Transcripcion de baja latencia en entornos de laboratorio: con lookahead 3 el retardo por chunk es de 320 ms, adecuado para pruebas de subtitulado o dictado en tiempo real en un unico flujo.
- Comparacion de precisiones (fp32 frente a bfloat16) en CPU y tarjeta: las comprobaciones de ingles reportan WER identico en ambas precisiones y en la tarjeta (0,0395 con lookahead 3 y 0,0411 con lookahead 13), lo que permite calibrar expectativas antes de desplegar.
- Validacion multilingue preliminar: las pruebas sobre 32 clips de FLEURS (coreano, japones, espanol es_419 y aleman) sirven para comprobar el etiquetado de idioma en un pipeline de transcripcion; el lookahead 3 pasa 18 de 18 filas y el lookahead 13 falla 16 de 18.
- Integracion en pipelines de investigacion de voz: el código Apache-2.0 puede adaptarse dentro de proyectos internos de ASR, siempre que se respeten las licencias del modelo base (OpenMDW-1.1) y de los datos de evaluacion (CC BY 4.0).
- Verificacion de integridad de pesos en despliegues: el script de descarga comprueba el sha256 de cada fichero obtenido del repositorio de NVIDIA, util en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

| Prueba | Lookahead | Resultado | Detalle |
|---|---|---|---|
| Comprobacion de ingles (16 clips de LibriSpeech) | 3 y 13 | PASS, 14 de 14 filas | WER reportado: fp32 = bfloat16 = tarjeta = 0,0395 (lookahead 3) y 0,0411 (lookahead 13) |
| Comprobacion de idioma (32 clips de FLEURS: 8 de ko_kr, 8 de ja_jp, 8 de es_419, 8 de de_de) | 3 | PASS, 18 de 18 filas | Se juzgan cinco filas de etiqueta de idioma |
| Comprobacion de idioma (mismos 32 clips) | 13 | FAIL, 16 de 18 filas | Fallan `lang_miss` (agrupado, 1 de 32 clips) y `lang_miss_es_419` (1 de 8) en el clip `es_419-test-6187969749969606638`: fp32 y bfloat16 en CPU emiten la etiqueta es-ES y la tarjeta no emite ninguna; causa no investigada |

No se han publicado en la informacion disponible resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) ni datos de latencia o throughput mas alla de los tamanos de chunk.

## Requisitos de hardware

- Acelerador requerido: una Tenstorrent Blackhole p150a (un unico dispositivo), con la pila TTNN/tt-metal.
- VRAM o memoria en tarjeta: no disponible como cifra explicita; el modelo tiene 0,6 mil millones de parametros y el repositorio no indica requisitos minimos de memoria.
- GPU consumer: no aplica; la implementacion esta escrita para Tenstorrent, no para CUDA. Las comprobaciones de referencia se ejecutaron en CPU en fp32 y bfloat16.
- CPU: se usa para el front end de audio (extractor de caracteristicas de Transformers), los argmax y la detokenizacion.
- Concurrencia: un solo flujo de audio a la vez; no hay servidor incluido.
- Latencia: determinada por el tamano de chunk, 320 ms (lookahead 3) o 1.120 ms (lookahead 13); throughput medido no disponible.
- Opciones de despliegue: script de este repositorio sobre TTNN/tt-metal; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Los pesos se descargan del repositorio de NVIDIA con verificacion sha256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/nemotron-asr-p150` (port del nemotron-3.5-asr-streaming-0.6b) | 0,6 mil millones | 320 ms y 1.120 ms de chunk | WER 0,0395 y 0,0411 en LibriSpeech; fallo de etiqueta de idioma en lookahead 13 | Codigo Apache-2.0; modelo OpenMDW-1.1 | Pesos no incluidos; descarga desde NVIDIA |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (revision `ea30d66d`) | 0,6 mil millones | 320 ms y 1.120 ms de chunk | Mismo modelo base; resultados de referencia en CPU (fp32 y bfloat16) | OpenMDW-1.1 | Pesos en Hugging Face |
| Port de Parakeet en tt-metal | no disponible | no disponible | no disponible | no disponible (parte del codigo adaptada, ver NOTICE) | Repositorio tt-metal |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para comparar con otros modelos ASR de tamano equivalente.

## Limitaciones y advertencias

- Uso unicamente en investigacion y pruebas. No es un dispositivo medico y no debe emplearse para diagnostico ni tratamiento.
- No es oficial: no esta afiliado ni respaldado por Tenstorrent ni por NVIDIA.
- Comprobacion de idioma fallida con lookahead 13: 16 de 18 filas fallan. En el clip `es_419-test-6187969749969606638`, fp32 y bfloat16 en CPU emiten la etiqueta es-ES y la tarjeta no emite ninguna etiqueta; la causa no se ha investigado.
- No incluye pesos: la descarga depende del repositorio de NVIDIA y de la verificacion sha256, que puede fallar si cambian los ficheros.
- Un solo flujo de audio simultaneo y sin servidor: no es apto para cargas concurrentes tal cual.
- Cobertura de idiomas no documentada; solo se han comprobado ingles, coreano, japones, espanol (es_419) y aleman.
- Riesgo de alucinacion y errores de transcripcion no cuantificado fuera de LibriSpeech (WER 0,0395 y 0,0411).
- Licencia del modelo base OpenMDW-1.1, distinta de la Apache-2.0 del codigo; los datos de evaluacion (LibriSpeech y FLEURS) son CC BY 4.0 y se referencian en `eval/` solo como transcripciones.
- Documentacion escrita en ingles; no hay version en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/1c99/nemotron-asr-p150
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Repositorio de codigo y resultados: https://github.com/1c99/nemotron-asr-p150
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper FLEURS (arXiv:2205.12446): https://arxiv.org/abs/2205.12446
- Licencias y avisos: `LICENSES/OpenMDW-1.1.txt`, `LICENSES/ORIGIN-NOTICES.md`, `NOTICE` y `LICENSE` en el repositorio de GitHub
