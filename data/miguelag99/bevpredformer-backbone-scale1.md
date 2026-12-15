# miguelag99/BEVPredFormer-Backbone-scale1

## Resumen

BEVPredFormer-Backbone-scale1 es el checkpoint de la etapa 1 (segmentación BEV del fotograma presente) del modelo BEVPredFormer, una red de predicción de instancias en espacio BEV para conducción autónoma desarrollada por Miguel Antunes-García y colaboradores (Universidad de Alcalá, grupo de investigación en robótica y vehículos inteligentes). El modelo parte de un barrido multicámara de nuScenes (3 fotogramas pasados, 6 cámaras) y produce una segmentación de vehículos sobre una rejilla BEV de 100 m x 100 m a 0,5 m/celda (200 x 200 celdas).

Este checkpoint concreto corresponde al estudio de resolución de entrada del artículo: procesa las 6 cámaras a resolución completa de 640x1600 (alto x ancho) y contiene 31.847.109 parámetros en formato safetensors. No es un modelo de lenguaje: es un backbone de visión para percepción 3D en conducción autónoma, y su función principal es inicializar (y opcionalmente congelar) el codificador de imagen, la transformación de vista y el codificador BEV del modelo de predicción de etapa 2.

Su relevancia radica en que separa el entrenamiento en dos etapas (segmentación BEV primero, predicción de instancias y flujo después) y en que emplea operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), lo que lo hace útil como referencia reproducible para investigación en percepción BEV, aunque requiere el entorno específico del repositorio para ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (codificador de imagen) + proyección 3D basada en atención tipo BEVFormer + UNet disperso (spconv) como codificador BEV + transformador espacio-temporal guiado por diferencias + cabezas de predicción multiescala |
| Parametros totales | 31.847.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada: 6 cámaras a 640x1600, 3 fotogramas pasados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `bevpredformer`, con `pytorch_model_hub_mixin`) |

## Arquitectura y entrenamiento

BEVPredFormer es un modelo *camera-only* de predicción de instancias en BEV. La arquitectura combina un codificador de imagen EfficientViT, una proyección 3D basada en atención (inspirada en BEVFormer), un codificador BEV tipo UNet disperso implementado con spconv, un transformador espacio-temporal guiado por diferencias y cabezas de predicción multiescala. En su configuración completa, el modelo segmenta vehículos en BEV y predice sus instancias y flujo futuros para 6 fotogramas.

El entrenamiento se organiza en dos etapas. Este checkpoint es el resultado de la etapa 1: segmentación BEV del fotograma presente sobre nuScenes, con entrada de 6 cámaras redimensionadas a 640x1600. Las cabezas `net.heads.map_out.flow` y `net.temporal` no están entrenadas en este checkpoint (quedan con inicialización aleatoria tras `from_pretrained`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de visión). Como innovación técnica destacable, el modelo usa operadores CUDA personalizados (`MultiScaleDeformableAttention` y `spconv`), lo que condiciona su despliegue al entorno del repositorio oficial.

## Capacidades

- Segmentación de vehículos en espacio BEV sobre una rejilla de 100 m x 100 m a 0,5 m/celda (200 x 200).
- Procesamiento de barridos multicámara: 6 cámaras de nuScenes a 640x1600, con 3 fotogramas pasados como entrada temporal.
- Proyección 3D basada en atención para transformar características de imagen a BEV.
- Inicialización de la etapa 2 de predicción de instancias y flujo (el modelo completo predice 6 fotogramas futuros).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento (*thinking*) ni capacidades de audio o vídeo general.

## Casos de uso

- Investigación en percepción BEV: usar el checkpoint como punto de partida reproducible para experimentos de segmentación de vehículos en BEV con nuScenes, comparando resoluciones de entrada (este checkpoint usa 640x1600).
- Inicialización de entrenamiento de etapa 2: cargar los pesos con `from_pretrained` y congelar `net.backbone`, `net.neck`, `net.view_transform`, `net.decoder`, `net.coord_selector` y `net.query_gen` para acelerar la convergencia del modelo de predicción de instancias y flujo.
- Estudio de resolución de entrada: emplear este checkpoint (scale 1) como referencia frente a otras escalas del mismo backbone para medir el impacto de la resolución en la calidad de la segmentación BEV.
- Base para predicción de movimiento en conducción autónoma: al completar la etapa 2, el modelo sirve para anticipar la trayectoria de vehículos circundantes a 6 fotogramas vista, útil en planificación de trayectorias y evitación de colisiones.
- Evaluación comparativa de arquitecturas BEV: usar el backbone EfficientViT + proyección tipo BEVFormer como línea base frente a otros enfoques (LSS, BEVDet, etc.) en experimentos académicos.
- Reproducción de resultados del artículo: ejecutar el pipeline oficial con Docker + uv para validar las cifras publicadas en *Sensors* y arXiv:2604.02930.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que estos pesos de etapa 1 no se han evaluado para predicción de instancias y remite al artículo para los resultados de los modelos de predicción completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 31,8 M de parámetros en fp32, los pesos ocupan aproximadamente 127 MB, pero la memoria real depende de las activaciones a resolución 640x1600 con 6 cámaras y de los operadores CUDA personalizados.
- GPU recomendadas: no disponible. El modelo requiere CUDA por el uso de `MultiScaleDeformableAttention` y `spconv`, por lo que no puede ejecutarse en CPU.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay datos confirmados de VRAM pico; la resolución de entrada (640x1600 x 6 cámaras) es el factor dominante.
- Opciones de despliegue: únicamente el entorno oficial del repositorio BEVPredFormer (Docker + uv). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos cuantitativos de modelos comparables (parámetros, contexto, rendimiento, licencia y disponibilidad) para construir una comparativa fiable. Como referencia cualitativa, el propio artículo cita BEVFormer como inspiración de la proyección 3D basada en atención, pero no se aportan cifras comparativas en la model card.

## Limitaciones y advertencias

- Este checkpoint es solo la etapa 1 (segmentación BEV del fotograma presente); no realiza predicción de instancias ni de flujo. Las cabezas `net.heads.map_out.flow` y `net.temporal` quedan sin entrenar.
- Requiere operadores CUDA personalizados (`MultiScaleDeformableAttention` y `spconv`) y el entorno del repositorio (Docker + uv); no es un modelo portable a frameworks de inferencia estándar.
- Entrenado exclusivamente con nuScenes; el rendimiento fuera de ese dominio (otras cámaras, otras ciudades, otras condiciones meteorológicas) no está documentado.
- Sin evaluación publicada de este checkpoint en benchmarks; no se pueden citar métricas de rendimiento.
- Licencia MIT: permite uso comercial con atribución, pero el modelo depende de nuScenes, cuyo uso está sujeto a los términos del dataset.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos/negativos en la segmentación BEV, especialmente con objetos ocluidos o a larga distancia.
- No dispone de cuantizaciones publicadas ni de versiones GGUF/ONNX para despliegue ligero.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/BEVPredFormer-Backbone-scale1
- Artículo (arXiv): https://arxiv.org/abs/2604.02930
- Artículo (Sensors): https://www.mdpi.com/1424-8220/26/22/7206
- Repositorio de código: https://github.com/miguelag99/BEVPredFormer
- DOI: https://doi.org/10.3390/s26227206
