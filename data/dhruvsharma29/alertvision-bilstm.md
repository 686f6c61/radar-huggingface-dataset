# dhruvsharma29/alertvision-bilstm

## Resumen

AlertVision BiLSTM es una cabeza de clasificación temporal diseñada para etiquetar fragmentos de vídeo como violentos o no violentos. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un clasificador binario de vídeo construido sobre embeddings de un ResNet50 preentrenado en ImageNet. Lo desarrollan Dhruv Sharma, Shivanshu Bhandari y Kartikey Kashyap, y el repositorio de Hugging Face contiene únicamente la cabeza LSTM, no el codificador visual.

El modelo recibe una secuencia de 16 embeddings de 2048 dimensiones (extraídos por el ResNet50 congelado) y produce una probabilidad de violencia mediante una arquitectura Masking → BiLSTM(128) → Dropout → Dense(64) → Dropout → Dense(1, sigmoid). Está pensado como pieza de un sistema mayor de videovigilancia o moderación de contenido, no como solución autónoma.

Su relevancia es limitada pero concreta: es un ejemplo didáctico de clasificación de vídeo con arquitecturas recurrentes sobre features CNN, con métricas declaradas en un conjunto de test pequeño (264 clips) y una licencia muy restrictiva que impide el uso comercial. El repositorio no contiene pesos del encoder, por lo que su uso requiere descargar ResNet50 por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masking → Bidirectional(LSTM(128)) → Dropout(0.5) → Dense(64, relu) → Dropout(0.3) → Dense(1, sigmoid) sobre embeddings ResNet50 |
| Parametros totales | no disponible (no se declara el recuento; la cabeza es pequena, el encoder ResNet50 no esta incluido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | secuencia fija de 16 frames (submuestreados uniformemente si hay mas, zero-padding si hay menos) |
| Tipos de cuantizacion | no disponible (formato Keras nativo, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (clasificador visual, no linguistico) |
| Licencia | training-data-rights-reserved (solo investigacion y educacion no comercial) |
| Formato de pesos | `.keras` (best_lstm.keras) |

## Arquitectura y entrenamiento

El pipeline completo consta de dos etapas. Primero, un ResNet50 preentrenado en ImageNet (`include_top=False, pooling="avg"`) extrae un vector de 2048 dimensiones por frame; los frames se muestrean cada 10 y se redimensionan a 224×224 RGB. Segundo, la cabeza recurrente procesa una secuencia de 16 de esos vectores con una BiLSTM de 128 unidades por direccion, seguida de dos capas densas con dropout intermedio y salida sigmoide. El encoder esta congelado y no se incluye en el repositorio, por lo que solo se distribuyen los pesos de la cabeza.

El entrenamiento se realizo sobre el Real Life Violence Situations Dataset de Kaggle (1.000 clips violentos y 1.000 no violentos extraidos de YouTube), usando un subconjunto de 1.760 clips: 760 violentos y los 1.000 no violentos. El split es aleatorio estratificado a nivel de clip en proporcion 70/15/15 con `random_state=42`. Se entreno con Adam (lr 1e-3), entropia cruzada binaria, batch 32, hasta 25 epocas con early stopping sobre la perdida de validacion (paciencia 5). No se menciona RLHF, DPO ni tecnicas de aumento de datos mas alla del muestreo de frames.

## Capacidades

- Clasificacion binaria de clips de video en violento / no violento con una unica puntuacion por clip.
- Procesamiento de secuencias temporales cortas (16 frames) mediante recurrencia bidireccional.
- Aprovechamiento de features visuales genericas de ImageNet a traves de ResNet50 congelado.
- Capacidad de aplicar ventana deslizante sobre videos largos para localizar aproximadamente eventos (no nativa, requiere implementacion externa).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidad multilingue ni de generacion de texto: es un clasificador puro.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Prototipo de investigacion en deteccion de violencia en video: sirve como baseline reproducible para comparar arquitecturas recurrentes frente a enfoques 3D CNN o transformers de video, dado que el codigo y el split estan documentados.
- Moderacion de contenido en plataformas pequenas con revision humana obligatoria: el modelo puede priorizar clips sospechosos para que un moderador los revise, usando la probabilidad de violencia como cola de prioridad.
- Sistema de alertas en videovigilancia con ventana deslizante: aplicando el modelo sobre fragmentos solapados de un flujo CCTV se pueden generar alertas aproximadas, aunque el autor advierte que el rendimiento cae fuera del dominio YouTube.
- Docencia en vision por computador: ejemplo completo de pipeline CNN + RNN para clasificacion de video, con notebook de entrenamiento disponible en GitHub.
- Analisis retrospectivo de archivos de video: procesar lotes de clips para etiquetar y filtrar grandes volumenes antes de una revision manual.
- Investigacion sobre sesgos en datasets de violencia: el modelo y sus metricas permiten estudiar falsos positivos en casos confundibles (deportes de contacto, baile, abrazos, movimiento rapido de camara).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test reservado (264 clips, umbral 0,5):

| Metrica | Valor |
|---|---|
| Accuracy | 0,977 |
| Precision (violencia) | 0,958 |
| Recall (violencia) | 0,991 |
| F1 (violencia) | 0,974 |

Matriz de confusion (filas = real, columnas = predicho):

|  | pred. no violento | pred. violento |
|---|---|---|
| no violento (150) | 145 | 5 |
| violento (114) | 1 | 113 |

El propio autor advierte que el test es pequeno (±1–2 puntos dentro del ruido), que el split aleatorio por clip puede inflar resultados si hay casi-duplicados de un mismo video de YouTube en train y test, y que no se ha evaluado en dominios distintos (CCTV fijo, nocturno, multitudes, RWF-2000).

## Requisitos de hardware

- VRAM estimada para inferencia: la cabeza BiLSTM es muy ligera (del orden de pocos cientos de MB en fp32), pero el ResNet50 congelado anade aproximadamente 100 MB de pesos y requiere memoria para lotes de 16 frames a 224×224 (tipicamente 1–2 GB en fp32 segun batch).
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. En CPU es viable para clips cortos con latencia mayor.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer reciente (GTX 1650 en adelante).
- Opciones de despliegue: TensorFlow/Keras nativo (formato `.keras`), exportacion a TensorFlow SavedModel o TFLite para edge; no hay soporte directo en vLLM, llama.cpp u Ollama porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; dependeran del coste de extraccion de features ResNet50 por frame, que suele dominar el tiempo total frente a la BiLSTM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlertVision BiLSTM | no disponible (cabeza ligera + ResNet50 externo) | 16 frames | CNN + BiLSTM | training-data-rights-reserved | Hugging Face (solo cabeza) |
| RWF-2000 baselines (C3D, I3D, TSN) | no disponible | clips de 16–32 frames | CNN 3D / two-stream | depende del repo | repos publicos de investigacion |
| VideoMAE (variantes) | 87M–632M | clips de 16 frames | transformer de video | MIT / CC-BY-NC segun variante | Hugging Face |
| X3D (variantes) | 3,8M–30M | clips cortos | CNN 3D eficiente | Apache 2.0 (torchvision) | torchvision / Hugging Face |

La comparacion es orientativa: AlertVision no se ha evaluado en RWF-2000 ni en otros benchmarks publicos de deteccion de violencia, por lo que no hay una comparacion numerica directa fiable.

## Limitaciones y advertencias

- El modelo devuelve una unica puntuacion por clip; no localiza temporal ni espacialmente el evento sin ventana deslizante externa.
- Entrenado y evaluado solo con footage estilo YouTube; el rendimiento previsiblemente cae en CCTV fijo, escenas nocturnas, multitudes o angulos no vistos.
- El split aleatorio por clip puede contener casi-duplicados entre train y test, inflando las metricas declaradas.
- Casos confundibles documentados: deportes de contacto, baile, abrazos y movimiento rapido de camara; los 5 falsos positivos del test no han sido inspeccionados.
- Licencia `training-data-rights-reserved`: los pesos se comparten solo para investigacion y educacion no comercial; los videos de entrenamiento provienen de YouTube y no tienen licencia abierta.
- No apto para tomar acciones automaticas contra personas; cualquier despliegue real exige revision humana de cada alerta.
- Riesgo de sesgo por la composicion del dataset (fuente unica, contexto geografico y cultural limitado).
- El repositorio no incluye el encoder ResNet50; hay que descargarlo por separado, lo que introduce dependencia de los pesos ImageNet de Keras.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhruvsharma29/alertvision-bilstm
- Demo (Space): https://huggingface.co/spaces/dhruvsharma29/AlertVision
- Codigo y notebook de entrenamiento: https://github.com/Dhruv-Sharma29/AlertVision-Violence-Detection-System
- Dataset de entrenamiento: https://www.kaggle.com/datasets/mohamedmustafa/real-life-violence-situations-dataset
- Paper de referencia del dataset: M. Soliman et al., "Violence Recognition from Videos using Deep Learning Techniques", ICICIS'19, Cairo, pp. 79–84, 2019.
