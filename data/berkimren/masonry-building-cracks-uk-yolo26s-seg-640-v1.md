# berkimren/masonry-building-cracks-uk-yolo26s-seg-640-v1

## Resumen

`masonry-building-cracks-uk-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en la arquitectura YOLO26S-SEG de Ultralytics, publicado por el usuario berkimren en Hugging Face. Su objetivo es detectar y segmentar grietas en muros de fábrica (ladrillo, piedra, bloque) a partir de fotografías procedentes de inspecciones de vivienda en el Reino Unido. Es un modelo de una sola clase ("crack") entrenado a resolución de 640 píxeles.

El modelo parte de pesos preentrenados en COCO y se afina durante hasta 100 épocas sobre un conjunto de datos muy pequeño: 100 fotografías con 1.122 polígonos anotados a mano. El propio autor lo describe explícitamente como una línea base (baseline), no como un detector terminado, y advierte de que las métricas son bajas: mAP@50 de 7,46 % en caja y 7,5 % en máscara.

Su relevancia es metodológica más que operativa: sirve como referencia reproducible para experimentos de segmentación de grietas en patrimonio construido e infraestructura, y como punto de partida para quien quiera escalar el entrenamiento con más datos o modelos mayores de la familia YOLO26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentación de instancias, escala S |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; cuantización no documentada) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics |

## Arquitectura y entrenamiento

YOLO26S-SEG es un detector-segmentador de una sola etapa de la familia YOLO26 de Ultralytics, con rama de máscaras para segmentación de instancias. El modelo se inicializó desde pesos preentrenados en COCO y se entrenó a 640 píxeles durante un máximo de 100 épocas en una única GPU sobre la plataforma EVREN.

El conjunto de entrenamiento (`berkimren/masonry-building-cracks-uk-yoloseg`, CC BY 4.0, DOI 10.5281/zenodo.18458458) contiene 100 fotografías y 1.122 polígonos. Las máscaras binarias originales se dividieron manualmente en regiones conectadas y se convirtieron a polígonos; se descartaron 368 fragmentos menores de 40 px² y las grietas finas pueden quedar partidas en varios polígonos. El conjunto original no traía partición, por lo que se aplicó un reparto aleatorio 70/15/15 con semilla 42. No se documenta uso de RLHF, DPO ni técnicas de refinamiento posteriores.

## Capacidades

- Segmentación de instancias de grietas en muros de fábrica (clase única "crack"), devolviendo cajas y máscaras.
- Inferencia sobre imágenes individuales a 640 px mediante la API de Ultralytics (`model.predict`).
- Carga directa desde Hugging Face con `hf_hub_download` y el paquete `ultralytics`.
- Integración con el ecosistema de entrenamiento y exportación de Ultralytics (no se detallan formatos exportados en la documentación disponible).
- No soporta texto, visión general, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual de tarea específica.

## Casos de uso

- Línea base para investigación en inspección de patrimonio: permite reproducir el pipeline completo (descarga del dataset, partición 70/15/15 con semilla 42, entrenamiento YOLO26S-SEG) y comparar mejoras posteriores con un punto de referencia documentado.
- Prototipado de sistemas de inspección de fachadas: el modelo puede ejecutarse sobre lotes de fotografías de muros para obtener máscaras preliminares de grietas y validar el formato de salida antes de invertir en anotación adicional.
- Anotación asistida (pre-etiquetado): sus máscaras, aunque poco precisas, pueden servir como propuesta inicial que un revisor humano corrija, reduciendo el coste de etiquetado en nuevos conjuntos de grietas.
- Detección de regiones candidatas en pipelines de mantenimiento de vivienda social: combinado con umbrales de confianza bajos y revisión posterior, puede señalar imágenes que requieran inspección presencial.
- Docencia y benchmarking interno: útil como ejemplo de segmentación de instancias con Ultralytics y de cómo un dataset de 100 imágenes limita el rendimiento, para ilustrar la relación entre volumen de datos y métricas.
- Base para fine-tuning con datos propios: al cargar `best.pt` con Ultralytics, se puede continuar el entrenamiento con imágenes adicionales de muros de fábrica de otra región o tipo de material.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 7.5 % | 7.5 % |
| mAP@50-95 | 2.4 % | 2.6 % |
| Precision | 14.3 % | 18.1 % |
| Recall | 11.4 % | 14.6 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| crack | 6.6 % | 15.7 % | 13.0 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por la escala S y la resolución de 640 px, cabe previsiblemente en GPUs de consumo con 4-8 GB, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en una única GPU sobre la plataforma EVREN; no se indica el modelo exacto.
- Compatibilidad con GPU de consumo: probable pero no documentada.
- Opciones de despliegue: paquete `ultralytics` con PyTorch como vía oficial; no se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, cualquier otro detector-segmentador de grietas de la familia YOLO (por ejemplo, variantes SEG de YOLOv8 o YOLO11) sería comparable en arquitectura, pero no se dispone de métricas de esta ficha para establecer una comparación numérica. Tampoco se dispone de datos de modelos especializados en segmentación de grietas basados en transformers (SAM, Mask2Former) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: mAP@50 de 7,46 % en caja y precisión/recall por debajo del 20 %. No es apto para uso operativo sin un entrenamiento adicional sustancial.
- Tamaño de datos insuficiente: 100 imágenes y 1.122 polígonos, con fragmentos menores de 40 px² descartados y grietas finas posiblemente partidas en varios polígonos.
- Polígonos que representan regiones de grieta, no grietas individuales: la salida puede agrupar varias fisuras en una misma máscara.
- Partición aleatoria 70/15/15 sin control de fuga entre fotografías del mismo edificio; las métricas pueden estar sesgadas.
- Sesgos no evaluados: un solo país (Reino Unido), un solo tipo de muro (fábrica) y condiciones de iluminación, distancia y cámara limitadas al conjunto original.
- Riesgo de alucinación: en visión, falsos positivos sobre texturas de ladrillo, juntas o sombras; con precisión del 14-18 %, es alto.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por la comunidad.
- El autor recomienda explícitamente tratarlo como línea base y no como detector terminado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/masonry-building-cracks-uk-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/masonry-building-cracks-uk-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.18458458
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/yigma-duvar-catlaklari-bolutleme-birlesik-kra-yolo26s-seg
- Cita del dataset: Storey, K. A., & Snowball, A. L. (2026). Annotated Image Dataset of Masonry Building Cracks for Training Machine Learning Models for Crack Segmentation. Zenodo. CC BY 4.0.
