# miguelag99/BEVPredFormer-Backbone-scale05

## Resumen

BEVPredFormer-Backbone-scale05 es el checkpoint de la etapa 1 (backbone de segmentación BEV) del modelo BEVPredFormer, desarrollado por Miguel Antunes-García y colaboradores (Universidad de Alcalá, según la afiliación habitual del grupo de investigación en el paper). Se trata de un modelo de visión por computador orientado a conducción autónoma que, a partir de un barrido multi-cámara (3 fotogramas pasados, 6 cámaras del dataset nuScenes), proyecta la información a una representación bird's-eye view (BEV) y segmenta los vehículos en el fotograma presente.

Este checkpoint concreto no realiza predicción de instancias futuras: es el backbone de segmentación BEV que inicializa (y habitualmente se congela) el modelo de predicción de etapa 2, BEVPredFormer-scale05. Combina un codificador de imagen EfficientViT, una proyección 3D basada en atención (estilo BEVFormer), un codificador BEV UNet disperso y un transformador espaciotemporal guiado por diferencias. Cuenta con 41.698.370 parámetros y una rejilla BEV de 100 m × 100 m a 0,5 m/celda (200 × 200), con imágenes de entrada de 448×800 píxeles.

Su relevancia es acotada pero específica: sirve como punto de partida reproducible para entrenar modelos de predicción de instancias y flujo en BEV, un problema central en planificación y predicción de trayectorias para vehículos autónomos. Es un modelo de investigación, no un modelo de lenguaje, y su uso está ligado a un entorno de ejecución con operadores CUDA personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: EfficientViT (codificador de imagen) + proyección 3D basada en atención (BEVFormer) + UNet BEV disperso + transformador espaciotemporal guiado por diferencias |
| Parametros totales | 41.698.370 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 3 fotogramas pasados, 6 cámaras, 448×800) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | bevpredformer (PyTorch Model Hub Mixin) |
| Dataset de entrenamiento | nuScenes |
| Rango BEV | 100 m × 100 m, 0,5 m/celda (200 × 200) |
| Resolucion de entrada | 448 × 800 (alto × ancho), 6 cámaras |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

BEVPredFormer es un modelo camera-only de predicción de instancias en BEV. La arquitectura completa consta de un codificador de imagen EfficientViT, una transformación de vista (view transform) basada en atención al estilo BEVFormer que proyecta características de las 6 cámaras a una rejilla BEV, un codificador BEV tipo UNet disperso (sparse UNet), un transformador espaciotemporal guiado por diferencias y cabezas de predicción multi-escala. El modelo procesa 3 fotogramas pasados de 6 cámaras y predice instancias y flujo para 6 fotogramas futuros.

Este checkpoint corresponde únicamente a la etapa 1: el backbone de segmentación BEV del fotograma presente. Inicializa el codificador de imagen, la transformación de vista y el codificador BEV del modelo de predicción de etapa 2 (BEVPredFormer-scale05). La cabeza de flujo `net.heads.map_out.flow` no está entrenada en este checkpoint y queda con inicialización aleatoria tras `from_pretrained`. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni el uso de RLHF/DPO (no aplica a un modelo de visión). El entrenamiento se realiza sobre el dataset nuScenes.

## Capacidades

- Segmentación de vehículos en representación bird's-eye view (BEV) a partir de 6 cámaras.
- Proyección 3D de características de imagen a BEV mediante atención.
- Procesamiento de barridos temporales de 3 fotogramas pasados.
- Inicialización de modelos de predicción de instancias y flujo en BEV (etapa 2).
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión generativa ni audio.
- No realiza predicción de instancias futuras por sí solo (esa tarea corresponde al modelo de etapa 2).

## Casos de uso

- Inicialización de entrenamiento de predicción de instancias en BEV: se carga este checkpoint y se congela el backbone (`net.backbone`, `net.neck`, `net.view_transform`, `net.decoder`, `net.coord_selector`, `net.query_gen`) para entrenar el modelo de etapa 2 con menos épocas y mejor convergencia.
- Segmentación BEV de vehículos en investigación: permite evaluar la calidad de la proyección multi-cámara a BEV sobre nuScenes sin entrenar desde cero.
- Predicción de trayectorias y flujo para planificación: al combinarse con la etapa 2, sirve de base para predecir el movimiento futuro de vehículos en 6 fotogramas, útil en planificación de trayectorias.
- Reproducción de resultados académicos: facilita replicar los experimentos del paper BEVPredFormer en entornos de investigación con nuScenes.
- Desarrollo de sistemas de percepción camera-only: como componente de un pipeline de percepción que evita sensores LiDAR y usa solo cámaras.
- Evaluación comparativa de backbones BEV: permite comparar EfficientViT + proyección BEVFormer frente a otras alternativas en tareas de segmentación BEV.
- Prototipado en conducción autónoma urbana: escenarios de tráfico denso donde la representación BEV de 100 m × 100 m a 0,5 m/celda cubre el entorno relevante del vehículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que estos pesos de etapa 1 no se han evaluado para predicción de instancias y remite al paper para los resultados de los modelos de predicción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 41,7 M de parámetros en precisión completa (FP32) el peso ronda los 167 MB, y el consumo real depende de las activaciones de 6 cámaras a 448×800 y de la rejilla BEV de 200×200.
- GPU recomendadas: no disponible en la información proporcionada; el modelo requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que necesita GPU NVIDIA compatible.
- Cabe en GPU consumer: previsiblemente sí por tamaño de parámetros, pero no hay datos confirmados de consumo de memoria ni de compatibilidad con GPUs concretas.
- Opciones de despliegue: entorno BEVPredFormer (Docker + uv) con el repositorio oficial; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión con operadores CUDA personalizados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEVPredFormer-Backbone-scale05 | 41,7 M | 3 fotogramas, 6 cámaras, 448×800 | Segmentación BEV (etapa 1) | MIT | Hugging Face |
| BEVPredFormer-scale05 (etapa 2) | no disponible | 3 fotogramas, 6 cámaras, 448×800 | Predicción de instancias y flujo | MIT (según repo) | Referenciado en el paper y repo |
| Alternativas de segmentación BEV (p. ej. BEVFormer, FIERY) | no disponible | no disponible | Segmentación / predicción BEV | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Este checkpoint no está entrenado para predicción de instancias; la cabeza de flujo `net.heads.map_out.flow` queda con inicialización aleatoria tras `from_pretrained`.
- Requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que no funciona en entornos sin GPU NVIDIA ni en despliegues estándar de inferencia.
- Depende del dataset nuScenes y de su configuración de 6 cámaras; no es directamente transferible a otras configuraciones de sensores sin reentrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni multilingües.
- Riesgo de sesgo ligado a la distribución de nuScenes (escenarios de conducción en Singapur y Boston), con posible menor generalización a otras ciudades o condiciones meteorológicas.
- No hay información sobre cuantización ni sobre uso comercial más allá de la licencia MIT del checkpoint; conviene revisar las condiciones de uso de nuScenes para los datos.
- No se han publicado métricas de rendimiento para este checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/BEVPredFormer-Backbone-scale05
- Paper (arXiv): https://arxiv.org/abs/2604.02930
- Paper (Sensors): https://www.mdpi.com/1424-8220/26/22/7206
- Repositorio de código: https://github.com/miguelag99/BEVPredFormer
- DOI: https://doi.org/10.3390/s26227206
