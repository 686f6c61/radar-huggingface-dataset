# miguelag99/TGRIP-CLIPB16

## Resumen

TGRIP-CLIPB16 es un checkpoint del modelo TGRIP (Text-Guided appRoach to vehIcle instance Prediction), una red de visión por computador para conducción autónoma desarrollada por Miguel Antunes-García y colaboradores de la Universidad de Alcalá, publicado en la revista Image and Vision Computing. El modelo predice instancias futuras de vehículos en representación BEV (bird's-eye view) a partir de un barrido multi-cámara de nuScenes (3 fotogramas pasados y 6 cámaras), resolviendo el problema de la predicción de movimiento e instancias en entornos de tráfico denso.

La variante CLIPB16 se caracteriza por emplear embeddings visuales de CLIP ViT-B/16 como supervisión semántica de las características BEV durante el entrenamiento, mediante una rama semántica que no se utiliza en inferencia. El modelo opera sobre una rejilla BEV de 100 m x 100 m a 0,5 m/celda (200 x 200) y cuenta con 150.253.284 parámetros totales según los metadatos del Hub. Es relevante porque aborda la predicción de instancias futuras (no solo detección actual) combinando supervisión guiada por texto/visión-lenguaje con un pipeline de conducción autónoma de largo alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red BEV con rama semántica guiada por CLIP ViT-B/16 (supervisión en entrenamiento); operadores CUDA personalizados (MultiScaleDeformableAttention y spconv) |
| Parametros totales | 150.253.284 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje); rejilla BEV de 100 m x 100 m a 0,5 m/celda (200 x 200) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión; el texto se emplea solo como supervisión durante el entrenamiento) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `tgrip`, con `pytorch_model_hub_mixin`) |

## Arquitectura y entrenamiento

TGRIP procesa un barrido multi-cámara de nuScenes compuesto por 3 fotogramas pasados y 6 cámaras, y produce predicciones de instancias de vehículos en BEV. La red emplea operadores CUDA personalizados (MultiScaleDeformableAttention y spconv) para el procesamiento eficiente de las características BEV. Durante el entrenamiento, una rama semántica supervisa las características BEV con semántica BEV instance-aware generada por un modelo visión-lenguaje; en esta variante concreta, dicha supervisión se realiza con embeddings de `openai/clip-vit-base-patch16`. Esta rama semántica no se utiliza en inferencia, aunque sus pesos se incluyen en el checkpoint.

La salida del modelo (`out["bev"]`) incluye cuatro mapas por lote y fotograma: `binimg` (segmentación), `centerness`, `offsets` y `flow`, cada uno con forma (B, T, C, H, W). El post-procesado de instancias utiliza NMS con kernel 5 y umbral de confianza 0,1, valores almacenados en `config.json` bajo `postproc_kwargs`. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO (no aplica a un modelo de visión).

## Capacidades

- Predicción de instancias futuras de vehículos en BEV a partir de secuencias multi-cámara.
- Segmentación BEV (`binimg`), centerness, offsets y flow como salidas del modelo.
- Detección de objetos orientada a conducción autónoma (pipeline `object-detection`).
- Predicción de movimiento (motion-prediction) e instancias (instance-prediction) en nuScenes.
- Procesamiento de barridos de 3 fotogramas pasados y 6 cámaras con rejilla BEV de 100 m x 100 m.
- Supervisión semántica guiada por CLIP ViT-B/16 durante el entrenamiento (no en inferencia).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión especializado).

## Casos de uso

- Predicción de trayectorias de vehículos en sistemas ADAS: el modelo genera mapas de flow y centerness en BEV que permiten anticipar la posición futura de vehículos circundantes a partir de 3 fotogramas y 6 cámaras, adecuado para planificación de movimiento en entornos urbanos de nuScenes.
- Percepción BEV en vehículos autónomos: la salida `binimg` proporciona segmentación BEV de vehículos en una rejilla de 100 m x 100 m, útil como entrada para módulos de planificación y control.
- Investigación en predicción de instancias: el checkpoint sirve como referencia reproducible para evaluar VPQ e IoU en el conjunto de validación de nuScenes con el script `tgrip/val.py`.
- Desarrollo de pipelines de conducción autónoma con supervisión visión-lenguaje: la rama semántica guiada por CLIP permite estudiar cómo la supervisión con embeddings de un VLM mejora las representaciones BEV.
- Integración en sistemas de detección y seguimiento multi-objeto: las salidas de offsets y centerness permiten construir detecciones orientadas y asociarlas entre fotogramas mediante el flow predicho.
- Benchmarking de modelos BEV de largo alcance: el checkpoint permite comparar configuraciones de supervisión semántica (CLIP-B/16 frente a otras variantes) sobre nuScenes val.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre nuScenes val:

| Setting | IoU | VPQ |
|---|---|---|
| Long range | 43.79 | 36.58 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de visión especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,6 GB, lo que sugiere que el checkpoint en precisión completa ocupa aproximadamente ese orden de magnitud, pero no se especifica el consumo en inferencia.
- GPU recomendadas: no disponible; el modelo requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que necesita una GPU NVIDIA compatible con CUDA.
- Cabe en GPU consumer: no disponible de forma explícita; con 150 M de parámetros es plausible en GPUs consumer con suficiente VRAM, pero no se confirma en la información proporcionada.
- Opciones de despliegue: el modelo se ejecuta dentro del entorno TGRIP (Docker + uv) clonando el repositorio; se carga con `TGRIPModel.from_pretrained("miguelag99/TGRIP-CLIPB16")` desde la librería `tgrip`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card solo reporta resultados propios (IoU 43.79, VPQ 36.58 en nuScenes val, setting long range) sin tablas comparativas frente a alternativas.

## Limitaciones y advertencias

- Modelo especializado en conducción autónoma sobre nuScenes; no es un modelo de propósito general ni de lenguaje.
- Requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), lo que limita su despliegue a entornos con GPU NVIDIA y el entorno TGRIP (Docker + uv).
- La rama semántica guiada por CLIP se usa solo en entrenamiento; sus pesos se incluyen en el checkpoint pero no son necesarios en inferencia, lo que puede confundir sobre el tamaño efectivo del modelo.
- El post-procesado depende de parámetros fijos (NMS kernel 5, umbral de confianza 0,1) almacenados en `config.json`; cambiarlos afecta a las métricas.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica directamente) ni limitaciones de idioma.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los términos de nuScenes y de CLIP ViT-B/16 para los datos y pesos derivados.
- El número de descargas (35) y likes (0) indica un modelo reciente y poco adoptado; no hay evidencia de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/TGRIP-CLIPB16
- Paper (arXiv): https://arxiv.org/abs/2607.04812
- Repositorio de código: https://github.com/miguelag99/TGRIP
- Publicación en Image and Vision Computing: https://www.sciencedirect.com/science/article/pii/S0262885626004075
- DOI: 10.1016/j.imavis.2026.106300
- Diagrama de arquitectura: https://raw.githubusercontent.com/miguelag99/TGRIP/main/docs/architecture.png
