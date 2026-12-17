# jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-mix90new10old-groot-step120000

## Resumen

Este repositorio contiene un checkpoint de ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario jongbob1918 bajo el identificador `ai_worker-green_tea_bottle_pick-real_camera_cali-mix90new10old-groot-step120000`. Se trata de un modelo de politica visuomotora (vision-language-action, VLA) especializado en la tarea de recoger una botella de te verde, entrenado sobre una mezcla de dos datasets de simulacion: uno de camara calibrada con 557 episodios al 90% de peso de muestreo y otro previo (Task656 CenterPose) con 319 episodios al 10%.

El modelo parte de los pesos base de NVIDIA GR00T-N1.7-3B (3.144.016.000 parametros segun los metadatos del Hub) y solo ajusta el proyector y el modelo de difusion, manteniendo congelados los backbones visual y de lenguaje. El checkpoint exportado corresponde al paso 120.000 de un objetivo de 150.000 pasos de optimizacion, con batch 8 y precision BF16.

Su relevancia es acotada: es un experimento de ajuste de politica robotica en simulacion, no evaluado todavia ni en simulacion ni en robot fisico, con 0 descargas y 0 likes en el momento de la consulta. Resulta util como referencia tecnica de como se compone una mezcla de datasets en el ecosistema GR00T y de los requisitos de preprocesado asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de NVIDIA GR00T-N1.7-3B; proyector y modelo de difusion ajustados, backbones visual y de lenguaje congelados |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (tamano del repo: 9.5 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica de tipo VLA que combina un backbone de lenguaje/vision con un modulo de accion basado en difusion. En este ajuste concreto solo se entrenan el proyector y el modelo de difusion; los backbones visual y de lenguaje permanecen congelados. El entrenamiento se realizo con batch 8 en BF16, con un objetivo de 150.000 pasos de optimizacion y checkpoints retenidos en 100.000, 120.000 y 150.000; este export corresponde al paso 120.000.

La mezcla de datos usa `SingleDatasetConfig` y `ShardedMixtureDataset` de la implementacion upstream: el dataset de camara calibrada actual (557 episodios) con peso de muestreo 0.9 y el dataset antiguo Task656 CenterPose (319 episodios) con peso 0.1. El 9:1 es un peso probabilistico de muestreo, no una division exacta por batch. Todos los episodios estan disponibles. El ajuste parte independientemente de los pesos base de NVIDIA, no del modelo ajustado solo con datos actuales. La etiqueta `real_camera_cali` indica que las camaras y la apariencia de simulacion se ajustaron contra fotografias reales de referencia; los datos de entrenamiento son grabaciones de simulacion. El yaw de la botella en el dataset nuevo se corrigio. El preprocesado incluye letterbox corregido por camara, recorte aleatorio fraccional de 0.95 y color jitter durante el entrenamiento, y recorte central por vista sin color jitter en inferencia. Las imagenes de muneca ya incluyen su rotacion fija.

## Capacidades

- Generacion de acciones roboticas (politica visuomotora) para la tarea de recoger una botella de te verde.
- Entrada multimodal con tres vistas de camara: `cam_left_head`, `cam_left_wrist` y `cam_right_wrist`.
- Control condicionado por instruccion en lenguaje a traves del backbone de lenguaje de GR00T (no se detalla el conjunto de idiomas).
- Soporte de mapeo de embodiment (embodiment mapping) incluido en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento; el modelo esta orientado exclusivamente a robotica.

## Casos de uso

- Recogida de objetos en simulacion: el modelo ejecuta la politica de agarre de una botella de te verde sobre las tres vistas de camara configuradas, util para validar pipelines de entrenamiento antes de pasar a robot fisico.
- Generacion de datos sinteticos y aumento de dataset: al estar entrenado sobre mezclas de simulacion con apariencia calibrada contra fotos reales, sirve para estudiar tecnicas de domain randomization (color jitter, recortes) en tareas de manipulacion.
- Investigacion en mezclas de datasets: el checkpoint documenta una mezcla 90/10 con pesos probabilisticos, por lo que es un caso de estudio para analizar el efecto de combinar datasets nuevos y antiguos en el ajuste de politicas VLA.
- Base para ajustes posteriores: al incluir configuracion de entrenamiento, estadisticas de normalizacion y mapeo de embodiment, puede reutilizarse como punto de partida para nuevas tareas de picking con el mismo robot y camaras.
- Benchmarking interno de checkpoints: al existir checkpoints en los pasos 100.000, 120.000 y 150.000, permite comparar la evolucion de la politica a lo largo del entrenamiento en simulacion.
- Integracion en pipelines de robotica con GR00T: el repositorio incluye `inference_preprocessing.yaml` y ajustes de procesador, lo que facilita probar el checkpoint dentro del ecosistema de inferencia de NVIDIA GR00T.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado todavia ni en simulacion ni en el robot fisico, y que la evaluacion del modelo entrenado solo con datos actuales no aplica a este checkpoint de datos mezclados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 9.5 GB en safetensors, lo que da una referencia del orden de magnitud para cargar los pesos en BF16 (mas overhead de activaciones y del procesador Cosmos-Reason2-2B requerido).
- GPU recomendadas: no disponible; por el tamano (3.144 millones de parametros) y el uso de BF16, se requiere una GPU con memoria suficiente para cargar los pesos y el procesador asociado, pero no se documentan modelos concretos.
- Cabe en GPU consumer: no disponible; no se confirma compatibilidad con RTX 4090 ni similares.
- Opciones de despliegue: no se detallan frameworks de serving (vLLM, llama.cpp, Ollama, TGI); el despliegue se realiza mediante el stack de inferencia de NVIDIA GR00T con el `inference_preprocessing.yaml` y los ajustes de procesador guardados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T-N1.7-3B fine-tune) | 3.144.016.000 | no disponible | no evaluado | nvidia-open-model-license | publico en Hugging Face, 0 descargas |
| NVIDIA GR00T-N1.7-3B (base) | 3.144.016.000 (mismo base) | no disponible | no disponible | nvidia-open-model-license | publico en Hugging Face |
| Otros VLA de robotica (p. ej. familia OpenVLA, pi0) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a la relacion de dependencia con el modelo base de NVIDIA.

## Limitaciones y advertencias

- El modelo no ha sido evaluado ni en simulacion ni en robot fisico; no hay evidencia publicada de su rendimiento real.
- Entrenado exclusivamente con datos de simulacion (aunque con camaras y apariencia calibradas contra fotos reales), por lo que el gap sim-to-real no esta cuantificado.
- Especifico de una unica tarea (recoger una botella de te verde) y de una configuracion concreta de robot y camaras; no es un modelo generalista.
- Requiere el `inference_preprocessing.yaml` junto al checkpoint y los ajustes de procesador guardados; usar otra configuracion puede degradar el comportamiento.
- Requiere ademas los assets del tokenizer/procesador de Cosmos-Reason2-2B.
- Los identificadores de dataset portables en `training_config.yaml` deben sustituirse por rutas locales descargadas para reproducir el entrenamiento.
- La licencia `nvidia-open-model-license` impone condiciones de uso comercial que deben revisarse (se incluyen LICENSE y NOTICE de NVIDIA); el Hub la etiqueta como "other".
- El estado del optimizador se conserva localmente y no se incluye en el export.
- Riesgo de alucinacion y sesgos: no disponible (modelo de accion robotica, no de generacion de texto abierto).

## Enlaces

- Hugging Face: https://huggingface.co/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-mix90new10old-groot-step120000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset camara calibrada: https://huggingface.co/datasets/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali
- Dataset Task656 CenterPose: https://huggingface.co/datasets/jongbob1918/cyclo-lerobot-task656-centerpose-15fps
