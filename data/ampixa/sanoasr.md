# ampixa/sanoasr

## Resumen

sanoASR es un par de modelos de reconocimiento automático del habla (ASR) en inglés, de tamano extremadamente reducido, desarrollados por Ampixa Labs. Se trata de dos variantes de un transductor Zipformer causal (streaming) entrenado con la receta icefall sobre LibriSpeech 960 h: una de 5,54 millones de parametros (sanoASR-5M, fichero int8 de 6,7 MB) y otra de 1,99 millones (sanoASR-2M, 2,6 MB). El modelo escribe texto mientras se habla en fragmentos de 320 ms y, al finalizar el enunciado, una segunda pasada corrige los errores.

La relevancia del proyecto reside en su huella: ambos modelos caben en un navegador web (compilados a WebAssembly) o en una CPU sin GPU ni servidor, con un runtime propio (ratna-rt) de unos 110 KB. El modelo 5M alcanza un WER del 4,98 % en LibriSpeech dev-clean en segunda pasada y del 6,72 % en streaming a 320 ms, sin modelo de lenguaje. Es una propuesta orientada a ASR on-device y privacidad (el audio no sale del dispositivo).

El repositorio incluye pesos en formato .rtw (int8 y fp32) para ratna-rt, checkpoints PyTorch de icefall, vocabulario BPE de 500 piezas y hashes SHA-256. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer causal (streaming), receta icefall |
| Parametros totales | 5.541.191 (sanoASR-5M) / 1.985.689 (sanoASR-2M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto izquierdo de 128 frames; chunks de 320 ms (primer chunk ~470 ms por look-ahead del front-end) |
| Tipos de cuantizacion | int8 (.rtw) y fp32 (.rtw) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | .rtw (ratna-rt), checkpoint PyTorch (.pt) de icefall |
| Entrada | Log-mel de 80 bins a 100 Hz |
| Salida | 25 frames/s, vocabulario BPE de 500 piezas |
| Decoder / joiner dim | 192 (5M) / 160 (2M) |
| Multiply-adds por segundo de audio | 214 M (5M) / 170 M (2M) |

## Arquitectura y entrenamiento

sanoASR emplea un transductor Zipformer causal derivado de la receta `egs/librispeech/ASR/zipformer` de icefall (commit `f3353b77`). El encoder consta de 6 stacks: en el modelo 5M, 2 capas por stack con dimensiones 96, 128, 128, 128, 128, 96 y feed-forward 256, 256, 384, 384, 256, 256; en el 2M, 1 capa por stack con dimensiones 80, 96, 96, 96, 96, 80 y feed-forward 160, 192, 256, 256, 192, 160. El decoder es una red de prediccion sin estado de 2 tokens. El streaming usa chunks de 320 ms con 128 frames de contexto izquierdo.

El entrenamiento se realizo exclusivamente sobre LibriSpeech 960 h, sin perturbacion de velocidad, sin aumento de ruido y sin destilacion. Se uso perdida RNN-T podada, SpecAugment, 30 epocas en una unica RTX 4090 (unas 16-17 GPU-horas por modelo), semilla 42, y promediado de pesos de las epocas 21-30. El entrenamiento con tamanos de chunk aleatorios permite que el checkpoint PyTorch funcione en streaming con otras latencias (por ejemplo, 640 ms).

## Capacidades

- Reconocimiento de voz en ingles en modo streaming con baja latencia (chunks de 320 ms).
- Segunda pasada sobre el enunciado completo que reduce el WER una vez finalizada la locucion.
- Ejecucion en CPU y en navegador via WebAssembly (runtime ratna-rt de ~110 KB), sin GPU ni servidor.
- Vocabulario BPE de 500 piezas con decoder sin estado de 2 tokens.
- Decodificacion greedy sin modelo de lenguaje.
- No incluye puntuacion ni mayusculas.
- No soporta tool calling, agentes, vision ni audio de entrada mas alla del propio ASR.
- Multilingue: no; solo ingles.

## Casos de uso

- Dictado en el navegador: el modelo corre en WebAssembly dentro de la pestana, transcribe en tiempo real y el audio no abandona el dispositivo, lo que resulta adecuado para aplicaciones de privacidad estricta.
- Subtitulado en directo de contenido en ingles: los chunks de 320 ms y la segunda pasada permiten mostrar texto provisional y corregido al final de cada frase.
- Asistentes de voz embebidos en aplicaciones de escritorio: al necesitar solo CPU y unos 6,7 MB en int8, se integra en clientes ligeros sin dependencia de la nube.
- Transcripcion de audiolibros y podcasts en ingles: el dominio de entrenamiento (LibriSpeech, lectura de audiolibros) coincide con este caso, donde el WER es mas bajo (4,98 % en dev-clean en segunda pasada).
- Prototipado rapido de pipelines ASR: el checkpoint PyTorch de icefall permite evaluar y ajustar latencias (320 ms, 640 ms) antes de desplegar la version .rtw.
- Filtrado y busqueda de voz en dispositivos con recursos limitados: la huella de 2,6 MB del modelo 2M permite indexar fragmentos de audio en entornos sin GPU.
- Pruebas de concepto de ASR on-device en entornos web: el demo Space y el runtime WebAssembly sirven como base para integrar dictado en formularios o notas.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER, pesos int8, decodificacion greedy, sin modelo de lenguaje, runtime ratna-rt; LibriSpeech dev-clean con 2.703 enunciados y dev-other con 2.864):

| Modelo | Dataset | Streaming 320 ms | Segunda pasada |
|---|---|---|---|
| sanoASR-5M | LibriSpeech dev-clean | 6,72 % | 4,98 % |
| sanoASR-5M | LibriSpeech dev-other | 16,11 % | 12,01 % |
| sanoASR-2M | LibriSpeech dev-clean | 11,29 % | 8,89 % |
| sanoASR-2M | LibriSpeech dev-other | 23,47 % | 19,08 % |

El build WebAssembly reproduce resultados dentro de 0,05 puntos en dev-clean (5M: 6,71 % / 4,98 %; 2M: 11,34 % / 8,88 %). El autor tambien reporta WER de icefall en streaming greedy: 5M 6,60 / 16,10 a 320 ms y 5,90 / 14,76 a 640 ms; 2M 11,15 / 23,63 y 10,19 / 21,95. No se evaluo el test set de LibriSpeech.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU.
- GPU recomendadas: no aplica; el entrenamiento se hizo en una RTX 4090, pero la inferencia es CPU.
- Cabe en cualquier hardware de consumo: el fichero int8 pesa 6,7 MB (5M) o 2,6 MB (2M); el fp32, 22,3 MB y 8,0 MB respectivamente.
- Despliegue: runtime ratna-rt (navegador via WebAssembly o C) y checkpoint PyTorch via icefall (`streaming_decode.py --chunk-size 16 --left-context-frames 128`).
- Rendimiento: 5,6x tiempo real en un navegador de escritorio con un Intel i5-10400; no hay mediciones en telefono ni microcontrolador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER LibriSpeech dev-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanoASR-5M | 5,54 M | Streaming 320 ms, contexto izquierdo 128 frames | 6,72 % streaming / 4,98 % segunda pasada | Apache 2.0 | Hugging Face (ampixa/sanoasr) |
| sanoASR-2M | 1,99 M | Streaming 320 ms, contexto izquierdo 128 frames | 11,29 % streaming / 8,89 % segunda pasada | Apache 2.0 | Hugging Face (ampixa/sanoasr) |
| Modelo icefall 6M LibriSpeech+GigaSpeech (referencia citada) | ~6 M | Streaming | no disponible en la informacion | no disponible | icefall |
| Conformer vs Zipformer vs Zapformer a 2M | 2 M | Comparativa del blog del autor | no disponible en la informacion | no disponible | Blog de Ampixa |

## Limitaciones y advertencias

- Solo lectura de audiolibros en ingles: el habla conversacional, con acento, ruido o de campo lejano empeora notablemente; el modelo 2M alcanza un 40 % de WER en VoxPopuli (habla del Parlamento Europeo).
- Sin puntuacion ni mayusculas, y sin modelo de lenguaje.
- Un unico seed y evaluacion solo en dev-clean y dev-other; no se puntuo el test set de LibriSpeech.
- No probado en telefono ni microcontrolador; solo hay mediciones en navegador de escritorio.
- Riesgo de alucinacion y errores en palabras fuera de dominio no cuantificado en la informacion.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion y aviso de licencia; no hay clausulas adicionales reportadas.
- Para produccion: al carecer de LM y puntuacion, puede requerir postprocesado; la segunda pasada anade latencia hasta el final del enunciado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/sanoasr
- Demo Space: https://huggingface.co/spaces/ampixa/sanoasr-demo
- Playground de Ampixa: https://ampixa.com/playground/#/sanoasr
- Blog (Conformer vs Zipformer vs Zapformer at 2M): https://ampixa.com/blog/conformer-vs-zipformer-vs-zapformer-at-2m/
- Paper Zipformer: https://arxiv.org/abs/2310.11230
- Receta icefall: https://github.com/k2-fsa/icefall/tree/f3353b772b0f8f4c7b0c74dc091ebbb0f2d417bf/egs/librispeech/ASR/zipformer
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
