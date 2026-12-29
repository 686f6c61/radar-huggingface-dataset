# laurelthejas/state-space-models-speech-recognition

## Resumen

Repositorio de pesos entrenados desde cero para tareas de reconocimiento de voz en ingles basados en modelos de espacio de estados (SSM, *state space models*): segmentacion de palabras clave (*keyword spotting*) y transcripcion de voz a texto. Lo publica el desarrollador independiente laurelthejas en Hugging Face y el codigo de inferencia (no incluido en el repo) esta en GitHub.

Incluye seis checkpoints diferenciados: un sistema de voz a texto orientado a subpalabras (BPE) de 26,6 M de parametros (version 2, entrenada sobre 961 horas de LibriSpeech), un modelo de lenguaje Mamba-2 a nivel de subpalabras de 10,0 M, dos clasificadores de palabras clave de 1,21 M (S4D) y 1,33 M (Mamba-2) sobre Speech Commands v0.02, y una version 1 caracter a caracter de 6,92 M con su modelo de lenguaje de 3,34 M. Todo se entreno con PyTorch sin pesos preentrenados, en GPUs T4 gratuitas (Kaggle y Google Colab).

Su relevancia radica en mostrar que arquitecturas SSM recientes (S4D y Mamba-2) pueden competir en reconocimiento de voz con decodificacion CTC y modelos de lenguaje externos usando muy pocos parametros (26,6 M para el modelo acustico principal), lo que permite inferencia en CPU o GPUs de consumo y sirve como referencia reproducible de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM: Mamba-2-style (voz a texto v2, LM v2, KWS Mamba-2, voz a texto v1 y LM v1) y S4D (KWS) |
| Parametros totales | 26,6 M (voz a texto v2), 10,0 M (LM v2), 1,21 M (KWS S4D), 1,33 M (KWS Mamba-2), 6,92 M (voz a texto v1), 3,34 M (LM v1) |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | Hasta ~30 segundos de audio por pasada en v2; clips de 1 segundo en los modelos de palabras clave. No es un contexto de texto en tokens |
| Tipos de cuantizacion | no disponible (pesos en float; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, con configuracion en JSON (config.json y v2/config.json) y checksums SHA256 |
| Libreria | PyTorch (torch, numpy, safetensors, tokenizers para v2) |
| Tamano del repositorio | 0,2 GB |
| Pipeline de Hugging Face | automatic-speech-recognition |
| Datasets de entrenamiento | google/speech_commands, openslr/librispeech_asr, ademas de texto de libros de dominio publico para los LM |
| Metricas evaluadas | accuracy, CER, WER |
| Encoding del modelo v2 | BPE con 1.000 subpalabras (marcador ▁ de inicio de palabra) |

## Arquitectura y entrenamiento

Todos los modelos usan redes neuronales de espacio de estados entrenadas desde cero en PyTorch. El modelo acustico de la version 2 es un SSM estilo Mamba-2 de 26,6 M de parametros, entrenado sobre las tres particiones de entrenamiento de LibriSpeech (961 horas, 2.338 hablantes) durante 9,1 horas en dos GPUs T4 en Kaggle. Emite subpalabras BPE (1.000 piezas) y se decodifica con CTC, combinando en la decodificacion final: busqueda por haz que retiene 16 candidatos, una lista de 200.000 palabras y un modelo de lenguaje Mamba-2 a nivel de subpalabras de 10,0 M entrenado durante 3,5 horas sobre 40,4 millones de frases de libros de dominio publico. El peso del LM en la decodificacion se ajusto sobre dev-clean.

La version 1 (6,92 M, caracter a caracter) se entreno sobre train-clean-100 (100,7 horas, 251 hablantes) y su LM de 3,34 M sobre 305 millones de caracteres de libros de dominio publico (45 minutos de entrenamiento). Los modelos de palabras clave, de 1 y 1,33 M de parametros (S4D y Mamba-2 respectivamente), se entrenaron en una T4 en Google Colab sobre Speech Commands v0.02 y clasifican 35 palabras. No se documenta el uso de RLHF ni de DPO; el entrenamiento es supervisado con funcion CTC en la parte acustica y de lenguaje causal en los LM.

## Capacidades

- Reconocimiento automatico de voz en ingles con CTC para audio mono a 16 kHz, con valores entre -1 y 1.
- Transcripcion por subpalabras BPE (v2) y por caracteres (v1), adaptandose a piezas de palabra de hasta ~30 segundos.
- Decodificacion asistida por busqueda por haz con restriccion a un lexico de 200.000 palabras y reranking por modelo de lenguaje Mamba-2.
- Clasificacion de palabras clave (*keyword spotting*) sobre clips de 1 segundo con 35 clases (Speech Commands v0.02).
- Modelos de lenguaje propios en dos granularidades (subpalabras y caracteres) entrenados especificamente para corregir la salida del modelo acustico.
- Adecuado para *voice activity*-independiente? no disponible; no se documentan capacidades de puntuacion, diarizacion ni deteccion de hablante.
- No soporta tool calling, agentes, vision ni audio de entrada en streaming con estado persistente documentado.

## Casos de uso

- Transcripcion de notas y dictados en ingles en GPUs de consumo o CPU: con 26,6 M de parametros, el modelo v2 puede transcribir fragmentos de hasta 30 segundos y aplicar la lista de palabras y el LM para obtener CER del 2,9 % en test-clean.
- Dispositivos de borde con palabra clave: los clasificadores de 1,2-1,3 M parametros (S4D y Mamba-2) con 95,5-96,3 % de precision sobre 35 palabras permiten detectar comandos locales en microcontroladores o Raspberry Pi con coste computacional minimo.
- Investigacion reproducible de SSMs: el repositorio incluye configuracion, pesos y scripts de entrenamiento que permiten reproducir resultados de Mamba-2 y S4D en libros; util para estudiar el impacto de LM y busqueda por haz en la decodificacion CTC.
- Prototipos de asistentia por voz *offline* en ingles: combinando el reconocimiento acustico v2 con la lista de 200.000 palabras, se puede construir un asistente que solo reconoce vocabulario valido, reduciendo falsos positivos en frases fuera de dominio.
- Linea base de comparacion para tareas de reconocimiento de voz: utilidad para comparar modelos ligeros de SSM frente a transformadores (Whisper, Wav2Vec2) en terminos de parametros y WER.
- Evaluacion de tecnicas de decodificacion: el paquete permite comparar decodificacion *greedy* (9,7 % WER) frente a busqueda por haz con LM (5,6 % WER) con los mismos pesos, util para diseno de sistemas ASR.
- Filtrado de palabras clave en grabaciones largas: encadenando el detector de palabras clave y el transcribed v2 se pueden indexar audios de reuniones en ingles con un coste total muy bajo.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Tarea | Conjunto | Metrica | Resultado |
|---|---|---|---|
| Voz a texto v2 (greedy) | LibriSpeech test-clean | CER / WER | 3,7 % / 9,7 % |
| Voz a texto v2 (beam + lista) | LibriSpeech test-clean | CER / WER | 3,3 % / 8,4 % |
| Voz a texto v2 (beam + lista + LM) | LibriSpeech test-clean | CER / WER | 2,9 % / 5,6 % |
| Voz a texto v2 (greedy) | LibriSpeech test-other | CER / WER | 10,7 % / 22,7 % |
| Voz a texto v2 (beam + lista + LM) | LibriSpeech test-other | CER / WER | 9,4 % / 14,8 % |
| Voz a texto v1 (con LM) | LibriSpeech test-clean | CER / WER | 5,4 % / 13,5 % |
| Keyword spotting S4D (1,21 M) | Speech Commands v0.02 test | accuracy | 95,5 % |
| Keyword spotting Mamba-2 (1,33 M) | Speech Commands v0.02 test | accuracy | 96,3 % |

No se publican resultados de MMLU, HumanEval ni GSM8K (no son tareas de este modelo). Los resultados comparativos con otros ASR (Whisper, Wav2Vec2) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 26,6 M de parametros (v2) y 10 M (LM), el consumo en fp32 es del orden de ~150 MB, compatible con cualquier GPU o CPU moderna.
- GPU recomendadas: entrenamiento en T4 (documentado en Kaggle y Colab); inferencia viable en GTX 1660, RTX 3050/3060, RTX 4090, A100 o incluso CPU.
- Cabe en GPU de consumo: si, cualquier GPU con 1-2 GB de VRAM libre. No requiere GPU para la version de palabras clave (1,2 M) ni para el modelo v1 (6,9 M).
- Opciones de despliegue: PyTorch puro con los scripts `ssm_speech.py`, `ssm_language_model.py` y `v2/ssm_speech_v2.py` del repositorio de GitHub; el autor menciona una aplicacion Streamlit. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son modelos de audio, no de texto generativo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER en LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (voz a texto v2 + LM) | 26,6 M + 10,0 M | ~30 s de audio | 5,6 % | MIT | Hugging Face + GitHub |
| whisper-tiny (OpenAI) | ~39 M | 30 s de audio | ~7,6 % (referencia publica) | MIT | Disponible |
| Vosk small / Kaldi small (modelo generico) | ~20-50 M | variable | ~10-15 % (referencia publica) | Apache 2.0 / varias | Disponible |
| Wav2Vec2-base (Hugging Face) | ~95 M | 30 s de audio | ~4-5 % con LM | MIT / Apache 2.0 | Disponible |

Nota: las cifras de modelos de terceros son referencias publicas aproximadas y no provienen de la informacion proporcionada; la comparativa se da a modo orientativo. Los modelos de palabras clave de este repo (1,2-1,3 M) no tienen comparables directos en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El modelo acustico v2 esta disenado para fragmentos de hasta ~30 segundos; audios mas largos requieren segmentacion externa.
- No incluye el codigo de inferencia en el repositorio de Hugging Face: los pesos requieren los modulos del repositorio de GitHub (`ssm_speech.py`, `ssm_language_model.py`, `v2/ssm_speech_v2.py`) y las dependencias `torch`, `numpy`, `safetensors` y `tokenizers`.
- Audio de entrada con requisitos estrictos: mono, 16 kHz, rango [-1, 1]. Sin el preprocesado adecuado los resultados degradan.
- La decodificacion con lista y LM esta ajustada a 200.000 palabras y optimizada para libros (dominio de LibriSpeech); en dominios tecnicos o nombres propios puede forzar sustituciones erroneas.
- Riesgo de alucinacion en transcripcion: como todo sistema CTC con LM y restriccion lexica, puede emitir palabras plausibles ausentes del audio, especialmente con ruido.
- Los modelos de palabras clave solo reconocen 35 palabras y ventanas de 1 segundo; no sirven para comandos fuera de ese vocabulario.
- Licencia MIT permitida para uso comercial, pero sin garantias y sin soporte; los datasets de entrenamiento (Speech Commands v0.02 y LibriSpeech) tienen sus propias licencias de uso que deben revisarse.
- El repositorio tiene pocas descargas (102) y 1 like; no hay evidencia de validacion comunitaria extensa ni de mantenimiento continuado.
- No se documentan estudios de sesgo demografico; el WER en test-other (9,4 % con LM) sugiere una degradacion notable con hablantes y grabaciones mas dificiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laurelthejas/state-space-models-speech-recognition
- Repositorio de codigo y notebooks: https://github.com/laurelthejas/state-space-models-speech-recognition
- LibriSpeech: https://www.openslr.org/12
- Articulo de Speech Commands: https://arxiv.org/abs/1804.03209
- S4 (articulos de referencia citados en los tags del repo): https://arxiv.org/abs/1408.2873 y https://arxiv.org/abs/1503.03535
- Lista de palabras (v2/words.txt) y configuraciones incluidas en el mismo repositorio de Hugging Face.
