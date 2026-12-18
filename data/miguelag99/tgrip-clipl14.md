# miguelag99/TGRIP-CLIPL14

## Resumen

TGRIP-CLIPL14 es un checkpoint del modelo TGRIP (Text-Guided Approach to Vehicle Instance Prediction in Autonomous Driving), desarrollado por Miguel Antunes-García y colaboradores de la Universidad de Alcalá (grupo de investigación en robótica y conducción autónoma). El modelo resuelve la predicción de instancias futuras de vehículos en representación BEV (Bird's Eye View) a partir de un barrido multi-cámara de nuScenes (3 fotogramas pasados y 6 cámaras), combinando detección, segmentación y predicción de movimiento en una sola red.

La innovación principal es el uso de supervisión semántica guiada por texto: durante el entrenamiento, una rama semántica supervisa las características BEV con embeddings de `openai/clip-vit-large-patch14`, generando semántica BEV consciente de instancias. Esta rama no se utiliza en inferencia. La variante CLIPL14 corresponde a la configuración de largo alcance (long range), con una rejilla BEV de 100 m x 100 m a 0,5 m/celda (200 x 200).

El checkpoint tiene 150.515.684 parámetros y un tamaño de repositorio de 0,6 GB. Es relevante para la comunidad de conducción autónoma porque aborda la predicción conjunta de instancias y movimiento con supervisión multimodal (visión-lenguaje), un enfoque poco común frente a los métodos puramente geométricos o de detección por cajas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red BEV multi-cámara con rama semántica de supervisión (CLIP-L/14) solo en entrenamiento; detalles internos no disponibles |
| Parametros totales | 150.515.684 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de percepción, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `tgrip`, con `pytorch_model_hub_mixin`) |

## Arquitectura y entrenamiento

TGRIP opera sobre un barrido multi-cámara de nuScenes (3 fotogramas pasados, 6 cámaras) y produce predicciones BEV con cuatro cabezas de salida: `binimg` (segmentación), `centerness`, `offsets` y `flow`, cada una con forma (B, T, C, H, W). La rejilla BEV cubre 100 m x 100 m con resolución de 0,5 m/celda (200 x 200). El post-procesado de instancias utiliza NMS con kernel 5 y umbral de confianza 0,1, almacenados en `config.json` bajo `postproc_kwargs`.

El entrenamiento incorpora una rama semántica que supervisa las características BEV con embeddings de `openai/clip-vit-large-patch14`, generando semántica BEV consciente de instancias a partir de un modelo visión-lenguaje. Esta rama y sus pesos se incluyen en el checkpoint, pero no son necesarios en inferencia. No se dispone de información sobre el número de tokens, composición del dataset (más allá de nuScenes) ni si se empleó RLHF/DPO (no aplicable en un modelo de percepción). La red utiliza operadores CUDA personalizados: MultiScaleDeformableAttention y spconv.

## Capacidades

- Predicción de instancias futuras de vehículos en BEV a partir de entrada multi-cámara.
- Segmentación BEV (`binimg`), centerness, offsets y flujo de movimiento (`flow`).
- Detección de objetos en el pipeline `object-detection`.
- Predicción de movimiento (motion prediction) e instancia (instance prediction).
- Procesamiento de barridos temporales (3 fotogramas pasados) y 6 cámaras simultáneas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de visión-lenguaje en inferencia.

## Casos de uso

- Percepción BEV para vehículos autónomos: el modelo genera una representación BEV de 100 m x 100 m a 0,5 m/celda con instancias y flujo de movimiento, adecuada para planificación de trayectorias en entornos urbanos de nuScenes.
- Predicción de movimiento de vehículos cercanos: la cabeza `flow` estima el desplazamiento futuro de cada instancia, útil para sistemas de evitación de colisiones y planificación predictiva.
- Segmentación y detección conjunta en un solo pase: las salidas `binimg`, `centerness` y `offsets` permiten obtener máscaras e instancias sin un detector de cajas separado, simplificando el pipeline de percepción.
- Investigación en supervisión visión-lenguaje para conducción: el checkpoint sirve como referencia para reproducir el enfoque de supervisión semántica con CLIP-L/14 en tareas BEV.
- Evaluación comparativa en nuScenes val: con VPQ 36,73 e IoU 43,87 en configuración long range, es útil como baseline para métodos de instance prediction.
- Integración en pipelines de investigación con Docker + uv: el repositorio oficial proporciona scripts de validación (`tgrip/val.py`) que descargan los pesos desde el Hub, facilitando la reproducción de resultados.
- Análisis de alcance largo (long range): la rejilla de 100 m x 100 m permite estudiar el rendimiento de la predicción de instancias a distancias superiores a las configuraciones de corto alcance.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre nuScenes val:

| Configuracion | IoU | VPQ |
|---|---|---|
| Long range | 43.87 | 36.73 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 150,5 M de parámetros y pesos safetensors en un repo de 0,6 GB, la inferencia en FP32 requeriría aproximadamente 0,6 GB solo de pesos, más activaciones y buffers BEV (200 x 200 x T x C), no cuantificados.
- GPU recomendadas: no disponible; el modelo requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que necesita GPU NVIDIA compatible.
- Cabe en GPU consumer: no confirmado; el requisito de spconv y MultiScaleDeformableAttention limita la portabilidad, pero el tamaño de pesos es reducido.
- Opciones de despliegue: entorno TGRIP oficial (Docker + uv) con la librería `tgrip`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de instance prediction en BEV con supervisión visión-lenguaje. La model card solo reporta resultados propios (IoU 43,87, VPQ 36,73 en nuScenes val, configuración long range) sin tablas comparativas frente a alternativas.

## Limitaciones y advertencias

- Modelo específico de percepción para conducción autónoma; no es un modelo de lenguaje ni soporta tareas de texto, código o razonamiento.
- Entrenado y evaluado exclusivamente en nuScenes; la generalización a otros datasets o dominios no está documentada.
- Requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), lo que restringe el despliegue a entornos con GPU NVIDIA y el entorno TGRIP oficial.
- La rama semántica CLIP-L/14 se incluye en el checkpoint pero no se usa en inferencia; su presencia incrementa el tamaño del repo sin aportar capacidad en producción.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí existe riesgo de falsos positivos/negativos en detección e instancias; el umbral de confianza (0,1) y NMS (kernel 5) están fijados en `config.json` y deben revisarse según el caso de uso.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones de nuScenes y de CLIP-L/14 (pesos incluidos) para usos derivados.
- No se han publicado datos sobre sesgos, latencia, throughput ni requisitos mínimos de VRAM.
- El checkpoint tiene 36 descargas y 0 likes en el Hub; es un modelo de investigación reciente (creado en diciembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/TGRIP-CLIPL14
- Repositorio de código: https://github.com/miguelag99/TGRIP
- Paper (arXiv): https://arxiv.org/abs/2607.04812
- Publicación (Image and Vision Computing): https://www.sciencedirect.com/science/article/pii/S0262885626004075
- DOI: 10.1016/j.imavis.2026.106300
- Arquitectura (imagen): https://raw.githubusercontent.com/miguelag99/TGRIP/main/docs/architecture.png
- Modelo CLIP utilizado en entrenamiento: `openai/clip-vit-large-patch14`
