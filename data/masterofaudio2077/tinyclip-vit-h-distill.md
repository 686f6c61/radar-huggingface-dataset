# masterofaudio2077/tinyclip-vit-h-distill

## Resumen

TinyCLIP ViT-H/14 Distilled Text Encoder es un codificador de texto compacto publicado por el usuario masterofaudio2077 en Hugging Face. Consiste en una torre de texto TinyCLIP de 39 millones de parámetros más un adaptador MLP, destilada a partir del codificador de texto OpenCLIP ViT-H/14 que utiliza Stable Diffusion 2.1. Su propósito es sustituir ese codificador de 354 millones de parámetros por una alternativa mucho más ligera que produzca embeddings de condicionamiento compatibles con la entrada de cross-attention del UNet de SD2.1, sin necesidad de reentrenar el modelo de difusión.

La relevancia del modelo reside en su enfoque de destilación: en lugar de igualar directamente los embeddings del profesor, se entrena al estudiante para que, alimentando el UNet congelado de SD2.1, reproduzca las mismas predicciones de ruido que produciría el profesor. Este método, basado en el artículo DistillT5 (Wang et al., 2025, arXiv:2503.19897), evita la necesidad de imágenes durante el entrenamiento y reduce el coste computacional de la inferencia de texto en pipelines de generación de imágenes.

El modelo se distribuye en formato Keras 3 sobre JAX (pesos en `model_weights.h5`), con una variante de uso directo en `diffusers` mediante la carga del backbone desde el checkpoint base `wkcn/TinyCLIP-ViT-61M-32-Text-29M-LAION400M`. Está pensado como componente de extracción de características y condicionamiento, no como modelo generativo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto CLIP) + adaptador MLP (Dense 2048 → ReLU → Dropout 0.1 → Dense 1024) |
| Parametros totales | 39M en la torre de texto TinyCLIP; el adaptador añade una capa densa de 2048 y otra de 1024 sobre 512 dimensiones ocultas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens (longitud estándar de CLIP, inferida del uso con SD2.1) |
| Tipos de cuantizacion | no disponible (pesos en HDF5 de Keras; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (etiqueta `language: en`) |
| Licencia | MIT |
| Formato de pesos | `model_weights.h5` (Keras/HDF5); backbone cargable vía `transformers`/`diffusers` desde el checkpoint base |

## Arquitectura y entrenamiento

La arquitectura del estudiante es una torre de texto TinyCLIP con `hidden_size=512`, 9 capas Transformer, 8 cabezas de atención e `intermediate_size=2048`, tomada del checkpoint `wkcn/TinyCLIP-ViT-61M-32-Text-29M-LAION400M`. Sobre la salida de 512 dimensiones se aplica un adaptador MLP que proyecta a 2048, aplica ReLU y dropout, y reduce a 1024 dimensiones, que es la dimensión de cross-attention del UNet de SD2.1. El profesor es el codificador de texto OpenCLIP ViT-H/14 congelado de SD2.1-base.

El entrenamiento sigue destilación de conocimiento basada en pasos (step-following), según DistillT5. La pérdida principal es el error cuadrático medio entre las predicciones de ruido del UNet congelado cuando se condiciona con embeddings del profesor frente a los del estudiante, sobre trayectorias de denoising cacheadas del profesor. Como término auxiliar se usa una distancia coseno enmascarada por token entre embeddings de contexto, con un peso `emb_lambda` que decae linealmente de 0,2 a 0,0 en los primeros 50.000 pasos. Los datos de entrenamiento son solo prompts, sin imágenes, mezclados en proporción 45/35/20 entre DiffusionDB, LAION-6.5-aesthetics e ImageNet con captions JoyCaption. Se usó el optimizador Lion con learning rate 1e-5, weight decay 1e-3, batch size 16, 20 pasos de inferencia por trayectoria, guidance scale muestreado entre 2,0 y 5,0, precisión mixta bfloat16 y hardware TPU v5e con JAX.

## Capacidades

- Extracción de embeddings de texto para condicionamiento de modelos de difusión (feature-extraction).
- Generación de contexto de 77 tokens × 1024 dimensiones compatible con la cross-attention del UNet de SD2.1.
- Sustitución directa del codificador de texto de Stable Diffusion 2.1-base en pipelines `diffusers`.
- Procesamiento de prompts largos y composicionales, con énfasis en atributos y composición (DiffusionDB fue el corpus dominante).
- Uso en pipelines de text-to-image como componente de condicionamiento, no como generador autónomo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Sustitución del text encoder en Stable Diffusion 2.1: se asigna este modelo a `pipe.text_encoder` en un `StableDiffusionPipeline` construido sobre SD2.1-base, reduciendo el coste de codificación de prompts de 354M a 39M de parámetros sin reentrenar el UNet.
- Inferencia de text-to-image en hardware limitado: al reducir el peso del codificador de texto, se libera VRAM que puede destinarse al UNet o a mayores resoluciones, útil en GPUs de consumo.
- Servicios de generación de imágenes con alto throughput: un text encoder más pequeño reduce la latencia por prompt en despliegues con muchas peticiones concurrentes.
- Prototipado e investigación en destilación: el repositorio documenta el método completo (pérdida, configuración, datos) y sirve como referencia reproducible para experimentos de destilación step-following.
- Integración en pipelines Keras 3 / JAX: equipos que ya trabajan con Keras Hub y JAX pueden cargar el modelo y el adaptador sin salir del ecosistema.
- Evaluación comparativa de calidad de condicionamiento: permite medir la degradación de calidad al sustituir el codificador original por uno destilado, con muestras comparativas incluidas en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB; la torre de texto de 39M en bf16 requiere del orden de 80 MB de pesos, y el adaptador añade una cantidad marginal. El grueso de VRAM en un pipeline SD2.1 lo consume el UNet.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB para el pipeline completo de SD2.1; el codificador en sí cabe en GPUs integradas o de gama baja.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, así como en Apple Silicon.
- Opciones de despliegue: Keras 3 sobre JAX (entrenamiento e inferencia), `transformers` + `diffusers` con PyTorch (uso como text encoder), y `huggingface_hub` para descarga de pesos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de generación de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (text encoder) | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyCLIP ViT-H/14 Distill (este) | 39M + adaptador | 77 tokens | Condicionamiento SD2.1 | MIT | Hugging Face |
| OpenCLIP ViT-H/14 (profesor, SD2.1) | ~354M | 77 tokens | Condicionamiento SD2.1 | MIT (OpenCLIP) | Hugging Face |
| TinyCLIP-ViT-61M-32-Text-29M (base) | 29M (texto) | 77 tokens | Embeddings CLIP genéricos | no disponible | Hugging Face |

La comparación con el profesor es la más directa: el estudiante reduce el tamaño del codificador en aproximadamente un orden de magnitud a cambio de una fidelidad de condicionamiento que la model card describe cualitativamente mediante muestras, sin métricas numéricas publicadas. Frente al checkpoint base de TinyCLIP, este modelo añade el adaptador y el entrenamiento de destilación específico para SD2.1.

## Limitaciones y advertencias

- No se han publicado métricas cuantitativas de calidad (FID, CLIP score ni similitud de embeddings); la evaluación se limita a muestras visuales en la model card.
- El modelo está especializado en inglés; los prompts en otros idiomas pueden degradar el condicionamiento.
- La ventana de contexto está limitada a 77 tokens, lo que trunca prompts largos.
- Al ser un codificador destilado, puede introducir degradaciones en prompts composicionales o con atributos poco frecuentes respecto al profesor original.
- No es un modelo generativo: no produce texto ni imágenes por sí mismo, solo embeddings de condicionamiento.
- El adaptador debe cargarse junto con el backbone correcto (`wkcn/TinyCLIP-ViT-61M-32-Text-29M-LAION400M`); usar otro preset rompe la compatibilidad dimensional.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento (DiffusionDB, LAION, ImageNet) tienen sus propias condiciones que conviene revisar.
- El repositorio tiene un número muy bajo de descargas (27) y ningún like, por lo que la validación por parte de la comunidad es escasa.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de condicionamiento incorrecto cuando el prompt se aleja de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/tinyclip-vit-h-distill
- Modelo base: https://huggingface.co/wkcn/TinyCLIP-ViT-61M-32-Text-29M-LAION400M
- Paper de referencia (DistillT5): https://arxiv.org/abs/2503.19897
- Dataset DiffusionDB: https://huggingface.co/datasets/poloclub/diffusiondb
