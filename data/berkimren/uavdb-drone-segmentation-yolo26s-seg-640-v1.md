# berkimren/uavdb-drone-segmentation-yolo26s-seg-640-v1

## Resumen

`uavdb-drone-segmentation-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en la arquitectura Ultralytics YOLO26S-SEG, publicado por el usuario berkimren en Hugging Face. Está especializado en la detección y segmentación de drones (UAV) a larga distancia en imágenes captadas por cámaras terrestres, con una única clase objetivo (`uav`). El modelo se ha entrenado a partir de pesos preentrenados en COCO durante hasta 100 épocas con resolución de entrada de 640 píxeles en una única GPU.

Su relevancia radica en el escenario de contra-UAS (counter-UAS): la detección de objetos pequeños y lejanos en imágenes de alta resolución, donde los enfoques genéricos de detección suelen fallar por la baja relación señal-objeto-píxel. El modelo se apoya en el conjunto de datos UAVDB, compuesto por 3.780 fotogramas con drones distantes y máscaras generadas automáticamente mediante SAM2. Es una línea base útil para investigaciones de detección de objetos pequeños y para prototipos de sistemas de vigilancia aérea, aunque con métricas modestas y una licencia AGPL-3.0 que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (instancia de segmentación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la variante S de la familia YOLO26 en su configuración de segmentación de instancias (`-seg`), una arquitectura de red neuronal convolucional de una sola etapa orientada a detección y máscaras simultáneas. Se inicializó desde pesos preentrenados en COCO y se ajustó durante un máximo de 100 épocas con resolución de entrada de 640 píxeles sobre una sola GPU. No se especifican en la información disponible detalles sobre el optimizador, la función de pérdida, técnicas de aumento de datos ni el número total de parámetros.

El entrenamiento se realizó en la plataforma EVREN con el conjunto de datos UAVDB (`berkimren/uavdb-drone-segmentation-yoloseg`, CC BY 4.0), compuesto por 3.780 fotogramas con drones lejanos y pequeñas, con 3.780 polígonos de segmentación. Las máscaras fueron generadas por los autores originales mediante el modelo SAM2, no anotadas manualmente. La partición (2.700 / 540 / 540) mantiene grabaciones completas y agrupa grabaciones que ven el mismo lugar, lo que evita fuga de información entre conjuntos. Cada fotograma contiene un único dron, de tamaño muy reducido, por lo que el autor recomienda entrenar a mayor resolución. Los fotogramas 4K originales se redujeron a 1.920 píxeles de ancho.

## Capacidades

- Segmentación de instancias de drones a larga distancia en imágenes de cámaras terrestres.
- Detección de objetos pequeños con cajas delimitadoras y máscaras por instancia.
- Clasificación en una única clase: `uav`.
- Procesamiento de imágenes a 640 píxeles de resolución en inferencia.
- Integración con la librería Ultralytics (`YOLO`) para predicción, visualización y exportación a formatos de despliegue.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje.
- No es multilingüe ni maneja texto; el modelo es puramente visual.

## Casos de uso

- Vigilancia de perímetros sensibles: el modelo detecta y segmenta drones que sobrevuelan zonas restringidas, permitiendo activar alertas sobre su posición y extensión en la imagen.
- Sistemas de contra-UAS en infraestructuras críticas: como módulo de percepción en un pipeline de defensa pasiva que combina detección visual con sensores de RF o radar.
- Monitorización de espacio aéreo en aeropuertos o plantas industriales: detección temprana de aeronaves no tripuladas no autorizadas mediante cámaras fijas de larga focal.
- Investigación en detección de objetos pequeños: línea base reproducible para comparar técnicas de segmentación de objetos de pocos píxeles sobre el conjunto UAVDB.
- Prototipado de sistemas de seguimiento visual: las máscaras generadas pueden alimentar un tracker multi-objeto para estimar trayectorias de drones en secuencias de vídeo.
- Automatización de análisis forense de grabaciones aéreas: segmentación de drones en material grabado para estudios de incidentes o auditorías de seguridad.
- Evaluación de plataformas de despliegue edge: al ser un modelo YOLO de tamaño S, puede servir para medir latencia y throughput en GPUs de consumo o dispositivos embebidos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 65,6 % | 44,0 % |
| mAP@50-95 | 31,2 % | 16,7 % |
| Precision | 92,2 % | 66,5 % |
| Recall | 51,5 % | 38,3 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| uav | 50,0 % | 70,2 % | 48,5 % |

Los valores de `model-index` coinciden con las métricas de caja (mAP@50 = 0,65625; mAP@50-95 = 0,31239). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo YOLO de variante S a 640 px suele bastar con 2-4 GB en FP16, pero el dato exacto no está publicado.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una sola GPU en la plataforma EVREN sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; por el tamaño de la variante S es previsible que quepa en GPUs consumer como RTX 3060 o superiores, pero no hay dato explícito.
- Opciones de despliegue: el modelo se distribuye en formato `.pt` de Ultralytics y se puede cargar con la librería `ultralytics`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente en la documentación para comparar con alternativas concretas de forma cuantitativa. Como referencia cualitativa de categoría:

| Modelo | Tamaño | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| uavdb-drone-segmentation-yolo26s-seg-640-v1 | variante S de YOLO26 | Segmentación de drones (1 clase) | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO-seg (n/s/m/l) | n, s, m, l | Segmentación de instancias genérica | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| Modelos SAM2 | no disponible | Segmentación promptable genérica | Apache-2.0 (según versión) | GitHub / Hugging Face |

## Limitaciones y advertencias

- Métricas modestas: el recall es bajo (51,5 % en caja y 38,3 % en máscara) y la clase `uav` obtiene un AP@50 del 50,0 %, lo que implica una tasa notable de falsos negativos en objetos muy pequeños.
- Las máscaras de entrenamiento fueron generadas automáticamente con SAM2, no anotadas por humanos, lo que puede introducir ruido en la supervisión.
- El modelo se ha entrenado a 640 px sobre imágenes reducidas a 1.920 px; el autor recomienda entrenar a mayor resolución por el tamaño diminuto de los drones.
- Riesgo de alucinación/no detección: puede confundir drones con aves, farolas u otros objetos pequeños, y fallar en condiciones de baja visibilidad.
- Sesgos: el conjunto proviene de 21 grabaciones con cámara terrestre, por lo que el rendimiento fuera de esa distribución (cámaras aéreas, drones grandes, entornos nocturnos) no está garantizado.
- Restricción de licencia: los pesos son AGPL-3.0 y el uso comercial requiere una licencia Enterprise de Ultralytics.
- El conjunto de datos es CC BY 4.0 y exige atribución a los autores originales de UAVDB.
- No se han documentado experimentos de robustez, calibración ni evaluación en dominios externos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/berkimren/uavdb-drone-segmentation-yolo26s-seg-640-v1)
- [Conjunto de datos UAVDB](https://huggingface.co/datasets/berkimren/uavdb-drone-segmentation-yoloseg)
- [DOI de UAVDB en Zenodo](https://doi.org/10.5281/zenodo.16017313)
- [Página en la plataforma EVREN](https://evren.ssyz.org.tr/models/u9f8927a84422/uzak-mesafede-iha-bolutleme-uavdb-yolo26s-seg)
