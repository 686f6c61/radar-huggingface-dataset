# michsethowusu/kolokwa-classifier

## Resumen

Kolokwa-classifier es un modelo de clasificación de audio derivado de `facebook/wav2vec2-xls-r-300m`, ajustado por michsethowusu en el marco de la iniciativa AfriSpeech. Su tarea es distinguir entre dos registros del habla de Liberia: el kolokwa (pidgin liberiano auténtico, clase 1) y el inglés liberiano formal (clase 0), operando directamente sobre formas de onda de audio a 16 kHz mono sin necesidad de transcripciones.

El modelo resuelve un problema concreto de filtrado y curación de corpus para pipelines de reconocimiento de voz en lenguas africanas de bajos recursos: separar automáticamente grabaciones en registro coloquial de las de registro formal antes de entrenar o evaluar sistemas ASR. Con 315,7 millones de parámetros y un repositorio de 1,3 GB, es un clasificador binario ligero, no un modelo generativo.

Es relevante por su carácter especializado y por la escasez de herramientas para dialectos y registros del inglés africano. Su licencia MIT y su compatibilidad con la librería transformers facilitan su integración en pipelines existentes. La model card declara métricas perfectas en el conjunto de validación, lo que conviene interpretar con cautela por el tamaño y la naturaleza del corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R), transformer convolucional + encoder, con cabeza de clasificación (`classifier_proj_size=256`) |
| Parametros totales | 315.701.634 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clips de audio de 3 a 6 segundos durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés liberiano), lir (kolokwa / pidgin liberiano) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xls-r-300m`, un transformer preentrenado de forma autosupervisada sobre audio multilingüe. El ajuste fino congela el extractor de características convolucional (`model.freeze_feature_encoder()`) y entrena las capas superiores del encoder transformer junto con una cabeza de clasificación binaria de proyección de 256 dimensiones. La entrada es audio mono a 16 kHz, remuestreado automáticamente desde cualquier formato.

El corpus de entrenamiento suma 20,34 horas y 12.803 enunciados equilibrados de 3 a 6 segundos. La clase 1 (kolokwa puro) procede de 333 programas de audio nativos del corpus LIRNHGP1DA (unas 11,02 horas); la clase 0 (inglés liberiano formal) proviene del conjunto `michsethowusu/kolokwa-speech-text` (otras 11,02 horas). El reparto es 85 % entrenamiento (17,08 h, 10.739 clips) y 15 % validación (3,26 h, 2.064 clips), con partición estricta por grabación y capítulo para evitar fuga de hablante o sesión. No se documentan fases de RLHF ni DPO, al tratarse de una tarea discriminativa.

## Capacidades

- Clasificación binaria de audio: distingue kolokwa (clase 1) de inglés liberiano formal (clase 0) a partir de forma de onda cruda.
- Puntuación probabilística por clip mediante softmax sobre los logits.
- Comparación por pares de dos audios para determinar cuál es "más kolokwa", con margen de diferencia.
- Funciona sin transcripciones: no requiere ASR previo.
- Acepta múltiples formatos de audio (WAV, MP3, FLAC, M4A) con remuestreo automático a 16 kHz.
- No soporta tool calling, agentes, generación de texto, visión ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidad multilingüe limitada a los dos registros del inglés de Liberia etiquetados.

## Casos de uso

- Curación de corpus ASR: filtrar grabaciones de kolokwa frente a inglés formal antes de entrenar modelos de reconocimiento de voz para Liberia, usando la probabilidad de clase 1 como criterio de selección.
- Control de calidad de datasets: detectar mezclas de registro en un corpus etiquetado como formal y reasignar clips mal clasificados.
- Enrutamiento de audio en producción: dirigir llamadas o emisiones a distintos pipelines (por ejemplo, un ASR ajustado a kolokwa frente a uno estándar) según la probabilidad de registro.
- Investigación sociolingüística: cuantificar la proporción de kolokwa en emisiones de radio o archivos históricos de forma automática y a escala.
- Selección de muestras para anotación: priorizar clips con alta confianza en kolokwa para etiquetado humano y reducir coste de anotación.
- Evaluación de sistemas TTS o de traducción: comprobar si la salida sintetizada se percibe como kolokwa auténtico comparando contra clips de referencia mediante la puntuación por pares.
- Filtrado previo en plataformas de contenido: separar registro coloquial de formal para indexación o moderación de archivos de audio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de validación no visto:

| Metrica | Valor |
|---|---|
| Accuracy | 100,0 % |
| F1 | 1,0000 |
| ROC-AUC | 1,0000 |
| Loss | 0,0039 |

No se han publicado comparaciones con otros modelos en la información disponible. Las métricas perfectas deben interpretarse con cautela: el conjunto de validación procede del mismo corpus y las clases están balanceadas, por lo que no reflejan necesariamente el rendimiento en audio fuera de distribución.

## Requisitos de hardware

- Inferencia en CPU viable: con 315,7 M de parámetros, un clip de pocos segundos se procesa en CPU en tiempos del orden de décimas de segundo a pocos segundos según el hardware.
- VRAM estimada en GPU: aproximadamente 1,3 GB en fp32 para los pesos; menos de 1 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060, RTX 4090, A100 o H100; para lotes grandes de audio conviene GPU, pero no es imprescindible.
- Despliegue: pipeline `audio-classification` de transformers, `AutoModelForAudioClassification`, y servidores compatibles con endpoints de Hugging Face. No se documentan integraciones con vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma oficial; dependen del hardware y de la duración del clip.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kolokwa-classifier | 315,7 M | Clasificación binaria de registro (kolokwa vs. inglés formal) | Audio 16 kHz, clips de 3-6 s | MIT | Hugging Face |
| facebook/wav2vec2-xls-r-300m | ~300 M | Representaciones de voz autosupervisadas (base) | Audio 16 kHz | MIT (según model card original) | Hugging Face |
| Clasificadores de dialecto/accento basados en wav2vec2 | variable | Clasificación de acento o dialecto | Audio 16 kHz | variable | Hugging Face |

No se dispone de comparativas con otros clasificadores específicos de kolokwa o de inglés liberiano en la información proporcionada.

## Limitaciones y advertencias

- Métricas de validación perfectas obtenidas sobre un corpus limitado (20,34 h) y balanceado; el rendimiento real en audio fuera de distribución puede degradarse notablemente.
- Riesgo de sobreajuste a las condiciones de grabación del corpus de origen (programas de radio y material formal), con posible sesgo hacia locutores, canales o entornos concretos.
- Solo distingue dos clases; no identifica otros dialectos, acentos ni registros intermedios, y puede asignar probabilidades poco fiables a audio fuera de dominio (música, ruido, otras lenguas).
- No genera texto ni transcribe: no sustituye a un sistema ASR.
- La ventana efectiva útil es de pocos segundos; clips muy largos requieren segmentación previa.
- Sesgos no documentados respecto a género, edad o región de los hablantes del corpus.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las licencias de los corpus de entrenamiento citados antes de redistribuir derivados.
- El identificador usado en los ejemplos de la model card (`AfriSpeech/kolokwa-classifier`) difiere del ID del repositorio (`michsethowusu/kolokwa-classifier`); usar el segundo para cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/michsethowusu/kolokwa-classifier
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset de texto y voz: https://huggingface.co/datasets/michsethowusu/kolokwa-speech-text
- Dataset de inglés liberiano: https://huggingface.co/datasets/michsethowusu/liberian-english-speech
- Iniciativa AfriSpeech: no disponible en la información proporcionada.
