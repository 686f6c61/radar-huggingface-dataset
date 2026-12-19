# arianaanna/parking-vehicle-type

## Resumen

`parking-vehicle-type` es un detector de objetos YOLO26 de tres clases (car, truck, van) desarrollado por el usuario arianaanna y publicado en Hugging Face bajo el identificador `arianaanna/parking-vehicle-type`. Su propósito es clasificar el tipo de vehículo en imágenes de vigilancia de aparcamientos, devolviendo la caja delimitadora del vehículo completo junto con la etiqueta de clase. Es un modelo de tipo objeto-detection, no un modelo de lenguaje: no genera texto ni razona, sino que localiza y clasifica vehículos en píxeles.

El modelo se construye sobre `yolo26n` de Ultralytics, con aproximadamente 2,38 millones de parámetros fusionados y un coste computacional de 5,3 GFLOPs a 640 píxeles y 12,3 GFLOPs a 960 píxeles. Los pesos `best.pt` ocupan 5,4 MB. Se entrenó con 140 imágenes de 1920×1080 procedentes de vigilancia real de aparcamientos, con 825 cajas anotadas en total (727 car, 27 truck, 71 van), divididas por tiempo en 112 imágenes de entrenamiento y 28 de validación.

Es relevante porque demuestra cómo un modelo de detección muy pequeño y rápido (unos 145 FPS en una RTX 3090 a 960 píxeles) puede especializarse en una tarea de clasificación de vehículos con datos privados y sin publicar las imágenes por motivos de privacidad. Sin embargo, el propio autor advierte de que la clase `truck` tiene solo 27 cajas en total (19 en entrenamiento), por lo que no debe usarse tal cual en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | ~2,38 M (fusionados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | zh, en (metadatos de la model card; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`, 5,4 MB) |
| Tarea | Object detection (detección de objetos) |
| Clases | 0 = car, 1 = truck, 2 = van |
| Resolución de entrada recomendada | 960 píxeles (`imgsz=960`) |
| Computo | 5,3 GFLOPs (@640) / 12,3 GFLOPs (@960) |
| Framework | Ultralytics 8.4.161 |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 de una etapa, basado en `yolo26n.pt` de Ultralytics. La arquitectura YOLO26 emplea una columna vertebral convolucional y una cabeza de detección que predice cajas y clases directamente sobre una rejilla de características. En la model card se menciona que YOLO26 utiliza pérdida `l1_loss` y no DFL (Distribution Focal Loss), lo que supone una diferencia respecto a versiones anteriores de YOLO. El modelo está fusionado (fused) a 2,38 millones de parámetros.

El entrenamiento se realizó durante 100 épocas con tamaño de entrada 960, batch 16, paciencia 30, optimizador automático, tasa de aprendizaje inicial 0,01, `close_mosaic` 10, semilla 0 y precisión AMP, sobre una NVIDIA RTX 3090. El conjunto de datos consta de 140 imágenes de 1920×1080 capturadas en un único aparcamiento, con 825 cajas anotadas: 727 car, 27 truck y 71 van. La división se hizo por tiempo (112 imágenes de entrenamiento con 678 cajas y 28 de validación con 147 cajas). No se realizó RLHF ni DPO, ya que no es un modelo de lenguaje. El peso publicado (`best.pt`) corresponde a la época 82, la de mayor fitness (mAP50-95) en el registro de entrenamiento. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, por no ser aplicables a un detector.

## Capacidades

- Detección de objetos en imágenes de vigilancia de aparcamientos, con tres clases: `car` (turismos, SUV, crossover), `truck` (camiones ligeros, furgones, pickups, vehículos de obra) y `van` (microbuses, MPV, vehículos comerciales).
- Salida de caja delimitadora del vehículo completo y etiqueta de clase con puntuación de confianza.
- Inferencia rápida: aproximadamente 6,9 ms por imagen en RTX 3090 a 960 píxeles (2,3 ms preprocesado, 3,7 ms inferencia, 0,9 ms postprocesado), lo que equivale a unos 145 FPS.
- Integración con la librería Ultralytics mediante Python (`YOLO("best.pt")`) y línea de comandos (`yolo predict`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto, porque no es un modelo de lenguaje.
- No dispone de modo de pensamiento (thinking), visión generativa ni audio; su única modalidad es la visión por computador para detección.

## Casos de uso

- **Clasificación de vehículos en aparcamientos**: el modelo detecta y etiqueta cada vehículo en fotogramas de vigilancia a 960 píxeles, lo que permite contabilizar turismos, furgones y camiones en un aparcamiento concreto. Es adecuado por su bajo coste computacional y su velocidad (145 FPS en RTX 3090), aunque la clase `truck` no es fiable con los datos actuales.
- **Análisis de ocupación por tipo de vehículo**: integrado en un pipeline de vídeo, el detector puede alimentar un contador de plazas ocupadas por categoría, útil para estudios de movilidad o gestión de flotas en un aparcamiento. La resolución de 960 píxeles permite detectar vehículos lejanos de pocos píxeles, algo que a 640 píxeles se degrada.
- **Preprocesado para modelos complementarios**: el autor publica modelos de orientación (`parking-vehicle-orientation`) y color (`parking-vehicle-color`) que son detectores independientes con conjuntos de cajas distintos. Este modelo puede usarse como primer paso y combinar sus cajas con las de los otros modelos mediante coincidencia por IoU (recomendado ≥ 0,5) para obtener tipo, orientación y color en un mismo vehículo.
- **Prototipado de sistemas de vigilancia**: por su tamaño (5,4 MB) y su licencia AGPL-3.0, sirve para experimentar en investigación y desarrollo de sistemas de monitorización de aparcamientos antes de entrenar un modelo propio con más datos.
- **Filtrado de eventos en vídeo**: al procesar fotogramas a alta velocidad, el modelo puede servir para disparar alertas cuando aparece un vehículo de una clase concreta (por ejemplo, furgones o camiones) en una zona monitorizada, siempre que se asuma la falta de fiabilidad en `truck`.
- **Generación de datos etiquetados de forma asistida**: las detecciones del modelo pueden usarse como preetiquetado para acelerar la anotación de nuevas imágenes del mismo aparcamiento, revisando manualmente las clases dudosas, especialmente `truck` y los límites entre `van` y `car`.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la revalidación de `best.pt` en el conjunto de validación (28 imágenes, 147 instancias), con RTX 3090, `imgsz=960` y Ultralytics 8.4.161:

| Clase | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| all | 147 | 0,797 | 0,852 | 0,865 | 0,799 |
| car | 128 | 0,821 | 0,961 | 0,920 | 0,873 |
| truck | 8 | 0,814 | 0,750 | 0,764 | 0,638 |
| van | 11 | 0,755 | 0,844 | 0,911 | 0,887 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. El autor advierte de que la clase `truck` solo tiene 8 instancias en validación y 19 cajas en entrenamiento, por lo que sus métricas son inestables y no deben interpretarse como fiabilidad real. En la época 100 los indicadores fueron mAP50 0,777 y mAP50-95 0,712, lo que muestra fluctuación en el entrenamiento tardío.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; por el tamaño del modelo (2,38 M de parámetros, pesos de 5,4 MB) el consumo es muy bajo y cabe holgadamente en cualquier GPU con unos pocos GB de VRAM, pero no se documenta una cifra concreta.
- **GPU recomendadas**: el autor reporta entrenamiento y validación en NVIDIA RTX 3090. Por la ligereza del modelo, es razonable esperar buen rendimiento en GPUs consumer como RTX 4090, RTX 3080 o RTX 3060, aunque no se publican mediciones para esas tarjetas.
- **¿Cabe en GPU consumer?**: sí, por tamaño y GFLOPs (12,3 GFLOPs a 960 píxeles) es un modelo apto para GPU consumer; no se especifican modelos concretos más allá de la RTX 3090.
- **Opciones de despliegue**: librería Ultralytics (Python y CLI `yolo predict`), con descarga mediante `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de este tipo.
- **Latencia y throughput**: en RTX 3090 a 960 píxeles, 2,3 ms de preprocesado, 3,7 ms de inferencia y 0,9 ms de postprocesado, total aproximado de 6,9 ms por imagen (unos 145 FPS).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia estructural, el modelo deriva de `yolo26n` de Ultralytics, pero no se aportan métricas de ese modelo base ni de otros detectores (por ejemplo, versiones previas de YOLO o detectores de vehículos de terceros) para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parking-vehicle-type | ~2,38 M | no aplica (visión) | mAP50 0,865 / mAP50-95 0,799 en validación propia | AGPL-3.0 | Hugging Face |
| yolo26n (base) | no disponible | no aplica (visión) | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |
| Alternativas de detección de vehículos | no disponible | no aplica (visión) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Clase `truck` insuficiente**: solo 27 cajas en total (19 en entrenamiento), lo que hace que la detección de camiones sea poco fiable. El autor recomienda no usar el modelo directamente en producción y ampliar a 150-300 cajas antes de desplegarlo.
- **Escenario único**: los datos provienen de un único aparcamiento y no se ha validado la generalización a otros lugares, ángulos de cámara o condiciones de iluminación.
- **Conjunto de datos pequeño**: 140 imágenes en total, con 28 de validación; las métricas presentan fluctuación entre épocas (por ejemplo, mAP50-95 de 0,799 en la época 82 frente a 0,712 en la 100).
- **Fronteras entre clases subjetivas**: la distinción entre `van`, `car` y `truck` es ambigua en algunos casos, y la matriz de confusión muestra confusiones entre clases.
- **Sesgos conocidos**: no se documentan sesgos específicos más allá de los derivados de un conjunto de datos reducido y de un único escenario.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en detecciones, especialmente en la clase `truck` y en vehículos lejanos.
- **Restricciones de licencia**: AGPL-3.0. Para uso en productos comerciales cerrados sin cumplir las obligaciones de código abierto de AGPL-3.0, es necesario obtener una licencia empresarial de Ultralytics.
- **Uso previsto**: solo para investigación y asistencia; no es apto para escenarios críticos de seguridad.
- **Privacidad**: el repositorio no incluye imágenes, vídeos ni anotaciones originales, solo métricas agregadas; esto limita la reproducibilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianaanna/parking-vehicle-type
- Modelo complementario de orientación de vehículos: https://huggingface.co/arianaz/parking-vehicle-orientation
- Modelo complementario de color de vehículos: https://huggingface.co/arianaz/parking-vehicle-color
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
