# arsentev-ai/wav2vec2-large-robust-alternative-age-gender

## Resumen

`wav2vec2-large-robust-alternative-age-gender` es un modelo de clasificacion de audio desarrollado por Evgenii Arsentev (organizacion `arsentev-ai`) que estima la edad y el genero del hablante a partir de una senal de audio en bruto. Se construye mediante fine-tuning de `facebook/wav2vec2-large-robust` (24 capas, 317,5 millones de parametros) sobre el split en ingles de Common Voice 17.0, con una arquitectura y un orden de salidas identicos a los del modelo `audeering/wav2vec2-large-robust-24-ft-age-gender`, de modo que funciona como reemplazo directo cambiando unicamente el nombre del modelo en el codigo de inferencia.

Su relevancia principal es la licencia: el modelo de audeering se distribuye bajo CC BY-NC-SA 4.0, lo que prohibe el uso comercial, mientras que esta alternativa se publica bajo Apache-2.0, permitiendo integrarla en productos comerciales. El modelo devuelve una prediccion de edad en el rango 0-1 (equivalente a 0-100 anos), probabilidades para las clases mujer, hombre y nino, y los estados pooled de la ultima capa del transformer. El autor reporta una precision de genero de 0,9651 en Common Voice 17 EN test y un error absoluto medio de edad de 6,27 anos en el mismo conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer de 24 capas) con cabeza de clasificacion personalizada |
| Parametros totales | 317.542.020 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente de la longitud de la senal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-large-robust`, un encoder Wav2Vec2 de 24 capas transformer preentrenado de forma auto-supervisada sobre audio sin etiquetar, y anade una cabeza de clasificacion (`ModelHead`) con una capa densa, dropout y una proyeccion final hacia las salidas de edad y genero. La salida de edad se expresa en el rango aproximado 0-1 (multiplicable por 100 para obtener anos) y la de genero como probabilidades sobre las clases mujer, hombre y nino; adicionalmente se exponen los estados pooled de la ultima capa transformer.

El fine-tuning se realizo sobre el split en ingles de Common Voice 17.0 (`fsicoli/common_voice_17_0`, licencia CC0). No se dispone en la informacion proporcionada del numero de tokens, horas de audio, composicion exacta del dataset ni de si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo discriminativo de clasificacion). El autor indica que la arquitectura y el orden de salidas replican los del modelo de audeering para garantizar compatibilidad drop-in con el codigo existente.

## Capacidades

- Estimacion de edad del hablante como valor continuo en el rango 0-1 (0-100 anos).
- Clasificacion de genero en tres clases: mujer, hombre y nino, con probabilidades por clase.
- Extraccion de representaciones: devuelve los estados pooled de la ultima capa transformer, utiles como embeddings de voz para tareas posteriores.
- Entrada de audio en bruto a cualquier frecuencia de muestreo (el script de ejemplo del repositorio gestiona el remuestreo).
- Inferencia en CPU o GPU.
- Compatibilidad drop-in con el codigo de uso de `audeering/wav2vec2-large-robust-24-ft-age-gender`.
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales mas alla del audio.

## Casos de uso

- Analitica de audiencia en medios y publicidad: clasificar grabaciones o llamadas para segmentar por franja de edad y genero, aprovechando la licencia Apache-2.0 que permite uso comercial sin restricciones del modelo original no comercial.
- Atencion al cliente y telefonia: enrutar llamadas o adaptar el tono de la respuesta automatica segun el perfil demografico estimado del interlocutor, con la ventaja de procesar audio en bruto sin transcripcion previa.
- Investigacion academica en linguistica y ciencias sociales: analizar corpus de voz etiquetados por edad y genero con un modelo de pesos abiertos y licencia permisiva, reproducible y citable (DOI Zenodo disponible).
- Moderacion y verificacion de edad en plataformas: estimar si un hablante es menor (clase nino) como senal auxiliar en flujos de control de acceso o proteccion de menores, siempre como indicador probabilistico y no como decision automatica.
- Generacion de datos sinteticos y aumentacion: usar las predicciones de edad y genero para etiquetar automaticamente clips de voz en pipelines de entrenamiento de modelos TTS o de reconocimiento de hablante.
- Sistemas de recomendacion de contenido audio: personalizar recomendaciones de podcasts o audiolibros a partir del perfil demografico inferido de la voz del usuario.
- Investigacion sobre sesgos en modelos de voz: emplear el modelo como referencia para medir disparidades de precision entre grupos de edad y genero en conjuntos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Reconocimiento de genero (mujer vs hombre) | Common Voice 17.0 EN test | Accuracy | 0,9651 |
| Estimacion de edad | Common Voice 17.0 EN test | MAE (anos) | 6,27 |
| Reconocimiento de genero (mujer vs hombre) | VCTK (2.180 clips) | Accuracy | 0,9913 |
| Estimacion de edad | VCTK (2.180 clips) | MAE (anos) | 6,63 |
| Reconocimiento de genero (mujer vs hombre) | LibriSpeech test-clean + test-other (1.460 clips) | Accuracy | 0,9534 |

Segun la model card, la precision de genero es superior o equivalente a la de ambos modelos de audeering en los tres conjuntos, y el error de edad es aproximadamente la mitad en Common Voice (6,3 frente a 11,3 anos), pero mayor en VCTK (6,6 frente a 4,7 anos).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB de pesos; en FP16/BF16, alrededor de 650 MB, mas el overhead de activaciones y del feature extractor.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para FP16; A100, H100, L4 o RTX 4090 ofrecen margen sobrado y permiten procesar lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1660, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (probado con `transformers 5.27.1` y `torch 2.15.0` segun la model card), con `soundfile` y `scipy` para carga de audio; exportacion a ONNX o TorchScript posible aunque no documentada en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste dominante es la extraccion de caracteristicas Wav2Vec2 sobre la duracion del clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Genero (CV17 EN) | Edad MAE (CV17 EN) | Licencia | Uso comercial |
|---|---|---|---|---|---|---|
| `arsentev-ai/wav2vec2-large-robust-alternative-age-gender` | 317,5 M | audio en bruto, Wav2Vec2 24 capas | 0,9651 | 6,27 anos | Apache-2.0 | Si |
| `audeering/wav2vec2-large-robust-24-ft-age-gender` | no disponible en la informacion | audio en bruto, Wav2Vec2 24 capas | inferior o equivalente segun el autor | 11,3 anos segun el autor | CC BY-NC-SA 4.0 | No |
| `audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim` (referencia de la familia audeering) | no disponible en la informacion | audio en bruto, Wav2Vec2 12 capas | no aplica (emocion) | no aplica | CC BY-NC-SA 4.0 | No |

La comparativa directa mas relevante es frente a `audeering/wav2vec2-large-robust-24-ft-age-gender`: misma arquitectura y mismo contrato de salida, con la diferencia clave de la licencia Apache-2.0 y un MAE de edad notablemente menor en Common Voice pero mayor en VCTK.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: el rendimiento en otros idiomas no esta garantizado ni documentado.
- El MAE de edad en VCTK (6,63 anos) es peor que el del modelo de audeering (4,7 anos segun el autor); la mejora en edad no es uniforme entre dominios.
- Riesgo de sesgo demografico: la estimacion de genero binaria (mujer/hombre) y la clase nino pueden no representar adecuadamente voces no binarias, acentos no nativos o condiciones acusticas adversas.
- La edad se predice como un valor continuo en 0-1; errores de varios anos son esperables y el modelo no debe usarse como unico criterio en decisiones sensibles (verificacion de edad, creditos, contratacion).
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de los datasets de evaluacion (VCTK y LibriSpeech tienen sus propias licencias para su uso).
- No se documentan tipos de cuantizacion ni formatos alternativos (GGUF, ONNX); el despliegue en entornos sin PyTorch requeriria conversion propia.
- El modelo no genera texto ni mantiene conversaciones; es puramente discriminativo.

## Enlaces

- Hugging Face: https://huggingface.co/arsentev-ai/wav2vec2-large-robust-alternative-age-gender
- Repositorio GitHub (codigo y evaluacion): https://github.com/arsentev-ai/wav2vec2-large-robust-alternative-age-gender
- Script de ejemplo (quickstart): https://github.com/arsentev-ai/wav2vec2-large-robust-alternative-age-gender/blob/main/examples/quickstart.py
- Changelog: https://github.com/arsentev-ai/wav2vec2-large-robust-alternative-age-gender/blob/main/CHANGELOG.md
- DOI Zenodo: https://doi.org/10.5281/zenodo.25308942
- Modelo base: https://huggingface.co/facebook/wav2vec2-large-robust
- Modelo de referencia (audeering, no comercial): https://huggingface.co/audeering/wav2vec2-large-robust-24-ft-age-gender
- Dataset Common Voice 17.0: https://huggingface.co/datasets/fsicoli/common_voice_17_0
