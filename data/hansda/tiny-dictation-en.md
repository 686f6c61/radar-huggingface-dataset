# Hansda/tiny-dictation-en

## Resumen

Tiny Dictation English es un modelo de reconocimiento automatico del habla (ASR) en ingles, desarrollado por el usuario Hansda, que transcribe grabaciones WAV y FLAC de forma completamente local y offline. El modelo combina dos ramas acusticas derivadas de NVIDIA Citrinet-256 gamma 0.25 y Conformer-CTC Small, cuantizadas a 4 y 8 bits respectivamente, junto con un selector de palabras aprendido de 24.353 parametros que elige la secuencia final a partir de las propuestas de ambos decodificadores CTC.

El archivo completo del modelo ocupa 17,91 MB, lo que lo situa en la categoria de modelos ultraligeros aptos para ejecucion en CPU sin GPU dedicada. Su relevancia actual radica en que ofrece dictado offline con un WER de 3,41% en LibriSpeech test-clean y 9,97% en FLEURS English (US), con una huella de almacenamiento muy reducida y sin dependencia de servicios en la nube.

El modelo esta pensado para aplicaciones de dictado y transcripcion en ingles donde la privacidad, el consumo de recursos y la ausencia de conectividad son requisitos criticos. Su licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Citrinet-256 (CTC) + Conformer-CTC Small, con selector de palabras aprendido |
| Parametros totales | No disponible (el selector de palabras tiene 24.353 parametros; el total de las ramas acusticas no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en chunks; la duracion maxima por chunk no se especifica) |
| Tipos de cuantizacion | Citrinet en 4 bits agrupados; Conformer en 8 bits agrupados; algunos tensores y escalas en FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (runtime: onnxruntime) |

## Arquitectura y entrenamiento

El modelo es una arquitectura hibrida de dos ramas. La primera rama parte de NVIDIA Citrinet-256 gamma 0.25 (exportado a ONNX por OpenVoiceOS) y la segunda de NVIDIA Conformer-CTC Small. Ambas ramas se cuantizaron de forma agrupada (4 bits para Citrinet, 8 bits para Conformer), con algunos tensores y escalas en FP16. La rama Citrinet incorpora ademas una proyeccion de caracteristicas aprendida y un residual temporal. Un paso de ganancia de pico limitada facilita el procesamiento de grabaciones de bajo nivel por ambos frontends.

Cada decodificador CTC propone transcripciones a partir de la velocidad de reproduccion original y de dos velocidades cercanas. Las dos ramas se puntuan mutuamente en sus propios vocabularios de tokens. Un selector de palabras de 24.353 parametros utiliza contexto local de palabras, puntuaciones acusticas y acuerdo entre fuentes para elegir la secuencia final. El selector se entreno con 1.536 grabaciones de entrenamiento de FLEURS English (US) y 1.024 de LibriSpeech; el checkpoint de la epoca 8 es el incluido en esta release. La adaptacion acustica previa uso datos de FLEURS, LibriSpeech, LoquaciousSet y VoxPopuli. Los datos de entrenamiento de los checkpoints base se documentan en sus model cards originales.

## Capacidades

- Transcripcion de voz a texto en ingles para grabaciones WAV y FLAC.
- Inferencia completamente offline una vez instalado el archivo y las dependencias.
- Ejecucion en CPU mediante onnxruntime, sin necesidad de GPU.
- Decodificacion CTC con multiples velocidades de reproduccion y puntuacion cruzada entre dos ramas acusticas.
- Seleccion de palabras mediante un selector aprendido que combina contexto local, puntuaciones acusticas y acuerdo entre fuentes.
- Remuestreo y mezcla de la entrada a 16 kHz mono de forma automatica en el runner incluido.
- Procesamiento de grabaciones largas por chunks, generando texto tras decodificar cada chunk.
- Salida en texto en minusculas, sin puntuacion.
- No dispone de soporte de tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso

- Dictado personal offline en escritorio: el modelo transcribe notas de voz o grabaciones WAV/FLAC localmente en CPU, sin enviar audio a servicios externos, gracias a su archivo de 17,91 MB y a su ejecucion via onnxruntime.
- Transcripcion de reuniones y entrevistas en ingles: el runner procesa grabaciones largas por chunks y devuelve texto en minusculas, adecuado para generar actas o borradores que se post-procesan despues.
- Asistentes de voz embebidos en dispositivos con recursos limitados: al caber en CPU y ocupar menos de 18 MB, es apto para Raspberry Pi, mini-PC o sistemas empotrados que requieran dictado en ingles sin conectividad.
- Accesibilidad y entrada por voz en aplicaciones de escritorio: integracion en editores o herramientas de notas para dictar texto en ingles en entornos sin red.
- Pipeline de transcripcion por lotes en servidores sin GPU: al no requerir acelerador, puede desplegarse en contenedores CPU para procesar archivos de audio en cola.
- Prototipado y evaluacion de ASR en investigacion: su reducido tamano y su licencia CC BY 4.0 facilitan reproducir los benchmarks publicados (FLEURS y LibriSpeech) y comparar con otros modelos ligeros.
- Subtitulado o indexacion de archivos de audio en ingles: transcripcion local para generar indices de busqueda o subtitulos preliminares que luego se revisan.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Conjunto de test | WER |
|---|---:|
| FLEURS English (US), `en_us/test` | 9,97% |
| LibriSpeech `test-clean` | 3,41% |

Ambas puntuaciones usan el checkpoint publicado con decodificacion solo de audio. El WER se calcula como la suma de sustituciones, deleciones e inserciones dividida por el total de palabras de referencia normalizadas. El script de puntuacion aplica el normalizador ingles de Whisper con un mapa de ortografia vacio a referencias y predicciones. El checkpoint y el ajuste de ganancia se fijaron con grabaciones de desarrollo antes de evaluar en los dos conjuntos de test completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecucion en CPU con onnxruntime. El archivo completo ocupa 17,91 MB.
- GPU recomendadas: no disponibles ni necesarias; el runner incluido ejecuta en CPU.
- Cabe en GPU consumer: si, aunque el caso de uso principal es CPU; el consumo de memoria es minimo.
- Opciones de despliegue: onnxruntime con el runner `transcribe.py` incluido en el repositorio; requiere Python 3.11 o superior. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no de ASR).
- Latencia y throughput estimados: no disponibles. El modelo procesa grabaciones largas por chunks y devuelve texto tras decodificar cada chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny Dictation English | No disponible (selector de 24.353; archivo de 17,91 MB) | No disponible | 3,41% | CC BY 4.0 | Hugging Face (Hansda/tiny-dictation-en) |
| NVIDIA Citrinet-256 gamma 0.25 (base) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (OpenVoiceOS/stt_en_citrinet_256_gamma_0_25_onnx) |
| NVIDIA Conformer-CTC Small (base) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (nvidia/stt_en_conformer_ctc_small) |

No se dispone de datos de benchmarks de los modelos base en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a los resultados publicados por Tiny Dictation English.

## Limitaciones y advertencias

- Los tests cubren unicamente habla leida en ingles; la precision en conversacion, voces superpuestas y ruido de microfono no esta medida.
- El runner publicado devuelve texto en minusculas y sin puntuacion.
- El procesamiento de grabaciones largas es por chunks, generando texto tras decodificar cada chunk, lo que puede afectar la coherencia entre segmentos.
- El resultado en FLEURS English (US) supera el 5% de WER (9,97%), por lo que no es adecuado para escenarios que exijan alta precision en habla no leida.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; el archivo contiene los avisos originales de los componentes.
- El modelo es una modificacion de pesos de NVIDIA (Citrinet y Conformer) y del export ONNX de OpenVoiceOS; las modificaciones incluyen cuantizacion, fine-tuning, priors compactos de decodificador, selector de palabras aprendido y ganancia de entrada.
- El tamano de 17,91 MB cubre solo el archivo del modelo; el entorno Python y los tensores descomprimidos en runtime ocupan espacio adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Hansda/tiny-dictation-en
- Modelo base Citrinet ONNX (OpenVoiceOS): https://huggingface.co/OpenVoiceOS/stt_en_citrinet_256_gamma_0_25_onnx/tree/3362d8d46028
- Modelo base Conformer-CTC Small (NVIDIA): https://huggingface.co/nvidia/stt_en_conformer_ctc_small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset LibriSpeech: https://www.openslr.org/12
- Dataset LoquaciousSet: https://huggingface.co/datasets/speechbrain/LoquaciousSet
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
