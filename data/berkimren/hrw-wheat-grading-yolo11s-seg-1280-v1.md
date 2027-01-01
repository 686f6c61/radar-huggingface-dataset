# berkimren/hrw-wheat-grading-yolo11s-seg-1280-v1

## Resumen

El modelo `hrw-wheat-grading-yolo11s-seg-1280-v1`, publicado por el usuario berkimren, es un modelo de segmentación de instancias basado en YOLO11S-SEG de Ultralytics, entrenado específicamente para la clasificación y segmentación de granos de trigo rojo duro de invierno (hard red winter wheat) y materiales extraños asociados. Resuelve el problema de la inspección automatizada de calidad de grano, identificando y delimitando diez clases distintas: cinco variedades de trigo (HRW, SRW, Durum, HW y HRS), granos dañados, granos encogidos, piedras, sorgo y materias extrañas (dockage).

El modelo parte de pesos preentrenados en COCO y se ajusta a resolución de 1280 px durante hasta 200 épocas sobre una única GPU. Es relevante porque ofrece una línea base reproducible y de código abierto para tareas de visión por computador en agricultura, con métricas de validación declaradas superiores al 98 % de mAP@50 en caja y al 81,8 % de mAP@50-95 en máscara, lo que lo hace adecuado para pipelines de control de calidad en la industria molinera y cerealista.

Con una arquitectura YOLO11 de tamaño pequeño (S) orientada a segmentación de instancias, el modelo prioriza un equilibrio entre precisión y coste computacional, permitiendo despliegue en GPUs de consumo con las cuantizaciones y exportaciones habituales de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 1280 px) |
| Tipos de cuantizacion | no disponible explícitamente; exportable a formatos Ultralytics (ONNX, TensorRT, etc.) según la librería |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), compatible con Ultralytics |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura YOLO11S-SEG de Ultralytics, una red de detección y segmentación de instancias de tipo single-stage con cabeza de máscaras. Se inicializa desde pesos preentrenados en COCO y se ajusta a resolución de 1280 px durante hasta 200 épocas sobre una única GPU, en la plataforma EVREN.

Los datos de entrenamiento provienen del conjunto `berkimren/hrw-wheat-grading-yoloseg` (licencia CC BY 4.0, DOI 10.5281/zenodo.22905434), con partición original de 628/112/30 imágenes (train/val/test), aproximadamente 38 000 polígonos y diez clases. La model card indica que el archivo original contenía cinco copias byte-idénticas que se eliminaron en EVREN, quedando 624/111/30; además se excluyeron 40 imágenes sin etiquetar de no-trigo y se corrigió un error tipográfico en el nombre de clase (`Shruken` → `Shrunken`). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, al tratarse de un modelo de visión supervisado.

## Capacidades

- Segmentación de instancias de granos de trigo y materiales extraños en imágenes de alta resolución (1280 px).
- Clasificación en diez clases: Stones, SRW_wheat, Sorghum, Durum_wheat, HRW_wheat, HW_wheat, HRS_wheat, Damaged_kernels, Dockage y Shrunken.
- Generación de máscaras de instancia y cajas delimitadoras por objeto.
- Detección de granos dañados y encogidos, relevante para la evaluación de calidad del grano.
- Detección de materias extrañas (piedras, sorgo, dockage) para control de pureza.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento ni capacidades de audio o visión general fuera del dominio de granos.

## Casos de uso

- Control de calidad en plantas cerealistas: el modelo segmenta y clasifica cada grano en una imagen de muestra, permitiendo calcular porcentajes de granos dañados, encogidos y materias extrañas de forma automática en lugar de inspección manual.
- Clasificación de variedades de trigo en laboratorio: distingue HRW, SRW, Durum, HW y HRS, útil para verificar la pureza varietal de lotes antes de la molienda.
- Detección de contaminantes en la recepción de grano: identifica piedras, sorgo y dockage para rechazar o penalizar lotes que superen umbrales de pureza.
- Automatización de líneas de inspección con cámara: al ser un YOLO11S exportable a ONNX/TensorRT, puede integrarse en sistemas de visión embebidos con inferencia en tiempo real sobre cintas transportadoras.
- Auditoría y trazabilidad de muestras: la salida de máscaras permite generar informes por instancia con conteo y área de cada clase, facilitando el registro documental de cada lote.
- Investigación agronómica: permite cuantificar automáticamente daños y encogimiento en ensayos de variedades, acelerando la anotación y el análisis estadístico de imágenes.
- Prototipado de aplicaciones móviles de campo: con exportaciones ligeras de Ultralytics, puede desplegarse en dispositivos con GPU de consumo para inspección in situ.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset `berkimren/hrw-wheat-grading-yoloseg`):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 98,0 % (0,97956) | 98,1 % |
| mAP@50-95 | 87,7 % (0,87684) | 81,8 % |
| Precision | 96,0 % | 96,1 % |
| Recall | 95,9 % | 96,0 % |

Rendimiento por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Stones | 99,5 % | 97,8 % | 99,6 % |
| SRW_wheat | 99,2 % | 97,2 % | 97,0 % |
| Sorghum | 99,0 % | 97,6 % | 99,8 % |
| Durum_wheat | 98,7 % | 95,2 % | 97,9 % |
| HRW_wheat | 98,5 % | 97,2 % | 96,6 % |
| HW_wheat | 98,1 % | 98,4 % | 97,8 % |
| HRS_wheat | 98,1 % | 98,4 % | 92,4 % |
| Damaged_kernels | 97,3 % | 96,5 % | 91,1 % |
| Dockage | 95,7 % | 93,3 % | 90,5 % |
| Shrunken | 94,6 % | 89,5 % | 91,0 % |

Las métricas de `model-index` (box mAP@50 = 0,97956; box mAP@50-95 = 0,87684) figuran con `verified: false`, es decir, no verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa para un YOLO11S-SEG a 1280 px, la inferencia en FP16 suele requerir del orden de 2-4 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizó en una única GPU no identificada en la model card.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño S de la arquitectura es previsible que quepa en GPUs de consumo medias, pero no hay dato verificado.
- Opciones de despliegue: librería Ultralytics (`YOLO`), con exportación a los formatos que soporta la librería (ONNX, TensorRT, entre otros) según el ecosistema Ultralytics.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card cita el trabajo original `VRI-YOLO11` de Olagunju, Caragea y Li (2026) como origen del dataset, pero no incluye cifras de rendimiento de ese modelo para comparar.

| Modelo | Parametros | Contexto | mAP@50 (box) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hrw-wheat-grading-yolo11s-seg-1280-v1 | no disponible | no aplica (visión, 1280 px) | 98,0 % | AGPL-3.0 | Hugging Face |
| VRI-YOLO11 (referencia en dataset) | no disponible | no disponible | no disponible | no disponible | Zenodo (dataset) |
| Alternativas YOLO11-SEG genéricas | no disponible | no disponible | no disponible | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; al entrenarse con un dataset específico de trigo HRW, el dominio está acotado a ese tipo de imágenes y condiciones de captura.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos o confusiones entre clases visualmente próximas (por ejemplo, variedades de trigo entre sí o granos dañados frente a encogidos).
- Limitaciones de contexto o idioma: no es un modelo de lenguaje, por lo que no tiene capacidades de idioma ni contexto textual.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Olagunju, Caragea y Li, 2026).
- Caveats para producción: las métricas no están verificadas de forma independiente (`verified: false`); el reparto de validación es reducido (112 imágenes), lo que puede afectar la generalización; la resolución de entrenamiento (1280 px) debe respetarse en inferencia para mantener el rendimiento.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/berkimren/hrw-wheat-grading-yolo11s-seg-1280-v1)
- [Dataset de entrenamiento](https://huggingface.co/datasets/berkimren/hrw-wheat-grading-yoloseg)
- [DOI del dataset en Zenodo](https://doi.org/10.5281/zenodo.22905434)
- [Plataforma EVREN](https://evren.ssyz.org.tr/models/u9f8927a84422/sert-kirmizi-kislik-bugday-tane-siniflandirma-yolo11s-seg)
- [Ultralytics YOLO](https://github.com/ultralytics/ultralytics)
