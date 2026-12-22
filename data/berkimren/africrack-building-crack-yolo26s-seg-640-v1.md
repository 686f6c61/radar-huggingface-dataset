# berkimren/africrack-building-crack-yolo26s-seg-640-v1

## Resumen

africrack-building-crack-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, especializado en la detección y segmentación de grietas en paredes y columnas de edificios en Nigeria. El modelo parte de pesos preentrenados en COCO y se ha ajustado fino a 640 px durante hasta 100 épocas sobre el dataset AfriCrack, compuesto por 1.000 fotografías de móvil y 1.613 polígonos de grietas anotados manualmente.

El modelo resuelve un problema concreto de inspección de infraestructura en contextos de dominio desplazado (Sub-Saharan Africa), donde los modelos genéricos de segmentación de grietas suelen degradarse por diferencias de textura, iluminación y materiales. Se distribuye en formato de pesos Ultralytics (`best.pt`) y está pensado como línea base reproducible para investigación en segmentación de grietas, no como herramienta de evaluación estructural.

Su relevancia actual radica en la combinación de un dataset abierto con DOI Zenodo y un modelo de segmentación ligero (variante S) que puede ejecutarse en hardware modesto, facilitando la experimentación en entornos con recursos limitados. El rendimiento reportado es moderado (box mAP@50 de 54,1 %, mask mAP@50 de 45,7 %), lo que refleja la dificultad del dominio y la ausencia de partición por edificio en el split.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640x640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`; cuantizaciones INT8/FP16 no documentadas) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | Ultralytics `.pt` (`best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentación de instancias de una etapa que combina un backbone de extracción de características con cabezas de detección y predicción de máscaras. Se inicializó desde pesos preentrenados en COCO y se ajustó fino a resolución de 640 px durante un máximo de 100 épocas en una única GPU sobre la plataforma EVREN.

Los datos de entrenamiento provienen del dataset AfriCrack (DOI 10.5281/zenodo.23735697, CC BY 4.0): 1.000 fotografías tomadas con smartphone y 1.613 polígonos de grietas, con imágenes estiradas a 640x640 por la fuente. Los polígonos originales en formato COCO se convirtieron a formato YOLO. El dataset no incluye partición oficial, por lo que se aplicó un split aleatorio 800/200 con semilla 42; esto implica que fotografías de un mismo edificio pueden aparecer en train y val, lo que introduce fuga de información y sobreestima el rendimiento en validación. La clase única es `crack`.

## Capacidades

- Segmentación de instancias de grietas en paredes y columnas de edificios, con máscaras por instancia además de cajas delimitadoras.
- Detección de cajas delimitadoras (box) asociada a cada máscara.
- Entrada de imagen a 640x640 px, con redimensionado interno.
- Inferencia en una sola etapa, adecuada para despliegue en tiempo casi real en GPU modesta o CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Inspección de fachadas en campo: el modelo puede procesar fotografías de móvil de paredes y columnas para localizar y segmentar grietas, generando máscaras que un inspector revisa posteriormente. Es adecuado por su resolución de entrada de 640 px, alineada con las imágenes del dataset.
- Línea base para investigación en domain shift: sirve como referencia reproducible para comparar modelos de segmentación de grietas en contextos subsaharianos frente a modelos entrenados en datasets europeos o norteamericanos.
- Preetiquetado asistido: las máscaras generadas pueden usarse como propuestas iniciales para acelerar la anotación manual de nuevos conjuntos de grietas en edificios.
- Monitorización de mantenimiento preventivo: integrado en un pipeline de captura periódica de fachadas, permite detectar la aparición o evolución de grietas entre inspecciones.
- Evaluación comparativa de arquitecturas de segmentación: al ser un YOLO26S-SEG con métricas detalladas por clase, permite comparar variantes S/M/L o modelos alternativos (Mask R-CNN, SegFormer) bajo el mismo protocolo.
- Docencia y prototipado: su tamaño reducido (variante S) y su formato `.pt` facilitan demostraciones en aula o prototipos con Ultralytics en entornos con una sola GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 54,1 % | 45,7 % |
| mAP@50-95 | 26,6 % | 14,9 % |
| Precision | 60,4 % | 58,3 % |
| Recall | 50,4 % | 46,3 % |

Resultados por clase (clase `crack`):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| crack | 54,3 % | 60,1 % | 50,2 % |

El model-index declara box mAP@50 = 0,54141 y box mAP@50-95 = 0,26596 sobre el dataset `berkimren/africrack-building-crack-yoloseg`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) por tratarse de un modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño de la variante S y la entrada 640x640, se espera un consumo bajo (del orden de 1-2 GB en FP16), aunque no está confirmado por el autor.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en 1 GPU sin detallar modelo. Para inferencia, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 y superiores, y probablemente en CPU con latencia mayor.
- Opciones de despliegue: Ultralytics (Python), exportación a ONNX, TensorRT o OpenVINO mediante `model.export()`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, este modelo se sitúa en la categoría de segmentación de grietas con YOLO de una etapa, pero no se han aportado métricas de alternativas (Mask R-CNN, SegFormer, variantes YOLO previas) en el mismo dataset, por lo que no es posible establecer una comparación numérica rigurosa.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| africrack-building-crack-yolo26s-seg-640-v1 | no disponible | 640x640 px | box mAP@50 54,1 %; mask mAP@50 45,7 % | AGPL-3.0 | Hugging Face |
| Alternativas de segmentación de grietas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El split aleatorio 800/200 (semilla 42) no está estratificado por edificio, por lo que fotografías del mismo edificio pueden aparecer en train y val; el rendimiento en validación está sobreestimado.
- El modelo no está destinado a evaluación de seguridad estructural; el propio autor lo advierte explícitamente.
- Rendimiento moderado: mask mAP@50-95 de 14,9 % indica máscaras poco precisas, especialmente en grietas finas o de bajo contraste.
- Sesgo de dominio: entrenado únicamente con 1.000 fotografías de móvil de Nigeria; el rendimiento puede degradarse en otros países, materiales, iluminaciones o cámaras.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Alucinación: como todo modelo de visión, puede producir detecciones falsas positivas en texturas que se parezcan a grietas (juntas, sombras, manchas); no se han documentado tasas específicas.
- No se documentan cuantizaciones ni formatos exportados oficiales; el despliegue en producción requeriría validar la exportación a ONNX/TensorRT.
- El repositorio tiene 0,0 GB reportados y 2 descargas, lo que sugiere un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/africrack-building-crack-yolo26s-seg-640-v1
- Dataset AfriCrack en Hugging Face: https://huggingface.co/datasets/berkimren/africrack-building-crack-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23735697
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/bina-duvari-ve-kolonlarinda-catlak-bolutleme-yolo26s-seg
