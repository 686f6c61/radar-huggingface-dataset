# Armand-NAHUET/bee-vision-yolo26

## Resumen

Bee-vision-yolo26 es un conjunto de dos detectores de objetos de una sola clase (abejas) publicados por Armand-NAHUET en Hugging Face. Se trata de fine-tunings de los modelos Ultralytics YOLO26 en sus variantes nano y small, partiendo de pesos preentrenados en COCO. El objetivo es localizar abejas en imágenes y fotogramas de vídeo, y el proyecto se complementa con un repositorio de código para comparación de modelos y seguimiento multiobjeto mediante ByteTrack y BoT-SORT.

Los dos checkpoints publicados son `yolo26n_bee_v1.pt` (2,5 M de parámetros, 5,6 MB) y `yolo26s_bee_v1.pt` (9,9 M de parámetros, 20,4 MB), ambos con pesos en FP16 y sin estado del optimizador. La clase única es `0: bee`. El modelo small es más preciso y el nano más pequeño y rápido, lo que permite elegir según las restricciones de latencia y memoria del despliegue.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un detector especializado de nicho con licencia AGPL-3.0 heredada de Ultralytics. Su interés práctico está en el seguimiento de abejas en vídeo y en servir como ejemplo de fine-tuning de YOLO26 a resolución 1280 para objetos pequeños. El repositorio no incluye información sobre el origen ni la licencia del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2,5 M (nano) / 9,9 M (small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP16 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (pickle de Ultralytics, requiere el paquete `ultralytics`) |

## Arquitectura y entrenamiento

La arquitectura es YOLO26, la familia de detectores de una etapa de Ultralytics, en configuraciones nano (2,5 M de parámetros) y small (9,9 M). Se parte de los pesos `yolo26n.pt` y `yolo26s.pt` preentrenados en COCO y se hace fine-tuning sobre una única clase. El entrenamiento se realizó con Ultralytics 8.4.177 (nano) y 8.4.210 (small), durante 50 épocas, a resolución de imagen 1280, con optimizador AdamW (lr0 = 0,002), semilla 0 y batch de 8 para el nano y de 4 para el small. Se usaron las aumentaciones por defecto de Ultralytics sobre imágenes completas sin recortar.

Los datos proceden del `continuous_bee_dataset`, anotado en formato YOLO con una sola clase y dividido aleatoriamente en entrenamiento, validación y prueba. La model card deja marcado como pendiente de completar el origen del dataset, su licencia y el número de imágenes y anotaciones por split, por lo que esos datos no están disponibles. No se documenta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un detector de objetos.

## Capacidades

- Detección de objetos de una sola clase: localiza abejas y devuelve cajas delimitadoras con puntuación de confianza.
- Inferencia sobre imágenes y fotogramas de vídeo con Ultralytics (`model.predict` y `model.track`).
- Seguimiento multiobjeto en vídeo mediante ByteTrack (`bytetrack.yaml`) o BoT-SORT, con identidades gestionadas por el tracker y no por los pesos.
- Funcionamiento a resolución 1280, el tamaño de entrenamiento, adecuado para objetos pequeños.
- Preprocesado opcional en inferencia: recorte de bordes (200 px izquierda y derecha, 80 px inferior por defecto) y mejora de contraste CLAHE, aplicados en el código compañero y no durante el entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües.

## Casos de uso

- Monitorización de colmenas: el detector localiza abejas en fotogramas de una cámara fija y el tracker de ByteTrack mantiene identidades entre fotogramas para estimar el tráfico de entrada y salida.
- Estudios de comportamiento en laboratorio: con imágenes a 1280 px y recorte de bordes, se pueden contar abejas en arenas experimentales y analizar su distribución espacial.
- Análisis de vídeo de campo: procesar grabaciones con `model.track` para obtener trayectorias y métricas de actividad por individuo, aceptando que la identidad proviene del tracker.
- Automatización de conteo en imágenes de trampas o paneles: usar el modelo nano para conteos rápidos en hardware limitado y el small cuando prime la precisión.
- Pipeline de investigación reproducible: el repositorio compañero incluye `export_metrics.py` y `compare_models.py` para evaluar en un split de prueba reservado y comparar ambos checkpoints.
- Prototipado de sistemas de visión embebidos: los 5,6 MB del nano permiten integrarlo en dispositivos con poca memoria, reentrenando o revalidando si cambian cámara, iluminación o especie.
- Docencia y ejemplos de fine-tuning: sirve como caso práctico de ajuste de YOLO26 a una clase y resolución concretas con métricas de validación documentadas.

## Benchmarks y rendimiento

Métricas de validación registradas por Ultralytics en la mejor época (IoU 0,5 para mAP50 y 0,5-0,95 para mAP50-95). El split de validación se usó también para elegir el checkpoint, por lo que los valores son ligeramente optimistas y no son resultados de test.

| Modelo | Mejor época | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| `yolo26n_bee_v1` | 50 / 50 | 0,959 | 0,940 | 0,968 | 0,682 |
| `yolo26s_bee_v1` | 48 / 50 | 0,981 | 0,952 | 0,972 | 0,756 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (5,6 MB y 20,4 MB en FP16) el modelo cabe holgadamente en cualquier GPU consumer, pero el consumo real depende de la resolución 1280 y del batch.
- GPU recomendadas: no disponible; cualquier GPU compatible con PyTorch y Ultralytics debería bastar, aunque no se documentan modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna, dado el reducido número de parámetros; no se especifican modelos concretos.
- Opciones de despliegue: el paquete `ultralytics` con PyTorch es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, los dos checkpoints se comparan entre sí:

| Modelo | Parámetros | Tamaño | mAP50 | mAP50-95 | Licencia |
|---|---|---|---|---|---|
| `yolo26n_bee_v1` | 2,5 M | 5,6 MB | 0,968 | 0,682 | AGPL-3.0 |
| `yolo26s_bee_v1` | 9,9 M | 20,4 MB | 0,972 | 0,756 | AGPL-3.0 |

## Limitaciones y advertencias

- Entrenado sobre un único dataset: se espera menor precisión con otras cámaras, iluminación, fondos, especies de abeja o escalas de imagen; hay que reevaluar antes de confiar en el modelo en un entorno nuevo.
- La diferencia entre mAP50 (en torno a 0,97) y mAP50-95 (0,68-0,76) indica que localizar la abeja es más fácil que ajustar con precisión la caja.
- El modelo detecta abejas pero no identifica individuos; las identidades del seguimiento provienen del tracker, no de los pesos.
- Las métricas son de validación y el checkpoint se eligió con ese mismo split, por lo que son ligeramente optimistas; no son resultados de test.
- Licencia AGPL-3.0 heredada de Ultralytics: el uso comercial exige cumplir la AGPL o adquirir una licencia Enterprise de Ultralytics.
- El dataset puede tener sus propias condiciones de uso, que no se detallan en la model card y deben comprobarse antes de reutilizarlo.
- Los pesos son pickles de Python en formato `.pt` y requieren el paquete `ultralytics`; su pickle contiene solo clases de `torch` y `ultralytics`.
- Riesgo de sesgos y de alucinación: no aplica en el sentido de los modelos de lenguaje; el riesgo equivalente es el de falsos positivos y negativos en condiciones distintas a las de entrenamiento, no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Armand-NAHUET/bee-vision-yolo26
- Repositorio de código compañero: https://github.com/YOUR-USERNAME/bee-vision (la URL aparece sin completar en la model card)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
