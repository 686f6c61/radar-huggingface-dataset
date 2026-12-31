# beatapi/wan2.2-i2v-14b-4step-distill-lora

## Resumen
Este repositorio de Hugging Face contiene un paquete de LoRA de destilación para el modelo de imagen a vídeo `Wan-AI/Wan2.2-I2V-A14B`. Lo publica el usuario `beatapi` y se compone de dos adaptadores LoRA de rango 64, uno para el experto de ruido alto y otro para el de ruido bajo de la arquitectura MoE del modelo base, empaquetados en precisión BF16 con verificación SHA-256. El objetivo declarado es reducir la inferencia de imagen a vídeo a 4 pasos totales (2 de ruido alto y 2 de ruido bajo), frente a los 20 pasos habituales de Wan 2.2 I2V, lo que se traduce en una aceleración declarada de hasta 5x.

El paquete se distribuye junto a un flujo de trabajo de ComfyUI de 26 nodos (`workflow_comfyui.json`) que preconfigura los dos LoRA, el sampler y los parámetros recomendados. Por las fechas de creación y actualización (31 de diciembre de 2026), el repositorio es muy reciente y no presenta descargas ni likes. El repositorio ocupa 1,4 GB y la licencia declarada es Apache-2.0. Según la propia model card, los pesos del LoRA son un reempaquetado realizado por BeatAPI de los originales de LightX2V (`lightx2v/Wan2.2-Distill-Loras`).

La relevancia de este tipo de adaptador radica en que permite generar clips de vídeo de ~5 segundos (81 fotogramas a 16 fps) en resoluciones de 832x480 o 1280x720 con muy pocos pasos de muestreo y con CFG desactivado (1.0), lo que reduce drásticamente el coste computacional frente al modelo base sin destilar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelo base de difusion imagen a video Wan 2.2 I2V con arquitectura MoE (expertos de ruido alto y ruido bajo) |
| Parametros totales | No disponible para el modelo base; los LoRA suman 3.249 tensores en total |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo generativo de video, no de texto) |
| Tipos de cuantizacion | BF16 (pesos proporcionados); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles (modelo de video; los prompts se muestran en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); incluye `workflow_comfyui.json` |
| Rango del LoRA | 64 |
| Tamanos de fichero | `wan2.2_i2v_A14b_high_noise_lora_rank64_lightx2v_4step_1022.safetensors`: 605,25 MB (1.500 tensores); `wan2.2_i2v_A14b_low_noise_lora_rank64_lightx2v_4step_1022.safetensors`: 705,22 MB (1.749 tensores) |
| Pasos de inferencia recomendados | 4 (2 de ruido alto + 2 de ruido bajo), CFG 1.0 |
| Sampler recomendado | euler, simple, Shift 5.0 |
| Modelo base | Wan-AI/Wan2.2-I2V-A14B |

## Arquitectura y entrenamiento
Los ficheros distribuidos no son un modelo completo, sino dos adaptadores LoRA de rango 64 de tipo destilación, cada uno alineado con uno de los dos expertos (ruido alto y ruido bajo) de la arquitectura MoE del modelo base Wan 2.2 I2V de 14B. La destilación procede de los pesos `lightx2v/Wan.2.2-Distill-Loras`, reempaquetados por BeatAPI con verificación SHA-256 y el flujo de trabajo de ComfyUI incluido. No se documentan en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se empleó RLHF o DPO.

La innovación principal es la reducción del número de pasos de muestreo: los LoRA destilados permiten operar con 4 pasos totales y CFG 1.0 (guidance desactivado), lo que elimina la ejecución de dos pasadas por paso propias del classifier-free guidance. La model card recomienda una fuerza de LoRA de 1.0 en ambos adaptadores, o bien 0.85-1.0 en el de ruido alto para obtener mayor diversidad de movimiento. No se especifica si el modelo emplea decodificación especulativa ni técnicas de atención lineal.

## Capacidades
- Generación de vídeo a partir de una imagen (image-to-video) mediante el modelo base Wan 2.2 I2V de 14B.
- Aceleración de la inferencia a 4 pasos totales con una velocidad declarada de hasta 5x frente a los 20 pasos estándar.
- Generación de clips de 81 fotogramas a 16 fps (aproximadamente 5 segundos) en resoluciones de 832x480 o 1280x720.
- Ejecución con CFG a 1.0 (sin classifier-free guidance), reduciendo el coste por paso.
- Integración directa en ComfyUI mediante un flujo de trabajo de 26 nodos preconfigurado.
- Compatibilidad con la librería diffusers (etiqueta `diffusers`).
- Preservación declarada de dinámica de movimiento nítida y coherencia de iluminación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe.

## Casos de uso
- Generación rápida de prototipos de vídeo publicitario: con 4 pasos y CFG 1.0 se pueden iterar varias versiones de un plano (por ejemplo, revelado de producto) en minutos, útil para maquetas de campaña antes de renderizar la versión final.
- Control de movimiento en rodajes virtuales: a partir de una imagen fija (un vehículo, un paisaje, un objeto), el LoRA genera clips de 5 segundos con movimiento de cámara controlado por prompt, como planos de dron o travelling, para previsualización de storyboard.
- Contenido para redes sociales a partir de una fotografía: convertir una imagen de producto o de un paisaje en un clip vertical u horizontal de 5 segundos 16 fps (832x480 o 1280x720) sin requerir infraestructura de renderizado pesada.
- Pipeline de creación de vídeo en ComfyUI: el flujo de 26 nodos permite encadenar este LoRA con otros nodos de postprocesado o interpolación, útil para equipos que ya trabajan en ese ecosistema.
- Demostraciones interactivas y aplicaciones web: al reducirse a 4 pasos, la latencia por generación baja lo suficiente como para ofrecer generación de vídeo bajo demanda en herramientas con cuota de tiempo de GPU.
- Investigación sobre destilación de modelos de difusión: el paquete sirve como referencia reproducible para estudiar la aplicación de LoRA de destilación de rango 64 sobre arquitecturas MoE de dos expertos.
- Automatización de marketing dinámico: generar variantes de un mismo plano a partir de plantillas de imagen y prompts, con fuerza de LoRA ajustable (0.85-1.0 en ruido alto) para modular la variabilidad del movimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card solo declara una aceleración de hasta 5x frente al modelo no destilado de 20 pasos y proporciona tres prompts de ejemplo, pero sin métricas cuantitativas de calidad (FVD, CLIP, etc.) ni comparaciones numéricas.

## Requisitos de hardware
- VRAM estimada del modelo base Wan 2.2 I2V 14B: no disponible en la información proporcionada. Al ser un modelo de 14.000 millones de parámetros en BF16, se requeriría en torno a 28 GB solo para pesos, más estado de activaciones y caché, por lo que no cabe en GPUs de consumo sin cuantización o descarga a memoria del sistema.
- Los dos LoRA suman aproximadamente 1,3 GB en BF16 y se cargan sobre el modelo base, por lo que no añaden requisitos significativos de VRAM por sí mismos.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del base (14B BF16) cabe esperar GPUs de datacenter (A100 40/80 GB, H100) o configuraciones multi-GPU, pero el autor no lo especifica.
- GPU de consumo: no disponible; la model card sugiere alternativamente usar una API en la nube (BeatAPI) cuando no se disponga de GPU local para el modelo de 14B con doble experto.
- Opciones de despliegue: ComfyUI (flujo de trabajo incluido), diffusers y, según los tags, compatibilidad con la etiqueta `comfyui`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no se proporcionan cifras absolutas; solo la aceleración relativa de hasta 5x frente a 20 pasos.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Pasos de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beatapi/wan2.2-i2v-14b-4step-distill-lora | LoRA destilación sobre Wan 2.2 I2V 14B | No disponible (base 14B); LoRA ~1,3 GB | 4 (2+2) | Apache-2.0 | Hugging Face (repo reciente, 0 descargas) |
| lightx2v/Wan.2.2-Distill-Loras | LoRA destilación originales | No disponible | 4 (origen de este paquete) | No disponible | Hugging Face (referenciado en la model card) |
| Wan-AI/Wan2.2-I2V-A14B | Modelo base imagen a vídeo | 14B | 20 (estándar) | No disponible en la información | Hugging Face (modelo base) |

La información disponible no permite comparar rendimiento numérico con otros adaptadores de destilación de vídeo (por ejemplo, variantes para Wan 2.1 u otros modelos como HunyuanVideo), por lo que esos datos se consideran no disponibles.

## Limitaciones y advertencias
- No se documentan sesgos conocidos en la información disponible; el modelo base puede heredar sesgos propios de sus datos de entrenamiento, no detallados.
- Riesgo de alucinación visual: como modelo generativo de vídeo, puede producir artefactos, incoherencias temporales o movimientos no fieles a la imagen de partida, especialmente al operar con solo 4 pasos.
- Restricción práctica: el LoRA está diseñado específicamente para el modelo base `Wan-AI/Wan2.2-I2V-A14B`; no es intercambiable con otras variantes de Wan 2.2 ni de otros modelos sin verificación.
- Al ser un LoRA de destilación con CFG 1.0, el seguimiento del prompt depende en gran medida del texto y la fuerza del LoRA; el autor recomienda 0.85-1.0 en el experto de ruido alto para mayor diversidad, lo que implica un compromiso calidad-variabilidad.
- Licencia Apache-2.0 declarada en el repositorio, pero la model card indica que los pesos son un reempaquetado de los originales de LightX2V; conviene verificar la licencia de esos pesos originales antes de uso comercial en producción.
- Los ejemplos de prompt están en inglés; no hay evidencia de rendimiento multilingüe en la información disponible.
- Repositorio sin descargas ni likes y con fechas muy recientes; no hay evidencia de validación por parte de la comunidad ni de mantenimiento continuado.
- La model card incluye enlaces y código de ejemplo a la API comercial de BeatAPI; conviene revisar términos y costes de dicha API antes de integrarla en producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/beatapi/wan2.2-i2v-14b-4step-distill-lora
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Pesos LoRA originales de LightX2V (referenciados): https://huggingface.co/lightx2v/Wan.2.2-Distill-Loras
- API BeatAPI Wan 3.0: https://beatapi.io/wan-3-0-api
- API BeatAPI Seedance 2.6: https://beatapi.io/seedance-2.6-api
- Panel de claves de BeatAPI: https://beatapi.io/dashboard/apikeys
