# Ansu/whisper-large-v2-basque

## Resumen

Whisper large-v2 basque es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) Whisper large-v2 de OpenAI, publicado por el usuario Ansu en Hugging Face. El modelo toma el checkpoint original de 1.550 millones de parametros y lo especializa en la transcripcion de audio en euskera (codigo de idioma `eu`), un idioma de bajos recursos para el que los modelos multilingues genericos suelen ofrecer tasas de error elevadas. El ajuste se realizo sobre un corpus compuesto por tres fuentes: un conjunto denominado `composite_eu`, el corpus Faktoria y el corpus Dialektoak.

El modelo es relevante porque cubre una necesidad concreta: la transcripcion automatica fiable de euskera, incluyendo variantes dialectales, en un contexto en el que existen pocos modelos ASR especializados y publicados abiertamente para este idioma. Con 1.609.692.160 parametros en formato safetensors y un repositorio de 3,2 GB, mantiene la arquitectura encoder-decoder transformer original de Whisper, por lo que es compatible con el ecosistema Transformers y con las herramientas de inferencia habituales para Whisper.

La model card declara un WER de 11,68 sobre el conjunto de evaluacion, obtenido tras 5.000 pasos de entrenamiento. La licencia Apache 2.0 permite uso comercial, lo que facilita su integracion en productos y servicios. No obstante, la documentacion del autor es minima: no se detalla la composicion exacta de los datasets, el volumen de horas de audio ni las condiciones de evaluacion, lo que limita la reproducibilidad de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) |
| Parametros totales | 1.609.692.160 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper) |
| Tipos de cuantizacion | no disponible en la model card; al ser compatible con Transformers y whisper.cpp, admite cuantizaciones estandar (int8, float16) mediante herramientas externas |
| Idiomas soportados | euskera (`eu`) como idioma objetivo del ajuste |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v2`, un transformer encoder-decoder con 1.550 millones de parametros disenado para ASR multilingue y traduccion de voz. Whisper procesa el audio como espectrogramas mel logaritmicos en ventanas de 30 segundos y genera la transcripcion de forma autorregresiva, con tokens especiales de control de idioma y de tarea. El ajuste fino conserva esta arquitectura completa y solo modifica los pesos mediante entrenamiento supervisado sobre pares audio-transcripcion en euskera.

El entrenamiento se realizo con los siguientes hiperparametros declarados: tasa de aprendizaje 2e-05, optimizador Adam con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 500 pasos de calentamiento, 5.000 pasos totales, batch efectivo de 512 (256 por dispositivo en 2 GPUs), precision mixta nativa AMP y semilla 42. Se emplearon Transformers 4.38.0, PyTorch 2.1.1+cu121 y Datasets 2.8.0. El corpus de entrenamiento combina `composite_eu`, Faktoria y Dialektoak; la model card no especifica el numero de horas, la proporcion de cada fuente ni si se aplicaron tecnicas de aumento de datos o de RLHF (no procede en ASR supervisado).

## Capacidades

- Transcripcion de voz a texto en euskera, incluyendo variedades dialectales presentes en el corpus Dialektoak.
- Reconocimiento de audio en ventanas de hasta 30 segundos por segmento, con encadenamiento de segmentos para audios mas largos.
- Generacion de marcas temporales a nivel de segmento propias de Whisper (timestamps), utiles para subtitulado.
- Capacidad multilingue heredada del modelo base, aunque el ajuste esta orientado a euskera y el rendimiento en otros idiomas no esta documentado.
- Compatibilidad con el pipeline ASR de Transformers y con herramientas derivadas de Whisper (whisper.cpp, faster-whisper, WhisperX) mediante conversion de pesos.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo puramente ASR.

## Casos de uso

- Subtitulado automatico de contenido audiovisual en euskera: el modelo genera transcripciones con marcas temporales que pueden alinearse con el video para producir subtitulos en euskera en plataformas de streaming o television autonomica.
- Transcripcion de reuniones y actas administrativas: en administraciones publicas del Pais Vasco y Navarra, permite convertir sesiones orales en texto para generar actas y facilitar la accesibilidad, con la ventaja de la licencia Apache 2.0 para uso institucional.
- Atencion al cliente en euskera: integrado en un pipeline de telefonia o chat de voz, transcribe las consultas de los usuarios para su clasificacion y enrutamiento, cubriendo un idioma que los ASR genericos suelen degradar.
- Investigacion linguistica y corpus orales: permite transcribir entrevistas y grabaciones de campo en euskera, incluyendo variantes dialectales, para construir corpus anotados y estudiar fonetica y morfologia.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en directo de clases, charlas y eventos en euskera, con la posibilidad de desplegar el modelo en local para evitar enviar audio a servicios en la nube.
- Archivado y busqueda de fondos sonoros: transcripcion masiva de archivos de radio y television en euskera para indexar y permitir busqueda por texto sobre el contenido hablado.
- Educacion: transcripcion de clases y materiales docentes en euskera para generar apuntes y material de repaso, aprovechando que el modelo cabe en una GPU de consumo con cuantizacion.

## Benchmarks y rendimiento

La model card declara un unico resultado sobre el conjunto de evaluacion, sin detallar su composicion ni el numero de muestras:

| Metrica | Valor |
|---|---|
| WER (conjunto de evaluacion) | 11,6794 |
| Loss (conjunto de evaluacion) | 0,2286 |

Evolucion durante el entrenamiento (seleccion de pasos):

| Paso | Epoca | Validation loss | WER |
|---|---|---|---|
| 500 | 0,42 | 0,2822 | 18,4744 |
| 1500 | 1,26 | 0,2257 | 13,1672 |
| 2500 | 2,10 | 0,2094 | 12,1473 |
| 3500 | 2,94 | 0,2047 | 11,5891 |
| 5000 | 4,20 | 0,2286 | 11,6794 |

El mejor WER se alcanza en el paso 3500 (11,5891); el checkpoint final presenta un ligero sobreajuste respecto a ese punto. No se han publicado comparaciones con otros modelos ASR en euskera en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en float16, aproximadamente 3,2 GB de pesos mas memoria de activaciones y cache; en la practica se recomienda un minimo de 6-8 GB de VRAM para inferencia comoda con batch pequeno.
- En cuantizacion int8 (via faster-whisper o whisper.cpp), el modelo puede ejecutarse con alrededor de 2 GB de memoria, lo que permite desplegarlo en GPUs de consumo modestas.
- GPU recomendadas: A100 o H100 para procesamiento por lotes de alto volumen; RTX 4090, RTX 3090 o RTX A6000 para produccion en un solo nodo; RTX 3060 (12 GB) o superior para uso en consumer.
- Tambien es viable en CPU mediante whisper.cpp, con latencia mayor pero suficiente para transcripcion por lotes no interactiva.
- Opciones de despliegue: pipeline ASR de Transformers, faster-whisper (CTranslate2), whisper.cpp, WhisperX (con diarizacion y alineamiento) y servidores de inferencia compatibles con Transformers como TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware, del backend y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER en euskera | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ansu/whisper-large-v2-basque | 1.609.692.160 | 30 s por ventana | 11,68 (conjunto propio) | Apache 2.0 | Hugging Face |
| openai/whisper-large-v2 | 1.550 millones | 30 s por ventana | no disponible | Apache 2.0 | Hugging Face, uso amplio |
| openai/whisper-large-v3 | no disponible en esta ficha | 30 s por ventana | no disponible | Apache 2.0 | Hugging Face |

La comparacion directa con Whisper large-v2 original y con large-v3 no puede cuantificarse porque no se han publicado en la informacion disponible resultados de WER en euskera para esos checkpoints. El valor diferencial de este modelo es el ajuste especifico al idioma y la inclusion de variantes dialectales en el entrenamiento.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed"): no se documenta la composicion del dataset, el numero de horas de audio ni el protocolo de evaluacion.
- El WER de 11,68 corresponde a un conjunto de evaluacion no descrito, por lo que no es directamente comparable con cifras publicadas de otros sistemas.
- El modelo esta especializado en euskera; su rendimiento en otros idiomas puede degradarse respecto al modelo base y no esta documentado.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio musical; se recomienda aplicar deteccion de voz (VAD) y filtros de confianza en produccion.
- Sesgos: al entrenarse con un corpus no descrito, puede presentar sesgos hacia las variedades dialectales mejor representadas y peor rendimiento en acentos o registros poco presentes en los datos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene conservar el aviso de licencia y verificar las condiciones de los corpus de entrenamiento (Faktoria, Dialektoak) si se redistribuye el modelo.
- El checkpoint final muestra un ligero sobreajuste respecto al mejor punto de validacion (paso 3500); para produccion puede ser preferible evaluar ambos checkpoints.
- No hay informacion sobre latencia, throughput ni pruebas en dominios ruidosos (telefonia, audio de campo), lo que exige validacion propia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ansu/whisper-large-v2-basque
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- WhisperX: https://github.com/m-bain/whisperX
