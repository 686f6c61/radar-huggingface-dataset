# alpeza/autopiloto-yolo11n

## Resumen

Autopiloto YOLO11n es un detector de objetos basado en YOLO11n (Ultralytics) y ajustado por el usuario alpeza para reconocer coches, peatones, señales de tráfico y semáforos en capturas de un videojuego de conducción. El modelo parte de los pesos preentrenados de YOLO11n y se ha afinado con el dataset propio `alpeza/autopiloto`, compuesto por 286 imágenes sintéticas generadas a partir de un entorno de conducción virtual.

El proyecto tiene una finalidad exclusivamente educativa: sirve para aprender el flujo completo de fine-tuning de un detector YOLO, desde la generación del dataset hasta la exportación a ONNX y el despliegue en una demo web. El autor advierte de forma explícita de que el modelo no es válido para conducción real ni para imágenes de la calle, ya que solo ha visto un videojuego con iluminación constante.

Con 10 clases detectables (coche, peatón, señal de stop, paso de peatones, otra señal, semáforo verde, ámbar, rojo, semáforo de espaldas y semáforo de peatones) y un mAP50 global de 0,77 en validación, se trata de un modelo muy pequeño y ligero, pensado para ejecutarse en cualquier equipo y para ser probado en el navegador a través de un Space de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | no disponible (variante nano de YOLO11) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en PyTorch `.pt` y ONNX) |
| Idiomas soportados | es (etiquetas de clase en castellano) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`autopiloto.pt`) y ONNX (`autopiloto.onnx`) |

## Arquitectura y entrenamiento

El modelo es un YOLO11n, la variante más pequeña de la familia YOLO11 de Ultralytics, una arquitectura de detección de objetos de una sola etapa basada en una red troncal convolucional con cuellos de agregación de características y cabezas de predicción ancladas. Se partió de los pesos preentrenados de YOLO11n (entrenados con imágenes naturales) y se realizó un fine-tuning sobre 286 imágenes del dataset `alpeza/autopiloto`, generadas en un videojuego de conducción.

El entrenamiento se llevó a cabo en Google Colab con resolución de 640 píxeles. No se aplicaron aumentos de datos de volteo horizontal ni cambios fuertes de color, porque el sentido de las señales y el color de los semáforos son información semántica crítica que se perdería con esas transformaciones. La exportación a ONNX produce un modelo que acepta una imagen RGB de 640×384 con valores normalizados entre 0 y 1, lo que permite su uso sin depender de la librería Ultralytics.

## Capacidades

- Detección de objetos en imágenes con 10 clases: `coche`, `peaton`, `senal_stop`, `senal_paso_peatones`, `otra_senal`, `semaforo_verde`, `semaforo_ambar`, `semaforo_rojo`, `semaforo_de_espaldas` y `semaforo_peatones`.
- Localización con cajas delimitadoras y etiquetas de clase sobre imágenes de un videojuego de conducción.
- Inferencia en PyTorch mediante Ultralytics o en ONNX Runtime con entrada RGB 640×384 normalizada.
- Ejecución en CPU y GPU sin requisitos de hardware elevados, gracias al tamaño nano del modelo.
- Demo interactiva en el navegador a través de un Space de Hugging Face para subir una imagen y visualizar las detecciones.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multimodales más allá de la visión para detección.

## Casos de uso

- Aprendizaje del flujo de fine-tuning de YOLO: el modelo sirve como ejemplo completo y reproducible de cómo generar un dataset sintético, ajustar un detector preentrenado y exportarlo a ONNX, ideal para cursos y talleres de visión por computador.
- Prototipado de asistentes de conducción en entornos simulados: se puede integrar en un pipeline de un videojuego de conducción para detectar semáforos y señales y probar lógicas de decisión sin riesgo real.
- Demo interactiva para divulgación: el Space de Hugging Face permite a cualquier usuario subir una captura del juego y ver las detecciones, lo que resulta útil para explicar conceptos de detección de objetos a audiencias no técnicas.
- Generación de datos etiquetados en entornos virtuales: al ser un detector entrenado sobre imágenes sintéticas, puede usarse como preetiquetador en nuevos fotogramas del mismo videojuego para acelerar la anotación manual.
- Benchmark educativo de comparación de arquitecturas: su tamaño reducido permite ejecutar experimentos de comparación con otras variantes de YOLO (s, m, l) en Google Colab o en portátiles sin GPU dedicada.
- Integración en pipelines ONNX ligeros: el archivo `autopiloto.onnx` puede cargarse en aplicaciones de escritorio o web (por ejemplo, con ONNX Runtime Web) para demostrar despliegue de visión por computador sin dependencias de Python.

## Benchmarks y rendimiento

Resultados publicados por el autor en las 131 imágenes de validación (barrios no usados en entrenamiento):

| Clase | Precision | Cobertura (recall) | mAP50 |
|---|---|---|---|
| `coche` | 0,68 | 0,81 | 0,80 |
| `peaton` | 0,81 | 0,63 | 0,70 |
| `senal_stop` | 0,82 | 0,77 | 0,95 |
| `senal_paso_peatones` | 1,00 | 0,77 | 0,91 |
| `otra_senal` | 0,62 | 0,51 | 0,55 |
| `semaforo_verde` | 0,40 | 0,67 | 0,66 |
| `semaforo_ambar` | 0,76 | 0,69 | 0,81 |
| `semaforo_rojo` | 0,70 | 0,76 | 0,80 |
| `semaforo_de_espaldas` | 0,62 | 0,72 | 0,72 |
| `semaforo_peatones` | 0,69 | 0,80 | 0,79 |
| **Todas** | **0,71** | **0,71** | **0,77** |

En las 8 imágenes de test el mAP50 es 0,74, aunque el autor advierte de que la muestra es demasiado pequeña para extraer conclusiones fiables y carece de peatones y semáforos en verde. También señala que la métrica de validación puede ser algo optimista porque con esas mismas imágenes se seleccionó la mejor versión durante el entrenamiento, y que clases como `senal_stop`, `semaforo_ambar` y `semaforo_verde` tienen menos de 10 ejemplos en validación, por lo que sus resultados son poco fiables.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por debajo de 1 GB en FP32 para el modelo nano, y considerablemente menos en ONNX o con cuantización (no se publican cifras exactas).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) es más que suficiente.
- Cabe en cualquier GPU consumer y en equipos sin GPU, incluidos portátiles y entornos de Google Colab en CPU.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, y a través de la librería Ultralytics con el archivo `.pt`; el Space de Hugging Face actúa como demo alojada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño nano de YOLO11, se espera inferencia en decenas de milisegundos en CPU y de pocos milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Autopiloto YOLO11n | Variante nano de YOLO11 (no disponible en cifra) | Imagen 640×384 RGB | mAP50 0,77 en validación (10 clases) | AGPL-3.0 | Hugging Face (alpeza/autopiloto-yolo11n) |
| YOLO11n (Ultralytics) | Variante nano de YOLO11 | Imagen 640×640 | mAP COCO estándar de YOLO11n (no incluido aquí) | AGPL-3.0 | Ultralytics y Hugging Face |
| YOLOv8n (Ultralytics) | Variante nano de YOLOv8 | Imagen 640×640 | mAP COCO estándar de YOLOv8n (no incluido aquí) | AGPL-3.0 | Ultralytics y Hugging Face |

La comparación directa con otros modelos no es posible porque Autopiloto YOLO11n está entrenado sobre un dataset propio de un videojuego con 10 clases específicas, mientras que los modelos base se evalúan sobre COCO con 80 clases. La alternativa más cercana es el propio YOLO11n preentrenado, del que este modelo es un fine-tuning.

## Limitaciones y advertencias

- Dominio muy restringido: solo ha visto imágenes de un videojuego de conducción con iluminación constante; con fotos de la calle fallará, tal como advierte el autor.
- No es apto para conducción real ni para aplicaciones de seguridad; su finalidad es exclusivamente educativa.
- Riesgo de alucinación en detección: el autor indica que a veces señala objetos que no están presentes y que se le escapan objetos pequeños o lejanos.
- Métricas poco fiables en varias clases: `senal_stop`, `semaforo_ambar` y `semaforo_verde` tienen menos de 10 ejemplos en validación; el conjunto de test tiene solo 8 imágenes y no cubre todas las clases.
- La métrica de validación puede estar sesgada al alza porque se usó para seleccionar la mejor versión durante el entrenamiento.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red, lo que puede condicionar su integración en productos comerciales cerrados.
- Sin soporte multilingüe ni de texto: las etiquetas están en castellano y el modelo no procesa lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpeza/autopiloto-yolo11n
- Dataset de entrenamiento: https://huggingface.co/datasets/alpeza/autopiloto
- Demo en el navegador (Space): https://huggingface.co/spaces/alpeza/autopiloto-yolo11n-app
- Repositorio de Ultralytics (YOLO11): https://github.com/ultralytics/ultralytics
