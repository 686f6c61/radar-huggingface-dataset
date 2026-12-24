# elsayedelmandoh/lightweight-speech-emotion-recognition-on-open-datasets

## Resumen

Modelo ligero de reconocimiento de emociones en voz (speech emotion recognition) publicado por elsayedelmandoh en Hugging Face. Se trata de una red convolucional 1D entrenada sobre espectrogramas log-mel para clasificar clips de audio de 4 segundos en seis emociones: neutral, calm, happy, sad, angry y fearful. El desarrollo se enmarca en el proyecto academico cisc867, cuyo codigo y notebooks estan publicados en GitHub y Kaggle.

Su relevancia practica radica en el perfil de recursos: 132.806 parametros, 529 KB en disco y aproximadamente 0,5 ms por clip de 4 segundos en un solo nucleo de CPU. Esta pensado explicitamente para inferencia en CPU, lo que lo aleja de los modelos de audio basados en transformers y lo acerca a escenarios de prototipado, docencia y sistemas embebidos con presupuesto de computo minimo.

El checkpoint publicado obtiene un 66,48 % de accuracy en el split de test con hablantes nunca vistos (176 clips, actores 23-24), frente al 16,7 % del azar en seis clases. El autor advierte de que los reruns desde cero de la misma arquitectura caen entre el 44,3 % y el 52,3 %, por lo que el resultado debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D sobre espectrogramas log-mel (128 bandas x 251 frames) |
| Parametros totales | 132.806 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 4 segundos (64.000 muestras a 16 kHz) |
| Tipos de cuantizacion | No disponible; pesos en precision nativa PyTorch (float32) |
| Idiomas soportados | Ingles (dataset RAVDESS) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`cnn1d_best.pth`, 529 KB) |

## Arquitectura y entrenamiento

La red tiene tres bloques convolucionales seguidos de una cabeza de clasificacion: conv1 (128 a 64 canales, kernel 5, batch-norm, ReLU, maxpool 2), conv2 (64 a 128 canales, kernel 5, batch-norm, ReLU, maxpool 2) y conv3 (128 a 128 canales, kernel 3, batch-norm, ReLU, global average pool), con dropout 0,3 y una capa lineal de 128 a 6 clases. Sigue la propuesta de Neumann y Vu (Interspeech 2017), simplificada para inferencia en CPU.

El pipeline de audio replica el usado en entrenamiento: mono a 16 kHz, pre-enfasis 0,97, recorte de silencio a 25 dB, normalizacion RMS con clipping a 3,0, padding o truncado a 4 segundos y espectrograma log-mel de 128 bandas con `n_fft` 1024, hop 256 y rango 20-8000 Hz, convertido a dB respecto al maximo del clip y estandarizado por clip.

Se entreno sobre RAVDESS (2.068 clips tras descartar disgust y surprised), con split disjunto por hablante: 1.628 clips de entrenamiento (actores 1-19), 264 de validacion (actores 20-22) y 176 de test (actores 23-24). Hiperparametros: 80 epocas, batch 32, AdamW, OneCycleLR, weight decay 5e-4, label smoothing 0,05 y spec-augment (2 mascaras temporales de hasta 30 frames y 2 en frecuencia de hasta 12 bandas), con early stopping sobre accuracy de validacion. No se menciona RLHF ni DPO; es un entrenamiento supervisado puro con etiquetas del dataset.

## Capacidades

- Clasificacion de emociones en voz en seis clases cerradas: neutral, calm, happy, sad, angry y fearful.
- Extraccion integrada de caracteristicas log-mel y preprocesado de audio en el script `inference.py`.
- Inferencia en CPU de un solo nucleo con latencia sub-milisegundo por clip.
- Salida de probabilidades por clase via softmax, util para umbrales y analisis de confusion.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso.
- No tiene modo de pensamiento ni capacidades multimodal mas alla del audio.
- Multilingue: no. Entrenado unicamente con hablantes de ingles de RAVDESS.

## Casos de uso

- Prototipado academico y docencia en procesamiento de audio: el modelo y el pipeline completo ocupan menos de 600 KB, por lo que se puede desplegar en portatiles sin GPU para ilustrar un flujo end-to-end de clasificacion con datos reales.
- Sistemas embebidos con presupuesto de computo minimo: con 0,53 ms medios por clip en un nucleo, es viable integrar la clasificacion en un dispositivo de borde con Raspberry Pi o microcontrolador Linux para preetiquetado de grabaciones.
- Analisis de corpus existentes: preclasificar grandes colecciones de clips de 4 segundos para priorizar revision humana. La velocidad de CPU permite procesar miles de clips por minuto en un modesto servidor.
- Linea base reproducible en investigacion: al publicar configuracion, splits y metricas, sirve como referencia cuantitativa (66,48 % de accuracy en test) para comparar arquitecturas mas grandes en el mismo dataset y particion.
- Experimento de comparacion CNN frente a clasico: el repo y el notebook de Kaggle incluyen el baseline MFCC + SVM en el mismo split, lo que permite mostrar en un articulo o clase como un modelo de 132k parametros supera a un SVM (0,6288 de validacion frente a 0,7538 del CNN).
- Filtrado preliminar en aplicaciones de atencion al cliente con audio en ingles: por su coste casi nulo, puede usarse como primera etapa para detectar enfado o calma y decidir si se deriva a un analisis mas costoso o a un humano.

## Benchmarks y rendimiento

| Split | Metrica | Valor |
|---|---|---|
| Validacion (actores 20-22, 264 clips) | Accuracy | 0,7538 |
| Test (actores 23-24, 176 clips) | Accuracy | 0,6648 |
| Test | Chance (6 clases) | 0,1667 |
| Validacion, baseline MFCC + SVM | Accuracy | 0,6288 |
| Rerun desde cero (Kaggle, v. actual) | Accuracy en test | 0,443 |
| Rerun desde cero (Kaggle, v. anterior) | Accuracy en test | 0,523 |
| Rerun, baseline SVM | Accuracy en test | 0,375 aproximadamente |

Rendimiento por clase en el split de test:

| Emocion | Accuracy | Soporte |
|---|---|---|
| neutral | 0,500 | 16 |
| calm | 0,656 | 32 |
| happy | 0,469 | 32 |
| sad | 0,750 | 32 |
| angry | 0,844 | 32 |
| fearful | 0,688 | 32 |

Latencia en CPU, un nucleo, sobre el split de test: 0,53 ms de media, 0,50 ms de mediana, 0,86 ms en el percentil 99.

## Requisitos de hardware

- VRAM: practicamente nula; el modelo cabe en memoria y se ejecuta en CPU con 529 KB de pesos.
- GPU recomendada: ninguna. El autor lo disena explicitamente para CPU, aunque podria ejecutarse en cualquier GPU por inercia de PyTorch.
- Cabe en cualquier GPU consumer y en CPU de portatil o de placa embebida.
- Opciones de despliegue: PyTorch puro (script `inference.py`), exportacion a ONNX o TorchScript no documentada; no hay versiones GGUF, Ollama, vLLM ni TGI.
- Latencia: 0,50 ms mediana y 0,86 ms p99 por clip de 4 segundos en un solo nucleo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en RAVDESS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CNN 1D) | 132.806 | 4 s fijos | 0,6648 en test (66,48 %) | MIT | HF y GitHub |
| Baseline MFCC + RBF SVM del mismo autor | No disponible | 4 s fijos | 0,6288 en validacion; 0,375 en rerun de test | No indicada | Notebook de Kaggle |
| wav2vec2 / HuBERT fine-tuned para SER | Del orden de 90M a 300M | Variable | No disponible en la informacion | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado con emociones actuadas por 24 actores profesionales grabadas en estudio; domina vocabulario controlado y voz inglesa clara. Voz real, ruido ambiente, microfonos pobres y otros idiomas quedan fuera de distribucion y no han sido probados por el autor.
- Ventana fija de 4 segundos a 16 kHz: audio mas largo se trunca y audio mas corto se rellena con ceros, lo que degrada la prediccion en clips reales de duracion variable.
- Clases limitadas a seis; disgust y surprised se eliminaron del dataset por incompatibilidad con el canal de cancion. No se detectan otras emociones.
- Clases debiles: happy se confunde a menudo con calm o fearful (9 de 32 clips) y neutral solo acierta el 50 % sobre 16 clips. Angry y sad son las clases fiables.
- El 75,38 % de validacion es optimista por construccion: es la epoca seleccionada por early stopping. El dato honesto de generalizacion es el 66,48 % de test.
- Inestabilidad entre ejecuciones: reruns desde cero oscilan entre 44,3 % y 52,3 % de accuracy en test. El checkpoint publicado queda en el extremo alto del rango, segun el propio autor.
- Dependencia del dataset RAVDESS (CC BY 4.0): requiere atribucion en publicaciones y productos derivados. Los pesos y el codigo se publican bajo MIT.
- Sin soporte para produccion industrial: no hay version cuantizada, ni batch optimizado, ni evaluacion en hablantes enmascarados por acentos, edades o condiciones acusticas.

## Enlaces

- Hugging Face: https://huggingface.co/elsayedelmandoh/lightweight-speech-emotion-recognition-on-open-datasets
- GitHub del proyecto: https://github.com/elsayedelmandoh/cisc867-lightweight-speech-emotion-recognition
- Notebook de Kaggle (CNN 1D frente a SVM): https://www.kaggle.com/code/elsayedelmandoh/ravdess-speech-emotion-1d-cnn-vs-svm
- Portfolio del autor: https://elsayedelmandoh.github.io/
- Dataset RAVDESS: https://zenodo.org/record/1188976
