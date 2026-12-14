# cagataydev/bitig-large-v1.0-mlx-4bit

## Resumen

Bitig large v1.0 en 4 bits para MLX es una version cuantizada del modelo de reconocimiento automatico del habla (ASR) turco `turkish-sa-asr/bitig-large-v1.0`, convertida al formato de Apple MLX por el usuario cagataydev. El modelo original esta entrenado exclusivamente para turco y deriva de la familia Whisper (la model card indica el uso de `mlx-audio` y la pipeline `automatic-speech-recognition`, con un rendimiento en ingles claramente inferior al de Whisper large v3). Esta version reduce los pesos a 4 bits para poder ejecutarse en hardware Apple, con un tamano de repositorio de 0,9 GB (878 MB segun el autor).

La relevancia de esta ficha es practica: permite desplegar un ASR especializado en turco en dispositivos Apple (incluido iOS, segun los tags) con un consumo de memoria reducido, a costa de una ligera perdida de precision frente a la version de 8 bits. El modelo resuelve el problema de transcribir audio turco en entornos con recursos limitados, y su licencia Apache 2.0 facilita el uso comercial.

No se dispone de informacion sobre la arquitectura interna del modelo original mas alla de su vinculacion con Whisper y su tamano "large"; los datos de parametros no estan verificados y no deben inferirse del tamano del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base vinculado a la familia Whisper; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta version); existe version de 8 bits del mismo autor |
| Idiomas soportados | turco (tr); el modelo original solo se entreno en turco, aunque transcribe ingles con menor calidad |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo original. Los metadatos indican que se trata de un modelo de la familia Whisper (tags `whisper`, `mlx-audio`, pipeline `automatic-speech-recognition`) y que el modelo base es `turkish-sa-asr/bitig-large-v1.0`. Esta version concreta es una conversion a MLX con cuantizacion a 4 bits; el autor no aporta detalles sobre el proceso de cuantizacion mas alla del resultado (878 MB frente a 1645 MB de la version de 8 bits).

Segun la model card, el modelo original fue entrenado solo en turco, utilizando partes de FLEURS y Common Voice. No se especifican el numero de horas de audio, la composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en turco, con deteccion automatica del idioma.
- Transcripcion de ingles con calidad inferior a Whisper large v3 (la model card lo advierte explicitamente).
- Manejo de audio de distintas condiciones: lectura en voz alta (FLEURS), frases cortas (Common Voice), audio de YouTube (MediaSpeech) y reuniones (AMI, solo evaluado en ingles).
- Robustez limitada en entornos ruidosos: la tasa de error sube notablemente con eco, ruido y voces superpuestas.
- Integracion con `mlx-audio` para ejecucion en hardware Apple, incluido iOS segun los tags.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y notas de voz en turco: el modelo puede procesar audio de conversaciones y generar texto, adecuado para dispositivos Apple donde la memoria es limitada gracias a su tamano de 878 MB.
- Subtitulado de contenido en turco: util para generar subtitulos de videos o podcasts en turco, aunque en audio de YouTube la tasa de error de palabras ronda el 10,9 %, por lo que requiere revision humana.
- Aplicaciones moviles de dictado en iOS: la cuantizacion a 4 bits y el formato MLX permiten integrar el modelo en apps nativas de Apple con un consumo de memoria reducido.
- Procesamiento por lotes de audio limpio (lectura de textos, audiolibros): en condiciones de audio limpio la tasa de error es del 4,7 % en turco, lo que lo hace apto para transcripcion de material leido.
- Investigacion en ASR de bajo recurso para turco: sirve como punto de partida o referencia para experimentos con modelos especializados en un solo idioma.
- Transcripcion bilingue turco-ingles en contextos controlados: aunque el ingles es mas debil, puede usarse para audio limpio en ingles (4,3 % de error en FLEURS) con cautela.
- Prototipado rapido en Mac: la libreria `mlx-audio` permite cargar el modelo y transcribir con unas pocas lineas de Python, ideal para pruebas de concepto locales.

## Benchmarks y rendimiento

Tasas de error de palabras (WER, menor es mejor) publicadas por el autor. Medidas con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test de FLEURS, con idioma detectado por el modelo, ignorando mayusculas y puntuacion.

| Version | Turco | Ingles |
|---|---|---|
| 8 bits | 4,3 % | 4,6 % |
| 4 bits (esta version) | 4,7 % | 4,3 % |

Rendimiento de la version de 4 bits en grabaciones mas dificiles:

| Grabaciones | Turco | Ingles |
|---|---|---|
| Lectura en voz alta (FLEURS, 100 clips) | 4,7 % | 4,3 % |
| Frases cortas (Common Voice 17, 200 turco y 150 ingles) | 5,8 % | 20,0 % |
| YouTube (MediaSpeech, 150) | 10,9 % | no disponible |
| Reuniones (AMI, 150) | no disponible | 21,0 % |
| Sala ruidosa (FLEURS con eco, ruido y voces simulados, 100) | 24,4 % | 29,1 % |

El autor advierte que, con 100 clips, diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 878 MB para los pesos en 4 bits; el consumo real depende del runtime y del audio procesado.
- Hardware recomendado: chips Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada, ya que el formato MLX esta disenado para estos procesadores.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple Silicon y en dispositivos iOS compatibles con MLX, segun los tags del modelo.
- Opciones de despliegue: `mlx-audio` (libreria oficial indicada en la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo ASR en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| bitig-large-v1.0-mlx-4bit (esta ficha) | no disponible | no disponible | turco (principal), ingles | Apache 2.0 | MLX safetensors 4 bits |
| turkish-sa-asr/bitig-large-v1.0 (original) | no disponible | no disponible | turco (principal), ingles | Apache 2.0 | no disponible |
| cagataydev/bitig-large-v1.0-mlx-8bit | no disponible | no disponible | turco (principal), ingles | Apache 2.0 | MLX safetensors 8 bits |
| Whisper large v3 | no disponible en esta informacion | no disponible | multilingue | licencia de OpenAI (consultar) | varios |

La comparativa con Whisper large v3 se limita a lo que indica la model card: el rendimiento en ingles de este modelo es inferior al de Whisper large v3. No se dispone de datos de parametros ni contexto para el resto de alternativas.

## Limitaciones y advertencias

- Entrenado solo en turco: el rendimiento en ingles es notablemente peor, especialmente en frases cortas (20,0 % de WER en Common Voice) y reuniones (21,0 % en AMI).
- Riesgo de sobreajuste a los dominios de entrenamiento: el autor advierte que las puntuaciones en FLEURS y Common Voice pueden ser optimistas porque el modelo se entreno con partes de esos datasets.
- Degradacion severa en audio ruidoso: 24,4 % de WER en turco y 29,1 % en ingles con eco, ruido y voces superpuestas.
- Rendimiento limitado en audio espontaneo: 10,9 % de WER en YouTube (MediaSpeech) en turco.
- No hay informacion sobre sesgos demograficos, acentos o variedades dialectales del turco.
- Riesgo de alucinacion en transcripciones: como todo modelo ASR generativo, puede producir texto plausible no presente en el audio, especialmente con audio de baja calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y de los datasets de entrenamiento (FLEURS, Common Voice) para produccion.
- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir del tamano del repositorio.
- No se documenta soporte para despliegue en GPUs NVIDIA ni en runtimes distintos de MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/bitig-large-v1.0-mlx-4bit
- Version de 8 bits: https://huggingface.co/cagataydev/bitig-large-v1.0-mlx-8bit
- Modelo base: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
