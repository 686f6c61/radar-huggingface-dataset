# aksabar/whisper-medium-odia-c1

## Resumen

whisper-medium-odia-c1 es un modelo de reconocimiento automatico del habla (ASR) para odia (oriya) desarrollado por el usuario de Hugging Face aksabar. Parte del checkpoint IndicWhisper Odia de AI4Bharat (`whisper-medium-or_alldata_multigpu`, licencia MIT) y se afina sobre 114,7 horas de audio abierto en odia, incluyendo conversaciones y monologos de SPRING-INX, habla leida de Kathbath y Common Voice 27.0. El objetivo es mejorar la transcripcion de odia conversacional, incluyendo el cambio de codigo odia-ingles, un escenario mal cubierto por los modelos genericos.

El modelo emplea la arquitectura transformer encoder-decoder de Whisper en su variante medium, con 763.857.920 parametros totales (aproximadamente 764 millones) y pesos en safetensors. Es un checkpoint intermedio: run C, paso 10.620 de 12.741 (epoca 2.5), seleccionado por el menor WER medio no ponderado (30,85 %) sobre tres conjuntos de desarrollo antes de evaluar en test.

Su relevancia radica en que Whisper no dispone de token de idioma para odia, de modo que el modelo se entrena con un prompt fijo de transcripcion sin marcas de tiempo y sin especificar idioma. Los resultados publicados muestran mejoras claras frente al IndicWhisper original en Common Voice y SPRING-INX, aunque practicamente empatan en habla leida de Kathbath.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; el autor recomienda fragmentos de ~10 s) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; inferencia en fp16 o fp32) |
| Idiomas soportados | or (odia), en (cambio de codigo odia-ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Whisper medium estandar, es decir, un transformer encoder-decoder con atencion completa, adaptado al reconocimiento de voz. Se inicializa desde IndicWhisper Odia de AI4Bharat y se afina sobre 114,7 horas de audio en odia: 73,6 h de conversaciones y monologos simulados de SPRING-INX Odia R1, 30,0 h de habla leida de Kathbath (muestreadas de forma equilibrada entre 26 hablantes) y 11,1 h de Common Voice 27.0 Odia.

El entrenamiento se realizo en varias ejecuciones (runs A, B y C). Este checkpoint corresponde al run C, paso 10.620 de 12.741 (epoca 2.5), elegido por el menor WER medio no ponderado (30,85 %) sobre tres conjuntos de desarrollo de 150 clips cada uno (Common Voice, SPRING-INX y FLEURS) antes de cualquier evaluacion en test. Como Whisper carece de token de idioma para odia, el `generation_config.json` guardado fija el prompt `<|startoftranscript|><|transcribe|><|notimestamps|>`; no debe pasarse `language` ni `task` en la inferencia. La decodificacion recomendada es greedy (`num_beams=1`) con `max_new_tokens=445`.

## Capacidades

- Transcripcion de voz a texto en odia, incluyendo habla conversacional y monologos.
- Manejo de cambio de codigo odia-ingles (palabras y expresiones en ingles dentro de frases en odia).
- Transcripcion de habla leida (noticias, corpus de lectura) y de audio de dominio abierto.
- Inferencia compatible con el pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles.
- Decodificacion greedy en fp16 o fp32; sin soporte declarado de marcas de tiempo (el prompt fija `notimestamps`).
- No se documentan capacidades de traduccion, diarizacion, tool calling ni agentes; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de conversaciones telefonicas o de atencion al cliente en odia: el modelo esta afinado sobre dialogos simulados de SPRING-INX, por lo que maneja turnos conversacionales y mezcla de palabras en ingles habitual en ese contexto.
- Subtitulado de contenido audiovisual en odia: util para generar subtitulos de videos, entrevistas o podcasts, fragmentando el audio en trozos de ~10 s para respetar la ventana practica recomendada.
- Digitalizacion de archivos de audio de habla leida (noticias, lecturas): rinde de forma comparable a IndicWhisper en Kathbath (24,0 % WER frente a 24,6 %), por lo que sirve para transcribir corpus de lectura con calidad similar al estado del arte abierto en odia.
- Investigacion en ASR de lenguas indicas: al ser un checkpoint intermedio reproducible (scripts en el repositorio del autor), es util como punto de partida para experimentos de fine-tuning o comparativas de normalizacion.
- Sistemas de accesibilidad para hablantes de odia: dictado y conversion de voz a texto en aplicaciones de asistencia, con la salvedad de que no hay token de idioma y el prompt debe respetarse.
- Procesamiento de corpus multilingues odia-ingles: transcripcion de grabaciones donde se alternan ambos idiomas, gracias al entrenamiento con datos que incluyen ese cambio de codigo.

## Benchmarks y rendimiento

Resultados publicados por el autor (WER % y CER % con normalizacion segura para odia; decodificacion greedy, fp16, `max_new_tokens=445`):

| Conjunto de test | Modelo | WER % (IC 95 %) | CER % (IC 95 %) |
|---|---|---:|---:|
| Common Voice 27.0 test (479 clips) | whisper-medium-odia-c1 (run C) | 25,2 (21,7-29,2) | 5,1 (4,1-6,4) |
| Common Voice 27.0 test | IndicWhisper Odia (AI4Bharat) | 35,6 (32,8-38,7) | 8,0 (7,1-9,1) |
| Common Voice 27.0 test | auro/whisper-cli-small-or | 59,7 (54,6-66,5) | 15,6 (13,2-19,0) |
| Kathbath test-unknown (1.862 clips) | whisper-medium-odia-c1 (run C) | 24,0 (20,9-25,9) | 6,8 (5,4-7,6) |
| Kathbath test-unknown | IndicWhisper Odia (AI4Bharat) | 24,6 (21,5-26,5) | 6,9 (5,6-7,7) |
| Kathbath test-unknown | auro/whisper-cli-small-or | 80,1 (74,9-83,6) | 27,8 (23,1-31,0) |
| SPRING-INX test (2.476 clips) | whisper-medium-odia-c1 (run C) | 40,5 (39,5-41,6) | 21,4 (20,6-22,0) |
| SPRING-INX test | IndicWhisper Odia (AI4Bharat) | 74,4 (73,3-75,6) | 46,8 (45,7-47,9) |
| SPRING-INX test | auro/whisper-cli-small-or | 98,0 (97,3-98,7) | 73,7 (72,3-75,2) |

En Kathbath test-unknown sin clips con digitos (1.506 clips), el modelo obtiene 20,9 % WER y 4,5 % CER, frente a 21,6 % WER y 4,5 % CER de IndicWhisper Odia. El autor advierte que la mejora en SPRING-INX es en parte en dominio, ya que run C entreno con el split de entrenamiento de SPRING-INX, mientras que IndicWhisper y auro no.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en fp16 para los pesos (~764 M parametros); en fp32, alrededor de 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090, A100 y H100. El modelo es pequeno para su categoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, e incluso en CPU (mas lento).
- Opciones de despliegue: pipeline de transformers, endpoints compatibles, TGI y llama.cpp/whisper.cpp mediante conversion (no se documenta conversion oficial en la model card).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER Common Voice | WER Kathbath | Licencia |
|---|---|---:|---:|---:|---|
| whisper-medium-odia-c1 | ~764 M | 30 s (practico ~10 s) | 25,2 % | 24,0 % | MIT |
| IndicWhisper Odia (AI4Bharat) | ~764 M (Whisper medium) | 30 s | 35,6 % | 24,6 % | MIT |
| auro/whisper-cli-small-or | ~244 M (Whisper small) | 30 s | 59,7 % | 80,1 % | no disponible |

## Limitaciones y advertencias

- En habla leida de Kathbath el modelo empata con IndicWhisper (24,0 % frente a 24,6 % WER; diferencia de -0,6 puntos con IC 95 % de -1,0 a +0,0), no lo supera. La mejora en SPRING-INX es en parte en dominio por haber entrenado con su split de train.
- Whisper no tiene token de idioma para odia: es obligatorio no pasar `language` ni `task` y respetar el prompt guardado; de lo contrario, la calidad puede degradarse.
- El modelo esta pensado para fragmentos de ~10 s; para grabaciones mas largas hay que dividir el audio en pausas antes de transcribir.
- Riesgo de alucinacion y de formato de numeros: los modelos Whisper afinados suelen escribir numeros como palabras, lo que infla el WER en referencias con digitos (se observa en Kathbath: 24,0 % con digitos frente a 20,9 % sin ellos).
- No se documentan sesgos especificos, pero al entrenar con corpus abiertos (Common Voice, Kathbath, SPRING-INX) puede heredar desequilibrios de hablantes y acentos.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento subyacentes (Common Voice, Kathbath, SPRING-INX) antes de un despliegue en produccion.
- Es un checkpoint intermedio (epoca 2.5) seleccionado por WER de desarrollo, no el resultado de un entrenamiento completo hasta convergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aksabar/whisper-medium-odia-c1
- Codigo y scripts reproducibles: https://github.com/AmitSahoo45/odia-asr
- Modelo base IndicWhisper Odia (AI4Bharat): https://huggingface.co/ai4bharat/whisper-medium-or_alldata_multigpu
- Modelo comparado auro/whisper-cli-small-or: https://huggingface.co/auro/whisper-cli-small-or
- Common Voice: https://commonvoice.mozilla.org/
- Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- SPRING-INX: https://huggingface.co/datasets/ai4bharat/SPRING-INX
