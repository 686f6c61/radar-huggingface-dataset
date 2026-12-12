# ampixa/sanoasr

## Resumen

sanoASR es una familia de dos reconocedores de voz en inglés de tamano extremadamente reducido desarrollados por Ampixa Labs. Se trata de transductores Zipformer causales (streaming) construidos a partir de la receta de icefall para LibriSpeech, reducidos a dos variantes: sanoASR-5M con 5.541.191 par\u00e1metros (6,7 MB en int8) y sanoASR-2M con 1.985.689 par\u00e1metros (2,6 MB en int8). El modelo escribe texto mientras se habla, en fragmentos de 320 ms, y tras finalizar la locuci\u00f3n una segunda pasada sobre la emisi\u00f3n completa corrige errores.

La relevancia del modelo radica en su despliegue: funciona en CPU, en una pestana del navegador (v\u00eda WebAssembly) o en un tel\u00e9fono, sin GPU ni servidor, y con audio que nunca abandona el dispositivo. Est\u00e1 entrenado exclusivamente con LibriSpeech 960 h y comparte el vocabulario BPE de 500 piezas del modelo p\u00fablico icefall 6M LibriSpeech+GigaSpeech.

Es un modelo especializado en habla de audiolibros en inglés, no un ASR de prop\u00f3sito general. Su inter\u00e9s para desarrolladores e investigadores es el de un caso extremo de eficiencia: qu\u00e9 calidad se puede obtener con menos de 6M de par\u00e1metros y decodificaci\u00f3n greedy sin modelo de lenguaje.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Zipformer causal (streaming) con transductor RNN-T |
| Par\u00e1metros totales | 5.541.191 (sanoASR-5M) / 1.985.689 (sanoASR-2M) |
| Par\u00e1metros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentos de 320 ms con 128 tramas de contexto izquierdo |
| Tipos de cuantizaci\u00f3n | int8 (formato .rtw) y fp32 (formato .rtw) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | .rtw (int8 y fp32), checkpoint PyTorch de icefall (.pt) |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer causal de icefall (commit `f3353b77`), con seis stacks de capas. En sanoASR-5M cada stack tiene 2 capas con dimensiones de encoder 96,128,128,128,128,96 y dimensiones feed-forward 256,256,384,384,256,256; el decoder y el joiner tienen dimensi\u00f3n 192. En sanoASR-2M cada stack tiene 1 capa con dimensiones 80,96,96,96,96,80 y feed-forward 160,192,256,256,192,160; decoder y joiner de 160. La entrada es log-mel de 80 bins a 100 Hz y la salida son 25 tramas por segundo, con una red de predicci\u00f3n stateless de 2 tokens y vocabulario BPE de 500 piezas. El coste computacional es de 214 M multiply-adds por segundo de audio en el 5M y 170 M en el 2M (convoluci\u00f3n y lineal, atenci\u00f3n excluida).

El entrenamiento se realiz\u00f3 solo con LibriSpeech 960 h, sin perturbaci\u00f3n de velocidad, sin aumento de ruido y sin destilaci\u00f3n. Se us\u00f3 p\u00e9rdida RNN-T podada, SpecAugment, 30 \u00e9pocas en una RTX 4090 (16-17 GPU-horas por modelo), semilla 42 y promedio de pesos de las \u00e9pocas 21-30. El entrenamiento con tamanos de fragmento aleatorios permite que el checkpoint PyTorch haga streaming a otras latencias (por ejemplo, 640 ms).

## Capacidades

- Reconocimiento de voz en streaming en inglés con salida cada 320 ms.
- Segunda pasada sobre la emisi\u00f3n completa que reduce el WER (de 6,72 a 4,98 en dev-clean para el 5M).
- Decodificaci\u00f3n greedy sin modelo de lenguaje.
- Ejecuci\u00f3n en CPU, en navegador v\u00eda WebAssembly (runtime ratna-rt de ~110 KB) y en tel\u00e9fono.
- Procesamiento local: el audio no sale del dispositivo.
- No soporta tool calling, agentes, visi\u00f3n, audio de entrada m\u00e1s all\u00e1 del ASR ni modo de razonamiento.
- No genera puntuaci\u00f3n ni may\u00fasculas.

## Casos de uso

- Dictado en el navegador: el modelo se ejecuta con WebAssembly y permite transcribir en tiempo real sin enviar audio a un servidor, adecuado para aplicaciones de notas o formularios con requisitos de privacidad.
- Subtitulado local de audiolibros y p\u00f3dcasts en inglés: su entrenamiento con LibriSpeech lo hace especialmente adecuado para voz le\u00edda y limpia, con la segunda pasada mejorando la calidad final.
- Asistentes de voz en movilidad: al ocupar 2,6 MB en int8 (variante 2M) y funcionar en CPU, puede integrarse en aplicaciones m\u00f3viles con latencia de tiempo real.
- Transcripci\u00f3n en dispositivos con recursos limitados: el bajo coste de 170-214 M multiply-adds por segundo de audio permite ejecuci\u00f3n en hardware modesto.
- Preprocesado de corpus de voz: para generar transcripciones preliminares de audio de audiolibros antes de una revisi\u00f3n humana o de un modelo mayor.
- Educaci\u00f3n e investigaci\u00f3n: como referencia reproducible de ASR streaming extremadamente pequeno, con receta de entrenamiento y checkpoints p\u00fablicos para experimentos de eficiencia.
- Demos interactivas en p\u00e1ginas web: el Space de demostraci\u00f3n muestra la integraci\u00f3n del runtime WebAssembly con los pesos .rtw.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER sobre los conjuntos completos de LibriSpeech dev, pesos int8, decodificaci\u00f3n greedy, sin modelo de lenguaje, medidos con el runtime ratna-rt):

| Modelo | Conjunto | Streaming 320 ms | Segunda pasada |
|---|---|---|---|
| sanoASR-5M | LibriSpeech dev-clean | 6,72 % | 4,98 % |
| sanoASR-5M | LibriSpeech dev-other | 16,11 % | 12,01 % |
| sanoASR-2M | LibriSpeech dev-clean | 11,29 % | 8,89 % |
| sanoASR-2M | LibriSpeech dev-other | 23,47 % | 19,08 % |

La build WebAssembly ofrece resultados dentro de 0,05 puntos en dev-clean (5M: 6,71 % / 4,98 %; 2M: 11,34 % / 8,88 %). Con decodificaci\u00f3n greedy de icefall en PyTorch, el 5M obtiene 6,60 / 16,10 a 320 ms y 5,90 / 14,76 a 640 ms; el 2M, 11,15 / 23,63 y 10,19 / 21,95. No se puntu\u00f3 el conjunto de test de LibriSpeech.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo corre en CPU. Los pesos ocupan 6,7 MB (5M int8) y 2,6 MB (2M int8); en fp32, 22,3 MB y 8,0 MB respectivamente.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realiz\u00f3 en una RTX 4090.
- Cabe en cualquier GPU de consumo y en CPU, tel\u00e9fono y navegador; no hay tiempos medidos en microcontrolador.
- Opciones de despliegue: runtime ratna-rt (C y WebAssembly), checkpoint PyTorch con icefall (`streaming_decode.py --chunk-size 16 --left-context-frames 128`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: streaming en tiempo real en navegador y CPU de tel\u00e9fono seg\u00fan el autor; no se publican cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto / streaming | WER dev-clean / dev-other | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanoASR-5M | 5,54 M | 320 ms, contexto izquierdo 128 tramas | 6,72 / 16,11 (streaming); 4,98 / 12,01 (segunda pasada) | Apache-2.0 | Hugging Face |
| sanoASR-2M | 1,99 M | 320 ms, contexto izquierdo 128 tramas | 11,29 / 23,47; 8,89 / 19,08 | Apache-2.0 | Hugging Face |
| Modelo icefall 6M LibriSpeech+GigaSpeech | ~6 M | streaming icefall | no disponible en la informaci\u00f3n proporcionada | no disponible | icefall |

No se dispone de datos de benchmarks de otros modelos comparables en la informaci\u00f3n proporcionada.

## Limitaciones y advertencias

- Solo reconoce inglés de audiolibros: el habla conversacional, con acento, ruidosa o de campo lejano empeora mucho; el modelo 2M obtiene un 40 % de WER en VoxPopuli (habla del Parlamento Europeo).
- No genera puntuaci\u00f3n ni may\u00fasculas, y no usa modelo de lenguaje.
- Un solo seed y evaluaci\u00f3n solo en dev de LibriSpeech; no se puntu\u00f3 el conjunto de test.
- No hay tiempos medidos en microcontrolador; el rendimiento en tiempo real se ha verificado en navegador y CPU de tel\u00e9fono.
- Riesgo de alucinaci\u00f3n y errores en condiciones ac\u00fasticas distintas a las del entrenamiento; la segunda pasada mitiga parte de los errores pero no los elimina.
- Licencia Apache-2.0 para pesos y c\u00f3digo, lo que permite uso comercial; verificar los t\u00e9rminos de LibriSpeech como dataset de entrenamiento.
- Para producci\u00f3n en dominios distintos al habla le\u00edda en inglés, se recomienda evaluar el WER en datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/sanoasr
- Demo Space (WebAssembly): https://huggingface.co/spaces/ampixa/sanoasr-demo
- Art\u00edculo del autor: https://ampixa.com/blog/conformer-vs-zipformer-vs-zapformer-at-2m/
- Paper de Zipformer: https://arxiv.org/abs/2310.11230
- Receta icefall de Zipformer: https://github.com/k2-fsa/icefall/tree/f3353b772b0f8f4c7b0c74dc091ebbb0f2d417bf/egs/librispeech/ASR/zipformer
- Dataset LibriSpeech: https://www.openslr.org/12
- V\u00eddeo de demostraci\u00f3n: https://huggingface.co/ampixa/sanoasr/resolve/main/media/sanoasr-16x9.mp4
