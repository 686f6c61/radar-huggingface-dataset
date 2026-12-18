# Kiriti-Ray/switchhyper-hinglish

## Resumen

SwitchHyper Hinglish es un adaptador experimental para transcripcion automatica del habla (ASR) en contextos de code-switching hindi-ingles, donde el hablante mezcla devanagari y alfabeto latino en una misma frase. Lo desarrolla el usuario Kiriti-Ray y se construye sobre dos modelos base congelados: el encoder de audio de `openai/whisper-small` y el modelo de lenguaje `Qwen/Qwen2.5-1.5B-Instruct`, unidos mediante pesos entrenables de proyector, LoRA, enrutamiento y condicionamiento de acento.

El checkpoint publicado contiene unicamente los pesos del adaptador (el repositorio ocupa 0,1 GB); el cargador reconstruye ambos modelos base y aplica el adaptador. El modelo esta pensado para clips de hasta 12 segundos y se evalua con el corpus MUCS-Hinglish. Su relevancia radica en abordar un caso dificil para los ASR convencionales: la mezcla de escrituras en una misma emision, con metricas especificas de recall de palabras adyacentes a cambios de script y de terminos en ingles.

Los resultados publicados son mixtos: mejora a Whisper turbo en dominios tecnicos (su dominio de entrenamiento) pero empeora en conversacion cotidiana, y su latencia es notablemente mayor. Es un modelo de investigacion, no un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador multimodal sobre Whisper-small (encoder de audio) + Qwen2.5-1.5B-Instruct (LLM), con proyector, LoRA, enrutamiento y condicionamiento de acento |
| Parametros totales | No disponible (solo se publican los pesos del adaptador; los modelos base estan congelados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; los clips de audio deben ser de hasta 12 segundos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (devanagari) e ingles (latino), en modo code-switching |
| Licencia | No disponible |
| Formato de pesos | No disponible (checkpoint de adaptador; el cargador reconstruye los modelos base) |

## Arquitectura y entrenamiento

El modelo es un adaptador que conecta el encoder de audio de `whisper-small` con el LLM `Qwen2.5-1.5B-Instruct`. El checkpoint publicado incluye pesos entrenables de proyector (para proyectar representaciones de audio al espacio del LLM), LoRA sobre el modelo de lenguaje, un mecanismo de enrutamiento y condicionamiento de acento. Ambos modelos base permanecen congelados y se reconstruyen en tiempo de carga.

El entrenamiento se realizo en dos etapas sobre el corpus MUCS-Hinglish: 2.000 clips en la etapa uno y 3.500 clips de ASR mixto en la etapa dos, cada una durante dos epocas. El dominio de entrenamiento esta dominado por tutoriales tecnicos. El checkpoint publicado se selecciono en el paso 5.000 de la etapa dos, evaluado sobre 60 clips de test de MUCS-Hinglish que actuaron como conjunto de validacion, con un WER del 47,62 %, CER del 36,88 %, 68,36 % de recall exacto de palabras adyacentes a cambios de script y 61,45 % de recall de terminos en ingles.

## Capacidades

- Transcripcion automatica del habla (ASR) en modo `mixed_asr` para audio con code-switching hindi-ingles.
- Manejo de mezcla de escrituras: devanagari y alfabeto latino en una misma emision.
- Recall especifico de palabras adyacentes a cambios de script y de terminos en ingles.
- Condicionamiento de acento integrado en el adaptador.
- Procesamiento de clips de hasta 12 segundos.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio de salida o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de tutoriales tecnicos en hindi-ingles: es el dominio de entrenamiento y donde el modelo obtiene su mejor WER (47,89 % en los 100 clips de tutorial frente al 65,26 % de Whisper turbo), por lo que es adecuado para contenido educativo y divulgativo tecnico con terminologia inglesa intercalada.
- Generacion de subtitulos para videos formativos: el modelo conserva mejor los terminos en ingles (61,96 % de recall en tutoriales frente al 29,97 % de Whisper turbo), lo que reduce la perdida de nombres de tecnologias y conceptos clave en subtitulos.
- Analisis de grabaciones de soporte tecnico: en llamadas o notas de voz donde el usuario mezcla hindi e ingles, el adaptador puede transcribir manteniendo la escritura original de cada segmento, util para trazabilidad y busqueda.
- Investigacion en ASR code-switching: sirve como linea base reproducible para estudiar el efecto de adaptadores sobre modelos congelados en tareas de mezcla de escrituras, con metricas especificas de switch-word recall.
- Prototipado de pipelines de voz a texto en entornos de investigacion: al ser un adaptador pequeno (0,1 GB) sobre modelos base publicos, permite experimentar con bajo coste de almacenamiento y sin reentrenar los modelos base.
- Evaluacion comparativa de modelos ASR en hindi-ingles: el repositorio incluye scripts de benchmark y predicciones por clip, utiles para replicar comparaciones frente a Whisper turbo en el mismo corpus.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 112 clips cortos (100 de tutoriales, 12 de conversacion CoSHE) frente a Whisper turbo:

| Clips | Modelo | WER ↓ | CER ↓ | Recall switch-word ↑ | Recall terminos en ingles ↑ | Tiempo mediano |
|---|---|---:|---:|---:|---:|---:|
| Todos (112) | SwitchHyper | 53,75 % | 41,46 % | 58,41 % | 54,79 % | 1,82 s |
| Todos (112) | Whisper turbo | 63,85 % | 51,11 % | 47,66 % | 25,80 % | 0,31 s |
| 100 tutoriales | SwitchHyper | 47,89 % | 37,12 % | 64,89 % | 61,96 % | 1,76 s |
| 100 tutoriales | Whisper turbo | 65,26 % | 51,59 % | 50,18 % | 29,97 % | 0,30 s |
| 12 conversaciones | SwitchHyper | 80,22 % | 64,24 % | 22,45 % | 13,33 % | 3,67 s |
| 12 conversaciones | Whisper turbo | 57,51 % | 48,62 % | 33,67 % | 1,67 % | 0,40 s |

Validacion interna (60 clips de test de MUCS-Hinglish, paso 5.000 de la etapa dos): WER 47,62 %, CER 36,88 %, recall de palabras adyacentes a cambios de script 68,36 %, recall de terminos en ingles 61,45 %.

Notas de medicion: las latencias se midieron en un Apple M5 Max (MPS), incluyendo preprocesado y decodificacion tras la carga del modelo. El scorer cuenta los cambios de script como errores de palabra, incluidos los terminos en ingles escritos foneticamente en devanagari. Las etiquetas de referencia son las del corpus original; la retranscripcion independiente esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 0,1 GB, pero la inferencia requiere cargar `whisper-small` y `Qwen2.5-1.5B-Instruct` completos; el consumo total depende de la precision y del runtime elegido.
- GPU recomendadas: no disponibles en la informacion proporcionada. Las mediciones publicadas se realizaron en un Apple M5 Max con backend MPS.
- Cabe en GPU consumer: no confirmado en la informacion disponible, aunque ambos modelos base son de tamano pequeno (Whisper small y Qwen 1.5B).
- Opciones de despliegue: el repositorio oficial proporciona un script `scripts/infer.py` con `--checkpoint` y `--audio`; tambien existe un Space publico en Hugging Face para probar el modelo.
- Latencia y throughput: latencia mediana de 1,82 s en los 112 clips (1,76 s en tutoriales, 3,67 s en conversaciones) en Apple M5 Max; frente a 0,31 s de Whisper turbo en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Base | Enfoque | WER (112 clips) | Recall terminos en ingles | Latencia mediana | Licencia |
|---|---|---|---:|---:|---:|---|
| SwitchHyper Hinglish | Whisper-small + Qwen2.5-1.5B | Adaptador ASR code-switching | 53,75 % | 54,79 % | 1,82 s | No disponible |
| Whisper turbo | Whisper | ASR generico multilingue | 63,85 % | 25,80 % | 0,31 s | No disponible en la informacion |
| Whisper-small | Whisper | ASR generico multilingue | No disponible | No disponible | No disponible | No disponible en la informacion |

La comparativa directa publicada se limita a Whisper turbo con transcripcion en hindi y decodificacion greedy. SwitchHyper gana en tutoriales tecnicos y en recall de terminos en ingles, pero pierde en el subconjunto conversacional (WER 80,22 % frente a 57,51 %) y es aproximadamente seis veces mas lento.

## Limitaciones y advertencias

- Rendimiento pobre en conversacion cotidiana: en los 12 clips de CoSHE el WER sube al 80,22 % y el recall de terminos en ingles cae al 13,33 %, por debajo de Whisper turbo.
- Dominio de entrenamiento sesgado a tutoriales tecnicos; la calidad fuera de ese dominio no esta garantizada.
- Los numeros, finales de palabras y terminos en ingles pueden omitirse o sustituirse.
- La calidad para traduccion y preguntas habladas (spoken QA) no ha sido medida.
- Las etiquetas de evaluacion son las del corpus original y la retranscripcion independiente esta pendiente.
- El scorer penaliza los cambios de script como errores de palabra, incluidos terminos en ingles escritos en devanagari, lo que afecta a la comparabilidad con otras metricas WER.
- Limite de 12 segundos por clip de audio.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion del adaptador; deben consultarse las condiciones de los modelos base y del dataset.
- Latencia alta en comparacion con Whisper turbo (1,82 s frente a 0,31 s), lo que limita su uso en aplicaciones en tiempo real.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiriti-Ray/switchhyper-hinglish
- Repositorio de implementacion y resultados: https://github.com/Kiriti96-Ray/hinglish-speech-llm
- Scripts de sampling y scoring: https://github.com/Kiriti96-Ray/hinglish-speech-llm/tree/main/benchmarks
- Predicciones y tiempos por clip: https://github.com/Kiriti96-Ray/hinglish-speech-llm/blob/main/results/short-clip-comparison.json
- Dataset MUCS-Hinglish: https://huggingface.co/datasets/dianavdavidson/MUCS-Hinglish
- Dataset CoSHE-Eval: https://huggingface.co/datasets/soketlabs/CoSHE-Eval
- MUCS 2021 (OpenSLR): https://www.openslr.org/104/
- Space de demostracion: https://huggingface.co/spaces/Kiriti-Ray/switchhyper-hinglish
- Modelo base de audio: https://huggingface.co/openai/whisper-small
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
