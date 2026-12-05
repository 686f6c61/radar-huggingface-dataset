# mvdelibas/turkiye-bina-yolo11m

## Resumen

turkiye-bina-yolo11m es un detector de objetos de una sola clase (`bina`, edificio en turco) basado en la arquitectura YOLO11m de Ultralytics, publicado por el usuario mvdelibas. El modelo localiza edificios en teselas de imagen satelital de aproximadamente 1 m/pixel y ortofotografía aérea de aproximadamente 0,3 m/pixel del territorio de Turquía, y se distribuye como espejo en Hugging Face de un entrenamiento publicado en EVREN, la plataforma nacional de inteligencia artificial de Turquía.

El modelo parte de un ajuste fino de un detector de edificios de California (bina-naip-yolo11m-v2) y se reentrena con 2.110 teselas y 40.550 cajas de edificios derivadas de OpenStreetMap y de Microsoft GlobalMLBuildingFootprints. Es un modelo explícitamente marcado como experimental: en validación alcanza un mAP@50 del 58,33 % con una precisión del 76,80 % y una exhaustividad del 53,73 %, lo que significa que detecta algo más de la mitad de los edificios presentes.

Su relevancia práctica es acotada pero concreta: ofrece un punto de partida abierto para tareas de precribado en flujos municipales y cartográficos (detección de obra nueva, inventario tras desastres, huecos en OpenStreetMap) sobre imágenes de licencia abierta, siempre con revisión humana. No es un modelo de propósito general ni un modelo de lenguaje: es un detector visual de un único dominio geográfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (pesos de 40,6 MB en formato PyTorch) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 768 x 768 px |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y exportación ONNX en FP32) |
| Idiomas soportados | tr (etiqueta de idioma; la clase es `bina`) |
| Licencia | odbl-1.0-and-agpl-3.0 (ODbL 1.0 para el modelo derivado de etiquetas OSM y AGPL-3.0 para los pesos Ultralytics) |
| Formato de pesos | PyTorch `.pt` (Ultralytics) y ONNX con entrada fija 768 x 768 |
| Clases | 1 (`bina`) |
| Resolucion de entrada | 768 x 768 px |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es YOLO11m, un detector denso de una etapa con cuello de botella CSP y cabecera de predicción anclada, en su variante de tamaño medio. Se inicializa desde los pesos de un detector de edificios entrenado sobre el dataset NAIP de California y se ajusta fino sobre imágenes de Turquía. El entrenamiento se ejecutó en la infraestructura EVREN HPC con una GPU H200 durante 250 épocas (mejor época 234), con batch automático y resolución de 768 px, en aproximadamente 0,8 horas de GPU. La fecha de entrenamiento indicada es el 17 de octubre de 2026.

El conjunto de datos, denominado Türkiye Bina Tespiti v1.0, consta de 2.110 teselas: 1.883 teselas de Satellogic EarthView a 1 m/pixel de 384 x 384 px (provincias de Estambul, Batman, Siirt, Diyarbakır, Denizli, Aydın, Muğla, Afyon, Eskişehir, Bolu, Düzce, Iğdır y Ağrı) y 227 teselas de OpenAerialMap de 5 a 30 cm remuestreadas a 0,3 m (Florya en Estambul, Esmirna, Antalya, Tokat, Tracia y Bozcaada). Las etiquetas son 40.550 cajas derivadas de OpenStreetMap con completado de Microsoft Building Footprints, repartidas en 1.477 teselas de entrenamiento, 422 de validación y 211 de prueba. No se documenta uso de RLHF ni de técnicas de alineación, algo esperable en un detector visual.

La innovación técnica es limitada y deliberada: no hay atención lineal ni decodificación especulativa, sino un ajuste fino de dominio sobre un detector estándar, con la particularidad de que se entrena exclusivamente con fuentes de imagen de licencia abierta porque las ortofotos de alta resolución de Turquía no se distribuyen con licencias libres.

## Capacidades

- Detección de edificios en imágenes satelitales y aéreas mediante cajas delimitadoras alineadas a los ejes.
- Funcionamiento en dos escalas de resolución: aproximadamente 1 m/pixel (satélite) y aproximadamente 0,3 m/pixel (ortoimagen aérea).
- Salida de cajas con puntuación de confianza y clase única `bina`, consumible con la API de Ultralytics.
- Exportación a ONNX con entrada fija de 768 x 768 para despliegue en entornos sin PyTorch.
- Procesamiento por teselas: el modelo no recibe imágenes completas, sino recortes de 768 px, lo que permite paralelizar sobre grandes extensiones.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión general, audio ni modo de pensamiento. Es exclusivamente un detector visual de un dominio.
- Capacidad multilingüe: no aplica; el único idioma asociado es el turco por la etiqueta de la clase.

## Casos de uso

- Precribado de obra nueva en ayuntamientos: procesar ortofotos municipales propias por teselas de 768 px, filtrar cajas con confianza superior a 0,25 y comparar contra el catastro para generar una lista de candidatos a inspección. El modelo no sustituye la revisión, pero reduce el área a revisar manualmente.
- Detección de construcciones ilegales: aplicar el detector sobre series temporales de imagen satelital de 1 m para localizar edificaciones nuevas en suelo no urbanizable, usando la salida como señal de alerta para los servicios de disciplina urbanística.
- Inventario tras desastres: estimar de forma rápida el número y la distribución de edificios en una zona afectada a partir de imagen aérea de 0,3 m, con la salvedad de que la exhaustividad del 53,7 % implica subestimar el total y obliga a corregir al alza o a completar con inspección.
- Enriquecimiento de OpenStreetMap: ejecutar el modelo sobre teselas donde OSM tiene huecos y proponer edificios faltantes a la comunidad, recordando que las etiquetas de entrenamiento ya provienen de OSM y Microsoft, por lo que el modelo tiende a reproducir sus omisiones.
- Cartografía de referencia para empresas GIS: generar una capa preliminar de huellas de edificios para análisis de densidad, expansión urbana o planificación de redes, aceptando que las cajas son alineadas a los ejes y no polígonos de la base del edificio.
- Filtrado previo en pipelines de teledetección: usar el ONNX de 80,2 MB como etapa barata de cribado dentro de un pipeline mayor que después aplique un modelo más pesado de segmentación solo a las teselas con detecciones.
- Análisis de cobertura en investigación: servir como línea base reproducible (pesos, dataset y registro de entrenamiento publicados en EVREN) para comparar técnicas de detección de edificios en imágenes de resolución media.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el split de validación del dataset Türkiye satellite and aerial tiles con etiquetas de OSM y Microsoft footprints:

| Metrica | Valor |
|---|---|
| mAP@50 | 0,5833 (58,33 %) |
| mAP@50-95 | 0,2769 (27,69 %) |
| Precision | 0,7680 (76,80 %) |
| Recall | 0,5373 (53,73 %) |
| F1 | 0,6309 (63,09 %) |
| AP50 clase `bina` | 0,582 (58,2 %) |
| mAP@50 version anterior (v1) | 0,484 (48,4 %) |

No se han publicado en la informacion disponible resultados comparativos con otros detectores sobre el mismo conjunto de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos `.pt` ocupan 40,6 MB y el ONNX 80,2 MB. Con entrada de 768 x 768 y batch 1, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: para entrenamiento o reprocesado masivo, una H200 o A100 acelera el barrido de teselas; para inferencia interactiva, una RTX 4090, RTX 3090 o incluso una RTX 3060 de 12 GB son suficientes. El modelo se entrenó en una única H200 durante 0,8 horas de GPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM, y también en CPU para volúmenes moderados.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime con entrada fija 768 x 768, y exportaciones adicionales que Ultralytics soporte desde el `.pt` (TensorRT, OpenVINO). No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia cualitativa, YOLO11m a 768 px es un modelo ligero, pero el autor no publica cifras de latencia ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| turkiye-bina-yolo11m | YOLO11m ajustado | 1 (`bina`) | 768 x 768 | 0,5833 (validación propia) | ODbL 1.0 + AGPL-3.0 | Hugging Face y EVREN |
| bina-naip-yolo11m-v2 | YOLO11m ajustado | 1 (edificios EE. UU.) | no disponible | no disponible | no disponible | citado como base del ajuste |
| YOLO11m genérico (Ultralytics) | YOLO11m COCO | 80 | 640 x 640 por defecto | no comparable (clase edificio ausente en COCO) | AGPL-3.0 | Ultralytics |

No se dispone en la información proporcionada de otros detectores de edificios específicos para Turquía con los que comparar parámetros, contexto o rendimiento. La comparación con el modelo base de California no es posible porque el autor no publica sus métricas.

## Limitaciones y advertencias

- Exhaustividad baja (53,73 %): el modelo deja sin detectar cerca de la mitad de los edificios. No es apto por sí solo para inventarios automáticos ni para procedimientos legales.
- Etiquetas imperfectas: las cajas provienen de OSM y Microsoft Building Footprints, de modo que los edificios no cartografiados en esas fuentes quedan sin etiqueta y las detecciones correctas sobre ellos pueden contarse como falsos positivos. El propio autor advierte que esto puede infravalorar las métricas.
- Cobertura geográfica limitada: el entrenamiento cubre las provincias listadas; Ankara no está incluida y Esmirna solo aparece en unas pocas ortofotos aéreas. El rendimiento en otras provincias y tipologías constructivas no se ha medido.
- Limitación de resolución: las teselas satelitales son de 1 m/pixel, donde las viviendas unifamiliares pequeñas ocupan pocos píxeles y se pierden con frecuencia. No se ha evaluado con imágenes comerciales de 30 a 50 cm ni con ortofotos municipales.
- Desfase temporal: las imágenes de EarthView son de 2022, por lo que la construcción posterior no está representada en el entrenamiento.
- Geometría de salida: devuelve cajas alineadas a los ejes, no polígonos de la base del edificio; los edificios adosados o en hilera pueden fusionarse en una sola caja.
- Licencia: los pesos se consideran obra derivada bajo ODbL 1.0 por las etiquetas de OSM y además están sujetos a AGPL-3.0 de Ultralytics. El uso comercial exige revisar ambas condiciones: la AGPL-3.0 impone obligaciones de liberación del código en servicios en red, y la ODbL exige atribución y compartir igual para bases de datos derivadas.
- Estado experimental: el autor lo etiqueta explícitamente como experimental y recomienda revisión humana en todos los flujos.
- Riesgo de sesgo: al heredar las etiquetas de OSM y Microsoft, el modelo reproduce sus sesgos de cobertura, que suelen favorecer áreas urbanas bien cartografiadas frente a zonas rurales o informales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/turkiye-bina-yolo11m
- Registro en EVREN (modelo, entrenamiento y datasets): https://evren.ssyz.org.tr/users/u43bd0650c87e
- Licencia ODbL 1.0: https://opendatacommons.org/licenses/odbl/1-0/
- Ultralytics (framework y licencia AGPL-3.0): https://github.com/ultralytics/ultralytics
- Microsoft GlobalMLBuildingFootprints: https://github.com/microsoft/GlobalMLBuildingFootprints
- OpenStreetMap (fuente de etiquetas, ODbL): https://www.openstreetmap.org/
- OpenAerialMap (fuente de ortoimágenes): https://openaerialmap.org/
- Satellogic EarthView (fuente de imagen satelital): https://earthview.satellogic.com/
