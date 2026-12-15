# miguelag99/TGRIP-CLIPL14

## Resumen

TGRIP-CLIPL14 es un checkpoint del modelo TGRIP (Text-Guided Approach to Vehicle Instance Prediction in Autonomous Driving), desarrollado por Miguel Antunes-García y colaboradores de la Universidad de Alcalá, publicado en la revista Image and Vision Computing. No es un modelo de lenguaje, sino una red de visión para conducción autónoma que predice instancias futuras de vehículos en representación BEV (Bird's Eye View) a partir de un barrido multicámara de nuScenes (3 fotogramas pasados, 6 cámaras).

El checkpoint emplea embeddings visuales de CLIP-L/14 como supervisión semántica de las características BEV durante el entrenamiento; esta rama semántica no se utiliza en inferencia. La variante "long range" cubre una rejilla BEV de 100 m x 100 m con resolución de 0,5 m/celda (200 x 200). El modelo tiene 150.515.684 parámetros y un tamaño de repositorio de 0,6 GB en formato safetensors.

Su relevancia radica en el enfoque text-guiado para la predicción de instancias y movimiento de vehículos, una tarea crítica para la planificación en sistemas de conducción autónoma. En validación de nuScenes alcanza un IoU de 43,87 y un VPQ de 36,73 en el ajuste de largo alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de visión BEV para predicción de instancias y movimiento (detalles internos no disponibles; usa MultiScaleDeformableAttention y spconv) |
| Parametros totales | 150.515.684 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (rejilla BEV de 100 m x 100 m a 0,5 m/celda, 200 x 200; entrada de 3 fotogramas pasados y 6 cámaras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TGRIP es una red de percepción para conducción autónoma que procesa un barrido multicámara de nuScenes (6 cámaras, 3 fotogramas pasados) y predice instancias futuras de vehículos en una rejilla BEV de 100 m x 100 m con resolución de 0,5 m/celda. La arquitectura emplea operadores CUDA personalizados: MultiScaleDeformableAttention y spconv (convoluciones dispersas).

Durante el entrenamiento, una rama semántica supervisa las características BEV con semántica BEV instance-aware generada por un modelo de visión-lenguaje; en este checkpoint esa supervisión se realiza con embeddings de `openai/clip-vit-large-patch14`. Esta rama semántica solo se usa en entrenamiento: sus pesos están incluidos en el checkpoint, pero no son necesarios en inferencia. El postprocesado de instancias usa NMS con kernel 5 y umbral de confianza 0,1, almacenados en `config.json` bajo `postproc_kwargs`. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO (no aplica a un modelo de visión).

## Capacidades

- Predicción de instancias futuras de vehículos en BEV a partir de entrada multicámara (6 cámaras, 3 fotogramas pasados) de nuScenes.
- Salidas por fotograma futuro: segmentación binaria (`binimg`), centerness, offsets y flujo (`flow`), cada una con forma (B, T, C, H, W).
- Predicción de movimiento (flow) de vehículos en el espacio BEV.
- Cobertura de largo alcance: rejilla BEV de 100 m x 100 m a 0,5 m/celda.
- Supervisión semántica con embeddings CLIP-L/14 durante el entrenamiento (no requerida en inferencia).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción de trayectorias de vehículos en planificación de conducción autónoma: el modelo genera mapas de instancias y flujo en BEV para los fotogramas futuros, que el planificador puede usar para anticipar el movimiento de vehículos circundantes en un radio de 100 m.
- Evaluación comparativa en nuScenes: sirve como baseline reproducible con el script `tgrip/val.py` para medir IoU y VPQ frente a otros métodos de predicción de instancias.
- Investigación en supervisión guiada por texto: el checkpoint permite estudiar el efecto de usar embeddings CLIP-L/14 como supervisión semántica BEV en la calidad de la predicción.
- Integración en pipelines de percepción multicámara: consume 6 cámaras y 3 fotogramas pasados, adecuado para vehículos con configuración de sensores tipo nuScenes.
- Análisis de flujo de tráfico en BEV: las salidas de `flow` permiten estimar el movimiento agregado de vehículos en la escena para estudios de tráfico o simulación.
- Prototipado académico de percepción BEV: al estar bajo licencia MIT y con código público, es adecuado para experimentos en entornos de investigación con Docker y uv.

## Benchmarks y rendimiento

Resultados en nuScenes val (único ajuste reportado en la model card):

| Ajuste | IoU | VPQ |
|---|---:|---:|
| Long range | 43.87 | 36.73 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 150,5 M de parámetros en precisión completa el peso ronda los 0,6 GB, pero los operadores CUDA personalizados (MultiScaleDeformableAttention, spconv) y las activaciones BEV 200 x 200 añaden consumo no cuantificado en la información disponible.
- GPU recomendadas: no disponible; el ejemplo de uso emplea `.cuda()` y requiere un entorno con CUDA y los operadores personalizados compilados.
- Cabe en GPU consumer: no disponible (depende de los operadores personalizados y del consumo de activaciones).
- Opciones de despliegue: entorno TGRIP (Docker + uv) desde el repositorio oficial; carga mediante `TGRIPModel.from_pretrained("miguelag99/TGRIP-CLIPL14")`; evaluación con `uv run tgrip/val.py --config-name val ckpt.path=hf://miguelag99/TGRIP-CLIPL14`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia de la misma tarea (predicción de instancias y movimiento en BEV sobre nuScenes), el propio paper cita el enfoque TGRIP, pero no se incluyen métricas de alternativas en la model card.

| Modelo | Parametros | Contexto/entrada | IoU (nuScenes val) | VPQ (nuScenes val) | Licencia |
|---|---|---|---|---|---|
| TGRIP-CLIPL14 (long range) | 150.515.684 | 6 cámaras, 3 fotogramas, BEV 100x100 m | 43.87 | 36.73 | MIT |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de visión para conducción autónoma: no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- Entrenado y evaluado exclusivamente en nuScenes; la generalización a otros conjuntos de sensores o dominios no está documentada.
- Requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv) y el entorno TGRIP; no funciona con librerías de inferencia genéricas.
- La rama semántica con pesos CLIP-L/14 está incluida en el checkpoint pero no se usa en inferencia; hay que tenerlo en cuenta al calcular el tamaño efectivo del modelo.
- El postprocesado (NMS kernel 5, umbral 0,1) está fijado en `config.json`; cambiarlo altera las métricas reportadas.
- Licencia MIT: permite uso comercial, pero el modelo depende de nuScenes y de CLIP-L/14, cuyas condiciones de uso deben verificarse por separado.
- Riesgo de alucinación en el sentido de predicciones de instancias espurias: el umbral de confianza de 0,1 es bajo y puede producir falsos positivos en escenas complejas.
- No hay información sobre sesgos, cobertura geográfica ni condiciones meteorológicas o de iluminación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/TGRIP-CLIPL14
- Paper (arXiv): https://arxiv.org/abs/2607.04812
- Paper (Image and Vision Computing): https://www.sciencedirect.com/science/article/pii/S0262885626004075
- DOI: https://doi.org/10.1016/j.imavis.2026.106300
- Código: https://github.com/miguelag99/TGRIP
- Diagrama de arquitectura: https://raw.githubusercontent.com/miguelag99/TGRIP/main/docs/architecture.png
- Dataset nuScenes: https://www.nuscenes.org
- CLIP-L/14 (supervisión semántica): https://huggingface.co/openai/clip-vit-large-patch14
