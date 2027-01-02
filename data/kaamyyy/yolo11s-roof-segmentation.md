# kaamyyy/yolo11s-roof-segmentation

## Resumen

`kaamyyy/yolo11s-roof-segmentation` es un modelo de segmentación de instancias basado en la arquitectura YOLO11 Small Segment (`yolo11s-seg`) de Ultralytics, ajustado finamente por el usuario `kaamyyy` para la segmentación de tejados en imágenes aéreas. Su propósito principal es alimentar un pipeline de estimación de potencial solar: a partir de los píxeles segmentados como tejado se calcula el área física utilizable y, combinando ratios de eficiencia y datos de irradiancia, se estima la generación anual de energía.

El modelo se ha entrenado sobre el dataset AIRS (Aerial Imagery for Roof Segmentation) publicado por el propio autor en Hugging Face, con imágenes aéreas de Christchurch (Nueva Zelanda) a una resolución de 7,5 cm/píxel. Frente a la versión nano anterior (`yolov11n`), la adopción de la arquitectura Small y de una resolución de entrada de 768×768 eleva el Mask mAP50-95 de 0,436 a 0,518 y la exhaustividad (recall) de 0,769 a 0,831.

Es relevante ahora porque combina un formato de pesos ampliamente integrado (`ultralytics`, `.pt`) con una licencia permisiva CC-BY-4.0 y unas métricas de precisión altas (>0,86), lo que reduce el riesgo de falsos positivos que inflarían las estimaciones energéticas aguas abajo. El repositorio es muy reciente y cuenta con descargas casi nulas, por lo que debe considerarse un modelo experimental más que un componente maduro de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 Small Segment (`yolo11s-seg`), red neuronal convolucional de segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución de entrada 768×768 |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `.pt` de PyTorch; no se documenta exportación a FP16, INT8 ni GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `.pt` (archivo `yolo11s-roof-segmentation.pt`), librería `ultralytics` |
| Tarea | Segmentación de instancias, 1 clase (`roof`) |
| Framework | Ultralytics 8.4.271 |
| Hardware de entrenamiento | Kaggle Dual T4 (32 GB de VRAM) |
| Dataset base | `Kamy07/aerial-imagery-for-roof-segmentation` (AIRS, Christchurch, NZ) |
| GSD del dataset | 0,075 m/píxel |
| Umbral de confianza recomendado | 0,5 |
| Enmascarado | `retina_masks=True` para cálculo de área a nivel de píxel |

## Arquitectura y entrenamiento

Se trata de una red convolucional YOLO11 en variante Small con cabeza de segmentación, que produce máscaras de instancia por cada tejado detectado además de las cajas delimitadoras habituales. No emplea mecanismos de atención de largo alcance ni arquitecturas híbridas con estado (SSM); es una arquitectura de detección/segmentación en una sola pasada, optimizada para inferencia rápida sobre imágenes de dron o satélite. La entrada se fija en 768×768 píxeles, una resolución considerablemente mayor que la usada habitualmente en modelos de detección genéricos, lo que resulta crítico para captar la forma precisa de tejados complejos.

El ajuste se realizó durante 100 épocas con el optimizador AdamW sobre el dataset AIRS, con imágenes aéreas de Christchurch a 7,5 cm/píxel. La model card afirma que el modelo estaba preentrenado en la rama `yolo11s-seg` de Ultralytics, aunque no se detalla la composición completa del conjunto de datos de preentrenamiento ni el número de imágenes de los splits. No se documenta el uso de RLHF/DPO u otras técnicas de ajuste por preferencias, algo esperable en un modelo de visión. No se reporta ninguna innovación técnica propia más allá del ajuste fino y la configuración de inferencia.

## Capacidades

- Segmentación de instancias de tejados individuales en imágenes aéreas, con una única clase (`roof`).
- Cálculo de área física a partir del número de píxeles de la máscara y del GSD del dataset (0,075 m/píxel).
- Estimación de potencial solar mediante la fórmula `E_anual = A_total × R_util × η_panel × I_solar`, con valores por defecto de `R_util = 0,70`, `η_panel = 0,20` e `I_solar = 1800 kWh/m²/año`.
- Inferencia rápida: aproximadamente 8,7 ms/imagen en una GPU Tesla T4 con `retina_masks=True`, tal como declara la model card.
- Exportable a través de Ultralytics a formatos como ONNX, TensorRT o TFLite para despliegue sobre CPU/GPU, aunque la model card no documenta exportaciones probadas.
- Soporte de `tool calling`, agentes, razonamiento multi-paso y capacidades multilingües: no aplicable, no es un modelo de lenguaje.

## Casos de uso

- **Estimación de potencial solar por edificio**: el modelo segmenta los tejados de una imagen aérea, se cuentan los píxeles de la máscara y se aplica la fórmula documentada para obtener un valor de kilovatios-hora anuales por inmueble; es adecuado porque la precisión (>0,86) evita sobreestimar el área y, por tanto, la producción.
- **Cribado masivo de carteras inmobiliarias**: en un proceso batch con imágenes aéreas georreferenciadas se pueden segmentar cientos de miles de tejados para priorizar edificios candidatos a instalación fotovoltaica; la latencia de 8,7 ms/imagen en T4 hace viable el procesamiento en grandes volúmenes.
- **Integración en plataformas de instalación solar**: la API de Ultralytics permite cargar el checkpoint con `YOLO(model_path)` y ejecutar `predict` desde servicios Python, de modo que ofertas comerciales puedan calcular una superficie orientativa sin trabajo manual.
- **Generación de productos de segmentación sobre ortofotografías**: sirve como componente de una cadena GIS que enmascara tejados para uninmueble; el modelo trabaja con imágenes aéreo/satélite de resolución centimétrica, muy próximas a las ortofotos públicas.
- **Análisis urbano y planificación energética**: eventos como planes municipales de implantación solar pueden usar el modelo para inventariar superficie de cubierta aprovechable en un barrio y agregar los resultados por distrito.
- **Análisis comparativo de áreas**: gestoras de activos pueden medir la evolución o el estado de las cubiertas cuando hagan vuelos periódicos, comparando las máscaras producidas por el modelo entre fechas.
- **Investigación y prototipado**: al publicarse con CC-BY-4.0 y un ejemplo Python reproducible, el modelo se puede reutilizar como línea base para experimentos de segmentación sobre imágenes aéreas y como punto de partida para fine-tuning con otros conjuntos.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y corresponden a la validación sobre el aretest del dataset AIRS. Se incluyen también los valores de la versión nano anterior tal como la model card los indica, para ofrecer una comparación interna mínima.

| Metrica | yolo11s (este modelo) | yolo11n (versión previa declarada) |
|---|---|---|
| Mask mAP50 | 0,882 | no disponible |
| Mask mAP50-95 | 0,518 | 0,436 |
| Precisión | 0,866 | no disponible |
| Recall | 0,831 | 0,769 |
| Inferencia (Tesla T4, `retina_masks=True`) | ~8,7 ms/imagen | no disponible |

No se han publicado resultados de benchmarks comparativos con otros modelos de segmentación aérea (por ejemplo, Mask R-CNN o SegFormer) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: la model card no detalla requisitos de memoria. La arquitectura `yolo11s-seg` con resolución 768×768 corre cómodamente en GPUs con 4 GB o más de VRAM; no obstante, el dato exacto no está disponible.
- **GPU recomendadas**: el autor utilizó Kaggle Dual T4 (32 GB en total) para entrenar y midió la latencia (~8,7 ms/imagen) en una Tesla T4. También es adecuada para inferencia en una RTX 4090, RTX 3090 o similar.
- **GPU de consumo**: cabe en GPU de consumo media como una RTX 3060 (12 GB) o incluso en una GTX 1660 (6 GB) para inferencia puntual. El rendimiento exacto en esas tarjetas no está documentado.
- **Opciones de despliegue**: Últimoicon. `ultralytics` Python API (el autor incluye código ejecutable en la model card); exportación a ONNX, TensorRT, OpenVINO o TFLite mediante `model.export()` de Ultralytics (no documentado en el repositorio); llama.cpp, Ollama y TGI no son aplicables a un modelo de segmentación de imagen.
- **Latencia y throughput**: aproximadamente 8,7 ms/imagen en Tesla T4 (unos 115 FPS teóricos con un solo proceso, sin considerar cuello de botella de entrada/salida).

## Comparativa con modelos similares

La información disponible no incluye comparaciones directas con otros modelos de segmentación de tejados. La tabla siguiente recoge únicamente lo que se puede contrastar con la versión tratamiento nano interna y con el marco Ultralytics.

| Modelo | Parametros | Contexto / resolución | Mask mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kaamyyy/yolo11s-roof-segmentation` (este) | no disponible | 768×768, 7,5 cm/px | 0,518 | CC-BY-4.0 | Hugging Face, `.pt` |
| `yolo11n` (versión previa referencia) | no disponible | no disponible | 0,436 | AGPL-3.0 (Ultralytics) | Ultralytics |
| Mask R-CNN / SegFormer fine-tuned | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado comparativas públicas con otros modelos de segmentación aérea en la información proporcionada.

## Limitaciones y advertencias

- **Sesgo geográfico**: el dataset AIRS procede de Christchurch (Nueva Zelanda); el modelo puede degradarse en arquitectura urbana, tipos de cubierta o condiciones de iluminación diferentes a las de esa región.
- **Fijación de resolución y GSD**: la fórmula de cálculo solar asume un GSD de 0,075 m/píxel; imágenes con otra resolución producirán áreas incorrectas si no se reescala el cálculo.
- **Alucinación / falsos positivos**: aunque la precisión es alta (0,866), la model card advierte de que falsos positivos en zonas calientes inflarían las estimaciones de generación; conviene usar un umbral de confianza alto o una validación manual en casos críticos.
- **Una sola clase**: solo segmenta `roof`; no distingue tipos de cubierta, obstáculos, chimeneas ni paneles existentes, por lo que el ratio `R_util` de 0,70 es una aproximación fija y no una medición.
- **Licencia CC-BY-4.0**: permite uso comercial siempre que se reconozca la autoría; pero el modelo base Ultralytics YOLO11 se distribuye bajo AGPL-3.0, lo que puede imponer obligaciones adicionales sobre el código que lo utilice y debe revisarse antes de un despliegue comercial.
- **Madurez**: el repositorio es muy reciente (creado y actualizado el 1 de enero de 2027), con 0 descargas y 1 like; no hay evidencia de mantenimiento ni de soporte.
- **Cobertura documental**: no se detallan parámetros, número de imágenes, procedencia de los splits ni resultados en dominios distintos al de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaamyyy/yolo11s-roof-segmentation
- Dataset AIRS del autor: https://huggingface.co/datasets/Kamy07/aerial-imagery-for-roof-segmentation
- Documentación de Ultralytics: https://docs.ultralytics.com
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
