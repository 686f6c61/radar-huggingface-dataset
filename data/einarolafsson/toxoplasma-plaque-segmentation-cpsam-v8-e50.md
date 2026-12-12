# einarolafsson/toxoplasma-plaque-segmentation-cpsam-v8-e50

## Resumen

Toxoplasma Plaque V8 (epoch 50) es un checkpoint intermedio de segmentación de imágenes publicado por el usuario einarolafsson en Hugging Face. Se trata de un modelo Cellpose-SAM especializado en la segmentación de placas de *Toxoplasma gondii* en imágenes de microscopía, inicializado a partir del modelo preentrenado genérico `cpsam_v2`. No es un modelo de lenguaje, sino un modelo de visión para segmentación de instancias, por lo que su evaluación y uso difieren radicalmente de los LLM.

El modelo forma parte de un flujo de trabajo mayor (denominado spaCR) en el que este checkpoint ocupa la clave de zoo `toxoplasma_plaque_v8`, mientras que su versión de epoch 100 (`toxoplasma_plaque_v9`) es el modelo por defecto desde el 10 de noviembre de 2026. Esta release de epoch 50 es explícitamente interina, publicada mientras el entrenamiento continúa hasta al menos 100 épocas.

Su relevancia es acotada: se dirige a investigadores que trabajan con ensayos de placas de *Toxoplasma* y necesitan un modelo de segmentación afinado con un protocolo de preprocesado y evaluación concreto. El repositorio ocupa 1,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (checkpoint nativo de Cellpose, inicializado desde `cpsam_v2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; ventanas de 256x256 px) |
| Tipos de cuantizacion | no disponible (se indica `use_bfloat16=False` en inferencia) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Cellpose (`weights/cpsam_plaque_v8_e50`), compatible con `cellpose.models.CellposeModel` |

## Arquitectura y entrenamiento

El modelo es un checkpoint Cellpose-SAM, es decir, la arquitectura de segmentación de Cellpose en su variante SAM, inicializada desde los pesos preentrenados genéricos `cpsam_v2`. No se trata de un transformer de lenguaje ni de un modelo multimodal; su entrada son imágenes de microscopía y su salida son máscaras de instancias (placas).

El entrenamiento usó 810 recortes curados de entrenamiento, de los que se extrajeron 51.192 ventanas solapadas de 256x256 píxeles con stride 192. Cada época utilizó todas las ventanas y aplicó aumento de datos D4 sobre la imagen completa (las ocho simetrías del grupo diedral). La receta completa, versiones de software e historial están en el directorio `training/` del repositorio. No se especifica el número de tokens ni composición de dataset en el sentido de los LLM, ni se menciona RLHF/DPO. El checkpoint corresponde a la época 50 de un entrenamiento que continúa hasta al menos 100 épocas.

El protocolo de inferencia es parte integral del modelo: redimensionar cada pocillo a 1500 px de lado mayor (manteniendo aspecto, sin límite de ampliación), normalizar a los percentiles 1 y 99, y llamar a `eval` con `channel_axis=0`, `normalize=False`, `diameter=None`, `batch_size=8`, `bsize=256`, `tile_overlap=0.1`, `min_size=0`, `max_size_fraction=0.4`, `cellprob_threshold=0.0`, `flow_threshold=0.4` y `niter=max(200, ceil(200*resize_ratio))`.

## Capacidades

- Segmentación de instancias de placas de *Toxoplasma gondii* en imágenes de microscopía.
- Segmentación de objetos con umbral de IoU >= 0.5 sobre píxeles originales.
- Procesamiento por ventanas solapadas de 256x256 con stride 192 para imágenes de mayor tamaño.
- Aumento D4 durante el entrenamiento (no en inferencia).
- Integración con la librería Cellpose mediante `cellpose.models.CellposeModel`.
- Uso dentro del flujo spaCR como clave de zoo `toxoplasma_plaque_v8` (alias `toxoplasma_plaque_v7`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto ni audio.

## Casos de uso

- Cuantificación de ensayos de placas de *Toxoplasma*: el modelo segmenta las placas en imágenes de microscopía y permite contar y medir áreas de placa por pocillo, sustituyendo el conteo manual.
- Análisis de citotoxicidad o inhibición de crecimiento: al medir el área de placa segmentada por condición, se puede estimar el efecto de fármacos o anticuerpos sobre la formación de placas.
- Cribado de alto rendimiento en placas multi-pocillo: el protocolo de redimensionado a 1500 px y el procesamiento por ventanas permiten aplicar el modelo a imágenes de pocillos completos de forma sistemática.
- Control de calidad de imágenes de microscopía: la comparación entre máscaras predichas y esperadas ayuda a detectar imágenes mal enfocadas o con artefactos.
- Reproducibilidad de pipelines de investigación: al publicarse la receta, versiones de software e historial en `training/`, otros grupos pueden replicar el entrenamiento y la inferencia.
- Punto de partida para afinado en otros patógenos o ensayos de placa: al ser un checkpoint Cellpose-SAM, puede reentrenarse con nuevos recortes curados siguiendo el mismo protocolo.
- Integración en spaCR: los usuarios de ese flujo pueden seleccionar el modelo por su clave de zoo sin reconfigurar el pipeline.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 101 recortes de test (IoU de objeto >= 0.5, píxeles originales). Los umbrales se eligieron sobre 102 recortes de validación; el test solo se usó para reportar.

| Modelo | F1 | Precision | Recall |
|---|---|---|---|
| Toxoplasma Plaque V8 (epoch 50) | 0.6677 | 0.7537 | 0.5994 |
| `cpsam_v2` vanilla (umbrales propios de validación) | 0.1999 | no disponible | no disponible |

El autor advierte que los 101 recortes de test ya se habían reportado para un intento anterior de V8 y no constituyen un test externo ni prospectivo nuevo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 1,2 GB, lo que da una cota inferior orientativa del espacio de pesos, pero no se especifica el consumo en GPU.
- GPU recomendadas: no disponible. El autor no indica GPU concretas.
- Compatibilidad con GPU de consumo: no confirmada. El uso de `batch_size=8` y `bsize=256` sugiere que puede ejecutarse en GPU de gama media, pero no hay datos que lo confirmen.
- Opciones de despliegue: librería Cellpose (`cellpose.models.CellposeModel`), con `use_bfloat16=False`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Toxoplasma Plaque V8 (epoch 50) | Cellpose-SAM afinado | no disponible | ventanas 256x256 | 0.6677 | no disponible | Hugging Face |
| `cpsam_v2` vanilla | Cellpose-SAM genérico | no disponible | ventanas 256x256 | 0.1999 | no disponible | pesos preentrenados referenciados |
| Toxoplasma Plaque V9 (epoch 100) | Cellpose-SAM afinado | no disponible | ventanas 256x256 | no disponible | no disponible | modelo por defecto de spaCR desde 2026-11-10 |

No se dispone de comparación con otras familias de segmentación (por ejemplo, SAM, Mask R-CNN o U-Net) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint interino (epoch 50) de un entrenamiento que continúa; su sucesor V9 (epoch 100) es el modelo por defecto en spaCR, por lo que V8 puede quedar obsoleto.
- Los 101 recortes de test ya se habían usado para reportar un intento anterior de V8; no son un test externo ni prospectivo, lo que limita la validez de las métricas como estimación de generalización.
- El modelo depende de un protocolo de preprocesado e inferencia muy específico (redimensionado a 1500 px, normalización por percentiles, parámetros de `eval`); usarlo con otra configuración puede degradar los resultados de forma significativa.
- No se distribuyen imágenes privadas, máscaras ni estado del optimizador, lo que impide reproducir el entrenamiento completo desde cero.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a un modelo de segmentación de imágenes; el riesgo principal es la segmentación incorrecta de placas en imágenes fuera de la distribución de entrenamiento.
- No hay datos de robustez frente a variaciones de microscopio, tinción o condiciones de cultivo distintas de las del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-plaque-segmentation-cpsam-v8-e50
- Receta, versiones de software e historial de entrenamiento: directorio `training/` del repositorio
- Figuras de métricas: `cards/page1.png`, `cards/page2.png`, `cards/page3.png`, `cards/page4.png` en el repositorio
- Cellpose (librería): no disponible en la información proporcionada
- Paper de Cellpose-SAM: no disponible en la información proporcionada
- Repositorio o demo de spaCR: no disponible en la información proporcionada
