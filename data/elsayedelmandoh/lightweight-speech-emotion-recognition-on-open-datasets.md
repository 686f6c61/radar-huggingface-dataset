# elsayedelmandoh/lightweight-speech-emotion-recognition-on-open-datasets

## Resumen

Este repositorio contiene un clasificador ligero de emociones en voz (speech emotion recognition) desarrollado por elsayedelmandoh, basado en una red convolucional 1D de 132.806 parámetros que opera sobre espectrogramas log-mel de 128 bandas y 251 fotogramas temporales. El modelo clasifica clips de 4 segundos en seis emociones (neutral, calm, happy, sad, angry, fearful) y está diseñado explícitamente para inferencia en CPU, con una latencia media de 0,53 ms por clip en un solo núcleo.

El proyecto se apoya en el dataset público RAVDESS (Livingstone y Russo, PLOS ONE 2018), con 2.068 clips de 24 actores profesionales divididos por hablante para evitar fugas entre entrenamiento y evaluación. Se trata de un modelo pequeño y reproducible, útil como referencia docente o como componente embebido en pipelines de audio donde no hay GPU disponible.

Su relevancia actual es limitada: es un modelo de nicho con cero descargas y cero likes en Hugging Face, pensado más como ejercicio de ingeniería reproducible y comparación frente a una línea base clásica (MFCC + SVM) que como solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D sobre espectrograma log-mel (3 capas convolucionales + cabeza lineal) |
| Parametros totales | 132.806 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 segundos (64.000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en fp32, 529 KB) |
| Idiomas soportados | ingles (dataset RAVDESS en ingles) |
| Licencia | MIT (pesos y codigo); RAVDESS es CC BY 4.0 y requiere atribucion |
| Formato de pesos | PyTorch `state_dict` (`cnn1d_best.pth`) |

## Arquitectura y entrenamiento

La red es una CNN 1D con entrada de forma (128 bandas mel, 251 fotogramas temporales). Consta de tres bloques convolucionales: conv1 de 128 a 64 canales con kernel 5, padding 2, batch-norm, ReLU y maxpool 2; conv2 de 64 a 128 con la misma configuración; y conv3 de 128 a 128 con kernel 3, padding 1, batch-norm, ReLU y global average pooling. La cabeza es un dropout de 0,3 seguido de una capa lineal de 128 a 6 clases. Está inspirada en Neumann y Vu (Interspeech 2017), simplificada para CPU.

El pipeline de audio replica el de entrenamiento: carga mono a 16 kHz, pre-énfasis 0,97, recorte de silencio a 25 dB, normalización RMS con clip a 3,0, ajuste a 4 segundos (padding o truncado) y espectrograma log-mel con 128 bandas, `n_fft` 1024, hop 256 y rango 20-8000 Hz, convertido a dB respecto al máximo del clip y estandarizado por clip.

El entrenamiento se realizó sobre 2.068 clips de RAVDESS (actores 1-19 para train, 20-22 para validación, 23-24 para test, sin solapamiento de hablantes), tras descartar 384 archivos de disgust y surprised. Se usaron 80 épocas, batch 32, AdamW, OneCycleLR, weight decay 5e-4, label smoothing 0,05, SpecAugment (2 máscaras temporales de hasta 30 fotogramas y 2 de frecuencia de hasta 12 bandas) y early stopping sobre precisión de validación.

## Capacidades

- Clasificación de emociones en voz en seis clases: neutral, calm, happy, sad, angry, fearful.
- Inferencia en CPU con latencia de 0,53 ms por clip de 4 segundos en un solo núcleo.
- Entrada de audio mono a 16 kHz con ventana fija de 4 segundos (truncado o zero-padding).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto, solo etiquetas de emoción con probabilidades.
- No tiene capacidades multilingües: entrenado solo con hablantes ingleses de RAVDESS.
- No dispone de modo thinking, visión, audio generativo ni otras capacidades especiales.

## Casos de uso

- Clasificación de emociones en grabaciones cortas de laboratorio: el modelo se aplica directamente sobre clips de 4 segundos a 16 kHz y devuelve una distribución de probabilidad sobre seis emociones, adecuado para experimentos reproducibles sobre RAVDESS.
- Componente embebido en dispositivos sin GPU: con 529 KB de pesos y 0,53 ms por clip en CPU, puede integrarse en Raspberry Pi o sistemas de bajo consumo para análisis offline de audio.
- Línea base para investigación en SER: sirve como referencia rápida frente a modelos más grandes o a enfoques clásicos (MFCC + SVM), con código de inferencia y métricas publicadas.
- Docencia y formación: el repositorio incluye `model.py`, `inference.py` y notebooks de Kaggle que permiten reproducir el entrenamiento y la evaluación paso a paso.
- Filtrado previo en pipelines de audio: puede usarse para etiquetar automáticamente clips cortos en un corpus mayor antes de un análisis más costoso.
- Detección de emociones en demos interactivas: al ser un modelo de 132k parámetros, cabe en cualquier entorno de demostración sin requisitos de GPU.

## Benchmarks y rendimiento

| Split | Accuracy | Notas |
|---|---|---|
| Validación (actores 20-22, 264 clips) | 0,7538 | mejor época, seleccionada por early stopping |
| Test (actores 23-24, 176 clips) | 0,6648 | nunca usado para decisiones |
| Línea base MFCC + SVM (validación) | 0,6288 | mismo split que la CNN |
| Línea base MFCC + SVM (test, run independiente) | 0,375 | run independiente en Kaggle |

Precisión por clase en test:

| Emoción | Accuracy | Support |
|---|---|---|
| neutral | 0,500 | 16 |
| calm | 0,656 | 32 |
| happy | 0,469 | 32 |
| sad | 0,750 | 32 |
| angry | 0,844 | 32 |
| fearful | 0,688 | 32 |

Latencia en CPU (test, un núcleo): 0,53 ms de media, 0,50 ms de mediana, 0,86 ms en p99. El azar en seis clases es 16,7 %. Un entrenamiento independiente desde cero con la misma arquitectura y split alcanzó 52,3 % de accuracy en test con macro-F1 de 0,4639, lo que indica alta varianza entre semillas.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para CPU y pesa 529 KB en disco.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y también en CPU de un solo núcleo.
- Opciones de despliegue: PyTorch nativo mediante `model.py` e `inference.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,53 ms de media por clip de 4 segundos en un núcleo; el throughput depende del número de núcleos y del pipeline de extracción de características.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CNN 1D, RAVDESS) | 132.806 | 4 s a 16 kHz | 0,6648 accuracy en test | MIT | Hugging Face, GitHub, Kaggle |
| MFCC + SVM (línea base del mismo autor) | no disponible | 4 s a 16 kHz | 0,6288 validación / 0,375 test en run independiente | MIT (código) | Kaggle |
| Modelos SER basados en wav2vec2 o HuBERT | millones de parámetros | variable | no disponible en la información proporcionada | variable | Hugging Face |

No se dispone de comparativas publicadas frente a modelos SER más grandes en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con emociones actuadas de 24 actores profesionales en estudio; voz real, otros idiomas y micrófonos ruidosos quedan fuera de distribución y no se han probado.
- Ventana fija de 4 segundos a 16 kHz: audio más largo se trunca y audio más corto se rellena con ceros.
- Solo seis clases; las clases disgust y surprised de RAVDESS se descartaron por incompatibilidad con el canal de canción.
- Las clases happy y neutral son débiles: happy se confunde a menudo con calm o fearful (9 de 32) y neutral alcanza solo el 50 % sobre 16 clips.
- La precisión en test varía mucho entre ejecuciones (52,3 % a 66,5 % en runs independientes), por lo que debe tratarse como un rango aproximado en hablantes no vistos.
- El 75,4 % de validación es optimista por construcción, al proceder de la época seleccionada por early stopping.
- Licencia MIT para pesos y código, pero RAVDESS es CC BY 4.0 y exige atribución al dataset en cualquier uso.
- Riesgo de alucinación no aplica (no es generativo), pero sí de clasificaciones erróneas en dominios fuera de distribución.
- El repositorio tiene cero descargas y cero likes, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/elsayedelmandoh/lightweight-speech-emotion-recognition-on-open-datasets
- GitHub: https://github.com/elsayedelmandoh/lightweight-speech-emotion-recognition-on-open-datasets
- Notebook de Kaggle: https://www.kaggle.com/code/elsayedelmandoh/ravdess-speech-emotion-1d-cnn-vs-svm
- Portfolio del autor: https://elsayedelmandoh.github.io/
- Dataset RAVDESS: https://zenodo.org/record/1188976
