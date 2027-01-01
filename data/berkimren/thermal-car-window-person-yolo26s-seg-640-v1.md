# berkimren/thermal-car-window-person-yolo26s-seg-640-v1

## Resumen

El modelo `thermal-car-window-person-yolo26s-seg-640-v1`, publicado por el usuario berkimren, es un detector y segmentador de instancias basado en la arquitectura Ultralytics YOLO26S-SEG, entrenado específicamente sobre imágenes térmicas (infrarrojas) para localizar y segmentar dos clases: ventanillas laterales de coche (`car_window`) y personas observadas a través de ellas (`person`). Está pensado para escenarios de seguridad perimetral, control fronterizo y defensa, donde la detección de ocupantes en vehículos mediante imagen térmica aporta capacidades que la visión visible no ofrece en condiciones de baja luminosidad.

Se trata de un modelo de segmentación de instancias de tamaño "small" (S), entrenado a 640 píxeles durante hasta 100 épocas sobre una única GPU, partiendo de pesos preentrenados en COCO. El entrenamiento utilizó el conjunto de datos abierto `berkimren/thermal-car-window-person-yoloseg` (CC BY 4.0), con 1.685 imágenes térmicas de 640x640 píxeles y 4.968 polígonos anotados.

Su relevancia radica en que cubre una tarea muy específica y poco representada en modelos abiertos: segmentación de ventanillas y ocupantes en térmico. La licencia AGPL-3.0 impuesta por Ultralytics condiciona su uso comercial, pero el modelo es directamente desplegable con la librería Ultralytics y con el formato de pesos `best.pt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (modelo de visión) / resolución de entrada 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 (pesos); datos CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics PyTorch) |

Resolución de entrenamiento e inferencia: 640x640 píxeles. Clases detectadas: 2 (`car_window`, `person`).

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentación de instancias en una sola etapa que combina detección de cajas y predicción de máscaras por instancia. Se entrenó desde pesos preentrenados en COCO a 640 píxeles durante hasta 100 épocas sobre una sola GPU.

Los datos de entrenamiento provienen del conjunto `berkimren/thermal-car-window-person-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.17295714), generado en el marco del proyecto europeo ODYSSEUS. Incluye 1.685 imágenes térmicas de 640x640 px con 4.968 polígonos (1.641 de `person` y 3.327 de `car_window`), además de 240 imágenes sin etiquetar. La partición mantiene bloques de fotogramas consecutivos juntos (1.181 / 248 / 256 para entrenamiento / validación / test). Los 10.703 archivos originales son copias aumentadas de 4.267 fotogramas. El entrenamiento se realizó en la plataforma EVREN (`evren.ssyz.org.tr`).

## Capacidades

- Segmentación de instancias de ventanillas laterales de coche (`car_window`) en imágenes térmicas.
- Segmentación y detección de personas vistas a través de esas ventanillas (`person`).
- Predicción conjunta de cajas delimitadoras y máscaras de instancia.
- Salida directa en formato Ultralytics (`results[0].show()`, polígonos y probabilidades).
- Pipeline estándar de inferencia con `ultralytics.YOLO` a 640 px.
- No dispone de capacidades de texto, tool calling, agentes, multilingüe, audio ni visión general (es un detector específico de dos clases, no un modelo de lenguaje o multimodal).

## Casos de uso

- Control fronterizo y aduanas: detección de ocupantes ocultos en ventanillas laterales de vehículos gracias a las máscaras de instancia que delimitan tanto la ventana como la persona vista a través de ella.
- Seguridad perimetral en infraestructuras críticas: análisis de grabaciones térmicas nocturnas para identificar vehículos con presencia humana en sus ventanillas.
- Vigilancia de aparcamientos o accesos restringidos en condiciones de baja visibilidad: la imagen térmica permite detectar ocupantes sin depender del visible, y el modelo localiza de forma específica las ventanillas.
- Sistemas de inspección de vehículos en movimiento (peaje, carriles): el modelo predice cajas y máscaras a 640 px con un pipeline Ultralytics ligero, apto para procesamiento por vídeo.
- Auditoría de conjuntos térmicos: uso como línea base `yolo26s-seg` para comparar anotaciones y detectar falsos negativos en el etiquetado de ocupantes.
- Investigación en visión térmica aplicada a defensa: el modelo sirve como referencia reproducible (pesos AGPL + dataset CC BY 4.0 con DOI) para experimentos con segmentación de instancias en infrarrojo.
- Análisis forense de grabaciones: generación de máscaras por instancia que permiten recortar ventanillas y ocupantes para inspección posterior.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto de validación del dataset `berkimren/thermal-car-window-person-yoloseg` (2 clases):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 97,5 % | 96,4 % |
| mAP@50-95 | 71,6 % | 64,9 % |
| Precision | 96,0 % | 92,6 % |
| Recall | 90,4 % | 92,9 % |

Resultados por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| car_window | 98,7 % | 98,0 % | 94,8 % |
| person | 96,4 % | 94,0 % | 85,9 % |

`model-index` del autor: box mAP@50 = 0,9752; box mAP@50-95 = 0,71576 (no verificados).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño "S" y la resolución de 640 px, un modelo YOLO de esta familia suele requerir del orden de 2-4 GB en FP16, aunque este dato no está confirmado en la documentación proporcionada.
- GPU recomendadas: no disponible en la información del modelo (el entrenamiento se realizó en 1 GPU sobre la plataforma EVREN sin especificar modelo).
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño pequeño de la variante S cabe esperar viabilidad en GPUs de gama media, pero no está confirmado.
- Opciones de despliegue: librería Ultralytics (`from ultralytics import YOLO`) con pesos `best.pt`; el resto de backends (ONNX, TensorRT, TFLite, OpenVINO) no están documentados en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thermal-car-window-person-yolo26s-seg-640-v1 | Segmentación de instancias en térmico | 2 (car_window, person) | 640 | AGPL-3.0 (pesos) | Hugging Face |
| Alternativas específicas de segmentación térmica de vehículos/ocupantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de segmentación térmica de ventanillas y ocupantes en la documentación proporcionada; por tanto, la comparativa cuantitativa con alternativas queda como "no disponible".

## Limitaciones y advertencias

- Dominio muy restringido: solo dos clases (`car_window`, `person`); no etiqueta parabrisas, lunetas traseras, ruedas ni personas fuera del coche.
- Dataset pequeño: 1.685 imágenes con 240 sin etiquetar; procede de un número reducido de vídeos, por lo que la generalización a cámaras, altitudes, condiciones climáticas y vehículos distintos no está garantizada.
- Splits por bloques de fotogramas consecutivos: reduce la filtración entre particiones, pero la procedencia desde pocos vídeos puede inflar métricas respecto a escenarios reales más diversos.
- Métricas declaradas por el autor y marcadas como no verificadas (`"verified": false`); deben interpretarse como referencia, no como benchmark validado.
- Recall de `person` inferior al de `car_window` (85,9 % frente a 94,8 %), lo que implica mayor riesgo de falsos negativos en ocupantes.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics. Es un caveat relevante para integración en producto propietario.
- Datos de entrenamiento bajo CC BY 4.0: obliga a citar a los autores del dataset (Stavros, T. & John, Z., 2025) en trabajos derivados.
- Modelo de visión: no aplica riesgo de alucinación textual, pero sí riesgo de falsos positivos/negativos en segmentación; no hay documentación de sesgos conocidos.
- No hay información sobre cuantización, formatos alternativos ni requisitos de hardware en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/thermal-car-window-person-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/thermal-car-window-person-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.17295714
- Entrenamiento en plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/termal-kamerada-arac-cami-ve-arac-ici-insan-b-yolo26s-seg
