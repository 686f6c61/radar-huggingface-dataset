# laurelthejas/state-space-models-speech-recognition

## Resumen
`laurelthejas/state-space-models-speech-recognition` es un repositorio de pesos entrenados desde cero con modelos de espacio de estados (SSM) para dos tareas de voz en ingles: reconocimiento automatico del habla (ASR) y deteccion de palabras clave (keyword spotting). Lo publica el autor independiente laurelthejas en Hugging Face, con codigo y notebooks de entrenamiento en GitHub.

El componente principal es un modelo ASR de tipo Mamba-2 con 26,6 millones de parametros (version 2, recomendada), que transcribe audio mono a 16 kHz en piezas de palabras (1000 tokens BPE) y se apoya en un modelo de lenguaje Mamba-2 de 10,0 millones de parametros y una lista de 200 000 palabras para el decodificado con beam search. Sobre LibriSpeech test-clean alcanza un 2,9 % de CER y un 5,6 % de WER con el pipeline completo, frente al 24,9 % de WER de la version 1. La rama de keyword spotting clasifica un segundo de audio en una de 35 palabras con un 95,5 % (S4D) o un 96,3 % (Mamba-2) de exactitud.

Su relevancia es practica: demuestra que arquitecturas SSM de menos de 30 millones de parametros, entrenadas en GPU T4 gratuitas y con licencia MIT, pueden ofrecer ASR y KWS utiles para prototipado, dispositivos con recursos limitados y experimentacion academica sin depender de modelos preentrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM tipo Mamba-2 (v2 ASR 26,6M; v1 ASR 6,92M; LM v2 10,0M; LM v1 3,34M) y S4D (keyword spotting 1,21M) |
| Parametros totales | 26,6M (ASR v2), 10,0M (LM v2), 1,21M y 1,33M (keyword), 6,92M (ASR v1), 3,34M (LM v1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere el codigo Python del repositorio GitHub) |

## Arquitectura y entrenamiento
Los cinco modelos comparten una base de red neuronal recurrente de espacio de estados: un SSM lee la entrada paso a paso manteniendo un estado de tamano fijo. El ASR v2 usa un SSM de estilo Mamba-2 que emite probabilidades sobre 1000 piezas de palabras obtenidas por BPE de las transcripciones de entrenamiento, con un simbolo `▁` que marca el inicio de palabra; se decodifica con aprox. el mas probable, beam search de 16 hipotesis, o beam search combinado con lista de palabras (200 000 terminos) y modelo de lenguaje. El LM v2 es un Mamba-2 de nivel de piezas entrenado 3,5 horas sobre 40,4 millones de frases de libros de dominio publico, y el peso de su puntuacion se elige sobre dev-clean.

El ASR v2 seentreno 9,1 horas en dos GPU Tesla T4 en Kaggle sobre las tres particiones de entrenamiento de LibriSpeech (961 horas, 2338 hablantes), sin inicializacion desde modelos preentrenados. La version 1 (nivel de caracter, 6,92M) se entreno 99,9 minutos en una T4 sobre train-clean-100 (100,7 horas) y su LM (3,34M) 45 minutos sobre 305 millones de caracteres. Los dos modelos de keyword spotting se entrenaron sobre Google Speech Commands v0.02 en una T4 (44,6 minutos para S4D, 82,6 minutos para Mamba-2). No se reporta RLHF ni DPO; el ajuste se hace por entrenamientos supervisados con CTC y una etapa de decodificado guiado por LM.

## Capacidades
- Reconocimiento automatico del habla en ingles con entrada mono a 16 kHz y salida alineada por inicio de palabra.
- Decodificado configurable: codicioso, beam search (16 hipotesis) y rescoring con language model y lista de 200 000 palabras.
- Deteccion de palabras clave sobre segmentos de un segundo entre 35 palabras (yes, stop, seven, etc.).
- Modelado de lenguaje neuronal a nivel de piezas (v2) y de caracter (v1) del ingles.
- No dispone de tool calling, function calling ni soporte de agentes; tampoco de visión, audio generativo ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso
- Prototipado de transcripcion local: ejecutar el ASR v2 (26,6M) con beam search y LM en un portatil con GPU consumer para transcribir grabaciones de voz de pruebas internas sin depender de servicios en la nube.
- Comandos de voz en устройства/edge: integrar el modelo de keyword spotting de 1,33M (Mamba-2) como detector de las 35 palabras tipicas (yes, stop, seven) en un firmware o app con un presupuesto de memoria de pocos MB.
- Evaluacion academica de SSM frente a Transformers: usar los cinco modelos como linea base reproducible (code + notebooks + checksums) para comparar S4D, Mamba-2 y CTC en LibriSpeech y Speech Commands.
- Pipeline de subtitulado de audiolibros en un servidor compartido: aplicar beam search con LM sobre LibriSpeech-like audio en ingles con 40+ hablantes, aprovechando los 2,9 % de CER de test-clean.
- Investigacion de tokenizacion BPE para ASR: sustituir la lista de 1000 piezas por otra adaptada al dominio y reentrenar el modelo con la configuracion `v2/config.json`.
- Demo interactiva: desplegar la app Streamlit del repositorio como piloto para mostrar transcripcion y keyword spotting a usuarios finales en ingles.
- Sistema de verificacion de comandos: combinar la transcripcion del ASR v2 con reglas para confirmar instrucciones en ingles en un entorno controlado (por ejemplo, un juguete o kiosko de pruebas).

## Benchmarks y rendimiento

| Modelo / modo | Conjunto de prueba | CER | WER |
|---|---|---|---|
| ASR v2, decodificado codicioso | LibriSpeech test-clean | 3,7 % | 9,7 % |
| ASR v2, beam search + lista de palabras | test-clean | 3,3 % | 8,4 % |
| ASR v2, beam search + lista + LM | test-clean | 2,9 % | 5,6 % |
| ASR v2, codicioso | test-other | 10,7 % | 22,7 % |
| ASR v2, beam search + lista de palabras | test-other | 10,2 % | 21,2 % |
| ASR v2, beam search + lista + LM | test-other | 9,4 % | 14,8 % |
| ASR v1 + LM | test-clean | 5,4 % | 13,5 % |
| ASR v1 sin LM | test-clean | 7,9 % | 24,9 % |

Keyword spotting sobre Speech Commands v0.02 (11 005 grabaciones de hablantes no vistos):

| Modelo | Exactitud | Azar (35 clases) |
|---|---|---|
| keyword_s4d | 95,5 % | ~3 % |
| keyword_mamba2 | 96,3 % | ~3 % |

No hay comparaciones con modelos externos (Whisper, wav2vec2, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion; con 26,6M + 10M de parametros en fp32 el peso es de unos 150 MB, por lo que debe caber holgadamente en tarjetas consumer.
- GPU recomendadas: ninguna especifica; el entrenamiento se hizo en 2 x Tesla T4 (Kaggle) y 1 x T4 (Colab), lo que sugiere que T4, RTX 3060/4090 o superiores son suficientes.
- Cabe en GPU consumer: por tamano, si; no hay pruebas de despliegue reportadas.
- Opciones de despliegue: no hay soporte documentado de vLLM, Ollama, llama.cpp o TGI; el uso previsto es PyTorch + NumPy + safetensors con el codigo `ssm_speech.py`, `ssm_language_model.py` y `v2/ssm_speech_v2.py` del GitHub del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (reportado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este (ASR v2 + LM) | SSM Mamba-2 + BPE + LM | 26,6M + 10,0M | No disponible | 2,9 % CER / 5,6 % WER (test-clean) | MIT | Hugging Face + GitHub |
| Este (keyword Mamba-2) | SSM Mamba-2 | 1,33M | 1 s de audio | 96,3 % acc (Speech Commands v0.02) | MIT | Hugging Face + GitHub |
| Este (keyword S4D) | S4D | 1,21M | 1 s de audio | 95,5 % acc | MIT | Hugging Face + GitHub |
| Whisper small | Transformer codificador-decodificador | 244M | no disponible | No disponible en la info proporcionada | MIT | OpenAI / Hugging Face |
| wav2vec2 base | Transformer CTC | ~95M | no disponible | No disponible en la info proporcionada | MIT | Facebook AI / Hugging Face |

Los dos modelos externos se incluyen solo como referencia de categoria; los datos de rendimiento no provienen de la informacion proporcionada y no se comprueban aqui.

## Limitaciones y advertencias
- Modelo solo en ingles: no hay soporte de otros idiomas ni evaluaciones fuera de LibriSpeech y Speech Commands.
- Entrenado desde cero con recursos modestos (9,1 h en dos T4): la precision en dominios ruidosos, acentos no presentes en LibriSpeech o audio no telefonico puede degradarse.
- La lista de palabras (200 000) y el LM penalizan terminos fuera de vocabulario, nombres propios o jerga tecnica.
- Riesgo de alucinacion en segmentos cortos o ruidosos; conviene validar con el LM y revisar salidas.
- La integridad de los resultados depende del pipeline de decodificado; el codicioso simple empeora bastante (9,7 % vs 5,6 % WER).
- Licencia MIT permite uso comercial, pero el repositorio no ofrece garantia de calidad ni documentacion de sesgos; los pesos requieren codigo externo (GitHub) para cargarse.
- No se documenta longitud maxima de audio, cuantizacion ni comportamiento en streaming; su uso en produccion requeriria validacion propia.

## Enlaces
- Hugging Face: https://huggingface.co/laurelthejas/state-space-models-speech-recognition
- GitHub (codigo, notebooks, app Streamlit): https://github.com/laurelthejas/state-space-models-speech-recognition
- LibriSpeech (OpenSLR 12): https://www.openslr.org/12
- Speech Commands v0.02 (paper): https://arxiv.org/abs/1804.03209
- Referencias citadas en la model card: https://arxiv.org/abs/1408.2873 y https://arxiv.org/abs/1503.03535
