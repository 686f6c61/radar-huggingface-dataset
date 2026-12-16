# arianaz/parking-vehicle-type

## Resumen

El modelo `arianaz/parking-vehicle-type` es un detector de objetos de tres clases basado en YOLO26, desarrollado por el usuario arianaz y publicado en Hugging Face bajo la librería Ultralytics. Su propósito es clasificar vehículos en imágenes de vigilancia de aparcamientos en tres categorías: `car` (turismos, SUV, crossover), `truck` (camiones ligeros, furgones, pickups) y `van` (monovolúmenes, MPV, microbuses). El modelo parte del checkpoint `yolo26n` de Ultralytics y devuelve cajas delimitadoras del vehículo completo junto con la clase predicha.

El interés de esta ficha radica en que documenta un caso de uso muy específico (detección de tipo de vehículo en vigilancia de parking) con métricas transparentes y advertencias explícitas del propio autor sobre sus limitaciones. El conjunto de datos es muy reducido (140 imágenes, 825 cajas) y el desequilibrio de clases es severo: solo 27 cajas de `truck` en total. Esto convierte al modelo en un ejemplo útil de cómo evaluar críticamente un detector de dominio estrecho antes de llevarlo a producción.

El modelo se distribuye en formato PyTorch (`best.pt`, 5 MB) y está pensado para inferencia con el paquete `ultralytics`. Su licencia AGPL-3.0 impone obligaciones de código abierto si se integra en productos comerciales sin licencia empresarial de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | no disponible (checkpoint `best.pt` de 5 MB; base `yolo26n`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye solo `best.pt` en PyTorch) |
| Idiomas soportados | zh, en (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 de la familia Ultralytics, inicializado desde el checkpoint `yolo26n.pt` (la variante nano de la familia). Se entrenó durante 100 épocas con tamaño de entrada 960, batch 16, optimizador automático, learning rate inicial 0.01, `close_mosaic` en la época 10, semilla 0 y precisión mixta (AMP), usando Ultralytics 8.4.161 sobre una NVIDIA RTX 3090. El checkpoint publicado (`best.pt`) corresponde a la época 82, seleccionada por el mayor valor de fitness (mAP50-95 en tareas de detección).

El conjunto de entrenamiento consta de 140 imágenes de 1920×1080 procedentes de 14 cámaras fijas de un aparcamiento, con 825 cajas anotadas en total (727 `car`, 27 `truck`, 71 `van`). El reparto es estrictamente temporal: las primeras 8 jornadas de cada cámara se usan para entrenamiento (112 imágenes, 678 cajas) y las 2 últimas para validación (28 imágenes, 147 cajas). No se ha publicado información sobre aumentos de datos, composición detallada del dataset ni técnicas de regularización más allá de las opciones por defecto de Ultralytics. El autor indica que las imágenes y anotaciones originales no se publican por contener información identificable (vehículos y matrículas).

## Capacidades

- Detección de vehículos completos con caja delimitadora y clase en tres categorías: `car`, `truck` y `van`.
- Clasificación de tipo de vehículo en imágenes de vigilancia de aparcamiento a resolución 1920×1080.
- Inferencia rápida: aproximadamente 6,9 ms por imagen en RTX 3090 a `imgsz=960` (2,3 ms preprocesado, 3,7 ms inferencia, 0,9 ms postprocesado), unos 145 FPS.
- Salida compatible con el ecosistema Ultralytics (`model.names`, `result.boxes`), lo que facilita su integración en pipelines existentes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto; es exclusivamente un detector visual.
- No procesa lenguaje natural: los idiomas `zh` y `en` de la model card se refieren a la documentación, no a capacidades del modelo.

## Casos de uso

- Conteo y clasificación de vehículos en aparcamientos: el modelo permite inventariar cuántos turismos, furgonetas y camiones ocupan plazas en cada instante, usando las cajas del vehículo completo y las clases predichas con `conf=0.25` e `imgsz=960`.
- Control de acceso y ocupación por tipo de vehículo: integrado en un pipeline de visión por computador, permite distinguir turismos de furgonetas en cámaras de entrada, siempre que la clase `truck` se trate con cautela por su escasez de muestras.
- Analítica de flota en aparcamientos de empresa: combinado con un modelo de orientación (el autor publica `parking-vehicle-orientation`), permite estimar la composición de la flota por tipo de vehículo y sentido de circulación.
- Monitorización de zonas reservadas: detectar la presencia de camiones o furgonetas en áreas restringidas a turismos, usando las clases `truck` y `van` como filtro (con la advertencia de que `truck` no es fiable en producción).
- Generación de datasets etiquetados de forma semi-automática: el modelo puede preanotar imágenes de nuevos aparcamientos para acelerar el etiquetado humano, revisando después las predicciones de `truck` y `van` por su menor fiabilidad.
- Prototipado de sistemas de vigilancia y pruebas de concepto: por su tamaño reducido (5 MB) y su velocidad (145 FPS en RTX 3090), es adecuado para validar arquitecturas de despliegue en edge o en servidor antes de invertir en un modelo entrenado con más datos.
- Investigación sobre detección en dominios con desequilibrio de clases: el modelo y sus métricas publicadas sirven como caso de estudio de cómo el desequilibrio extremo (`truck` con 27 cajas) afecta a las métricas por clase.

## Benchmarks y rendimiento

Métricas publicadas por el autor, re-medidas sobre el split de validación con `best.pt` en RTX 3090, `imgsz=960`, Ultralytics 8.4.161:

| Clase | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| all | 147 | 0.797 | 0.852 | 0.865 | 0.799 |
| car | 128 | 0.821 | 0.961 | 0.920 | 0.873 |
| truck | 8 | 0.814 | 0.750 | 0.764 | 0.638 |
| van | 11 | 0.755 | 0.844 | 0.911 | 0.887 |

Rendimiento de inferencia (RTX 3090, `imgsz=960`, por imagen): preprocesado 2,3 ms, inferencia 3,7 ms, postprocesado 0,9 ms, total aproximado 6,9 ms (~145 FPS).

El autor advierte que las métricas de `truck` se calculan sobre solo 8 instancias de validación y que las métricas fluctúan en las épocas finales del entrenamiento (época 100: mAP50 0.777, mAP50-95 0.712). No se han publicado comparativas con otros detectores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (5 MB, variante nano) y el tamaño de entrada 960, se espera un consumo bajo, apto para GPUs de gama media.
- GPU recomendadas: el autor reporta mediciones en NVIDIA RTX 3090; no se han publicado mediciones en otras GPU.
- Compatibilidad con GPU de consumo: el modelo es lo bastante pequeño para caber en GPUs de consumo, aunque no se han publicado cifras concretas de VRAM ni latencias en esas tarjetas.
- Opciones de despliegue: el modelo se distribuye en formato PyTorch (`best.pt`) y se usa con el paquete `ultralytics` (`YOLO("best.pt")`), tanto en Python como por línea de comandos (`yolo predict`). No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos en la información disponible.
- Latencia y throughput: ~6,9 ms por imagen y ~145 FPS en RTX 3090 con `imgsz=960`.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la información disponible. Como referencia estructural, el modelo se basa en `yolo26n` de Ultralytics y comparte arquitectura con el resto de la familia YOLO26, pero no se dispone de datos que permitan comparar su rendimiento con alternativas como YOLOv8, YOLO11 u otros detectores de vehículos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianaz/parking-vehicle-type` | no disponible (base `yolo26n`) | no aplica | mAP50 0.865 (val. propio, 147 inst.) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Desequilibrio severo de clases: `truck` tiene solo 27 cajas en total (19 en entrenamiento y 8 en validación). El propio autor indica que la detección de camiones no es fiable y no debe usarse en producción sin ampliar la clase a 150-300 cajas.
- Dataset muy reducido: 140 imágenes de un único aparcamiento con 14 cámaras fijas. La generalización a otras ubicaciones, ángulos de cámara o condiciones de iluminación no está validada.
- Métricas ruidosas: con 8 instancias de `truck` y 11 de `van` en validación, las métricas por clase tienen alta varianza; el autor documenta fluctuaciones notables entre épocas (mAP50-95 de 0.799 en la época 82 frente a 0.712 en la época 100).
- Ambigüedad entre clases: la frontera entre `van`, `car` y `truck` es subjetiva y la matriz de confusión muestra confusiones entre ellas.
- Sesgo de dominio: entrenado exclusivamente con imágenes de vigilancia de un aparcamiento; no se ha evaluado en imágenes aéreas, de dron, interiores u otros contextos.
- Licencia AGPL-3.0: el uso en productos comerciales cerrados exige adquirir una licencia empresarial de Ultralytics; de lo contrario, se aplican las obligaciones de apertura de código de la AGPL.
- Uso previsto: solo investigación y asistencia; no apto para escenarios críticos de seguridad.
- Privacidad: el dataset original no se publica por contener vehículos y matrículas identificables; no es posible reproducir el entrenamiento ni auditar los datos.
- Resolución de entrada: bajar de `imgsz=960` a 640 degrada notablemente el rendimiento, porque los vehículos lejanos ocupan pocos píxeles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianaz/parking-vehicle-type
- Modelo complementario de orientación de vehículos: https://huggingface.co/arianaanna/parking-vehicle-orientation
- Repositorio de Ultralytics (framework y familia YOLO26): no se proporciona enlace en la información disponible; se referencia el paquete `ultralytics` instalable vía pip.
