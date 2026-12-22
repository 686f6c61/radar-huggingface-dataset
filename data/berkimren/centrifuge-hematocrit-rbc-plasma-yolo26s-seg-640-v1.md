# berkimren/centrifuge-hematocrit-rbc-plasma-yolo26s-seg-640-v1

## Resumen

El modelo `centrifuge-hematocrit-rbc-plasma-yolo26s-seg-640-v1`, publicado por el usuario berkimren, es un detector-segmentador de instancias basado en la arquitectura YOLO26S-SEG de Ultralytics. Su tarea concreta es segmentar dos clases de interés —glóbulos rojos (RBC) y plasma— dentro de imágenes de tubos de hematocrito colocados en un rotor de centrífuga multitubo, con el objetivo de automatizar la estimación del hematocrito.

Se trata de un modelo de visión por computador de tamaño pequeño (variante "s"), entrenado desde pesos preentrenados en COCO a una resolución de 640 píxeles durante un máximo de 100 épocas sobre una única GPU. El conjunto de datos empleado contiene 411 imágenes únicas con anotaciones poligonales, divididas en 288/82/41 para entrenamiento, validación y prueba.

Su relevancia radica en que cubre un nicho muy específico del laboratorio clínico: la lectura automatizada del hematocrito a partir de fotografías de tubos centrifugados, una tarea tradicionalmente manual. Los resultados declarados por el autor son muy altos en el conjunto de validación (mAP@50 de caja del 99,5 %), aunque el propio autor no ha verificado esos números de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics) |
| Resolución de entrada | 640 px |
| Clases | 2 (RBC, Plasma) |
| Librería | ultralytics |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es una red YOLO26S-SEG de Ultralytics, una arquitectura de detección y segmentación de instancias de una sola etapa. Se inicializó desde pesos preentrenados en COCO y se ajustó fino (fine-tuning) sobre el conjunto de datos `berkimren/centrifuge-hematocrit-rbc-plasma-yoloseg` a 640 px durante hasta 100 épocas en una sola GPU, en la plataforma EVREN.

El conjunto de datos contiene 411 imágenes únicas tras eliminar duplicados byte a byte (MD5), con etiquetas poligonales para las columnas de glóbulos rojos y de plasma. La partición se realizó de forma aleatoria 70/20/10 (288/82/41, semilla 42), ya que la fuente original no incluía división. El autor no documenta el uso de RLHF, DPO ni técnicas de aumento específicas más allá del pipeline estándar de Ultralytics.

## Capacidades

- Segmentación de instancias de dos clases: glóbulos rojos (RBC) y plasma en tubos de hematocrito.
- Detección de cajas delimitadoras asociadas a cada máscara.
- Predicción sobre imágenes de rotor de centrífuga multitubo a 640 px.
- Salida compatible con la API de Ultralytics (`model.predict`), incluyendo visualización con `results[0].show()`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.
- No incluye modo "thinking" ni capacidades de audio o vídeo documentadas.

## Casos de uso

- Automatización de la lectura del hematocrito en laboratorio clínico: el modelo segmenta las columnas de RBC y plasma en cada tubo de la imagen; a partir de las máscaras se puede calcular la proporción de volumen ocupado por glóbulos rojos y derivar el hematocrito sin intervención manual.
- Sistemas de control de calidad en cadenas de procesamiento de muestras: integrado en una cámara sobre el rotor, permite verificar que cada tubo presenta una separación RBC/plasma correcta antes de continuar el flujo.
- Digitalización de registros de laboratorio: al procesar lotes de fotografías de rotores, el modelo genera máscaras y cajas que alimentan bases de datos de resultados para trazabilidad.
- Investigación en hematología: permite medir de forma reproducible el volumen relativo de RBC y plasma en estudios con muchas muestras, reduciendo la variabilidad entre observadores.
- Prototipos de dispositivos point-of-care: al ser un modelo "s" a 640 px, puede ejecutarse en GPUs modestas o incluso en dispositivos embebidos con aceleración, lo que facilita su integración en equipos compactos de análisis.
- Formación y validación de pipelines de visión médica: sirve como baseline para comparar arquitecturas de segmentación en un dominio controlado con dos clases bien definidas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el conjunto de validación de `berkimren/centrifuge-hematocrit-rbc-plasma-yoloseg`:

| Metrica | Caja | Máscara |
|---|---|---|
| mAP@50 | 99,5 % | 99,0 % |
| mAP@50-95 | 86,9 % | 63,4 % |
| Precision | 99,8 % | 98,8 % |
| Recall | 99,6 % | 98,6 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| RBC | 99,5 % | 100,0 % | 99,6 % |
| Plasma | 99,5 % | 99,6 % | 99,6 % |

En el `model-index` de la model card solo se declaran las métricas de caja: `box mAP@50 = 0.995` y `box mAP@50-95 = 0.86873`, ambas marcadas como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tratarse de un YOLO26S-SEG a 640 px, el consumo esperado es bajo (del orden de 1-2 GB en FP16), aunque el autor no publica cifras.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA es suficiente; el entrenamiento se realizó en una única GPU, aunque el modelo concreto no se especifica.
- Compatibilidad con GPU de consumo: sí, es esperable que quepa en tarjetas como RTX 3060, RTX 4060 o superiores; no hay confirmación oficial.
- Opciones de despliegue: la librería `ultralytics` es la vía principal (`YOLO(...).predict(...)`); exportación a ONNX, TensorRT u otros formatos no está documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| centrifuge-hematocrit-rbc-plasma-yolo26s-seg-640-v1 | Segmentación de instancias | 2 (RBC, Plasma) | 640 px | AGPL-3.0 | Hugging Face (7 descargas) |
| YOLO26S-SEG base (Ultralytics) | Segmentación de instancias | 80 (COCO) | Configurable | AGPL-3.0 | Ultralytics |
| Otros modelos de segmentación médica | Segmentación | Variable | Variable | Variable | no disponible |

No se dispone de datos comparativos con otros modelos específicos de segmentación de hematocrito en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos antes de usarlos en producción.
- El conjunto de entrenamiento es pequeño (411 imágenes) y proviene de una única fuente; el modelo puede generalizar mal a condiciones de iluminación, ángulos de cámara, tipos de tubo o rotores distintos.
- La licencia AGPL-3.0 de los pesos implica que el uso comercial requiere una licencia Enterprise de Ultralytics; no es apto para uso comercial cerrado sin acuerdo.
- Los datos de entrenamiento son CC BY 4.0 y exigen atribución a los autores del dataset (Perera, Kalubowila y Gayan, 2026).
- No hay información sobre sesgos, robustez frente a imágenes degradadas ni sobre el comportamiento en tubos con separación incompleta.
- Al ser un modelo de visión especializado, no ofrece capacidades de texto, razonamiento ni multilingües.
- La segmentación de máscaras tiene un mAP@50-95 notablemente inferior al de cajas (63,4 % frente a 86,9 %), lo que sugiere que los contornos de las máscaras son menos precisos que las detecciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/centrifuge-hematocrit-rbc-plasma-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/centrifuge-hematocrit-rbc-plasma-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.22060370
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/santrifuj-rotorunda-hematokrit-tupu-bolutleme-yolo26s-seg
- Ultralytics (librería): https://github.com/ultralytics/ultralytics
