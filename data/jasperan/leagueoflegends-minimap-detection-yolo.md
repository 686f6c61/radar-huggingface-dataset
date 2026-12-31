# jasperan/leagueoflegends-minimap-detection-yolo

## Resumen

`jasperan/leagueoflegends-minimap-detection-yolo` es un repositorio de Hugging Face que documenta un entrenamiento de deteccion de objetos con YOLOv5 aplicado a los minimapas de League of Legends. El objetivo declarado es localizar los iconos de campeones en el minimapa e identificar a que campeon corresponde cada uno. Lo publica el usuario jasperan dentro de una serie de experimentos pequenos de vision por computador orientados a esports y analitica.

El punto critico es que el repositorio no contiene pesos del modelo: unicamente conserva los artefactos de la ejecucion de entrenamiento, es decir, la configuracion (`opt.yaml`, `hyp.yaml`), las metricas por epoca (`results.csv`), las graficas de entrenamiento y las imagenes de validacion con predicciones y etiquetas. Se entrenó partiendo de `yolov5x.pt` sobre imagenes de 640 pixeles con dos GPU y batch size 16, deteniendose tras 302 epocas, con mejor epoca en la 115.

Su relevancia es limitada pero ilustrativa: sirve como registro reproducible de hiperparametros y curvas de aprendizaje para un caso de deteccion en dominios de videojuego, y como referencia metodologica sobre como construir datasets sinteticos de minimapa. No es un modelo listo para desplegar en produccion sin reentrenar o recuperar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible (el punto de partida es `yolov5x.pt`; no se publican los pesos resultantes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; solo `results.csv`, `opt.yaml`, `hyp.yaml`, `results.png`, `val_batch*_pred.jpg`, `val_batch*_labels.jpg`) |

## Arquitectura y entrenamiento

La arquitectura es YOLOv5, un detector de objetos de una sola etapa basado en una red convolucional con cuello de agregacion multi-escala y cabezas de prediccion ancladas. El entrenamiento parte de los pesos preentrenados `yolov5x.pt`, la variante mas grande de la familia YOLOv5, sobre imagenes redimensionadas a 640 pixeles. Se ejecuto con dos GPU y batch size 16, y el proceso se detuvo tras 302 epocas, con la mejor metrica registrada en la epoca 115.

El dataset de entrenamiento es sintetico: segun la propia model card, las imagenes se generaron pegando iconos de campeones sobre capturas del minimapa, un campeon cada vez. Los hiperparametros y la configuracion del entrenamiento quedan registrados en `opt.yaml` y `hyp.yaml`, y la evolucion de las metricas por epoca en `results.csv`. No se documenta el numero de imagenes, la composicion exacta del dataset, el uso de tecnicas de aumento de datos ni si hubo validacion cruzada o particiones adicionales.

## Capacidades

- Deteccion de objetos sobre imagenes de minimapa de League of Legends, con localizacion (cajas delimitadoras) e identificacion de clase por campeon.
- Clasificacion de iconos de campeones correspondientes al roster de principios de 2023.
- Inferencia sobre imagenes de 640 pixeles, coherente con la resolucion de entrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento ni de etiquetas think.
- Los artefactos publicados permiten reproducir el analisis de metricas y revisar predicciones cualitativas sobre lotes de validacion.

## Casos de uso

- Analisis post-partida de posicionamiento: usar el detector para extraer trayectorias de campeones en el minimapa a lo largo de una repeticion y estudiar patrones de rotacion y agrupacion. Requiere reentrenar o recuperar los pesos, ya que el repositorio no los incluye.
- Investigacion sobre datasets sinteticos en vision: el repositorio documenta un metodo de generacion de datos pegando iconos sobre capturas reales, util como referencia metodologica para comparar rendimiento sintetico frente a datos reales.
- Reproduccion de experimentos de entrenamiento: `opt.yaml`, `hyp.yaml` y `results.csv` permiten replicar la configuracion y comparar curvas de aprendizaje con otras variantes de YOLOv5 (s, m, l, x).
- Deteccion de eventos en transmisiones de esports: integrar el detector en un pipeline de vision que marque la posicion de campeones en el minimapa durante una retransmision, siempre que se disponga de pesos entrenados con datos reales.
- Docencia y formacion en deteccion de objetos: caso practico de fine-tuning de YOLOv5 con un dominio acotado, con artefactos de seguimiento (TensorBoard, curvas, imagenes de validacion) listos para inspeccion.
- Control de calidad de anotaciones: las imagenes `val_batch*_pred.jpg` y `val_batch*_labels.jpg` permiten comparar predicciones con etiquetas y detectar errores sistematicos de anotacion en el dataset sintetico.
- Base para un pipeline de analitica de esports: combinar la deteccion de campeones con modelos tabulares del mismo autor (por ejemplo, `jasperan/league-of-legends`) para correlacionar posicionamiento con rendimiento del jugador.

## Benchmarks y rendimiento

Metricas declaradas en la model card sobre imagenes de validacion, en la mejor epoca (115):

| Metrica | Valor |
|---|---:|
| Precision | 0.978 |
| Recall | 1.000 |
| mAP 0.5 | 0.995 |
| mAP 0.5:0.95 | 0.995 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Los valores anteriores corresponden a un conjunto de validacion construido con imagenes sinteticas, por lo que no son extrapolables a minimapas de partidas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, porque el repositorio no publica pesos. Como referencia de la familia YOLOv5x a 640 pixeles, la inferencia suele requerir del orden de 2 a 4 GB de VRAM en precision FP16, aunque no es un dato confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. El entrenamiento se realizo con dos GPU y batch size 16, sin especificar modelo.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 4 GB o mas de VRAM, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: no disponible. Al no haber pesos, no se puede desplegar con vLLM, llama.cpp, Ollama ni TGI; para YOLOv5 el despliegue habitual seria mediante Ultralytics, ONNX Runtime o TensorRT, pero no se documenta en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jasperan/leagueoflegends-minimap-detection-yolo` | no disponible | no aplica | mAP 0.5 de 0.995 en validacion sintetica | no disponible | solo artefactos de entrenamiento, sin pesos |
| `jasperan/mask-detection-yolo` | no disponible | no aplica | no disponible | no disponible | repositorio del mismo autor |
| `jasperan/coral-segmentation-yolo` | no disponible | no aplica | no disponible | no disponible | repositorio del mismo autor |
| YOLOv5x oficial (Ultralytics) | no disponible en la informacion proporcionada | no aplica | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | pesos preentrenados publicos |

La comparativa se limita a los proyectos del mismo autor y a la familia YOLOv5 de referencia; no se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no se puede ejecutar inferencia directamente desde el.
- Las imagenes de entrenamiento y validacion son sinteticas, generadas pegando iconos de campeones uno a uno sobre capturas del minimapa. Unas metricas cercanas al perfecto en ese regimen dicen poco sobre el rendimiento en una partida real, tal como advierte la propia model card.
- El modelo solo reconoce los campeones existentes a principios de 2023; los campeones posteriores no estan cubiertos.
- No se especifica licencia, por lo que el uso comercial queda sin marco claro y requiere consultar al autor.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.
- No se documenta el tamano del dataset, la composicion de clases ni el reparto entre entrenamiento y validacion, lo que dificulta evaluar la solidez de las metricas.
- El repositorio figura con 0.0 GB de tamano, coherente con la ausencia de pesos, y con 0 descargas en el momento de la consulta.
- Para uso en produccion seria necesario reentrenar con minimapas reales anotados y validar el rendimiento en condiciones de juego en vivo.

## Enlaces

- Hugging Face: https://huggingface.co/jasperan/leagueoflegends-minimap-detection-yolo
- Perfil del autor: https://huggingface.co/jasperan
- Proyecto relacionado: https://huggingface.co/jasperan/league-of-legends
- Proyecto relacionado: https://huggingface.co/jasperan/mask-detection-yolo
- Proyecto relacionado: https://huggingface.co/jasperan/coral-segmentation-yolo
- Dataset relacionado: https://huggingface.co/datasets/jasperan/redbull-analytics-hol
- Repositorio YOLOv5: https://github.com/ultralytics/yolov5
