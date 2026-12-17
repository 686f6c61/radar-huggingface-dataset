# jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-mix90new10old-groot-step100000

## Resumen

Checkpoint de ajuste fino del modelo de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario jongbob1918 bajo el identificador `ai_worker-green_tea_bottle_pick-real_camera_cali-mix90new10old-groot-step100000`. Se trata de un modelo de politica visuomotora (vision-language-action) entrenado para la tarea concreta de recoger una botella de te verde, a partir de datos de simulacion con camaras y apariencia calibradas contra fotografias reales de referencia. El checkpoint corresponde al paso 100.000 de un objetivo de 150.000 pasos de optimizacion.

El entrenamiento mezcla dos datasets propios del autor: el dataset actual de camara calibrada (557 episodios) con peso de muestreo 0,9 y el antiguo dataset Task656 CenterPose (319 episodios) con peso 0,1. El modelo parte de los pesos base de NVIDIA, no de un ajuste previo solo con datos nuevos, y solo se han ajustado el proyector y el modelo de difusion, manteniendo congelados los backbones visual y de lenguaje. Es relevante como ejemplo de flujo de ajuste fino de politicas robóticas sobre GR00T con mezcla de datos y configuracion de preprocesado por camara, aunque todavia no ha sido evaluado ni en simulacion ni en robot fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo vision-language-action con proyector y cabeza de difusion; backbones visual y de lenguaje congelados) |
| Parametros totales | 3.144.016.000 (3,14 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el modelo es de robotica; el tokenizer/processor proviene de Cosmos-Reason2-2B) |
| Licencia | nvidia-open-model-license (campo `license: other` en la model card) |
| Formato de pesos | safetensors (tamano del repo: 9,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GR00T-N1.7-3B de NVIDIA: un sistema vision-language-action que combina backbones visual y de lenguaje congelados, un proyector entrenable y una cabeza de difusion para generar acciones. En este ajuste fino solo se actualizan el proyector y el modelo de difusion. Las entradas son tres camaras: `cam_left_head`, `cam_left_wrist` y `cam_right_wrist`.

El entrenamiento usa batch 8 en BF16 con mezcla probabilistica de datasets (0,9 para el dataset de camara calibrada de 557 episodios y 0,1 para el dataset Task656 CenterPose de 319 episodios), mediante `SingleDatasetConfig` y `ShardedMixtureDataset` de NVIDIA. El preprocesado aplica letterbox corregido por camara, recorte aleatorio fraccional de 0,95 y color jitter durante el entrenamiento; en inferencia se usa recorte central por vista sin color jitter. Los datos de entrenamiento son grabaciones de simulacion con camaras y apariencia ajustadas a fotografias reales; el yaw de la botella se fijo en el dataset nuevo. Se incluyen pesos de inferencia, processor, estadisticas de normalizacion, mapeo de embodiment y configuracion de entrenamiento; el estado del optimizador se conserva localmente.

## Capacidades

- Generacion de acciones robóticas para la tarea de recoger una botella de te verde a partir de observaciones de tres camaras.
- Procesamiento multimodal vision-lenguaje-accion con el tokenizer y processor de Cosmos-Reason2-2B.
- Preprocesado especifico por camara con configuracion `inference_preprocessing.yaml` y ajustes de processor guardados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio adicionales: no disponible (solo vision como entrada de politica).

## Casos de uso

- Recogida de botellas en simulacion: el checkpoint esta entrenado para la tarea concreta de pick de botella de te verde y puede usarse para reproducir la politica en el entorno de simulacion con las tres camaras configuradas.
- Evaluacion de mezcla de datos: sirve para comparar el efecto de mezclar 90 % datos nuevos y 10 % antiguos frente a un ajuste solo con datos nuevos, dado que parte de los pesos base de NVIDIA.
- Calibracion de camaras de simulacion: el flujo de letterbox y recorte central por vista permite validar pipelines de preprocesado de imagen antes de pasar a robot real.
- Base para ajuste adicional: al incluir processor, estadisticas de normalizacion y configuracion de entrenamiento, puede reutilizarse como punto de partida para nuevas tareas de manipulacion.
- Integracion en pipelines de robotica con GR00T: el mapeo de embodiment incluido facilita el despliegue con la configuracion de modalidades de robot suministrada.
- Referencia de reproducibilidad: el checkpoint documenta snapshot de origen (workspace 49f6d31 / NVIDIA 83485ee4) y pasos de optimizacion, util para auditar experimentos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado ni en simulacion ni en robot fisico, y que la evaluacion del modelo solo con datos nuevos no aplica a este checkpoint mezclado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 3,14 B parametros en BF16 el peso ronda los 6,3 GB, pero el autor no documenta requisitos.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI; el modelo usa pipeline de robotica GR00T con processor y `inference_preprocessing.yaml`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T-N1.7-3B fine-tune, step 100000) | 3,14 B | no disponible | sin evaluar | nvidia-open-model-license | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | no disponible en la informacion | no disponible | no disponible | nvidia-open-model-license | Hugging Face (modelo base) |
| Otros fine-tunes de GR00T | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone como referencia directa del modelo base NVIDIA GR00T-N1.7-3B; no hay datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido evaluado ni en simulacion ni en robot fisico; su rendimiento real es desconocido.
- Entrenado exclusivamente con datos de simulacion (camaras y apariencia calibradas contra fotos reales), por lo que puede presentar brecha de dominio en robot real.
- Especifico de una unica tarea (recoger botella de te verde); no es un modelo generalista.
- La mezcla 9:1 es un peso de muestreo probabilistico, no un reparto exacto por lote.
- Requiere el archivo `inference_preprocessing.yaml` junto al checkpoint y los ajustes de processor guardados; ignorarlos puede degradar la inferencia.
- Requiere los assets de tokenizer/processor de Cosmos-Reason2-2B.
- Los identificadores de dataset portables en `training_config.yaml` deben sustituirse por rutas locales descargadas.
- Licencia nvidia-open-model-license: revisar terminos antes de uso comercial.
- El estado del optimizador no se incluye en el repo (se conserva localmente).
- Sesgos conocidos y riesgo de alucinacion: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-mix90new10old-groot-step100000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset actual: https://huggingface.co/datasets/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali
- Dataset antiguo: https://huggingface.co/datasets/jongbob1918/cyclo-lerobot-task656-centerpose-15fps
- Licencia NVIDIA Open Model License: incluida en el repositorio (LICENSE)
