# Essacs50/Essacs50

## Resumen

Essacs50/Essacs50 es un detector de objetos YOLO11s entrenado para localizar y clasificar daños en carrocerías de automóviles. Lo desarrolla Essa Ali, ingeniero de IA y estudiante de último curso en la Faculty of Computers and Artificial Intelligence de la Minia National University (Egipto), como proyecto de graduación (DEPI Round 5) en un equipo de cuatro personas. El repositorio contiene el export a ONNX (`model.onnx`, unos 19 MB) que alimenta la demo web "AI Car Crash Analyst", ejecutada íntegramente en el navegador con ONNX Runtime Web.

El modelo resuelve una tarea concreta de visión por computador: detectar siete clases de daño (`broken_lamp`, `missing_part`, `dent`, `torn`, `puncture`, `scratch` y `broken_glass`) y devolver cajas delimitadoras con su confianza. Se entrenó sobre unos 13,9k imágenes de origen con unas 36k regiones poligonales, convertidas a cajas y depuradas hasta 13,680 imágenes y 35,410 cajas. Es relevante por su formato de despliegue: un detector YOLO11s exportado a ONNX que corre en cliente sin servidor, con un tamaño de fichero de ~19 MB, lo que facilita demos, prototipos y aplicaciones de inspección en navegador.

La arquitectura es YOLO11s (familia Ultralytics), un detector de una sola etapa con backbone y cabeza de detección estándar de la familia YOLO11. El modelo está disponible con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una sola etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640x640) |
| Tipos de cuantizacion | no disponible (export ONNX en float32 segun la model card) |
| Idiomas soportados | no aplica (visión por computador); etiquetas de clase en inglés |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`, ~19 MB); entrada NCHW float32 `[1, 3, 640, 640]`; salida `[1, 4 + 7, N]` |

## Arquitectura y entrenamiento

El modelo es un YOLO11s de Ultralytics entrenado a resolución de imagen 640, batch 16 y 50 épocas sobre una única GPU T4 de Colab durante unas 3 horas. El dataset de partida tenía unas 13,9k imágenes con unas 36k regiones poligonales y nombres de clase en vietnamita mapeados a inglés; tras convertir polígonos a cajas y gestionar duplicados quedaron 13,680 imágenes y 35,410 cajas. El split fue estratificado y consciente de duplicados 70/15/15: 9,576 imágenes de entrenamiento, 2,050 de validación y 2,054 de test. La distribución de clases está desbalanceada 6,8x, con `scratch` representando el 40,6% de las cajas y `broken_glass` el 6,0%.

El mejor checkpoint se seleccionó únicamente por mAP@50-95 en validación y el conjunto de test se evaluó una sola vez. La exportación a ONNX está pensada para inferencia en navegador con ONNX Runtime Web: la entrada espera una imagen RGB con letterbox a 640x640, padding gris (114, 114, 114), escalado a 0-1 y disposición NCHW float32; la salida es el tensor crudo de YOLO con forma `[1, 11, N]` (4 canales de caja centro x, centro y, ancho y alto, más 7 puntuaciones de clase), sobre el que hay que aplicar umbral de confianza y NMS consciente de clase. No se reporta uso de RLHF, DPO ni innovaciones técnicas adicionales más allá del export ONNX.

## Capacidades

- Detección de objetos en imágenes de vehículos dañados con siete clases: `broken_lamp`, `missing_part`, `dent`, `torn`, `puncture`, `scratch` y `broken_glass`.
- Localización con cajas delimitadoras y puntuación de confianza por clase.
- Inferencia en navegador mediante ONNX Runtime Web, sin servidor ni subida de la imagen.
- Inferencia en servidor o local mediante ONNX Runtime (por ejemplo, `CPUExecutionProvider`).
- Entrada de imagen RGB con letterbox a 640x640; salida en tensor crudo YOLO que requiere umbral y NMS.
- No dispone de tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de audio ni de generación de texto.
- No dispone de modo de razonamiento ni de visión general más allá de la detección de daños.

## Casos de uso

- Demo interactiva en navegador de análisis de daños: el modelo se carga como `model.onnx` (~19 MB) y procesa la imagen subida por el usuario en cliente con ONNX Runtime Web, como ya hace la Space "AI Car Crash Analyst", sin subir la foto a ningún servidor.
- Triaje preliminar en apps de seguros o peritaje: el detector marca regiones dañadas con clase y confianza para que un perito humano priorice la revisión; encaja por su formato ONNX ligero y su inferencia de milisegundos en GPU.
- Inspección en puntos de alquiler o devolución de vehículos: fotografiar el coche al recogerlo y devolverlo y comparar las detecciones de daños entre ambas capturas; el modelo ofrece clases concretas (`scratch`, `dent`, `broken_glass`, etc.) útiles para el parte.
- Portal web de valoración de siniestros sin backend: al ejecutarse en el navegador con ONNX Runtime, permite integrar la detección en una web estática o PWA sin infraestructura de inferencia.
- Filtrado y etiquetado asistido de imágenes en flujos de anotación: usar las detecciones con umbral de confianza como preanotaciones para acelerar el etiquetado manual de nuevos datasets de daños.
- Prototipado en dispositivos con CPU: con ~293 ms por imagen en 2 núcleos de CPU (y ~6,5 ms en T4), es viable en entornos de baja potencia para pruebas y demos.
- Investigación educativa: proyecto de graduación con notebook de entrenamiento, métricas por clase y pipeline ONNX reproducible, útil como referencia docente de un flujo Ultralytics → ONNX → navegador.

## Benchmarks y rendimiento

Resultados globales reportados en la model card:

| Conjunto | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| Validación (2,050 imágenes) | 0,489 | 0,306 | 0,575 | 0,483 |
| Test (2,054 imágenes) | 0,478 | 0,291 | 0,577 | 0,463 |

Resultados por clase en validación:

| Clase | mAP@50 | mAP@50-95 | Recall |
|---|---|---|---|
| broken_glass | 0,832 | 0,634 | 0,812 |
| missing_part | 0,668 | 0,466 | 0,639 |
| puncture | 0,543 | 0,312 | 0,567 |
| broken_lamp | 0,501 | 0,279 | 0,511 |
| torn | 0,308 | 0,171 | 0,315 |
| dent | 0,287 | 0,132 | 0,258 |
| scratch | 0,284 | 0,150 | 0,276 |

Latencia reportada: ~6,5 ms por imagen en GPU T4 y ~293 ms por imagen en 2 núcleos de CPU. No se han publicado comparaciones con otros detectores en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: viable; la model card reporta ~293 ms por imagen en 2 núcleos de CPU con ONNX Runtime.
- Inferencia en GPU: ~6,5 ms por imagen en una NVIDIA T4; cabrá en GPUs consumer como RTX 3060, RTX 4090 o similares con margen amplio dado el tamaño de ~19 MB del ONNX.
- Caben en consumer GPU y en portátiles habituales; el cuello de botella es la latencia de preprocesado y postprocesado (letterbox y NMS), no la memoria.
- Despliegue: ONNX Runtime (CPU o GPU), ONNX Runtime Web en navegador; también puede servirse detrás de un backend propio. No se indica soporte oficial de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: ~6,5 ms/imagen en T4 y ~293 ms/imagen en 2 CPU; throughput no reportado.
- Entrenamiento: factible en una única T4 de Colab, ~3 horas para 50 épocas a 640 con batch 16.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | mAP reportado | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Essacs50/Essacs50 | YOLO11s + ONNX | 7 de daños en coche | mAP@50 0,478 (test) | ONNX | no disponible | Hugging Face |
| YOLO11s (Ultralytics base) | Detector de una etapa | 80 COCO | no disponible | PyTorch, ONNX, otros | AGPL-3.0 / comercial Ultralytics | Ultralytics, GitHub |
| YOLOv8s (Ultralytics) | Detector de una etapa | 80 COCO | no disponible | PyTorch, ONNX, otros | AGPL-3.0 / comercial Ultralytics | Ultralytics, GitHub |
| Detectores genéricos de daños en coche | Variable | Variable | no disponible | Variable | variable | Hugging Face / GitHub |

No se han encontrado comparativas específicas con detectores de daños de coche equiparables en la información disponible. La comparación con YOLO11s y YOLOv8s de Ultralytics es estructural (misma familia de arquitectura), no de rendimiento en esta tarea concreta.

## Limitaciones y advertencias

- Clases débiles: `scratch` (mAP@50 0,284) y `dent` (mAP@50 0,287) son las peores; el desbalance del dataset (6,8x, con `scratch` al 40,6%) penaliza estas clases.
- Dataset único y público: el modelo se entrenó sobre una sola fuente de datos; fotos fuera de esa distribución (noche, lluvia intensa, primeros planos) serán menos fiables, según reconoce la propia model card.
- No estima coste ni gravedad de la reparación: es un detector de daños, no un evaluador de severidad.
- Licencia no disponible: no se puede verificar si permite uso comercial; conviene contactar con el autor antes de integrarlo en producción.
- Repositorio con 0 descargas y 0 likes y sin idiomas declarados: no hay evidencia comunitaria de uso ni mantenimiento continuado.
- Riesgo de falsos positivos y negativos por clase: la precisión global (0,575 en validación) implica margen de error importante en aplicaciones sensibles.
- El postprocesado (umbral de confianza y NMS consciente de clase) y la vuelta de coordenadas a la imagen original son responsabilidad del integrador; la salida ONNX es el tensor crudo.
- No se han publicado datos sobre sesgos demográficos ni geográficos del dataset; al proceder de un dataset con etiquetas en vietnamita, la representatividad geográfica de las imágenes es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Essacs50/Essacs50
- Demo "AI Car Crash Analyst": https://huggingface.co/spaces/Essacs50/car-crash-analyst
- Código fuente: https://github.com/Essacs50/car-crash-analyst
- Demo "Arabic News Topic Classifier (SANAD)": https://huggingface.co/spaces/Essacs50/sanad-arabic-news-classifier
- Demo "Credit Card Fraud Screening": https://huggingface.co/spaces/Essacs50/credit-card-fraud-detection
- Demo "Motion Intelligence": https://huggingface.co/spaces/Essacs50/motion-intelligence
- Portfolio del autor: https://essacs50.github.io/portfolio/
- GitHub del autor: https://github.com/Essacs50
- LinkedIn del autor: https://linkedin.com/in/essa-al-taieb-559136361
