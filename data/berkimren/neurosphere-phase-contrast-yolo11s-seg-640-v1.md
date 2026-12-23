# berkimren/neurosphere-phase-contrast-yolo11s-seg-640-v1

## Resumen

`neurosphere-phase-contrast-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, entrenado por el usuario berkimren para detectar y segmentar neuroesferas en imágenes de microscopía de contraste de fases. Resuelve una tarea muy concreta de análisis de imagen biológica: identificar y delimitar agregados de células madre neurales de ratón en cultivos in vitro, una tarea que normalmente se aborda con umbralización o métodos clásicos de procesamiento de imagen y que aquí se resuelve con un detector-segmentador entrenado de extremo a extremo.

El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 épocas sobre un conjunto de 96 imágenes (1.200 neuroesferas) procedentes de un Incucyte S3 a 10x y 2,48 µm/px. Es relevante porque demuestra que un YOLO11-Seg pequeño puede obtener métricas altas (mAP@50 de caja del 95,3 %) en un dominio científico con muy pocos datos etiquetados, lo que abarata el despliegue de pipelines de cuantificación celular en laboratorio.

Se trata de un modelo de visión por computador especializado, no de un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido de los LLM. Su licencia AGPL-3.0 (heredada de Ultralytics) condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), detector-segmentador de instancias de una etapa |
| Parametros totales | no disponible (variante "S" de YOLO11-Seg; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); tamaño de entrada de inferencia 640 px |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; cuantizaciones INT8/FP16 no documentadas por el autor) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO11S-SEG de Ultralytics, una arquitectura de detección y segmentación de instancias de una sola etapa que predice simultáneamente cajas delimitadoras y máscaras poligonales por instancia. Se inicializa desde pesos preentrenados en COCO y se ajusta a resolución de 640 px durante hasta 100 épocas en una única GPU. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión supervisado.

Los datos de entrenamiento provienen del dataset `berkimren/neurosphere-phase-contrast-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.24634284), con 96 imágenes de un Incucyte S3 (10x, 2,48 µm/px, día 4 in vitro) y 1.200 neuroesferas anotadas en una única clase (`neurosphere`). Las máscaras de instancia enteras se convirtieron a polígonos (ratio mediano área polígono/máscara de 1,00) y se mantuvo la partición por pocillo del origen: 64 imágenes de entrenamiento y 32 de validación (pocillos B4 y B6, que constituyen el conjunto de test original). Solo se etiquetan como neuroesferas los agregados compactos y de bordes suaves. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de neuroesferas en imágenes de contraste de fases, con una única clase (`neurosphere`).
- Predicción conjunta de cajas delimitadoras y máscaras poligonales por instancia.
- Inferencia sobre imágenes de microscopía de cultivo celular a 640 px.
- Integración directa con la librería Ultralytics (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de una sola tarea.
- No dispone de modo "thinking", visión general, audio ni generación de texto.

## Casos de uso

- Cuantificación automática de neuroesferas en cultivos de células madre neurales: el modelo segmenta cada agregado y permite contar instancias y medir área o perímetro por neuroesfera, sustituyendo el conteo manual en experimentos de proliferación o diferenciación.
- Seguimiento de crecimiento en experimentos de imagen en vivo: al procesar series temporales de un Incucyte S3, las máscaras por instancia permiten estimar el aumento de tamaño y número de neuroesferas a lo largo de varios días.
- Control de calidad en líneas celulares: detectar la formación de neuroesferas compactas frente a agregados dispersos o no etiquetados ayuda a validar protocolos de cultivo y condiciones de diferenciación.
- Automatización de pipelines de cribado: integrado en un script con Ultralytics, el modelo puede procesar lotes de imágenes de pocillos y exportar métricas por pocillo para análisis estadístico posterior.
- Etiquetado asistido: las predicciones del modelo pueden usarse como preanotaciones para acelerar la revisión manual de nuevas imágenes de microscopía, reduciendo el coste de anotación.
- Investigación reproducible en biología computacional: al publicarse pesos, dataset y DOI, el modelo sirve como línea base reproducible para comparar métodos de segmentación de neuroesferas en trabajos académicos.
- Análisis de imágenes de contraste de fases sin tinción: al no requerir marcadores fluorescentes, es adecuado para experimentos de imagen en vivo donde la tinción interferiría con el cultivo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 95,3 % | 93,0 % |
| mAP@50-95 | 58,9 % | 49,7 % |
| Precision | 88,6 % | 91,8 % |
| Recall | 91,2 % | 86,9 % |

Por clase (clase `neurosphere`):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| neurosphere | 95,1 % | 88,4 % | 91,3 % |

Los valores del `model-index` coinciden con los de la model card para caja: mAP@50 = 0,95276 y mAP@50-95 = 0,58865. No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la variante "S" de YOLO11-Seg a 640 px, es un modelo ligero que cabe holgadamente en GPUs de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizó en una única GPU en la plataforma EVREN sin detallar el modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU NVIDIA con unos pocos GB de VRAM (el autor no confirma el mínimo exacto).
- Opciones de despliegue: Ultralytics (PyTorch) como vía principal; exportación a otros formatos (ONNX, TensorRT, etc.) es posible con Ultralytics, aunque no está documentada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la información disponible. Como referencia cualitativa, el modelo pertenece a la familia YOLO11-Seg de Ultralytics (variantes N, S, M, L, X), pero no se dispone de métricas de esas variantes sobre este dataset ni de otros modelos de segmentación de neuroesferas para comparar.

| Modelo | Parametros | Contexto/entrada | Rendimiento en este dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neurosphere-phase-contrast-yolo11s-seg-640-v1 | no disponible (variante S) | 640 px | mAP@50 caja 95,3 % | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO11-Seg | no disponible | 640 px | no disponible | AGPL-3.0 | Ultralytics |
| Otros segmentadores de neuroesferas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con 96 imágenes de un Incucyte S3 a 10x y 2,48 µm/px; el rendimiento puede degradarse con otros microscopios, aumentos, resoluciones o condiciones de cultivo.
- Una única clase (`neurosphere`) y una definición estricta de neuroesfera (agregados compactos y de bordes suaves); agregados dispersos o irregulares no se detectan.
- Conjunto de validación pequeño (32 imágenes de dos pocillos), por lo que las métricas tienen alta incertidumbre y no están verificadas por terceros.
- Riesgo de falsos positivos y negativos en imágenes con solapamiento de agregados, artefactos de contraste de fases o baja calidad óptica.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Carrillo-Barberà et al., 2026, Zenodo).
- No es un modelo de propósito general: no realiza detección de células adherentes, clasificación de estados celulares ni otras tareas biológicas.
- No se documentan cuantizaciones ni requisitos mínimos de hardware, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/neurosphere-phase-contrast-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/neurosphere-phase-contrast-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24634284
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/faz-kontrast-mikroskobunda-norosfer-bolutleme-yolo11s-seg
