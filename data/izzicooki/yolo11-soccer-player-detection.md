# izzicooki/yolo11-soccer-player-detection

## Resumen

YOLO11 Soccer Player and Referee Detection es un detector de objetos basado en YOLO11 nano, desarrollado por izzicooki (proyecto COS 473 de Dean y Berhan en la Universidad de Maine) y publicado en Hugging Face. El modelo parte del checkpoint preentrenado `yolo11n.pt` de Ultralytics y se ha afinado sobre imágenes de retransmisiones de fútbol del dataset SoccerNet-GSR para detectar dos clases: jugadores (incluidos porteros de ambos equipos) y árbitros.

El problema que aborda es la detección de personas en retransmisiones deportivas como primera etapa de un pipeline que aspira a generar un minimapa 2D a partir del vídeo broadcast. No detecta el balón, no asigna equipos ni identifica jugadores individuales, y no predice posiciones en el campo: se limita a localizar jugadores y árbitros en el plano de la imagen.

Es relevante como ejemplo de fine-tuning ligero y reproducible sobre hardware de consumo (GTX 1060 de 6 GB), con licencia AGPL-3.0 y un cuaderno de Colab que permite probar detección sobre vídeo. No obstante, la propia model card advierte de que se trata de una instantánea de inferencia del epoch 15 de un entrenamiento planificado a 50 epochs, por lo que sus métricas deben interpretarse como resultados de validación en desarrollo y no como un modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 nano (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | no disponible (arquitectura `yolo11n`, tamaño no especificado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye `best.pt` en PyTorch; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics 8.4.224 |

## Arquitectura y entrenamiento

El modelo es un YOLO11 nano de Ultralytics sin cambios estructurales: se parte de los pesos preentrenados `yolo11n.pt` y se afinan todas las capas sin congelar ninguna. El entrenamiento usa un subconjunto convertido de SoccerNet/SN-GSR-2024, preservando la partición oficial de train y validación y seleccionando cada décima imagen: 4.275 imágenes de entrenamiento procedentes de 57 secuencias y 4.350 de validación de 58 secuencias. Las anotaciones de balón y de la categoría `other` se excluyeron, dejando un problema de dos clases (jugador y árbitro).

La configuración de entrenamiento emplea tamaño de imagen 640, batch de 2, optimizador AdamW con learning rate inicial 0.001, decaimiento coseno, mosaic 0.5, volteo horizontal 0.5 y paciencia de 15. El entrenamiento se realizó en una NVIDIA GTX 1060 de 6 GB, en Python 3.12 con PyTorch 2.7.1+cu118 y Ultralytics 8.4.224. La instantánea publicada corresponde al epoch 15 de una configuración objetivo de 50 epochs, e incluye solo los pesos de inferencia: el estado del optimizador se omite, de modo que se puede reinicializar el fine-tuning desde estos pesos pero no reanudar el estado original del optimizador y del scheduler.

## Capacidades

- Detección de objetos en imágenes: localiza jugadores (clase 0) y árbitros (clase 1) con cajas delimitadoras.
- Detección sobre vídeo: el cuaderno de Colab procesa fotogramas de forma independiente y genera un MP4 H.264 anotado, con barra de progreso y opciones de reproducción y descarga.
- Inferencia en streaming: `model.predict(..., stream=True)` permite procesar vídeo de forma incremental.
- Funcionamiento en CPU y GPU: recomendado T4 en Colab, pero funciona también en CPU.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multiturno ni agentes.
- No realiza seguimiento temporal: no asigna identificadores persistentes a jugadores entre fotogramas.
- No asigna equipos ni identifica jugadores individuales.
- No detecta el balón.
- No predice coordenadas sobre el campo: para una futura proyección al minimapa habría que estimar el centro inferior de cada caja (`u = (x1 + x2) / 2`, `v = y2`) y aplicar una homografía imagen-campo estimada por separado.

## Casos de uso

- Preprocesado de retransmisiones para analítica deportiva: usar el detector como primera etapa que extrae cajas de jugadores y árbitros por fotograma, alimentando módulos posteriores de seguimiento, asignación de equipos o proyección al campo.
- Prototipado de minimapa 2D: combinar las detecciones con una homografía imagen-campo para estimar posiciones aproximadas sobre el terreno de juego, tal como plantea el pipeline original del proyecto.
- Etiquetado asistido de datasets de fútbol: generar preanotaciones de jugadores y árbitros sobre nuevos clips para revisión humana, reduciendo el coste de anotación manual.
- Investigación académica y docencia: el repositorio incluye cuaderno de Colab y configuración de entrenamiento, lo que facilita reproducir el fine-tuning y experimentar con variantes sobre SoccerNet.
- Análisis de presencia de árbitros: al separar la clase árbitro de la de jugador, permite estudiar la distribución y visibilidad de árbitros en retransmisiones sin necesidad de un modelo adicional.
- Demos y pruebas de concepto en vídeo: el cuaderno permite subir un clip de 30-60 segundos y obtener un vídeo anotado sin token ni infraestructura propia, útil para validar rápidamente si el detector se ajusta a un dominio concreto.
- Filtrado previo en pipelines de visión: descartar fotogramas sin jugadores o generar regiones de interés antes de aplicar modelos más costosos (re-identificación, pose, etc.).

## Benchmarks y rendimiento

Resultados de validación del checkpoint publicado (epoch 15), promediando las clases jugador y árbitro sobre el conjunto de validación convertido. Son resultados de desarrollo, no de test independiente:

| Metrica | Valor |
|---|---|
| Precision media | 57,96 % |
| Recall medio | 64,05 % |
| mAP50 | 60,51 % |
| mAP50-95 | 32,90 % |

La model card indica que una comparación previa de 116 fotogramas entre el modelo original y el afinado usó un checkpoint más antiguo (epoch 11) y una categoría atleta fusionada, y que esos resultados no se presentan como válidos para esta instantánea. No se publican comparaciones con otros detectores en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tratarse de un YOLO11 nano, la inferencia a 640 px cabe holgadamente en GPUs de consumo, y el entrenamiento se completó en una GTX 1060 de 6 GB con batch 2.
- GPU recomendadas: NVIDIA T4 (recomendada en el cuaderno de Colab), GTX 1060 6 GB (hardware de entrenamiento), y en general cualquier GPU con soporte CUDA y suficiente memoria para un modelo nano.
- Cabe en GPU de consumo: sí; el propio autor entrenó en una GTX 1060 y el cuaderno funciona en T4 y en CPU.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict(...)`), con pesos `best.pt` descargados vía `huggingface_hub`; no se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la información disponible. Como referencia de categoría, el modelo parte de `yolo11n.pt` de Ultralytics, pero no se aportan métricas de esa versión base ni de alternativas como YOLOv8 nano o detectores especializados en deportes, por lo que no es posible establecer una comparación cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11-soccer-player-detection | no disponible (YOLO11 nano) | no aplica | mAP50 60,51 % (validación propia) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Instantánea incompleta: los pesos corresponden al epoch 15 de un entrenamiento planificado a 50 epochs; no deben tratarse como un modelo final convergido.
- Sin estado del optimizador: se puede reinicializar el fine-tuning desde estos pesos, pero no reanudar el entrenamiento original.
- Clasificación de árbitros especialmente difícil, según la propia model card.
- Jugadores pequeños, oclusiones y cambios de cámara provocan detecciones perdidas o imprecisas.
- El rendimiento puede degradarse en retransmisiones no vistas durante el entrenamiento.
- Sin seguimiento temporal ni asignación de equipos: cada fotograma se procesa de forma independiente.
- No detecta el balón, no identifica jugadores individuales y no predice posiciones en el minimapa.
- Métricas de validación en desarrollo, no de test independiente; la precisión y el recall registrados usan el punto de operación seleccionado por el validador.
- Licencia AGPL-3.0: implica obligaciones de copyleft para software derivado distribuido o expuesto como servicio; conviene revisar su compatibilidad con el uso comercial previsto. La model card menciona que Ultralytics identifica su software y modelos bajo AGPL-3.0 salvo licencia aplicable en contrario.
- El conjunto de datos SoccerNet debe descargarse por separado para reproducir el entrenamiento; el repositorio no incluye datasets, vídeos de partidos, entornos virtuales ni credenciales.
- Riesgo de sesgo por el dominio de entrenamiento: retransmisiones broadcast de SoccerNet, con posibles diferencias de iluminación, resolución y estilo de realización respecto a otras fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/izzicooki/yolo11-soccer-player-detection
- Cuaderno de Colab: https://huggingface.co/izzicooki/yolo11-soccer-player-detection/colab
- Dataset SoccerNet/SN-GSR-2024: https://huggingface.co/datasets/SoccerNet/SN-GSR-2024
- Fuente de la imagen de ejemplo: https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQeL2icTUG_Cn-MIzWmdBD-sMDJC5ymr1AL2vml1yhrvQ&s=10
