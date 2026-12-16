# arianaanna/parking-vehicle-type

## Resumen

`arianaanna/parking-vehicle-type` es un detector de objetos de tres clases (car, truck, van) entrenado con Ultralytics YOLO26 sobre la variante `yolo26n`, pensado para clasificar tipos de vehículo en imágenes de vigilancia de aparcamientos. El modelo devuelve un bounding box de vehículo completo junto con la clase, y se distribuye como un único checkpoint `best.pt` de 5,4 MB con unos 2,38 M de parámetros fusionados.

Su relevancia es acotada: se trata de un experimento de ajuste fino con un conjunto de datos muy pequeno (140 imágenes de 1920x1080 y 825 cajas anotadas, procedentes de un único aparcamiento), por lo que sirve como base de partida o prueba de concepto, no como componente listo para producción. El propio autor advierte de que la clase `truck` cuenta con solo 27 cajas en total (19 en entrenamiento) y de que el modelo no debe desplegarse tal cual.

Al ser un detector visual y no un modelo de lenguaje, no tiene ventana de contexto, cuantizaciones publicadas ni capacidades de generación de texto; las métricas relevantes son mAP, precisión, recall y latencia de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa, base `yolo26n` |
| Parametros totales | ~2,38 M (fused) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se publica `best.pt` en punto flotante) |
| Idiomas soportados | zh, en (etiquetas de la model card; las clases son `car`, `truck`, `van`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics), 5,4 MB |
| Entrada | imagen, tamaño recomendado 960 px |
| Clases | 0 = car, 1 = truck, 2 = van |
| Computo | 5,3 GFLOPs @640 / 12,3 GFLOPs @960 |
| Libreria | ultralytics (probado con 8.4.161) |

## Arquitectura y entrenamiento

Detector de una etapa de la familia YOLO26 en su variante nano (`yolo26n`), con backbone y cabeza de detección estándar de Ultralytics. La model card indica que YOLO26 emplea pérdida `l1_loss` en lugar de DFL, y que el entrenamiento se realizó con precisión AMP en una NVIDIA RTX 3090 durante 100 épocas, batch 16, paciencia 30, learning rate inicial 0,01, `close_mosaic` 10 y semilla 0. El checkpoint publicado (`best.pt`) corresponde a la época 82, la de mayor fitness (mAP50-95) en el registro de entrenamiento; en la época 100 las métricas caen a mAP50 0,777 y mAP50-95 0,712, lo que indica inestabilidad en la fase final.

Los datos provienen de grabaciones reales de vigilancia de un aparcamiento y no se publican por privacidad (contienen vehículos y matrículas identificables). El conjunto consta de 140 imágenes de 1920x1080 con 825 cajas: 727 de `car`, 71 de `van` y 27 de `truck`. La partición es temporal: 112 imágenes / 678 cajas para entrenamiento y 28 imágenes / 147 cajas para validación. No se menciona aumento de datos, destilación ni técnicas de decodificación especulativa.

## Capacidades

- Detección de vehículos con bounding box de vehículo completo y clasificación en tres clases: `car` (turismos, SUV, crossover), `truck` (camionetas ligeras, furgones, pickups, vehículos de obra) y `van` (microbuses, MPV, vehículos comerciales).
- Inferencia sobre imágenes de vigilancia de 1920x1080 con resolución de entrada recomendada de 960 px para no perder vehículos lejanos de pocos píxeles.
- Ejecución mediante la API de Ultralytics (`YOLO(...).predict(...)`) y por línea de comandos (`yolo predict`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento: es exclusivamente un detector.
- No hay capacidades multilingües en el sentido de procesamiento de lenguaje; los idiomas zh/en se refieren a la documentación.

## Casos de uso

- Conteo y clasificación de vehículos en aparcamientos: el modelo detecta y etiqueta cada vehículo en fotogramas de 1920x1080 a 960 px de entrada, lo que permite construir series temporales de ocupación por tipo de vehículo en un aparcamiento concreto.
- Control de acceso y gestión de plazas: integrado en un pipeline que capture una imagen al entrar o salir, el detector puede alimentar reglas de negocio (por ejemplo, plazas reservadas a furgonetas) siempre que la clase `truck` se excluya o se reentrene.
- Etiquetado asistido (pre-anotación): usar el modelo como generador de propuestas de cajas para acelerar la anotación manual de nuevos conjuntos en el mismo dominio, revisando y corrigiendo las detecciones antes de entrenar.
- Monitorización de ocupación en tiempo casi real: con ~6,9 ms por imagen en RTX 3090 (unos 145 FPS), es viable procesar varios flujos de cámara en una sola GPU para estimar ocupación agregada.
- Base para ajuste fino en un dominio nuevo: al ser un `yolo26n` de 2,38 M de parámetros y 5,4 MB, se puede reentrenar en una GPU de consumo con un conjunto mayor y específico del cliente.
- Emparejamiento con el modelo de orientación del mismo autor: ejecutar ambos detectores de forma independiente y asociar cajas por IoU ≥ 0,5 para obtener tipo de vehículo y orientación (front/rear) en un mismo pipeline.
- Análisis de mezcla de flota en un aparcamiento: agregar las detecciones de `car` y `van` (las clases con datos suficientes) para informes de composición de vehículos por franja horaria.

## Benchmarks y rendimiento

Métricas re-medidas sobre el split de validación con `best.pt` (RTX 3090, `imgsz=960`, Ultralytics 8.4.161):

| Clase | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| all | 147 | 0,797 | 0,852 | 0,865 | 0,799 |
| car | 128 | 0,821 | 0,961 | 0,920 | 0,873 |
| truck | 8 | 0,814 | 0,750 | 0,764 | 0,638 |
| van | 11 | 0,755 | 0,844 | 0,911 | 0,887 |

Velocidad de inferencia (RTX 3090, `imgsz=960`, por imagen): preprocesado 2,3 ms, inferencia 3,7 ms, postprocesado 0,9 ms; total aproximado de 6,9 ms (~145 FPS).

Advertencia del autor: la validación de `truck` tiene solo 8 instancias, por lo que sus métricas son muy ruidosas y no implican que la clase sea utilizable. No hay comparación publicada con otros modelos.

## Requisitos de hardware

- VRAM estimada: no publicada. Con 2,38 M de parámetros y 5,4 MB de pesos, la huella es mínima (del orden de cientos de MB incluyendo el runtime de PyTorch y los buffers de inferencia a 960 px), pero el dato exacto no está disponible.
- GPU de referencia del autor: NVIDIA RTX 3090, con ~6,9 ms por imagen a 960 px.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para cargas moderadas, aunque no se publican cifras de CPU.
- Opciones de despliegue: Ultralytics (Python o CLI) es la vía soportada; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un detector).
- Throughput estimado: ~145 FPS en RTX 3090 a 960 px; a 640 px el coste baja a 5,3 GFLOPs frente a 12,3 GFLOPs, pero el autor advierte de pérdida de precisión en vehículos lejanos.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia estructural, el modelo se apoya en `yolo26n` de Ultralytics, pero no hay datos de rendimiento frente a otras variantes de YOLO ni frente a detectores de vehículos de terceros.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parking-vehicle-type | ~2,38 M | imagen 960 px | mAP50 0,865 / mAP50-95 0,799 (val. propia, 28 imágenes) | AGPL-3.0 | Hugging Face |
| yolo26n (base) | no disponible en la información | imagen | no disponible en la información | AGPL-3.0 (Ultralytics) | Ultralytics |
| Otros detectores de vehículos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Clase `truck` con datos insuficientes: 27 cajas en total y 19 en entrenamiento; el autor recomienda al menos 150-300 cajas antes de considerar uso en producción.
- Un solo escenario: todas las imágenes proceden de un único aparcamiento; no se ha validado la generalización a otras ubicaciones, ángulos de cámara o condiciones de iluminación.
- Conjunto de datos muy pequeno (140 imágenes, 28 de validación): las métricas tienen alta varianza y el entrenamiento muestra fluctuaciones en las últimas épocas (época 100: mAP50 0,777 / mAP50-95 0,712 frente a 0,865 / 0,799 en la época 82).
- Fronteras de clase subjetivas: `van` se confunde con `car` y `truck` según la matriz de confusión incluida en `metrics/`.
- Licencia AGPL-3.0: cualquier uso en producto comercial cerrado exige cumplir las obligaciones de copyleft o adquirir una licencia enterprise de Ultralytics.
- Uso previsto solo para investigación y asistencia; no apto para escenarios críticos de seguridad.
- Dependencia de la resolución de entrada: bajar de 960 a 640 px degrada notablemente la detección de vehículos lejanos.
- El repositorio no incluye imágenes, vídeos ni anotaciones por privacidad, lo que impide reproducir el entrenamiento o auditar los datos.
- Riesgo de alucinación en el sentido de falsos positivos y confusiones de clase, especialmente en `truck` y en la frontera `van`/`car`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianaanna/parking-vehicle-type
- Modelo complementario de orientación (front/rear): https://huggingface.co/arianaz/parking-vehicle-orientation
- Ultralytics (framework y licencia enterprise): https://github.com/ultralytics/ultralytics
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
