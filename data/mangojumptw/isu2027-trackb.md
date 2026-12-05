# mangojumptw/isu2027-trackb

## Resumen

ISU2027-trackb es un modelo de clasificación de imágenes publicado por el equipo Mangojump (usuario mangojumptw) para el desafío ISU-Challenge 2027, Track B. Se trata de un ajuste fino del backbone DINOv2-L/14 de Meta (facebook/dinov2-large) al que se añaden 31 cabezas de clasificación multi-query, orientado a la comprensión de escenas en el interior de vehículos (in-car scene understanding). El modelo acompaña al artículo "Closed Questions, Fixed Camera: Fast In-Car Scene Understanding with a Gated Face Expert".

El problema que aborda es el reconocimiento rápido de atributos y estados en el habitáculo de un vehículo a partir de una cámara fija, un escenario con restricciones de latencia y donde la iluminación, la oclusión y la variabilidad de los ocupantes complican la clasificación. La propuesta combina el backbone DINOv2 con una estrategia de recorte estático de regiones de interés (ROI) sobre los tokens de parches y un "experto de cara" basado en prototipos de texto SigLIP2, lo que reduce el coste computacional al descartar tokens irrelevantes antes de procesar la imagen completa.

El modelo tiene 308.696.157 parámetros, un peso en repositorio de aproximadamente 0,6 GB y licencia Apache-2.0. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado como artefacto de investigación reproducible más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (DINOv2-L/14) con 31 cabezas de clasificación multi-query y experto de cara basado en prototipos SigLIP2 |
| Parametros totales | 308.696.157 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible (pesos en bf16 para el backbone y fp32 para el resto) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas dependen del vocabulario de meta.json) |
| Licencia | Apache-2.0 (el detector SCRFD-10G de InsightFace no está incluido y mantiene su propia licencia no comercial) |
| Formato de pesos | safetensors (model.safetensors), más meta.json, roi_keep.json y face/face_text.json |

## Arquitectura y entrenamiento

El modelo parte de facebook/dinov2-large, un Vision Transformer con parches de 14x14, y lo ajusta para clasificación de escenas en el interior de vehículos. Sobre el backbone se montan 31 cabezas multi-query, una por cada tarea o atributo de clasificación definido en el vocabulario de etiquetas (meta.json). Una innovación destacable es el uso de un ROI estático: roi_keep.json contiene los índices de tokens (CLS y parches) que se conservan tras el patch embedding, de modo que se descartan parches irrelevantes de la imagen fija y se reduce el cómputo en el backbone.

El componente de "experto de cara" emplea prototipos de texto SigLIP2 (google/siglip2-so400m-patch14-384) almacenados en face/face_text.json, lo que permite una clasificación guiada por texto de la región facial. La detección de caras se delega a un detector externo SCRFD-10G (InsightFace buffalo_l) que no se distribuye con los pesos y debe generarse con los scripts face/face_convert.py y face/face_retrace.py del repositorio de código. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; al tratarse de un modelo de visión, el ajuste se realiza presumiblemente por supervisión sobre el conjunto del desafío, pero este dato no está confirmado.

## Capacidades

- Clasificación de imágenes de escenas en el interior de vehículos mediante 31 cabezas multi-query.
- Comprensión de escena con cámara fija: el ROI estático permite centrar el cómputo en las regiones relevantes.
- Experto de cara guiado por prototipos de texto SigLIP2 para atributos faciales.
- Detección de caras externa vía SCRFD-10G (no incluida en el repositorio).
- Salida multi-etiqueta/multi-tarea a través de las cabezas de clasificación.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo puramente discriminativo de visión.
- Capacidades multilingües: no aplica; el modelo no procesa texto libre.

## Casos de uso

- Monitorización de ocupantes en vehículos: el modelo clasifica atributos de los pasajeros a partir de una cámara fija en el habitáculo, aprovechando el ROI estático para mantener baja la latencia en sistemas embebidos.
- Detección de distracciones al volante: las cabezas de clasificación y el experto de cara permiten inferir estados de atención del conductor en tiempo real sobre secuencias de cámara fija.
- Sistemas de seguridad pasiva: clasificación de presencia y posición de ocupantes para activar airbags o alertas, con el backbone DINOv2 como extractor robusto ante cambios de iluminación.
- Investigación en comprensión de escena in-car: reproducción de los resultados del artículo "Closed Questions, Fixed Camera" usando los pesos publicados y el código del repositorio.
- Prototipado de pipelines de visión en automoción: integración del modelo como etapa de clasificación dentro de un sistema mayor, con el detector SCRFD como preprocesado de caras.
- Evaluación comparativa de backbones ViT: servir de punto de partida para experimentos con DINOv2-L/14 ajustado a tareas de clasificación multi-tarea con ROI estático.
- Benchmarking de eficiencia: medir el ahorro computacional del recorte de tokens (roi_keep.json) frente a procesar la imagen completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 308,7 M de parámetros, los pesos en bf16 ocupan aproximadamente 0,6 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090, RTX 3090 o incluso GPUs de gama media con 8 GB o más son suficientes para el backbone. Para el detector SCRFD externo se requiere capacidad adicional mínima.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM, aunque el dato no está confirmado.
- Opciones de despliegue: no se documentan; al ser un modelo de visión con código propio (system.py), el despliegue esperado es mediante el repositorio de código del autor más PyTorch. No hay soporte conocido de vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ISU2027-trackb (este) | 308,7 M | Imagen (ViT-L/14) | Clasificación in-car multi-tarea | Apache-2.0 | Hugging Face, 0 descargas |
| facebook/dinov2-large | ~304 M | Imagen (ViT-L/14) | Backbone visual general | Apache-2.0 | Hugging Face, ampliamente usado |
| google/siglip2-so400m-patch14-384 | ~400 M | Imagen + texto | Visión-lenguaje (contrastivo) | Apache-2.0 | Hugging Face |
| InsightFace buffalo_l (SCRFD-10G) | no disponible | Imagen | Detección de caras | No comercial (research) | InsightFace |

La comparativa se limita a los modelos base citados por el autor; no se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no hay validación comunitaria ni reportes independientes de calidad.
- No se han publicado métricas de benchmarks, por lo que el rendimiento real es desconocido.
- El detector de caras SCRFD-10G no está incluido y su licencia es no comercial para investigación; su uso en producción requiere revisar los términos de InsightFace.
- El ROI estático (roi_keep.json) está diseñado para una cámara fija concreta; cambios de montaje, resolución o encuadre pueden degradar el rendimiento.
- Riesgo de sesgo y alucinación en clasificación: al ser un modelo discriminativo, los errores se manifiestan como etiquetas incorrectas, especialmente en condiciones de oclusión o iluminación adversas.
- No procesa texto ni mantiene conversaciones; no es adecuado para tareas de generación, agentes o tool calling.
- El vocabulario de etiquetas está fijado en meta.json; no es extensible sin reentrenamiento.
- La licencia Apache-2.0 cubre los pesos publicados, pero no el código de terceros ni el detector externo.

## Enlaces

- Hugging Face: https://huggingface.co/mangojumptw/isu2027-trackb
- Repositorio de código: https://github.com/MO7YW4NG/isu2027-trackb
- Modelo base DINOv2: https://huggingface.co/facebook/dinov2-large
- Modelo base SigLIP2: https://huggingface.co/google/siglip2-so400m-patch14-384
- InsightFace (detector SCRFD-10G, buffalo_l): https://github.com/deepinsight/insightface
