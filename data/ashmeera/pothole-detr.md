# ashmeera/pothole-detr

## Resumen

`pothole-detr` es un detector de objetos de una sola clase (baches o "potholes") entrenado para ortofotos de dron en nadir sobre carreteras de la provincia de Gandaki, Nepal. Lo desarrolla el usuario `ashmeera` y se construye con LightlyTrain 0.18.2 como un LT-DETR: un backbone DINOv3 ConvNeXt-Tiny congelado y un decodificador RT-DETRv2. El modelo resuelve la detección automática de daños en la superficie de la carretera a partir de imágenes aéreas de alta resolución, una tarea relevante para el mantenimiento vial en zonas donde la inspección manual es costosa o inviable.

La relevancia práctica del modelo radica en su resolución de trabajo: fue entrenado con chips de 2048 px a 1 cm por píxel, reescalados a 1024 px, de modo que opera a 2 cm por píxel. Esto permite procesar ortofotos RGB de 8 bits en CRS métrico o Mercator tras remuestrearlas a esa escala. El repositorio ocupa 0,5 GB e incluye el checkpoint de LightlyTrain (`checkpoint.pt`), el modelo exportado a ONNX en fp32 (`model.onnx`) y la configuración de entrenamiento (`config.yaml`).

El modelo se distribuye bajo una licencia compuesta (`agpl-3.0-and-dinov3-license`) que obliga a cumplir simultáneamente la DINOv3 License de Meta y la AGPL-3.0 de LightlyTrain, con restricciones específicas para uso comercial. No se han publicado datos de benchmarks estándar (MMLU, HumanEval, etc.) porque se trata de un modelo de visión especializado, no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LT-DETR: backbone DINOv3 ConvNeXt-Tiny congelado + decodificador RT-DETRv2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen [B, 3, 1024, 1024]) |
| Tipos de cuantizacion | fp32 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, no de lenguaje) |
| Licencia | agpl-3.0-and-dinov3-license (AGPL-3.0 + DINOv3 License) |
| Formato de pesos | checkpoint.pt (LightlyTrain) y model.onnx (ONNX, fp32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LT-DETR de LightlyTrain 0.18.2: un backbone DINOv3 ConvNeXt-Tiny congelado que extrae características de la imagen y un decodificador RT-DETRv2 (derivado de RT-DETR, Apache-2.0) que produce las cajas y las puntuaciones. La entrada ONNX es `images` con forma [B, 3, 1024, 1024] escalada a 0..1, y las salidas son `logits` [B, 300, 1] y cajas normalizadas `cxcywh` [B, 300, 4]. El decodificador se afinó a partir de los pesos COCO-pretrained de LT-DETR de LightlyTrain.

El entrenamiento utilizó el dataset "Road surface damage in Nepal" (`ashmeera/roadsurfacenepal`, revisión `d9cf03f7f38079d24c16a93111880c152d05226b`), dividido por grupos de carretera. Esta es la fold 5 de una validación cruzada de cinco folds: 1995 chips de entrenamiento (grupos Kanthekhola, Kudule and Baglung, Pokhara), 1099 de validación (Bihukot) y 380 de test (Tatopani y Pokhara Baglung Highway). Se entrenó durante 30 épocas con learning rate 5e-4 y weight decay 3e-4, conservando la época con mejor mAP de validación a IoU 0.25. No se documenta el número total de tokens ni el uso de RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Detección de objetos de una sola clase: localiza baches en ortofotos de carretera.
- Salida de hasta 300 cajas por imagen con puntuación de confianza asociada (formato `cxcywh` normalizado).
- Operación a resolución fija de 1024×1024 px, equivalente a 2 cm por píxel tras remuestreo.
- Procesamiento de ortofotos RGB de 8 bits en CRS métrico o Mercator (la herramienta `pothole-detr predict` remuestrea a 2 cm antes de la detección).
- Exportación a ONNX en fp32 para despliegue en entornos de inferencia estándar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Inventario de daños viales a escala regional: procesar ortofotos de dron de Gandaki Province para generar un mapa de baches con coordenadas, sustituyendo la inspección manual campo a campo.
- Planificación de mantenimiento preventivo: usar las detecciones y su confianza (umbral inicial 0.307) para priorizar tramos de carretera con mayor densidad de baches antes de la temporada de lluvias.
- Monitorización periódica de carreteras: volar la misma ruta en campañas sucesivas y comparar detecciones para medir la evolución del deterioro con el tiempo.
- Integración en pipelines GIS: alimentar las cajas detectadas a un sistema de información geográfica para superponerlas sobre cartografía de carreteras y generar informes de estado.
- Detección en zonas remotas o de difícil acceso: al operar sobre ortofotos de dron, cubre tramos sin cobertura de inspección terrestre, como carreteras de montaña en Nepal.
- Filtrado previo en grandes volúmenes de imagery: aplicar el modelo como primera pasada para reducir el número de chips que requieren revisión humana, usando el umbral de confianza ajustado por zona.
- Análisis de seguridad vial: cuantificar la exposición de tramos concretos a baches para estudios de riesgo o priorización de inversión pública.

## Benchmarks y rendimiento

Los resultados publicados en la model card se evalúan con emparejamiento uno a uno de cajas a IoU 0.25 mediante evaluación COCO. El umbral de confianza se elige maximizando F2 en validación y se aplica después a las carreteras de test.

| Modelo | Umbral | Precision | Recall | F2 | mAP25 |
|---|---|---|---|---|---|
| Este modelo, carreteras de test | 0.307 | 0.608 | 0.734 | 0.705 | 0.731 |
| Media de cinco folds, cada fold sobre su grupo de carretera reservado | 0.22 a 0.35 | 0.55 | 0.69 | 0.652 | 0.668 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al ser un modelo de visión especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo ONNX es fp32 con entrada 1024×1024 y backbone ConvNeXt-Tiny, por lo que el consumo es moderado y cabe en GPUs consumer.
- GPU recomendadas: no se especifican; por tamaño de backbone (ConvNeXt-Tiny) es viable en RTX 3060/4060 o superiores, y también en A100/H100 para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con suficiente VRAM para una entrada 1024×1024 en fp32; no se documenta el requisito exacto.
- Opciones de despliegue: ONNX Runtime (model.onnx), LightlyTrain (`pothole-detr predict` y `pothole-detr finetune`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pothole-detr | no disponible (ConvNeXt-Tiny + RT-DETRv2) | no aplica (entrada 1024×1024) | mAP25 0.731 en test; F2 0.705 | AGPL-3.0 + DINOv3 License | Hugging Face, ONNX y checkpoint |
| RT-DETR (referencia arquitectónica) | no disponible | no aplica | no disponible | Apache-2.0 | GitHub lyuwenyu/RT-DETR |
| LT-DETR COCO-pretrained (LightlyTrain) | no disponible | no aplica | no disponible | AGPL-3.0 (comercial requiere licencia) | LightlyTrain |
| DINOv3 ConvNeXt-Tiny (backbone) | no disponible | no aplica | no disponible | DINOv3 License | Meta |

No se dispone de comparativas con otros detectores de baches específicos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó solo con carreteras de Gandaki Province (Nepal), por lo que su generalización a otras regiones, tipos de firme o condiciones de iluminación no está validada.
- Riesgo de falsos positivos y negativos: la precisión en ortofotos completas que incluyen tejados y campos puede ser inferior a la medida en chips a lo largo de la carretera.
- Doble conteo: los chips se solapan a la mitad, de modo que un bache cerca del borde de un chip puede contarse más de una vez.
- Umbral dependiente de la zona: el umbral óptimo varió entre 0.22 y 0.35 en los cinco folds; una zona nueva puede requerir calibrar su propio umbral sobre unos pocos bloques etiquetados.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la resolución de entrada está fijada a 1024×1024 px (2 cm por píxel) y no se documenta soporte para otras escalas.
- Restricciones de licencia: los pesos combinan dos licencias que deben cumplirse simultáneamente. El backbone DINOv3 ConvNeXt-Tiny está bajo la DINOv3 License, que cubre obras derivadas y añade restricciones de uso; el decodificador, afinado desde LT-DETR de LightlyTrain, está bajo AGPL-3.0 para uso open source y exige licencia comercial para uso en entornos comerciales. Los datos de entrenamiento están bajo CC BY 4.0.
- Caveat para producción: el modelo es de una sola clase y no detecta otros tipos de daño vial; la evaluación se hizo sobre chips de carretera, no sobre ortofotos completas, por lo que el rendimiento en producción puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/ashmeera/pothole-detr
- Dataset: https://huggingface.co/datasets/ashmeera/roadsurfacenepal
- Repositorio de código: https://github.com/Ashmeeradahal/pothole-detr
- LightlyTrain: https://github.com/lightly-ai/lightly-train
- Licencia LightlyTrain: https://docs.lightly.ai/train/stable/index.html#license
- Repositorio RT-DETR: https://github.com/lyuwenyu/RT-DETR
- Licencia DINOv3: https://huggingface.co/ashmeera/pothole-detr/blob/main/LICENSE-DINOv3.md
