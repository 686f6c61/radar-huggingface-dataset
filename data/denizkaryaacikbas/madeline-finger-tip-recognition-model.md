# denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Model

## Resumen

Madeline - Finger Tip Recognition Model es un detector de objetos YOLO26n especializado en localizar la punta del dedo índice levantado o apuntando en un fotograma de cámara. Lo desarrolla denizkaryaacikbas como componente del proyecto Madeline, una aplicación Android de código abierto, y se distribuye exportado a TorchScript para su uso con PyTorch Mobile en dispositivos Android. El modelo resuelve un problema muy concreto: dar a la app una señal visual fiable de la posición del dedo para interacción sin contacto.

Se trata de un detector de una sola clase (`Finger`) construido sobre los pesos preentrenados de Ultralytics YOLO26n y afinado con dos conjuntos de datos propios: fotogramas grabados con la propia aplicación y una extensión de 15.460 imágenes extraídas de HaGRIDv2 correspondientes a 10.600 personas distintas. Esta tercera versión (2026-11-28) se entrenó durante más tiempo que la anterior y duplica en cada época las imágenes de dedo apuntando a la cámara, lo que reduce los dedos no detectados.

El modelo es relevante por su tamaño reducido (10,2 MB), su entrada fija de 640×384 pensada para retrato 9:16 y su salida directa sin NMS, lo que simplifica la integración en móvil. No es un modelo de lenguaje ni un modelo multimodal: es un detector visual de propósito muy específico, y su ficha debe leerse en esos términos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de una etapa, familia Ultralytics YOLO) |
| Parámetros totales | no disponible (pesos TorchScript de 10,2 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1×3×640×384) |
| Tipos de cuantización | no disponible (el artefacto publicado es TorchScript float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | TorchScript (`madeline_finger_recognition_model.pt`, 10,2 MB) |
| Clases | 1 (`0: Finger`) |
| Entrada | `1 × 3 × 640 × 384`, float32, RGB, valores 0 a 1 |
| Salida | `1 × 5 × 5040`, float32 (x centro, y centro, ancho, alto, score) |
| Umbral de detección recomendado | 0,25 |
| Modelo base | Ultralytics/YOLO26 (`yolo26n.pt` preentrenado) |
| Librería de entrenamiento | Ultralytics 8.4.220 |

## Arquitectura y entrenamiento

La arquitectura es la de YOLO26n, un detector de objetos de una etapa de la familia Ultralytics, afinado desde los pesos preentrenados `yolo26n.pt`. La entrada se fija en 640 de alto por 384 de ancho, pensada para fotogramas de cámara en retrato 9:16 (por ejemplo 1080×1920 redimensionados a 360×640 y rellenados con 12 píxeles grises de valor 114 a cada lado). La salida contiene 5040 cajas candidatas con cinco valores cada una y no incluye filtrado NMS: el autor indica que basta con tomar el candidato de mayor score, ya que se espera un solo dedo por fotograma.

El entrenamiento combinó 588 fotogramas grabados con la app Madeline (usados 4 veces por época) y 10.828 imágenes de la extensión HaGRID, de las cuales las 1.690 con dedo apuntando a la cámara se usan dos veces por época, sumando 14.870 imágenes por época. Se usó tamaño de imagen 640, batch 32 y un máximo de 100 épocas con parada temprana tras 20 épocas sin mejora; el entrenamiento se detuvo en la época 64 y los pesos publicados son los de la época 44. Se ejecutó en una GPU de Google Colab durante unos 100 minutos. La extensión se dividió por persona, de modo que validación y test contienen individuos no vistos en entrenamiento, lo que aporta una medida más realista de generalización. No se documenta uso de RLHF ni de técnicas de alineación, algo esperable en un detector visual.

## Capacidades

- Detección de la punta del dedo índice levantado o apuntando a la cámara en un fotograma, con una caja delimitadora y un score entre 0 y 1.
- Detección de una única instancia por fotograma mediante selección del candidato de mayor score (sin NMS).
- Funcionamiento sobre imágenes en retrato 9:16 con un preprocesado concreto (redimensionado a 360×640 y relleno gris de 12 píxeles laterales).
- Inferencia en Android mediante PyTorch Mobile (`org.pytorch:pytorch_android:2.1.0`) y en Python mediante `torch.jit.load`.
- Salida en píxeles del espacio de entrada 640×384, con transformación documentada para volver a coordenadas del fotograma original (multiplicar por 3 y restar el offset de 12 en x).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general ni audio.
- No tiene capacidades multilingües: no procesa lenguaje.

## Casos de uso

- Interacción sin contacto en Android: la app Madeline usa el modelo para localizar la punta del dedo en tiempo real y traducirla en un puntero o gesto, aprovechando los 10,2 MB y la compatibilidad con PyTorch Mobile.
- Control de interfaces en dispositivos con pantalla táctil o sin ella: señalar con el dedo para seleccionar elementos, con la ventaja de que el modelo distingue entre dedo levantado y dedo apuntando a la cámara (99,9% y 91,7% de acierto respectivamente en el test de la extensión).
- Sistemas de accesibilidad: sustituir el toque físico por gestos de señalamiento para personas con movilidad reducida, apoyándose en la baja tasa de falsos positivos observada (0 de 201 en imágenes sin dedo).
- Señalización en aplicaciones educativas o de presentaciones: detectar cuándo el usuario señala algo en cámara para activar anotaciones o resaltados.
- Automatización de captura de gestos en investigación de HCI: registrar la posición del dedo fotograma a fotograma como dato de entrada para estudios de interacción, dado el bajo coste computacional del detector.
- Filtro o disparador en aplicaciones de cámara: activar una acción (captura, temporizador, efecto) solo cuando se detecta un dedo apuntando, con el umbral 0,25 como control de sensibilidad.
- Preprocesado para pipelines mayores: usar la caja del dedo como región de interés para un segundo modelo (por ejemplo, reconocimiento de gestos o seguimiento), ya que la salida es una caja simple y barata de obtener.

## Benchmarks y rendimiento

Resultados de validación (3.313 imágenes de ambos conjuntos) en la época 44:

| Métrica | Valor |
|---|---|
| Precision | 0,968 |
| Recall | 0,959 |
| mAP50 | 0,972 |
| mAP50-95 | 0,665 |

Resultados en test, medidos sobre el TorchScript exportado con el preprocesado y el umbral 0,25 descritos, contando acierto cuando el centro de la caja del modelo cae dentro de la caja etiquetada:

| | Fotogramas grabados (80) | Extensión, 1.013 personas no vistas (1.487) |
|---|---|---|
| Imágenes con dedo: encontrado | 79 de 79 | 1.265 de 1.286 (98,4%) |
| Caja en posición incorrecta | 0 | 16 |
| Nada detectado | 0 | 5 |
| Imágenes sin dedo: falsa alarma | 0 de 1 | 0 de 201 |
| IoU mediana de la caja con la etiqueta | 0,87 | 0,85 |

Desglose de la extensión por tipo de imagen:

| Tipo | Encontrado |
|---|---|
| Dedo índice levantado | 1.045 de 1.046 (99,9%) |
| Dedo índice apuntando a la cámara | 220 de 240 (91,7%) |

Comparación con versiones anteriores sobre las mismas imágenes de test de la extensión: la segunda versión encontró 1.251 de 1.286 (97,3%), con 13 cajas mal colocadas y 22 imágenes sin detección; la primera encontró 519 de 1.286 (40,4%), con 6 falsas alarmas en las 201 imágenes sin dedo. No se han publicado resultados de benchmarks estándar (COCO, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con pesos TorchScript de 10,2 MB en float32, la inferencia cabe holgadamente en cualquier GPU consumer, aunque no se publica una cifra exacta de consumo.
- GPU recomendadas: cualquiera con soporte PyTorch; el autor entrenó en una GPU de Google Colab durante unos 100 minutos, lo que sugiere que el entrenamiento también es asequible en hardware modesto.
- Cabe en GPU consumer: sí, sin problema; el tamaño del artefacto (10,2 MB) permite incluso ejecución en CPU o en móvil.
- Despliegue: PyTorch Mobile en Android (`org.pytorch:pytorch_android:2.1.0`), TorchScript en Python (`torch.jit.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño (entrada 640×384, una sola clase, sin NMS) apunta a inferencia en tiempo real en móvil, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madeline - Finger Tip Recognition Model | YOLO26n afinado | 10,2 MB (TorchScript) | 1 (Finger) | AGPL-3.0 | Hugging Face |
| YOLO26n preentrenado (Ultralytics) | Detector general | no disponible | 80 (COCO) | AGPL-3.0 | Ultralytics / Hugging Face |
| HaGRID (conjunto de datos de gestos) | Dataset, no modelo | no aplica | gestos de mano | según HaGRID | Hugging Face |

No se dispone de datos de benchmarks comparables con otros detectores específicos de punta de dedo en la información proporcionada; la comparación más directa es con las versiones anteriores del propio modelo, cuyos resultados se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- Modelo de propósito muy específico: solo detecta la punta del dedo índice; no reconoce otros gestos, objetos ni escenas.
- Entrada rígida: exige el preprocesado exacto (redimensionado a 360×640 y relleno gris de 12 píxeles laterales); un preprocesado distinto degradará los resultados.
- Sin NMS: la salida es la cabeza de detección en bruto y el autor asume un solo dedo por fotograma; escenarios con varios dedos o manos no están cubiertos.
- Sesgo de dominio: los fotogramas grabados provienen de una sola persona y dos habitaciones; la extensión HaGRID aporta diversidad, pero sigue siendo un conjunto acotado (10.600 personas) y no se documentan sesgos por demografía, iluminación o tono de piel.
- Riesgo de fallo en dedo apuntando a la cámara: la tasa de acierto cae al 91,7% frente al 99,9% del dedo levantado, por lo que en ese gesto hay más margen de error.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; conviene revisar su compatibilidad con el producto antes de uso comercial.
- Sin datos de idioma ni de texto: no aplica para tareas de NLP; no debe presentarse como modelo de lenguaje.
- No se documentan cifras de latencia ni de consumo en dispositivo, por lo que el rendimiento en producción debe medirse en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Model
- Dataset principal: https://huggingface.co/datasets/denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Dataset
- Extensión HaGRID del dataset: https://huggingface.co/datasets/denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Dataset-HaGRID-Extension
- Repositorio de la app Madeline: https://github.com/denizkarya1999/Madeline
- Revisión de la segunda versión: https://huggingface.co/denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Model/tree/e00860f327106dc4f376965a555f38c564d746d4
- Revisión de la primera versión: https://huggingface.co/denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Model/tree/95e139554202ce6a3a012c9492084be5c6d82f2c
- Modelo base YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper referenciado en los tags (arXiv:2412.01508): https://arxiv.org/abs/2412.01508
