# laurelthejas/state-space-models-speech-recognition

## Resumen

El repositorio `laurelthejas/state-space-models-speech-recognition` agrupa cuatro modelos basados en modelos de espacio de estados (SSM) entrenados desde cero en PyTorch: dos para deteccion de palabras clave (keyword spotting), uno para reconocimiento de voz a texto y un modelo de lenguaje a nivel de caracter que corrige la salida del transcriptor. Todos los pesos se entrenaron en una unica GPU T4 de Google Colab en menos de cinco horas, sin usar modelos preentrenados, lo que lo convierte en un estudio reproducible de SSM aplicados al habla mas que en un sistema listo para produccion.

Los dos modelos de keyword spotting (S4D de 1,21M de parametros y Mamba-2 de 1,33M) clasifican un segundo de audio en una de las 35 palabras de Speech Commands v0.02, alcanzando 95,5% y 96,3% de accuracy respectivamente sobre hablantes no vistos. El modelo de voz a texto (Mamba-2 de 6,92M) transcribe audio ingles letra a letra con CTC, logrando un 7,9% de CER y un 24,9% de WER en LibriSpeech test-clean; al combinarlo con el modelo de lenguaje de 3,34M mediante beam search, las cifras bajan a 5,4% CER y 13,5% WER.

Su relevancia es doble: por un lado demuestra que arquitecturas SSM modernas (S4D y Mamba-2) pueden entrenarse con recursos minimos para tareas de habla; por otro, sirve como referencia educativa y como base para experimentos con decodificacion CTC y modelos de lenguaje caracter a caracter. No obstante, el propio autor advierte que para transcripcion fiable en condiciones reales conviene usar modelos como Whisper, entrenados sobre 680.000 horas de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM (S4D y Mamba-2-style), encoder bidireccional + cabeza CTC |
| Parametros totales | 1,21M (keyword S4D), 1,33M (keyword Mamba-2), 6,92M (speech-to-text), 3,34M (language model) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1 segundo de audio (keyword spotting); hasta ~30 segundos de audio (speech-to-text) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los cuatro modelos son redes neuronales basadas en modelos de espacio de estados. Los dos de keyword spotting usan variantes S4D (diagonal state space) y Mamba-2-style con dimensiones de 256 y 128 respectivamente, y clasifican un segundo de audio a 16 kHz en una de las 35 palabras de Speech Commands v0.02. El modelo de voz a texto es un SSM tipo Mamba-2 de 8 capas y dimension 256 con salida CTC sobre un alfabeto de caracteres; procesa la grabacion en sentido forward y backward, de modo que emite la transcripcion una vez finalizada la locucion. El modelo de lenguaje es un SSM a nivel de caracter de 8 capas y dimension 256, entrenado durante 45 minutos sobre 305 millones de caracteres de libros de dominio publico.

El entrenamiento se realizo integramente desde cero en una GPU T4 de Colab en menos de cinco horas en total. El modelo de voz a texto se entreno sobre LibriSpeech train-clean-100 (100,7 horas, 251 hablantes) y se evaluo en test-clean (2.620 grabaciones, 5,4 horas, 40 hablantes no vistos). La decodificacion combina CTC greedy con beam search de anchura 16, ponderando la probabilidad acustica y la del modelo de lenguaje con los coeficientes alpha=0,8 y beta=1,5, elegidos sobre dev-clean. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion de palabras clave: un segundo de audio mono a 16 kHz se mapea a una de 35 palabras de Speech Commands v0.02.
- Transcripcion de voz a texto en ingles a nivel de caracter mediante CTC, para grabaciones de hasta aproximadamente 30 segundos.
- Decodificacion con beam search asistida por un modelo de lenguaje caracter a caracter que corrige errores ortograficos plausibles.
- Procesamiento bidireccional del audio (forward y backward) en los modelos SSM.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Deteccion de palabras de activacion en dispositivos embebidos: los modelos de keyword spotting (1,21M y 1,33M de parametros) son lo bastante pequenos para ejecutarse en microcontroladores o moviles y clasifican un segundo de audio entre 35 comandos con mas del 95% de accuracy sobre hablantes no vistos.
- Prototipado educativo de SSM aplicados al habla: el repositorio incluye notebooks de entrenamiento y una app Streamlit, lo que permite reproducir el pipeline completo (datos, entrenamiento, evaluacion y decodificacion) en una T4 gratuita.
- Experimentacion con decodificacion CTC y modelos de lenguaje: el modelo de lenguaje de 3,34M y el beam search configurable (alpha, beta, beam) sirven para estudiar como un LM caracter a caracter reduce el WER de 24,9% a 13,5% en LibriSpeech test-clean.
- Transcripcion de audiolibros en ingles: dado que el modelo se entreno sobre LibriSpeech (lectura clara de audiolibros), es adecuado para voz leida y grabaciones limpias, con 5,4% CER y 13,5% WER en test-clean.
- Benchmark interno de arquitecturas SSM: permite comparar S4D frente a Mamba-2 en la misma tarea de keyword spotting con presupuesto de computo identico y sobre el mismo split de evaluacion.
- Filtrado y enrutado por comando de voz en pipelines de datos: el clasificador de 35 palabras puede usarse como etapa previa para etiquetar o segmentar audios antes de un transcriptor mayor.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Resultado |
|---|---|---|---|---|
| S4D (1,21M) | Keyword spotting, 35 palabras | Speech Commands v0.02 test (11.005 grabaciones, hablantes no vistos) | Accuracy | 95,5% |
| Mamba-2-style (1,33M) | Keyword spotting, 35 palabras | Speech Commands v0.02 test (11.005 grabaciones, hablantes no vistos) | Accuracy | 96,3% |
| Mamba-2-style (6,92M) | Speech-to-text, CTC greedy | LibriSpeech test-clean (2.620 grabaciones, 40 hablantes no vistos) | CER / WER | 7,9% / 24,9% |
| Mamba-2-style (6,92M) + LM (3,34M) | Speech-to-text, beam search (beam=16, alpha=0,8, beta=1,5) | LibriSpeech test-clean | CER / WER | 5,4% / 13,5% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los modelos, dado que el mayor tiene 6,92M de parametros y el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento original se hizo en una T4 de Colab.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con `safetensors`; requiere el codigo de `ssm_speech.py` y `ssm_language_model.py` del repositorio de GitHub. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laurelthejas speech-to-text (Mamba-2) | 6,92M | ~30 s | ASR ingles, CTC | MIT | Hugging Face + GitHub |
| OpenAI Whisper (base) | 74M | 30 s | ASR multilingue | MIT | OpenAI, Hugging Face |
| Wav2Vec 2.0 base | 95M | ~10 s (segmentable) | ASR con fine-tuning | MIT (fairseq) | Hugging Face, fairseq |
| laurelthejas keyword Mamba-2 | 1,33M | 1 s | Keyword spotting, 35 palabras | MIT | Hugging Face + GitHub |

La comparativa es orientativa: Whisper y Wav2Vec 2.0 estan entrenados a gran escala (Whisper sobre 680.000 horas) y soportan condiciones mucho mas variadas; los modelos de este repositorio son estudios desde cero con recursos minimos. No se dispone de cifras de WER comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Los modelos de keyword spotting solo conocen las 35 palabras de Speech Commands y siempre devuelven una de ellas, incluso ante ruido o palabras fuera del vocabulario.
- El modelo de voz a texto se entreno sobre audiolibros leidos en voz alta; funciona peor con habla casual, acentos marcados y grabaciones ruidosas.
- Sin el modelo de lenguaje, el transcriptor produce errores ortograficos plausibles (por ejemplo, *fervant* por *fervent*).
- El modelo de lenguaje corrige ortografia y patrones de palabras, no significado; puede elegir una palabra probable pero incorrecta (por ejemplo, *stew* se convirtio en *stool* en una grabacion de prueba).
- Los resultados publicados son cifras de mejor caso; microfonos de portatil y habla casual incrementan el WER.
- Ambos SSM procesan la grabacion en sentido forward y backward, por lo que la transcripcion no es en streaming: se emite al finalizar la locucion.
- Solo soporta ingles.
- No es un reconocedor de proposito general: para produccion se recomienda Whisper o un servicio en la nube.
- Licencia MIT para pesos y codigo; los datasets de entrenamiento (Speech Commands v0.02 y LibriSpeech) estan bajo CC BY 4.0 y el texto del LM es de dominio publico, lo que permite uso comercial con atribucion a los datasets.

## Enlaces

- Hugging Face: https://huggingface.co/laurelthejas/state-space-models-speech-recognition
- GitHub (codigo, notebooks y app Streamlit): https://github.com/laurelthejas/state-space-models-speech-recognition
- Speech Commands v0.02 (Warden, 2018): https://arxiv.org/abs/1804.03209
- LibriSpeech (Panayotov et al., 2015): https://www.openslr.org/12
- Texto del modelo de lenguaje LibriSpeech LM: https://www.openslr.org/11
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia S4D (Gu et al.): https://arxiv.org/abs/2206.11893
- Referencia Mamba-2 (Dao y Gu): https://arxiv.org/abs/2405.21060
