# jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-mix90new10old-groot-step150000

## Resumen

Checkpoint de ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario jongbob1918 bajo el identificador `ai_worker-green_tea_bottle_pick-real_camera_cali-mix90new10old-groot-step150000`. La tarea concreta es la recogida de una botella de té verde (green tea bottle pick) mediante un manipulador robótico, entrenado sobre una mezcla de dos datasets de simulación: uno de cámara calibrada contra fotografías reales (557 episodios, peso 0,9) y otro heredado de Task656 CenterPose (319 episodios, peso 0,1).

El modelo parte de los pesos base de NVIDIA de forma independiente (no del modelo ajustado solo con el dataset nuevo) y entrena únicamente el proyector y el modelo de difusión, manteniendo congelados los backbones visual y de lenguaje. El export corresponde al paso 150.000 de un objetivo de 150.000 pasos de optimización, con batch 8 en BF16. Es relevante como ejemplo de flujo de trabajo de fine-tuning de GR00T para tareas de manipulación específicas con mezcla de datos y calibración de cámara simulada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo fundacional de robótica con backbone visual/lenguaje congelado y modelo de difusión + proyector entrenables) |
| Parametros totales | 3.144.016.000 (3,14 B según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en BF16) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GR00T N1.7 de NVIDIA: un backbone de visión y lenguaje congelado (se requiere el tokenizador y procesador de Cosmos-Reason2-2B) junto con un proyector y un modelo de difusión que sí se ajustan durante el fine-tuning. Las entradas son tres vistas de cámara: `cam_left_head`, `cam_left_wrist` y `cam_right_wrist`, con preprocesado de letterbox corregido por cámara, recorte aleatorio fraccional de 0,95 y color jitter durante el entrenamiento; en inferencia se aplica un recorte central por vista sin color jitter. Las imágenes de muñeca ya incluyen su rotación fija.

El entrenamiento usa una mezcla nativa de datasets GR00T con pesos de muestreo probabilísticos 0,9/0,1 entre el dataset de cámara calibrada y el dataset heredado Task656 CenterPose (no es una división exacta por batch). Se entrenó con batch 8 en BF16 durante 150.000 pasos de optimización, con checkpoints retenidos en 100.000, 120.000 y 150.000 (este export es el de 150.000). La configuración usa `SingleDatasetConfig` y `ShardedMixtureDataset` de upstream; los identificadores portables de dataset en `training_config.yaml` deben sustituirse por rutas locales descargadas. El estado del optimizador se conserva localmente y no se incluye en el export.

## Capacidades

- Política de manipulación robótica para la tarea concreta de recoger una botella de té verde a partir de tres vistas de cámara.
- Consumo de observaciones multimodales de cámara (cabeza y dos muñecas) con preprocesado específico por vista.
- Generación de acciones mediante el componente de difusión ajustado.
- Integración con el ecosistema GR00T (configuración de modalidades de robot, mapeo de embodiment, estadísticas de normalización incluidas).
- Soporte de inferencia con el procesador y las estadísticas guardadas junto al checkpoint (`inference_preprocessing.yaml`).
- Capacidades multilingües: no disponibles (no se documentan).
- No se documenta soporte de tool calling, agentes ni modos de razonamiento; es un modelo de política robótica, no un LLM conversacional.

## Casos de uso

- Recogida de objetos en simulación: el modelo actúa como política entrenada para la tarea de green tea bottle pick en entornos simulados con cámaras calibradas, usando las tres vistas como observación.
- Evaluación de pipelines de fine-tuning GR00T: sirve como referencia de un flujo completo (mezcla de datasets, pesos de muestreo, congelación de backbones, checkpoints intermedios) para reproducir el entrenamiento de políticas en otras tareas.
- Transferencia sim-a-real en laboratorio: al calibrar las cámaras simuladas contra fotografías reales (`real_camera_cali`), el checkpoint es candidato para pruebas de transferencia a un robot físico, aunque aún no se ha evaluado en el robot real.
- Investigación en mezcla de datos: permite estudiar el efecto de combinar un dataset nuevo con uno heredado (9:1) frente a entrenar solo con el nuevo, ya que el modelo parte de los pesos base de NVIDIA y no del ajuste solo con datos nuevos.
- Benchmarking interno de políticas robóticas: como checkpoint de paso 150.000 frente a los de 100.000 y 120.000 para analizar la curva de aprendizaje en la tarea.
- Base para ajustes posteriores: al incluir configuración de entrenamiento, estadísticas de normalización y mapeo de embodiment, puede reutilizarse como punto de partida para fine-tuning en tareas de manipulación relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo aún no se ha evaluado ni en simulación ni en el robot físico, y que la evaluación del modelo entrenado solo con datos nuevos no aplica a este checkpoint de datos mezclados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,14 B de parámetros en BF16 el peso ronda los 6,3 GB, y el tamaño del repositorio es de 9,5 GB (incluye pesos, procesador y configuración). A ello hay que sumar el backbone Cosmos-Reason2-2B requerido y los búferes de las tres cámaras.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por tamaño de pesos sería plausible en GPUs con 16-24 GB, pero no hay confirmación en la documentación.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); el despliegue esperado es mediante el stack GR00T con el procesador y `inference_preprocessing.yaml` incluidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T-N1.7-3B fine-tune, step 150000) | 3,14 B | no disponible | Pick de botella de té verde (simulación) | nvidia-open-model-license | Hugging Face (0 descargas, 0 likes) |
| nvidia/GR00T-N1.7-3B (base) | 3,14 B (mismo backbone) | no disponible | Modelo fundacional de robótica general | nvidia-open-model-license | Hugging Face (oficial NVIDIA) |
| Checkpoint "current-only" del mismo autor (referenciado en la model card) | 3,14 B | no disponible | Misma tarea, solo dataset nuevo | nvidia-open-model-license | No enlazado en la información disponible |

La comparativa se limita al modelo base y al checkpoint solo-con-datos-nuevos mencionado en la model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sin evaluación: el modelo no se ha evaluado ni en simulación ni en el robot físico; no hay evidencia publicada de su rendimiento en la tarea.
- Datos de entrenamiento simulados: aunque las cámaras y la apariencia se calibraron contra fotografías reales, los datos son grabaciones de simulación, lo que puede limitar la transferencia a entornos reales.
- Mezcla probabilística: la proporción 9:1 es un peso de muestreo, no una división exacta por batch; el comportamiento efectivo puede variar entre lotes.
- Dependencias de inferencia: requiere mantener `inference_preprocessing.yaml` junto al checkpoint, usar los ajustes guardados del procesador y disponer de los assets del tokenizador/procesador de Cosmos-Reason2-2B; también hay que sustituir los identificadores portables de dataset por rutas locales en `training_config.yaml`.
- Configuración de modalidades: debe usarse la configuración de modalidades de robot suministrada; no es un modelo de propósito general.
- Licencia: nvidia-open-model-license (etiquetada como "other" en el Hub); deben revisarse los términos de la licencia de NVIDIA y los ficheros LICENSE y NOTICE incluidos antes de uso comercial.
- Sesgos y alucinación: no documentados; al ser una política robótica, el riesgo relevante es de fallo de manipulación más que de alucinación textual.
- Idiomas: no disponibles; el modelo no está orientado a tareas de lenguaje.
- Estado del optimizador: no se incluye en el export (retenido localmente), por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-mix90new10old-groot-step150000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset principal: https://huggingface.co/datasets/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali
- Dataset secundario: https://huggingface.co/datasets/jongbob1918/cyclo-lerobot-task656-centerpose-15fps
