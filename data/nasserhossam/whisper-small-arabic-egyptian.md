# NasserHossam/whisper-small-arabic-egyptian

## Resumen

whisper-small-arabic-egyptian es un ajuste fino (fine-tuning) de openai/whisper-small, el modelo de reconocimiento automatico del habla (ASR) de OpenAI, especializado en arabe egipcio (ar_eg). Lo desarrolla NasserHossam como parte de un proyecto mas amplio de comprension del habla en arabe, donde este modelo actua como la etapa de transcripcion previa a modulos de emocion, hablante, palabras clave y resumen.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper small, con 241,7 millones de parametros, y se ha ajustado sobre la particion de entrenamiento del dataset FLEURS en su configuracion ar_eg. El resultado es un modelo ligero y con licencia Apache 2.0 que alcanza un WER normalizado del 24,63 % en el conjunto de test de FLEURS ar_eg (428 muestras), lo que supone una mejora respecto al checkpoint base para este dialecto concreto.

Es relevante porque el arabe egipcio es un dialecto con escasa representacion en los modelos ASR multilingues genericos, y este ajuste ofrece una alternativa de bajo coste computacional (entrenado en una sola Tesla T4) para transcripcion de voz en dicho dialecto, con un pipeline estandar de transformers y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos (configuracion estandar de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar), con especializacion en dialecto egipcio (ar_eg) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura estandar de Whisper small: un encoder transformer que procesa espectrogramas mel de audio muestreado a 16 kHz y un decoder autorregresivo que genera tokens de transcripcion, con tareas y idioma controlados mediante tokens especiales. El ajuste fino se realizo sobre la particion de entrenamiento de FLEURS ar_eg, con audio remuestreado a 16 kHz y filtrado de clips corruptos.

El entrenamiento uso un batch efectivo de 16 (2 x 8 con acumulacion de gradientes), tasa de aprendizaje de 5e-6 con schedule coseno y 200 pasos de warmup, weight decay de 0.05, precision fp16 y un maximo de 2000 pasos, con evaluacion cada 200 pasos y early stopping con paciencia 5. Se aplico aumento de datos solo en entrenamiento: ruido gaussiano, estiramiento temporal de mas o menos 10 %, desplazamiento de tono de mas o menos 1,5 semitonos, escalado de volumen y relleno de silencio. Todo el entrenamiento se ejecuto en una unica Tesla T4 en Kaggle. El entrenamiento se detuvo en el paso 1600 y se conservo el checkpoint del paso 600, que obtuvo el mejor WER de validacion (22,98 %).

## Capacidades

- Transcripcion de voz a texto en arabe egipcio, con salida de texto plano.
- Reconocimiento de habla leida (FLEURS) con normalizacion de texto arabe: eliminacion de diacriticos, unificacion de variantes de alef, teh marbuta y yeh, y eliminacion de puntuacion en la evaluacion.
- Soporte del pipeline automatic-speech-recognition de transformers con parametros de generacion de idioma y tarea.
- Integracion como etapa ASR en un pipeline mayor de comprension del habla (emocion, hablante, palabras clave, resumen).
- Capacidades multilingues limitadas al arabe; no se declara soporte de otros idiomas.
- No se declara soporte de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y entrevistas en arabe egipcio: el modelo convierte audio de 16 kHz en texto para actas o busquedas posteriores, con un WER de referencia del 24,63 % en habla leida.
- Subtitulado de contenido audiovisual egipcio: permite generar subtitulos automaticos en arabe para videos de YouTube o archivos de medios, con revision humana posterior dada la tasa de error.
- Preprocesado para analisis de sentimiento y emocion: al ser la etapa ASR de un pipeline de comprension del habla, su salida alimenta modelos de emocion y resumen sobre conversaciones en dialecto egipcio.
- Investigacion en ASR dialectal: sirve como punto de partida (baseline) para experimentos de ajuste fino en otros dialectos arabes, dado su bajo coste de entrenamiento en una sola GPU T4.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de grabaciones para construir indices de texto buscables en bibliotecas de audio en arabe egipcio.
- Prototipado rapido en aplicaciones de voz: su tamano de 241,7 millones de parametros y su licencia Apache 2.0 permiten desplegarlo en entornos de desarrollo y pruebas sin coste de licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto | Muestras | WER normalizado |
|---|---|---|
| FLEURS ar_eg validation (mejor checkpoint, paso 600) | no disponible | 22,98 % |
| FLEURS ar_eg test | 428 | 24,63 % |

Evolucion del WER de validacion durante el entrenamiento:

| Paso | WER validacion | Perdida validacion |
|---|---|---|
| 200 | 24,86 % | 0,655 |
| 400 | 23,39 % | 0,374 |
| 600 | 22,98 % | 0,381 |
| 800 | 23,67 % | 0,401 |
| 1000 | 23,75 % | 0,430 |
| 1200 | 23,26 % | 0,452 |
| 1400 | 23,35 % | 0,465 |
| 1600 | 23,45 % | 0,472 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano (241,7 M de parametros) es esperable que quepa en GPUs de consumo con varios GB de VRAM, pero no se confirma en la informacion proporcionada.
- GPU de entrenamiento documentada: una Tesla T4 (Kaggle) con fp16.
- GPU recomendadas: no disponibles; el autor solo documenta la T4 para entrenamiento.
- Despliegue: pipeline de transformers (probado con transformers 4.57.6, datasets 3.6.0 y torch 2.11). Otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS ar_eg test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-arabic-egyptian | 241,7 M | audio de 30 s | 24,63 % (declarado) | Apache 2.0 | Hugging Face |
| openai/whisper-small (base) | 241,7 M | audio de 30 s | no disponible | Apache 2.0 | Hugging Face |
| whisper-large-v3 | no disponible en esta ficha | audio de 30 s | no disponible | Apache 2.0 | Hugging Face |

No se dispone de resultados comparativos de otros modelos en la informacion proporcionada; la comparativa se limita a la relacion de modelo base y tamano.

## Limitaciones y advertencias

- El WER de referencia se obtuvo sobre FLEURS, que es habla leida; en habla espontanea, con ruido o con code-switching en arabe egipcio se espera un WER considerablemente mayor.
- Los numeros se transcriben a menudo como palabras habladas o digitos fusionados (por ejemplo, "06:30" puede salir como "36"), lo que exige postprocesado para aplicaciones que dependan de cifras.
- El modelo solo declara soporte de arabe; no se garantiza su comportamiento en otros idiomas.
- Riesgo de alucinacion inherente a los modelos ASR generativos de la familia Whisper, especialmente en segmentos de silencio o audio de baja calidad.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- No se documentan sesgos especificos; al entrenarse solo con FLEURS ar_eg, la cobertura de acentos, registros y hablantes fuera de ese corpus es limitada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NasserHossam/whisper-small-arabic-egyptian
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Proyecto Arabic Speech Understanding: https://github.com/NasserHossam/Arabic-Speech-Recognition-ASR
