# hshiKoi/hsMuse-models

## Resumen

hsMuse Models es un repositorio de pesos y runtime de un modelo de vision-lenguaje (VLM) empaquetado específicamente para la aplicación de escritorio hsMuse V2.2+, una herramienta local de generación de prompts para modelos de difusión y etiquetado de datasets de entrenamiento LoRA. Los pesos reales del modelo son una cuantización Q4_K_M en formato GGUF de JoyCaption Beta One (arquitectura LLaVA), desarrollado por fancyfeast, que el autor del repositorio redistribuye junto con un servidor llama.cpp compilado con backend Vulkan para Windows x64.

El modelo resuelve el problema del etiquetado automático de imágenes con descripciones en lenguaje natural en inglés de alta fidelidad, orientado a la creación de datasets de captioning para fine-tuning de modelos de difusión y LoRA. El repositorio tiene 8.030.261.312 parámetros en los pesos safetensors de referencia y ocupa 5,8 GB en total, incluyendo el ejecutable del servidor Vulkan (~45 MB), el peso principal cuantizado (~5,0 GB) y el proyector visual en F16 (~800 MB).

Es relevante ahora porque ofrece una vía de despliegue sin dependencias de PyTorch ni CUDA, con soporte para GPU NVIDIA, AMD e Intel, lo que reduce la barrera de entrada para flujos de trabajo de captioning en hardware de consumo. La licencia es "other" y requiere consultar los términos del modelo upstream JoyCaption.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (vision encoder + proyector + LLM), empaquetado para llama.cpp |
| Parametros totales | 8.030.261.312 (pesos safetensors de referencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (peso principal), F16 (proyector visual mmproj) |
| Idiomas soportados | en, zh |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp), safetensors (referencia upstream) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA: un codificador visual que procesa la imagen, un proyector multimodal que mapea las características visuales al espacio del modelo de lenguaje y un LLM base que genera la descripción. En este repositorio el componente lingüístico se distribuye cuantizado en Q4_K_M y el proyector visual en F16, ambos en formato GGUF para su carga con llama.cpp. El modelo upstream es JoyCaption Beta One de fancyfeast, especializado en captioning descriptivo de imágenes para flujos de difusión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable del paquete es el servidor llama.cpp con backend Vulkan, que permite inferencia local sin PyTorch ni CUDA y con compatibilidad multiplataforma de GPU dentro del ecosistema Windows.

## Capacidades

- Generación de descripciones de imágenes en lenguaje natural en inglés, con alto nivel de detalle para prompts de difusión.
- Etiquetado por lotes (batch captioning) de datasets de imágenes para entrenamiento de LoRA y fine-tuning.
- Comprensión de imagen a texto (pipeline image-to-text).
- Soporte de conversación multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Integración con la aplicación hsMuse mediante carpeta `models/vlm/` y escaneo automático.
- Liberación de VRAM bajo demanda ("Free VRAM" / "Auto-Free VRAM") para entornos con memoria limitada.

## Casos de uso

- Etiquetado de datasets para LoRA: el modelo genera descripciones detalladas en inglés de cada imagen del dataset, listas para usarse como captions de entrenamiento en flujos de difusión.
- Generación de prompts para modelos de difusión: a partir de una imagen de referencia, el modelo produce un prompt en lenguaje natural que puede reutilizarse en herramientas de generación.
- Trabajo offline en hardware de consumo: gracias al backend Vulkan y la cuantización Q4_K_M, se puede ejecutar en GPU NVIDIA, AMD o Intel con 6,5-8 GB de VRAM libre, sin instalar CUDA ni PyTorch.
- Preprocesamiento en pipelines de fine-tuning: integrado en scripts que preparan datasets antes de entrenar LoRA, reduciendo el trabajo manual de captioning.
- Análisis de imágenes en lote dentro de la aplicación hsMuse: la función de auto-free VRAM permite procesar lotes grandes sin acumular memoria.
- Prototipado de aplicaciones image-to-text: el servidor llama.cpp con Vulkan puede levantarse como endpoint local compatible para pruebas de concepto.
- Documentación de archivos de imágenes: generación automática de descripciones textuales para catalogar bibliotecas de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM recomendada: 6,5-8 GB libres para la cuantización Q4_K_M con proyector F16.
- GPU compatibles: NVIDIA, AMD e Intel mediante backend Vulkan; no requiere CUDA.
- Cabe en GPU de consumo con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RX 7600).
- Opciones de despliegue: llama.cpp (servidor Vulkan incluido en el paquete), GGUF compatible con llama.cpp estándar.
- Latencia y throughput: no disponible.
- Almacenamiento: aproximadamente 5,8 GB para el paquete completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hsMuse Models (JoyCaption Beta One Q4_K_M) | 8.030.261.312 | no disponible | GGUF | other | Hugging Face, repo público |
| JoyCaption Beta One (upstream) | no disponible | no disponible | safetensors | no disponible | Hugging Face (fancyfeast) |
| LLaVA estándar | no disponible | no disponible | safetensors, GGUF | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los términos del modelo upstream JoyCaption Beta One antes de uso comercial.
- El paquete está pensado para Windows x64 (servidor Vulkan `.exe`); no se distribuyen binarios para Linux o macOS en este repositorio.
- Idiomas soportados limitados a inglés y chino; el captioning está orientado principalmente al inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje; las descripciones pueden incluir detalles no presentes en la imagen.
- La cuantización Q4_K_M puede degradar la fidelidad de las descripciones frente a los pesos completos en F16.
- El modelo está especializado en captioning; no debe asumirse un rendimiento óptimo en tareas generales de razonamiento o código.
- La aplicación hsMuse y su ecosistema son proyectos de un único autor; la sostenibilidad y el soporte a largo plazo no están garantizados.
- Requiere liberar VRAM manualmente o activar la liberación automática para evitar que el proceso de inferencia retenga memoria entre lotes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hshiKoi/hsMuse-models
- Repositorio GitHub de hsMuse: https://github.com/hshiKoi/hsMuse
- Última release de hsMuse: https://github.com/hshiKoi/hsMuse/releases/latest
- Modelo upstream JoyCaption Beta One (fancyfeast): no disponible en la información proporcionada
- llama.cpp (ggml-org): no disponible en la información proporcionada
- Espejo Quark (descarga en China): https://pan.quark.cn/s/c141e7abfce0
