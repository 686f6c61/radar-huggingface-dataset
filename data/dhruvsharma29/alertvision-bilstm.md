# dhruvsharma29/alertvision-bilstm

## Resumen

AlertVision BiLSTM es una cabeza clasificadora temporal de pequeno tamano que etiqueta un clip de video como violento o no violento. Lo desarrollan Dhruv Sharma, Shivanshu Bhandari, Kartikey Kashyap y Aditya Yadav, y se publica en Hugging Face bajo el ID `dhruvsharma29/alertvision-bilstm`. No es un modelo de extremo a extremo: recibe una secuencia de 16 embeddings de 2048 dimensiones extraidos por un ResNet50 congelado preentrenado en ImageNet y devuelve la probabilidad de violencia.

La arquitectura es una BiLSTM de 128 unidades bidireccional con masking, dropout y una cabeza densa, con 2.245.761 parametros entrenables. Se entreno sobre 1.760 clips del dataset Real Life Violence Situations de Kaggle (760 violentos y 1.000 no violentos), con un split estratificado 70/15/15 a nivel de clip. El modelo es relevante como ejemplo de enfoque ligero y reproducible para clasificacion de video en entornos con pocos datos, donde congelar el extractor visual evita sobreajuste, aunque sus cifras de test (accuracy 0,977) deben interpretarse con cautela por el tamano reducido del conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM sobre embeddings de ResNet50 congelado (Masking -> Bidirectional(LSTM(128)) -> Dropout(0.5) -> Dense(64, relu) -> Dropout(0.3) -> Dense(1, sigmoid)) |
| Parametros totales | 2.245.761 (solo la cabeza; el ResNet50 no esta incluido en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Secuencia fija de 16 frames (zero-padding si hay menos, muestreo uniforme si hay mas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | other / training-data-rights-reserved |
| Formato de pesos | Keras (`.keras`, archivo `best_lstm.keras`) |

## Arquitectura y entrenamiento

El pipeline completo parte del video, muestrea cada decimo frame, lo redimensiona a 224x224 en RGB y lo pasa por un `ResNet50(weights="imagenet", include_top=False, pooling="avg")` congelado que produce un vector de 2048 dimensiones por frame. Esos vectores se organizan en una secuencia de 16 posiciones (muestreo uniforme si hay mas, zero-padding al final si hay menos) y se alimentan a la cabeza BiLSTM, que es el unico componente entrenado. La decision de congelar el ResNet50 se justifica en la model card por el tamano del dataset: 1.760 clips son insuficientes para ajustar un CNN de 24 millones de parametros sin sobreajuste, a costa de que la cabeza solo pueda aprender como varian las features existentes de ResNet50 a lo largo de 16 frames.

El entrenamiento uso Adam con learning rate 1e-3, entropia cruzada binaria, batch de 32, hasta 25 epocas y early stopping sobre la perdida de validacion con paciencia 5. El dataset es el Real Life Violence Situations Dataset de Kaggle, con 1.000 clips violentos (peleas callejeras reales) y 1.000 no violentos (deportes, comer, caminar, etc.), todos recogidos de YouTube. Se usaron 760 clips violentos y los 1.000 no violentos, con split estratificado aleatorio a nivel de clip 70/15/15 (`random_state=42`). No se menciona RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion binaria de video: devuelve P(violence) para un clip dado.
- Procesamiento de secuencias temporales cortas mediante BiLSTM sobre embeddings de frame.
- Manejo de clips de distinta duracion: muestreo uniforme de 16 frames si el clip es largo, zero-padding si es corto (aproximadamente 5 segundos a 30 fps).
- Extraccion de features visuales mediante ResNet50 preentrenado en ImageNet (fuera del repo, debe cargarse aparte).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No tiene modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Investigacion academica en clasificacion de video: el modelo sirve como baseline reproducible para comparar cabezas temporales (LSTM, GRU, transformers ligeros) sobre features congeladas de ResNet50 en tareas de deteccion de violencia.
- Prototipado de sistemas de alerta en entornos controlados: integrado en un pipeline que extrae frames con OpenCV y ejecuta la cabeza, permite validar rapidamente la viabilidad de un detector antes de invertir en modelos mayores.
- Educacion y demos interactivas: la Space de AlertVision muestra el flujo completo y sirve para ensenar conceptos de transfer learning, congelacion de capas y clasificacion temporal.
- Filtrado previo en moderacion de contenido: como primera pasada de bajo coste computacional sobre clips cortos, marcando candidatos para revision humana, nunca para accion automatica.
- Analisis de datasets de video: permite etiquetar automaticamente clips no anotados de un corpus para explorar distribuciones o detectar posibles errores de etiquetado.
- Benchmark de robustez: util para estudiar como se degrada un clasificador de violencia cuando cambian las condiciones de captura (CCTV fija, noche, multitudes), dado que el modelo solo se evaluo en footage tipo YouTube.

## Benchmarks y rendimiento

Resultados en el split de test reservado (264 clips, umbral 0,5):

| Metrica | Valor |
|---|---|
| Accuracy | 0,977 |
| Precision (violencia) | 0,958 |
| Recall (violencia) | 0,991 |
| F1 (violencia) | 0,974 |

Matriz de confusion (filas = verdadero, columnas = predicho):

|  | pred. no violento | pred. violento |
|---|---|---|
| no violento (150) | 145 | 5 |
| violento (114) | 1 | 113 |

El propio autor advierte de que el test es pequeno (264 clips, ±1-2 puntos de accuracy dentro del ruido) y de que el split aleatorio por clip puede inflar la cifra si hay near-duplicates del mismo video de YouTube en train y test. No hay evaluacion en fuentes distintas (CCTV, noche, multitudes, RWF-2000).

## Requisitos de hardware

- VRAM estimada para inferencia: la cabeza BiLSTM ocupa unos pocos MB; el ResNet50 congelado anade aproximadamente 100 MB de pesos en float32. El cuello de botella real es el almacenamiento de frames y features, no la VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en CPU para clips cortos.
- Cabe en GPU de consumo: si, en practicamente cualquier RTX o incluso en CPU.
- Opciones de despliegue: TensorFlow/Keras nativo (unico formato publicado, `.keras`); no hay versiones GGUF, ONNX ni compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / secuencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| AlertVision BiLSTM (este) | 2,25 M (cabeza) + ResNet50 congelado | 16 frames | other / training-data-rights-reserved | Hugging Face (Keras) |
| X3D / SlowFast (video classification) | decenas de millones | clips de 16-64 frames | varian por repo | repos publicos (PyTorch) |
| VideoMAE (fine-tuned) | ~87 M (ViT-B) | 16 frames, 224x224 | MIT / CC-BY-NC segun variante | Hugging Face |
| RWF-2000 baselines (C3D, I3D) | 10-30 M | 16-32 frames | varian | publicaciones y repos |

No se dispone de comparativas directas publicadas por el autor. Los modelos anteriores son alternativas de la misma tarea (clasificacion de violencia en video) pero con arquitecturas y regimenes de entrenamiento distintos; la comparacion de rendimiento no es directa porque AlertVision solo entrena la cabeza.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado y evaluado solo con footage tipo YouTube; se espera un rendimiento menor en CCTV fija, escenas nocturnas, multitudes o datasets como RWF-2000.
- Riesgo de falsos positivos en casos confundibles: deportes de contacto, baile, abrazos y movimiento rapido de camara, segun la propia model card.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si hay riesgo de clasificaciones erroneas con alta confianza en escenas ambiguas.
- Sesgo de datos: los clips no violentos incluyen deportes, lo que puede introducir confusion con violencia en contextos deportivos.
- Restricciones de licencia: `training-data-rights-reserved`; el uso comercial no esta claro y los derechos sobre los datos de entrenamiento estan reservados por sus autores.
- Caveat de evaluacion: test pequeno y split aleatorio por clip; posibles near-duplicates entre train y test.
- Uso previsto: educacion e investigacion; no debe usarse para tomar acciones automaticas contra personas sin revision humana.
- Preparacion de entradas critica: convertir BGR a RGB antes de `preprocess_input` y hacer zero-padding si el clip tiene menos de 16 frames muestreados; ambos errores degradan la precision (de 59/60 a 40/60 en la comprobacion del autor).

## Enlaces

- Hugging Face: https://huggingface.co/dhruvsharma29/alertvision-bilstm
- Demo (Space): https://huggingface.co/spaces/dhruvsharma29/AlertVision
- Codigo y notebook: https://github.com/Dhruv-Sharma29/AlertVision-Violence-Detection-System
- Arquitectura en GitHub: https://github.com/Dhruv-Sharma29/AlertVision-Violence-Detection-System#architecture
- Dataset (Kaggle): https://www.kaggle.com/datasets/mohamedmustafa/real-life-violence-situations-dataset
