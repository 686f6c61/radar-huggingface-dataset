# jasperan/coral-segmentation-yolo

## Resumen

`coral-segmentation-yolo` es un registro de entrenamiento publicado por el usuario jasperan en Hugging Face, no un modelo con pesos descargables. El repositorio documenta una ejecución de segmentación de instancias basada en YOLOv5 (`yolov5s-seg.pt`) entrenada para delimitar corales en fotografías submarinas y clasificar su forma de crecimiento (incrustante, corimbosa, masiva, etc.). El pipeline declarado es `image-segmentation` y las etiquetas incluyen `yolov5`, `coral` y `marine-biology`.

El interés del repositorio es metodológico: conserva los hiperparámetros (`opt.yaml`, `hyp.yaml`), las métricas por época (`results.csv`), las curvas de entrenamiento (`results.png`) y las predicciones cualitativas sobre el conjunto de validación. Según la model card, en la mejor época (299) se alcanzan mAP@0.5 de 0,984 para cajas y 0,981 para contornos, con mAP@0.5:0.95 de 0,885 y 0,768 respectivamente.

Es relevante ahora como ejemplo reproducible de un flujo de segmentación aplicado a biología marina, aunque su utilidad práctica está limitada por la ausencia de pesos y por la advertencia del propio autor sobre la baja diversidad del conjunto de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5-seg (variante `yolov5s-seg.pt`, red de detección y segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 640 píxeles según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio no contiene pesos, solo artefactos de entrenamiento (`results.csv`, `opt.yaml`, `hyp.yaml`, `results.png`, `val_batch*_pred.jpg`, `val_batch*_labels.jpg`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLOv5-seg de Ultralytics, que combina un backbone CSP-Darknet con una cabeza de detección y una rama de predicción de máscaras para segmentación de instancias. El entrenamiento parte de los pesos preentrenados `yolov5s-seg.pt` y se ejecuta sobre imágenes redimensionadas a 640 píxeles, con tamaño de lote 32, 300 épocas y dos GPU.

No se detallan en la información disponible el número de imágenes del conjunto de entrenamiento, la composición del dataset, el origen de las anotaciones ni si se aplicaron técnicas de aumento de datos más allá de las configuración por defecto de YOLOv5 reflejadas en `hyp.yaml`. Tampoco se documenta ningún ajuste fino posterior con refuerzo o preferencias, algo esperable en un modelo de visión.

## Capacidades

- Segmentación de instancias de corales en imágenes submarinas, generando máscaras de contorno además de cajas delimitadoras.
- Clasificación de la forma de crecimiento del coral (incrustante, corimbosa, masiva, entre otras mencionadas en la model card).
- Detección de múltiples instancias en una misma imagen, propia del paradigma YOLO.
- Inferencia sobre imágenes de 640 píxeles, coherente con la resolución de entrenamiento.
- No dispone de pesos publicados en el repositorio, por lo que las capacidades solo son reproducibles reentrenando con los hiperparámetros incluidos.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Monitorización de arrecifes: reentrenando con los hiperparámetros del repositorio sobre un dataset propio, el modelo permitiría inventariar corales y clasificar su forma de crecimiento en campañas de buceo científico, reduciendo el trabajo manual de anotación.
- Seguimiento de salud de arrecifes: la segmentación por instancias facilita medir cobertura de coral vivo frente a algas o sustrato desnudo en series temporales de fotografías fijas.
- Investigación reproducible: el repositorio sirve como referencia metodológica para replicar un pipeline YOLOv5-seg con métricas por época y curvas de entrenamiento documentadas.
- Educación y divulgación: las imágenes `val_batch*_pred.jpg` y `val_batch*_labels.jpg` permiten ilustrar cómo funciona la segmentación de instancias en un contexto de biología marina.
- Base para modelos derivados: los archivos `opt.yaml` y `hyp.yaml` permiten reproducir el entrenamiento y ajustar hiperparámetros para nuevas especies o condiciones de iluminación.
- Prototipado de visión submarina: útil como punto de partida para equipos que quieran validar YOLOv5-seg en imágenes con turbidez, baja luz y dominantes azules antes de escalar a un modelo mayor.
- Análisis de forma de crecimiento: la clasificación por forma (incrustante, corimbosa, masiva) puede integrarse en estudios de estructura de comunidad arrecifal tras validar el modelo en nuevos conjuntos.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre imágenes de validación, en la mejor época (299):

| Métrica | Cajas | Contornos |
|---|---:|---:|
| Precision | 0,987 | 0,987 |
| Recall | 0,971 | 0,966 |
| mAP@0.5 | 0,984 | 0,981 |
| mAP@0.5:0.95 | 0,885 | 0,768 |

No se han publicado comparaciones con otros modelos en la información disponible. El propio autor advierte que muchas imágenes de validación son parecidas entre sí, por lo que estas cifras no son extrapolables a otros arrecifes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general de la familia YOLOv5s-seg, la inferencia en FP16 suele requerir menos de 2 GB de VRAM, pero este dato no está confirmado en la ficha del autor.
- GPU recomendadas: no disponibles. El entrenamiento se realizó con dos GPU y lote 32, sin especificar modelo.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido de la variante `s` de YOLOv5-seg, aunque no está documentado.
- Opciones de despliegue: no disponibles en la información proporcionada. Al no haber pesos publicados, no es posible desplegar el modelo directamente con vLLM, llama.cpp, Ollama ni TGI; sería necesario reentrenar con Ultralytics YOLOv5 y exportar a los formatos habituales (PyTorch, ONNX, TensorRT).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, la familia YOLOv8-seg de Ultralytics cubre la misma tarea de segmentación de instancias con variantes de distinto tamaño, pero no se han encontrado datos comparativos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coral-segmentation-yolo | no disponible | no aplica | mAP@0.5 cajas 0,984; contornos 0,981 | no disponible | Solo artefactos de entrenamiento, sin pesos |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible la inferencia directa sin reentrenar.
- Sesgos conocidos: el autor señala que muchas imágenes de validación son parecidas, por lo que las métricas pueden sobreestimar el rendimiento en arrecifes distintos.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y segmentaciones incorrectas en condiciones de imagen diferentes a las de entrenamiento (turbidez, baja luz, dominante azul).
- Limitaciones de contexto e idioma: no aplica; es un modelo de visión.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- Caveat para producción: sin pesos publicados, sin licencia declarada y con validación poco diversa, no es un modelo listo para producción; debe tratarse como una referencia metodológica o punto de partida para reentrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jasperan/coral-segmentation-yolo
- Perfil del autor: https://huggingface.co/jasperan
- YOLOv5 (Ultralytics): https://github.com/ultralytics/yolov5
- Otros proyectos del autor:
  - https://huggingface.co/jasperan/league-of-legends
  - https://huggingface.co/jasperan/leagueoflegends-minimap-detection-yolo
  - https://huggingface.co/jasperan/mask-detection-yolo
  - https://huggingface.co/datasets/jasperan/redbull-analytics-hol
