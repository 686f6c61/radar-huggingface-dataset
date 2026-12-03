# laurelthejas/state-space-models-speech-recognition

## Resumen

Este repositorio de Hugging Face, publicado por el autor laurelthejas, contiene los pesos entrenados de tres modelos de reconocimiento de voz basados en modelos de espacio de estados (SSM), no en transformers. Se trata de un estudio desde cero: los tres modelos se escribieron en PyTorch y se entrenaron en Google Colab sobre una única GPU T4, sin partir de ningún modelo de voz preentrenado. El repositorio incluye dos modelos de detección de palabras clave (keyword spotting) sobre el corpus Speech Commands y un modelo de reconocimiento de voz a texto (speech-to-text) sobre LibriSpeech.

La relevancia del proyecto es fundamentalmente didáctica y experimental: demuestra que arquitecturas SSM como S4D y variantes al estilo Mamba-2 pueden aplicarse a tareas de audio con un coste computacional mínimo. Los modelos de keyword spotting tienen 1,21M y 1,33M de parámetros, y el de transcripción 6,92M, varios órdenes de magnitud por debajo de los sistemas ASR convencionales. El contexto de audio admitido es de 1 segundo para los modelos de palabras clave y de hasta unos 30 segundos para el de transcripción.

Conviene subrayar que no es un modelo de propósito general ni un producto listo para producción: el propio autor lo describe como un estudio de SSM aplicados al habla, y recomienda Whisper o servicios en la nube para transcripción fiable en condiciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM: S4D (keyword spotting) y variante estilo Mamba-2 (keyword spotting y speech-to-text) |
| Parametros totales | 1,21M (keyword S4D), 1,33M (keyword Mamba-2), 6,92M (speech-to-text) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1 segundo de audio (keyword spotting); hasta ~30 segundos (speech-to-text) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión nativa; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere el código `ssm_speech.py` del repositorio de GitHub) |

## Arquitectura y entrenamiento

Los tres modelos son redes de espacio de estados. El modelo de keyword spotting S4D sigue la parametrización diagonal de modelos de espacio de estados de Gu et al. (NeurIPS 2022), con dimensión 256. Las otras dos variantes emplean una arquitectura al estilo Mamba-2, inspirada en el trabajo de Dao y Gu (ICML 2024) sobre dualidad estructurada entre transformers y SSM, con dimensión 128 para el keyword spotting y dimensión 256 con 8 capas para el speech-to-text. Los SSM procesan la señal de audio de forma secuencial manteniendo un estado de tamaño fijo, lo que evita la complejidad cuadrática de la atención.

El entrenamiento se realizó íntegramente desde cero en una GPU T4 de Google Colab, en menos de cuatro horas por modelo, sin modelos de voz preentrenados. Los modelos de keyword spotting se entrenaron sobre Speech Commands v0.02 (Warden, 2018), con 35 clases de palabras. El modelo de transcripción se entrenó sobre LibriSpeech train-clean-100 (100,7 horas, 251 hablantes) y utiliza Connectionist Temporal Classification (CTC) con decodificación greedy, sin modelo de lenguaje. No se documenta el uso de RLHF ni DPO, algo esperable en modelos de este tamaño y tarea.

## Capacidades

- Detección de palabras clave: clasifica 1 segundo de audio en una de 35 palabras del corpus Speech Commands.
- Reconocimiento de voz a texto: transcribe inglés letra a letra mediante CTC, hasta aproximadamente 30 segundos de audio.
- Procesamiento bidireccional del audio: los SSM leen cada grabación hacia delante y hacia atrás, por lo que responden tras finalizar la grabación.
- Entrada de audio mono a 16 kHz con valores normalizados entre −1 y 1.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking), visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Prototipado de wake words en dispositivos embebidos: el modelo de keyword spotting Mamba-2 (1,33M de parámetros) cabe holgadamente en microcontroladores y ofrece un 96,3% de accuracy sobre hablantes no vistos, adecuado para experimentos de activación por palabra en hardware de bajo consumo.
- Investigación educativa sobre SSM aplicados al audio: sirve como base reproducible para comparar S4D frente a Mamba-2 en tareas de clasificación de audio, con código y notebooks disponibles en el repositorio de GitHub.
- Benchmarking de arquitecturas secuenciales: permite medir el coste y la precisión de SSM frente a CNN o transformers en tareas de reconocimiento de voz de vocabulario limitado.
- Transcripción de audiolibros en inglés: el modelo de speech-to-text, entrenado sobre LibriSpeech, funciona mejor con habla leída y clara, por lo que puede emplearse en experimentos de transcripción de narraciones con acento neutro.
- Demostraciones interactivas con Streamlit: el repositorio incluye una aplicación Streamlit que permite probar los modelos en local sin infraestructura adicional.
- Validación de pipelines CTC: el modelo y la función `ctc_greedy_decode` sirven para probar implementaciones de decodificación CTC en proyectos de investigación.
- Enseñanza de procesamiento de audio con PyTorch: como los pesos y el código son pequeños y abiertos, resultan útiles en cursos y talleres para ilustrar el entrenamiento de SSM desde cero.

## Benchmarks y rendimiento

| Modelo | Tarea | Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|---|---|
| S4D (1,21M) | Keyword spotting (35 palabras) | Speech Commands v0.02 test, 11.005 grabaciones de hablantes no vistos | Accuracy | 95,5% |
| Mamba-2 (1,33M) | Keyword spotting (35 palabras) | Speech Commands v0.02 test, 11.005 grabaciones de hablantes no vistos | Accuracy | 96,3% |
| Mamba-2 (6,92M) | Speech-to-text | LibriSpeech test-clean, 2.620 grabaciones (5,4 h), 40 hablantes no vistos, decodificacion greedy sin LM | CER | 7,9% |
| Mamba-2 (6,92M) | Speech-to-text | LibriSpeech test-clean, mismas condiciones | WER | 24,9% |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en los tres casos, dado el tamaño de los modelos (entre 1,21M y 6,92M de parámetros).
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor los entrenó en una T4. Una RTX 4090 o una A100 quedan sobredimensionadas para la inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con `safetensors` y el módulo `ssm_speech.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; al ser modelos bidireccionales, requieren la grabación completa antes de responder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (S4D / Mamba-2) | 1,21M - 6,92M | 1 s (keyword) / ~30 s (ASR) | Keyword spotting y ASR en ingles | MIT | Hugging Face + GitHub |
| Whisper (OpenAI) | 39M - 1.550M | 30 s | ASR multilingue | MIT | Abierto |
| Wav2Vec 2.0 (Meta) | ~95M - 317M | variable | ASR | MIT / CC-BY-NC segun variante | Abierto |
| Speech Commands baseline (CNN) | ~0,5M - 1M | 1 s | Keyword spotting | variable | Referencia academica |

La comparación debe interpretarse con cautela: Whisper y Wav2Vec 2.0 se entrenaron sobre decenas o cientos de miles de horas de audio, mientras que este repositorio parte de 100,7 horas para el ASR y de Speech Commands para el keyword spotting. Los resultados no son directamente equiparables.

## Limitaciones y advertencias

- Los modelos de keyword spotting solo conocen las 35 palabras de Speech Commands y siempre devuelven una de ellas, incluso ante ruido o palabras desconocidas.
- El modelo de speech-to-text se entrenó con audiolibros leídos: funciona mejor con inglés claro y leído; el habla coloquial, los acentos marcados y el ruido degradan gravemente el resultado.
- El modelo deletrea por sonido sin diccionario, por lo que muchos errores son faltas de ortografía plausibles (por ejemplo, *fervant* por *fervent*). El propio autor documenta que *good morning everyone* grabado con un micrófono de portátil se transcribió como *s good moning yevreryon*.
- Los resultados publicados son cifras de mejor caso sobre conjuntos de test limpios; no reflejan condiciones reales de grabación.
- Al ser modelos bidireccionales, no permiten transcripción en streaming: responden únicamente tras finalizar la grabación.
- No hay datos publicados sobre sesgos demográficos, acentos o variedades dialectales más allá de la evaluación sobre hablantes no vistos de LibriSpeech y Speech Commands.
- Licencia MIT: permite uso comercial, pero los datos de entrenamiento (Speech Commands y LibriSpeech) están bajo CC BY 4.0, lo que exige atribución.
- No es adecuado para producción como ASR general; el autor recomienda explícitamente Whisper o servicios en la nube para aplicaciones que requieran transcripción fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laurelthejas/state-space-models-speech-recognition
- Repositorio de GitHub (código, notebooks y app Streamlit): https://github.com/laurelthejas/state-space-models-speech-recognition
- Paper S4D (Gu, Gupta, Goel, Ré, NeurIPS 2022): https://arxiv.org/abs/2206.11893
- Paper Mamba-2 (Dao y Gu, ICML 2024): https://arxiv.org/abs/2405.21060
- Speech Commands (Warden, 2018): https://arxiv.org/abs/1804.03209
- LibriSpeech (Panayotov et al., 2015): https://www.openslr.org/12
- Paper CTC (Graves et al., ICML 2006): https://www.cs.toronto.edu/~graves/icml_2006.pdf
- Dataset Speech Commands en Hugging Face: https://huggingface.co/datasets/google/speech_commands
- Dataset LibriSpeech en Hugging Face: https://huggingface.co/datasets/openslr/librispeech_asr
