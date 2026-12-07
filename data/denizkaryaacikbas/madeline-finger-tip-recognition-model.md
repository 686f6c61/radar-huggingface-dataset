# denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Model

## Resumen

Madeline Finger Tip Recognition Model es un detector de objetos YOLO26n entrenado específicamente para localizar la punta del dedo índice cuando se levanta o apunta hacia la cámara. Lo desarrolla denizkaryaacikbas como componente del proyecto Madeline, una aplicación Android de código abierto, y se distribuye como archivo TorchScript de 10,2 MB listo para PyTorch Mobile. No es un modelo de lenguaje: es un detector visual de una sola clase (`Finger`) pensado para ejecutarse en tiempo real en dispositivos móviles.

El modelo parte de los pesos preentrenados de Ultralytics YOLO26n y se afina sobre dos fuentes de datos: 588 fotogramas grabados con la propia aplicación Madeline (una persona, una habitación) y 10.828 imágenes de la extensión HaGRIDv2 etiquetadas con la misma regla, que cubren a 10.600 personas distintas. Esta combinación busca generalizar más allá del entorno de grabación original, y la partición de validación y test se hace por persona para evitar filtración de identidad.

Esta es la tercera versión del modelo (fechada el 28 de noviembre de 2026) y se envía con Madeline 1.5 y 1.6. Frente a la segunda versión, entrenada con las mismas imágenes pero durante menos epochs, mejora la tasa de detección en el conjunto de test de la extensión del 97,3 % al 98,4 %, reduciendo los dedos no detectados. El interés práctico está en su tamaño reducido, su formato móvil y su umbral de decisión calibrado, que permiten integrarlo en una app Android sin infraestructura de servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de una etapa, familia Ultralytics) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | float32 (exportado en CPU); no se documentan otras |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | TorchScript (`.pt`), versión de formato de archivo 4, 10,2 MB |
| Entrada | tensor `1 × 3 × 640 × 384` float32, RGB, valores 0 a 1 |
| Salida | tensor `1 × 5 × 5040` float32 (x centro, y centro, ancho, alto, score `Finger`) |
| Clases | 1 (`0: Finger`) |
| Modelo base | Ultralytics YOLO26n (`yolo26n.pt`, preentrenado) |
| Librería de entrenamiento | Ultralytics 8.4.220 |
| Dataset | Madeline Finger Tip Recognition Dataset + extensión HaGRIDv2 (15.460 imágenes, 10.600 personas) |

## Arquitectura y entrenamiento

La arquitectura es un detector YOLO26n de una sola etapa, la variante nano de la familia YOLO26 de Ultralytics, afinada desde los pesos preentrenados `yolo26n.pt`. La entrada está fijada a 640 × 384 píxeles en formato retrato 9:16 (una imagen 1080 × 1920 se redimensiona a 360 × 640 y se rellena con 12 píxeles grises de valor 114 a cada lado). La salida es la cabeza de detección en bruto, sin filtrado de cajas ni NMS: 5040 cajas candidatas con cinco valores cada una (x centro, y centro, ancho, alto, score). Para una sola mano por fotograma basta con tomar el candidato de mayor score y aplicar un umbral de 0,25.

El entrenamiento combina 588 fotogramas grabados con la app Madeline (usados 4 veces por epoch) y 10.828 imágenes de la extensión HaGRIDv2, de las cuales las 1.690 con el dedo apuntando a la cámara se usan dos veces por epoch, dando 14.870 imágenes por epoch. Se entrenó en una GPU de Google Colab durante unos 100 minutos, con tamaño de imagen 640, batch de 32 y un máximo de 100 epochs con parada temprana tras 20 epochs sin mejora; los pesos finales corresponden al epoch 44 de 64 ejecutados. La extensión se divide por persona, de modo que validación y test contienen individuos ausentes del entrenamiento. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa, lo cual es esperable en un detector visual.

## Capacidades

- Detección de la punta del dedo índice levantado o apuntando a la cámara, con una caja delimitadora y un score entre 0 y 1.
- Detección de una sola instancia por fotograma (un dedo), suficiente para el caso de uso previsto.
- Discriminación entre fotogramas con dedo y sin dedo mediante el umbral de score de 0,25.
- Ejecución en Android vía PyTorch Mobile (`org.pytorch:pytorch_android:2.1.0`) y en Python vía `torch.jit.load`.
- Inferencia en CPU en float32, sin necesidad de GPU en el dispositivo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No incluye modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Control por gestos en Android: la app Madeline usa el modelo para localizar la punta del dedo en cada fotograma de cámara y convertirla en un puntero o cursor, aprovechando su formato TorchScript y su ejecución en CPU en el dispositivo.
- Señalización en presentaciones o pizarras digitales: el modelo detecta hacia dónde apunta el dedo índice y permite dibujar o resaltar zonas de una imagen proyectada sin hardware adicional.
- Interacción sin contacto en quioscos o paneles: sustituye pantallas táctiles en entornos donde el contacto no es deseable, con un detector de 10,2 MB que cabe en el almacenamiento de un dispositivo embebido.
- Seguimiento de gestos en aplicaciones de accesibilidad: personas con movilidad reducida pueden señalar elementos de la interfaz con el dedo índice, y el modelo proporciona la coordenada de la punta para mapearla a controles.
- Automatización de pruebas de UI móvil: integrado en pipelines de test, el modelo puede verificar que un gesto de señalamiento se reconoce correctamente en distintas condiciones de iluminación y distancia.
- Filtrado previo en captura de imágenes: detectar si en el fotograma hay un dedo señalando permite activar o descartar capturas automáticamente en aplicaciones de fotografía o documentación.
- Prototipado rápido en Python: la API `torch.jit.load` permite validar el detector en un script antes de portarlo a Android, útil para investigación de interacción persona-ordenador.

## Benchmarks y rendimiento

Conjunto de validación (3.313 imágenes de ambos datasets) en el epoch 44:

| Precisión | Recall | mAP50 | mAP50-95 |
|---|---|---|---|
| 0,968 | 0,959 | 0,972 | 0,665 |

Conjuntos de test, medidos sobre el archivo TorchScript exportado con la preparación de fotograma y el umbral de 0,25 descritos (una punta cuenta como encontrada si el centro de la caja del modelo cae dentro de la caja etiquetada):

| Métrica | Fotogramas grabados (80) | Extensión, 1.013 personas no vistas (1.487) |
|---|---|---|
| Imágenes con dedo: encontrado | 79 de 79 | 1.265 de 1.286 (98,4 %) |
| Caja en posición incorrecta | 0 | 16 |
| Nada detectado | 0 | 5 |
| Imágenes sin dedo: falsa alarma | 0 de 1 | 0 de 201 |
| IoU mediana de la caja con la etiqueta | 0,87 | 0,85 |

Desglose de la extensión por tipo de imagen:

| Tipo | Encontrado |
|---|---|
| Dedo índice levantado | 1.045 de 1.046 (99,9 %) |
| Dedo índice apuntando a la cámara | 220 de 240 (91,7 %) |

Comparación con versiones anteriores sobre las mismas imágenes de test de la extensión: la segunda versión encontró 1.251 de 1.286 (97,3 %), con 13 cajas mal colocadas y 22 imágenes sin detección; la primera encontró 519 de 1.286 (40,4 %), con 6 falsas alarmas en las 201 imágenes sin dedo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso móvil; el modelo se exportó en CPU en float32 y está pensado para ejecutarse sin GPU. En escritorio, el consumo de memoria es mínimo (archivo de 10,2 MB).
- GPU recomendadas: no se requieren. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja práctica frente a CPU para este tamaño.
- Cabe en cualquier GPU de consumo e incluso en dispositivos Android de gama media mediante PyTorch Mobile.
- Opciones de despliegue: PyTorch Mobile en Android (`org.pytorch:pytorch_android:2.1.0`), `torch.jit.load` en Python, y exportación adicional a otros formatos si se desea (no documentada en la información disponible).
- Latencia y throughput: no disponibles. El entrenamiento completo requirió unos 100 minutos en una GPU de Google Colab.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madeline Finger Tip Recognition Model | YOLO26n afinado | 1 (`Finger`) | 640 × 384 | AGPL-3.0 | Hugging Face, TorchScript |
| YOLO26n preentrenado (Ultralytics) | Detector general | 80 (COCO) | configurable | AGPL-3.0 | Ultralytics |
| Detectores de manos HaGRID (p. ej. MediaPipe Hands) | Detección de mano/puntos clave | manos y landmarks | variable | variable | MediaPipe, varios repos |

La comparación directa con detectores de landmarks de mano (MediaPipe) es la más relevante: Madeline no devuelve los 21 puntos clave de la mano, solo la caja de la punta del dedo índice, lo que simplifica la integración en una app Android pero limita su uso a señalamiento. Frente a YOLO26n genérico, la ventaja es la especialización en una clase y el umbral calibrado; la desventaja, que no detecta otras clases. No se dispone de comparativas numéricas publicadas con estos alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola clase y una sola instancia: no detecta varias manos ni otras partes del cuerpo, y solo está entrenado para el dedo índice.
- Rendimiento inferior en dedos apuntando directamente a la cámara (91,7 %) frente a dedos levantados (99,9 %), por la mayor variabilidad de perspectiva.
- Los fotogramas de grabación provienen de una sola persona y una sola habitación; la generalización depende de la extensión HaGRIDv2, que no es pública, lo que dificulta reproducir el entrenamiento.
- La cabeza de detección se entrega sin NMS; el integrador debe aplicar el umbral de 0,25 y elegir el mejor candidato, o implementar su propio filtrado si espera varias detecciones.
- La preparación de entrada es estricta (redimensionar a 360 × 640, relleno gris de 12 píxeles a cada lado, valores 0 a 1); un preprocesado distinto degrada la precisión.
- Licencia AGPL-3.0: el uso comercial en un servicio en red obliga a liberar el código fuente derivado; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Riesgo de falsos negativos en condiciones de poca luz, oclusiones o manos fuera de encuadre, no cuantificado en la información disponible.
- No se documentan sesgos demográficos del dataset más allá de la partición por persona; la extensión cubre 10.600 personas, pero no se detalla su composición.
- No apto para generación de texto, razonamiento ni tareas de lenguaje: cualquier expectativa en ese sentido es un error de categoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Model
- Dataset: https://huggingface.co/datasets/denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Dataset
- Repositorio del proyecto Madeline: https://github.com/denizkarya1999/Madeline
- Segunda versión del modelo (revisión e00860f): https://huggingface.co/denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Model/tree/e00860f327106dc4f376965a555f38c564d746d4
- Primera versión del modelo (revisión 95e1395): https://huggingface.co/denizkaryaacikbas/Madeline-Finger-Tip-Recognition-Model/tree/95e139554202ce6a3a012c9492084be5c6d82f2c
- Ultralytics YOLO26 (modelo base): https://huggingface.co/Ultralytics/YOLO26
- Paper referenciado en los tags (arXiv:2412.01508): https://arxiv.org/abs/2412.01508
