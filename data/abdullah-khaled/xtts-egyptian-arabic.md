# abdullah-khaled/xtts-egyptian-arabic

## Resumen

XTTS-v2 Egyptian Arabic (Fine-tuned) es un checkpoint de síntesis de voz (text-to-speech) obtenido mediante ajuste fino de coqui/XTTS-v2 sobre un corpus de un único hablante en arabe egipcio. Lo desarrolla el usuario de Hugging Face abdullah-khaled y se distribuye con la libreria coqui y el pipeline text-to-speech. El modelo toma texto en arabe y audio de referencia para condicionar la voz, y genera audio a 24 kHz clonando el timbre del hablante de referencia.

La relevancia practica reside en que XTTS-v2 no dispone de codigo de idioma especifico para arabe egipcio (se usa `ar`) y su cobertura de dialectos arabes es limitada; este ajuste fino especializa el modelo en un unico hablante egipcio, El-Daheh (Ahmed El-Ghandour), a partir del dataset abdullah-khaled/xtts-egyptian-dataset-v2. El repositorio ocupa 2,1 GB y contiene los pesos en formato PyTorch (`model.pth`), no en safetensors ni GGUF.

Se trata de un proyecto de investigacion independiente, no afiliado ni respaldado por el hablante ni por los productores de su programa, y el propio autor lo marca como solo para investigacion y uso experimental, no apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XTTS-v2 (Coqui TTS): modelo GPT autorregresivo para tokens discretos de audio mas decoder y vocoder neuronal (los detalles exactos de capas no se detallan en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la ventana de audio de referencia se limita con `max_ref_length=30` y `gpt_cond_len=6`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (`ar`) y arabe egipcio (`arz`) en la etiqueta del modelo; en inferencia se emplea el codigo `ar` |
| Licencia | Coqui Public Model License (CPML), licencia `other` |
| Formato de pesos | PyTorch (`model.pth`), acompanado de `config.json` y `vocab.json`; no hay GGUF ni safetensors |
| Frecuencia de salida | 24.000 Hz |
| Frecuencia del dataset de entrenamiento | 22.05 kHz |
| Libreria / framework | coqui (Coqui TTS, `XttsConfig` / `Xtts`) |
| Modelo base | coqui/XTTS-v2 |
| Tamano del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Coqui XTTS-v2, un sistema de TTS neuronal con clonacion de voz basada en audio de referencia: el texto se procesa con un tokenizador propio (`vocab.json`) y la voz se condiciona mediante latentes GPT y un speaker embedding extraidos de un clip de referencia (`reference.wav` en el repositorio). El proceso de inferencia descrito en la model card separa la extraccion de latentes de condicionamiento (`get_conditioning_latents`, con `gpt_cond_len=6`, `max_ref_length=30` y `sound_norm_refs=False`) de la sintesis (`inference`, con `temperature=0.65`, `repetition_penalty=5.0`, `top_k=50`, `length_penalty=1.0` y `enable_text_splitting=True`).

El entrenamiento consiste en un ajuste fino sobre el dataset abdullah-khaled/xtts-egyptian-dataset-v2, un corpus de un solo hablante en arabe egipcio muestreado a 22,05 kHz. La model card no detalla el numero de tokens, horas de audio, epocas, tasa de aprendizaje, ni si se aplicaron tecnicas de RLHF o DPO; tampoco describe innovaciones tecnicas adicionales respecto al XTTS-v2 original. No se dispone de informacion sobre decodificacion especulativa ni attention lineal en este checkpoint.

## Capacidades

- Sintesis de voz en arabe con especializacion en el dialecto egipcio, usando el codigo de idioma `ar`.
- Clonacion de voz condicionada por audio de referencia mediante latentes GPT y speaker embedding.
- Reproduccion del timbre del hablante El-Daheh (Ahmed El-Ghandour) a partir de `reference.wav`.
- Generacion de audio a 24 kHz.
- Segmentacion automatica de texto largo mediante `enable_text_splitting=True`.
- Ajuste de expresividad y estabilidad mediante parametros de muestreo (`temperature`, `top_k`, `repetition_penalty`, `length_penalty`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada distinto a la referencia ni modo de razonamiento.

## Casos de uso

- Prototipado de investigacion en dialectologia arabe: generar locuciones en arabe egipcio a partir de texto y comparar la salida con grabaciones reales para estudiar rasgos foneticos y prosodicos del dialecto.
- Estudio de tecnicas de ajuste fino de TTS: el checkpoint sirve como referencia reproducible de adaptacion de XTTS-v2 a un unico hablante y un dialecto concreto.
- Pruebas de clonacion de voz con audio de referencia: evaluar la fidelidad del timbre frente al clip de condicionamiento variando `gpt_cond_len` y `max_ref_length`.
- Evaluacion de robustez del pipeline Coqui: medir la susceptibilidad a repeticiones y bucles con `repetition_penalty` y `temperature` en textos egipcios largos.
- Docencia y divulgacion sobre TTS neuronal: ilustrar el flujo completo de extraccion de latentes, inferencia y guardado de audio con `torchaudio` a 24 kHz.
- Generacion de muestras sinteticas etiquetadas como IA para investigacion sobre deteccion de audio sintetico, siempre que se marque explicitamente su origen artificial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MOS, WER, CER ni comparativas numericas frente a XTTS-v2 original u otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio de pesos ocupa 2,1 GB en `model.pth` en precision completa de entrenamiento, por lo que la huella de inferencia sera del orden de varios GB dependiendo de la precision y del vocoder.
- GPU recomendadas: no disponibles en la documentacion; el codigo de ejemplo usa `cuda` si esta disponible y recurre a CPU en caso contrario.
- GPU de consumo: no se especifica compatibilidad con modelos concretos; el codigo de ejemplo fija `torch==2.14.1+cu130` y `torchaudio==2.11.0+cu130`, orientados a CUDA 13.0.
- Despliegue: Coqui TTS (fork mantenido `coqui-tts==0.29.0`), con dependencias `unidecode`, `pyloudnorm` y `huggingface-hub`; tambien requiere `torchcodec` para carga y guardado de audio con PyTorch 2.9 o superior. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI, ya que no existen pesos GGUF.
- CPU: el propio autor advierte de que XTTS en CPU es lento y recomienda ajustar `torch.set_num_threads(os.cpu_count())`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en arabe egipcio |
|---|---|---|---|---|---|
| xtts-egyptian-arabic | no disponible | no disponible | ar, arz (uso con `ar`) | Coqui Public Model License | no disponible |
| coqui/XTTS-v2 (base) | no disponible | no disponible | multilingue segun modelo base | Coqui Public Model License | generico en arabe; sin codigo dialectal egipcio dedicado |
| Otros TTS en arabe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas. Las diferencias conocidas se limitan a que este checkpoint esta ajustado especificamente a un hablante egipcio, mientras que XTTS-v2 base es un modelo multilingue generico con soporte de clonacion por audio de referencia.

## Limitaciones y advertencias

- Estado experimental: el autor lo declara explicitamente como solo para investigacion y uso experimental, no apto para produccion, productos comerciales ni entornos donde los errores puedan causar dano.
- Licencia restrictiva: Coqui Public Model License (CPML); es necesario revisar sus terminos antes de cualquier uso, en particular para uso comercial.
- Riesgo de suplantacion: el modelo clona la voz de una persona real (El-Daheh, Ahmed El-Ghandour). Todo audio generado debe etiquetarse como sintetico y nunca presentarse como algo que esa persona dijo.
- Proyecto no oficial: no esta afiliado ni respaldado por el hablante ni por los productores de su programa.
- Sesgo de hablante y dialecto: entrenado con un corpus de un solo hablante egipcio; no cubre otros acentos, hablantes ni registros del arabe.
- Sin evaluacion de robustez: no se han publicado pruebas de seguridad, fiabilidad ni calidad objetiva; la calidad puede variar entre ejecuciones y clips de referencia.
- Limitaciones tecnicas: XTTS no tiene codigo dedicado para egipcio y se usa `ar`; el autor destaca la tendencia a bucles y repeticiones, mitigada parcialmente con `repetition_penalty=5.0`.
- Restriccion de formato: no hay pesos GGUF ni cuantizaciones documentadas, lo que limita su despliegue en entornos de solo CPU o de bajo consumo.
- Riesgo de alucinacion del TTS: la salida puede contener artefactos, silencios anomales o pronunciacion incorrecta en palabras poco frecuentes del dialecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah-khaled/xtts-egyptian-arabic
- Dataset de ajuste fino: https://huggingface.co/datasets/abdullah-khaled/xtts-egyptian-dataset-v2
- Modelo base: https://huggingface.co/coqui/XTTS-v2
- Licencia Coqui Public Model License: https://coqui.ai/cpml
