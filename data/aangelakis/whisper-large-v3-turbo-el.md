# aangelakis/whisper-large-v3-turbo-el

## Resumen

Whisper Large v3 Turbo EL es un ajuste fino (fine-tuning) de `openai/whisper-large-v3-turbo` especializado en transcripcion automatica de voz (ASR) en griego moderno. Lo publica el usuario aangelakis sobre el corpus STOMA, un conjunto de grabaciones de habla leida en estudio con seis hablantes nativos. El modelo conserva la arquitectura encoder-decoder transformer propia de la familia Whisper y los 808.878.080 parametros del checkpoint base.

El ajuste busca mejorar la precision en griego respecto al modelo original de OpenAI, que no esta especialmente optimizado para este idioma. Sobre el conjunto de test de STOMA, el WER baja de 14,84 % a 12,83 % (una reduccion de 2,01 puntos, aproximadamente un 14 % menos de errores), aunque con la advertencia de que solo cubre dos hablantes no vistos en entrenamiento.

Es relevante porque ejemplifica el patron habitual de adaptacion de modelos ASR multilingues a idiomas con menos recursos mediante fine-tuning ligero sobre corpus pequenos y controlados, con licencia MIT y pesos en safetensors compatibles con la libreria `transformers`. Su alcance, no obstante, es de investigacion: el propio autor lo restringe a ese uso y advierte que no se ha evaluado fuera de STOMA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de audio de 30 s por chunk (chunk_length_s=30 en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego (el); el modelo base es multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-large-v3-turbo |
| Dataset de entrenamiento | aangelakis/STOMA |
| Tamano del repositorio | 22,6 GB |
| Libreria | transformers (tambien con tensorboard) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante large-v3-turbo: un encoder que procesa espectrogramas de audio de 30 segundos y un decoder autorregresivo que genera tokens de texto, con 808.878.080 parametros totales. El ajuste se realizo sobre el corpus STOMA, formado por 14.552 clips (unas 23 horas) de habla leida en estudio de seis hablantes nativos (tres masculinos y tres femeninos), con audio remuestreado de 44,1 kHz a 16 kHz. La particion esta disjunta en frases entre train, dev y test, y disjunta en hablantes entre entrenamiento y test (train y dev: F, M, F1, M1; test: F2, M2).

El entrenamiento duro 3.000 pasos (aproximadamente 5 epocas) con learning rate 1e-5, schedule lineal con 500 pasos de warm-up, batch size 4 con 4 pasos de acumulacion (efectivo 16), optimizador AdamW fusionado con betas (0,9; 0,999) y epsilon 1e-8, semilla 42. El checkpoint seleccionado fue el paso 1.000 (epoch 1,72), con validation loss 0,06 y WER de 6,67 % en dev. A partir de ahi el WER de dev oscila entre 7,08 % y 7,70 %, sin mejora sostenida. El autor indica que el dev set se uso para seleccionar el checkpoint y que sus hablantes aparecen en entrenamiento, por lo que la ganancia mayor observada en dev no se traslada a hablantes nuevos. No se menciona RLHF, DPO ni otras tecnicas de alineacion; el entrenamiento es supervisado clasico de ASR con metrica WER.

## Capacidades

- Transcripcion automatica de voz en griego moderno (tarea `transcribe`), con la opcion `language: "greek"` en `generate_kwargs`.
- Traduccion de voz a texto en ingles mediante la tarea `translate` de Whisper (capacidad heredada del modelo base, aunque no evaluada en este ajuste).
- Procesamiento de audio en fragmentos de 30 segundos mediante `chunk_length_s=30` en el pipeline de `transformers`, lo que permite transcribir grabaciones mas largas que la ventana nativa.
- Integracion directa con la API de `transformers` (`pipeline("automatic-speech-recognition")`) y con endpoints compatibles.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades de vision o audio generativo: es un modelo ASR puro.
- Capacidad multilingue limitada al griego en la practica; aunque el modelo base soporta mas idiomas, este fine-tuning solo ha sido entrenado y evaluado en griego.

## Casos de uso

- Transcripcion de habla leida en estudio para investigacion linguistica en griego: el modelo esta entrenado especificamente sobre STOMA, un corpus de lectura en estudio, por lo que es adecuado para transcribir grabaciones limpias de lectura con hablantes similares a los del corpus (WER 12,83 % en test).
- Evaluacion comparativa de ASR en griego: sirve como referencia de fine-tuning ligero sobre Whisper large-v3-turbo para medir cuantitativamente la mejora en WER (de 14,84 % a 12,83 %) con solo 3.000 pasos de entrenamiento.
- Generacion de transcripciones para corpus de investigacion con habla controlada: al trabajar sobre audio remuestreado a 16 kHz, encaja en pipelines academicos que ya normalizan el audio a esa frecuencia.
- Prototipado de pipelines ASR en `transformers`: el ejemplo de uso con `pipeline` y `chunk_length_s=30` permite integrarlo rapidamente en cuadernos de investigacion o scripts de procesamiento por lotes.
- Base para futuros fine-tunings en griego: al partir de un checkpoint ya adaptado al idioma, puede servir de punto de partida para ajustes sobre corpus mas amplios o con mas hablantes.
- Traduccion de voz a ingles en contextos de investigacion: la tarea `translate` heredada de Whisper permite obtener transcripciones en ingles de audio griego, aunque no hay evaluacion publicada de esta capacidad en el ajuste.

## Benchmarks y rendimiento

Word error rate (%), menor es mejor, sin normalizacion de texto (las diferencias de mayusculas y puntuacion cuentan como errores):

| Split | Hablantes | Frases | Modelo base | Este modelo |
|---|---|---|---|---|
| STOMA dev | Vistos en entrenamiento | Reservadas | 10,73 | 6,67 |
| STOMA test | Reservados (F2, M2) | Reservadas | 14,84 | 12,83 |

En test, el WER baja 2,01 puntos (aproximadamente un 14 % menos de errores). El resultado de test cubre un solo fold con solo dos hablantes. No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 808.878.080 parametros, en precision completa (fp32) los pesos ocupan aproximadamente 3,2 GB, y en fp16/bf16 aproximadamente 1,6 GB, a lo que hay que sumar el estado del encoder/decoder y el buffer de audio.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU con al menos 4-6 GB de VRAM deberia poder ejecutar el modelo en fp16.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas consumer con 6 GB o mas de VRAM en fp16, aunque el autor no publica requisitos de hardware.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints compatibles (tag `endpoints_compatible`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento en griego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aangelakis/whisper-large-v3-turbo-el | 808.878.080 | chunks de 30 s | WER 12,83 % en STOMA test | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | chunks de 30 s | WER 14,84 % en STOMA test | MIT | Hugging Face |
| openai/whisper-large-v3 | no disponible | chunks de 30 s | no disponible | MIT | Hugging Face |

La comparativa se limita al modelo base y a la variante large-v3 de Whisper, ambos de OpenAI y con licencia MIT. No se dispone de datos de otros modelos ASR especificos para griego en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son habla leida y limpia grabada en estudio; el rendimiento en habla espontanea, con ruido, en campo lejano o telefonica no ha sido evaluado.
- STOMA solo tiene seis hablantes (tres hombres y tres mujeres), por lo que el modelo se ha entrenado con muy pocas voces; acentos, dialectos y grupos de edad estan mal cubiertos.
- El modelo no se ha comparado con el base fuera de STOMA, por lo que puede ser peor que el modelo original en otro tipo de material.
- El resultado de test cubre un solo fold con solo dos hablantes, lo que limita la generalizacion de la mejora reportada.
- El checkpoint se selecciono con el dev set, cuyos hablantes aparecen en entrenamiento; la ganancia de 6,67 % en dev no es representativa de hablantes nuevos.
- El WER se calcula sin normalizacion de texto, de modo que diferencias de mayusculas y puntuacion cuentan como errores; esto puede inflar las cifras frente a metricas normalizadas.
- Riesgo de alucinacion: no evaluado en la informacion disponible, pero es un comportamiento conocido de la familia Whisper en audio ambiguo o silencioso.
- Uso previsto: investigacion en reconocimiento de voz en griego; el autor no declara uso comercial como objetivo, aunque la licencia MIT lo permite tecnicamente.
- La licencia CC BY 4.0 de STOMA no cubre los textos fuente de terceros del corpus, que siguen sujetos a sus terminos originales.
- El repositorio ocupa 22,6 GB, muy por encima del tamano de los pesos (808,9 M de parametros), probablemente por artefactos de entrenamiento; conviene revisar que ficheros se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/whisper-large-v3-turbo-el
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Cita del corpus: Raptakis et al., "STOMA: A Multi-Speaker Greek Speech Corpus", Language Resources and Evaluation (Springer), aceptado para publicacion, 2026.
