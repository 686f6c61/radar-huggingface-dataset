# Magma-Studios/VERO-Flare

## Resumen

VERO-Flare es un modelo de generación de imágenes texto-a-imagen desarrollado por Magma Studios (Angelo Fontela), publicado como un pipeline Diffusers completo en fp16. Se trata de un LoRA de estilo entrenado sobre `stabilityai/sdxl-turbo` y fusionado en los pesos del UNet, por lo que no requiere cargar adaptadores externos. Su especialidad es el fotorrealismo cinematográfico: retratos con luz dramática, paisajes con niebla y hora dorada, y escenas urbanas con neón.

El modelo está pensado para generación rápida (1 a 4 pasos de inferencia, con `guidance_scale=0`) y resuelve el problema de obtener un look fotográfico consistente sin necesidad de un pipeline de difusión lento. Con 2,57B parámetros contados a partir de los archivos `.safetensors` (el pipeline completo ocupa 6,46 GB en fp16), es relevante para desarrolladores que necesitan un generador de imágenes ligero y desplegable en hardware modesto, incluyendo GPU de consumo.

El entrenamiento se realizó con un dataset muy reducido de 30 fotografías reales de Wikimedia Commons, lo que da un estilo amplio pero no permite reproducir identidades concretas. El disparador de estilo es `veroflare`, aunque también responde a descripciones normales en inglés o español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (SDXL-Turbo) con codificadores de texto congelados y VAE |
| Parametros totales | 2,57B (contados por Hugging Face sobre los `.safetensors`; la insignia redondea a 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, sin ventana de contexto textual) |
| Tipos de cuantizacion | fp16 (pesos publicados en fp16); no se documentan otras variantes |
| Idiomas soportados | en (la model card indica que también responde a prompts en español) |
| Licencia | apache-2.0 (con restricciones adicionales de uso indicadas por el autor) |
| Formato de pesos | safetensors (pipeline Diffusers completo) |

## Arquitectura y entrenamiento

El modelo parte de `stabilityai/sdxl-turbo`, un UNet de difusión diseñado para generar imágenes en muy pocos pasos (1 a 4). Sobre él se entrenó un LoRA de rango 16 y alpha 16 aplicado a los módulos `to_q`, `to_k`, `to_v` y `to_out.0` de la atención, con 23,22M parámetros (el 0,90 % del UNet). El adaptador se fusionó después en el UNet mediante `merge_and_unload()`, de modo que el repositorio contiene un pipeline listo para usar sin necesidad de cargar LoRA por separado.

El dataset de entrenamiento, `MagmaStudios/VERO-Flare-Dataset`, consta de 30 fotografías reales de Wikimedia Commons (Featured/Quality pictures), todas de al menos 512 px y verificadas individualmente. Las captions combinan la descripción real de cada foto con el disparador `veroflare` y anotaciones de luz, lente, grano y color. El entrenamiento se realizó en 300 pasos con `batch_size=1` y `gradient_accumulation_steps=4` (75 actualizaciones), resolución 512×512 con recorte central, precisión fp16 con `gradient_checkpointing`, optimizador AdamW8bit con learning rate 0,0001, cosine y 20 % de warmup. La pérdida MSE sobre el ruido pasó de 0,1676 a 0,1742, con 1,68 s por paso y un tiempo total de 7,91 minutos en una Tesla T4 (Google Colab, plan gratuito).

## Capacidades

- Generación de imágenes fotorrealistas con estética cinematográfica: retratos con luz dramática, paisajes con niebla y hora dorada, escenas urbanas con neón.
- Generación rápida en 1 a 4 pasos de inferencia con `guidance_scale=0`, lo que reduce coste computacional frente a pipelines de difusión estándar.
- Resolución nativa de 512×512; soporta también 768×768 con menor detalle fino.
- Disparador de estilo `veroflare`, aunque acepta descripciones normales en inglés o español.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un modelo texto-a-imagen puro).
- No está orientado a ilustración, anime ni generación de texto dentro de la imagen.

## Casos de uso

- Generación de retratos cinematográficos para prototipado de conceptos visuales: el modelo produce retratos con luz lateral dramática y grano de película en 4 pasos, adecuado para moodboards y pruebas rápidas de dirección de arte.
- Creación de fondos y paisajes atmosféricos: escenas de niebla, hora dorada y cordilleras en 512 px, útiles para fondos de aplicaciones, presentaciones o material editorial ligero.
- Escenas urbanas nocturnas con neón: calles lluviosas con reflejos en asfalto, apropiado para ilustrar artículos sobre ciudades, tecnología o cultura nocturna.
- Integración en pipelines de generación masiva de variaciones: al requerir solo 4 pasos y caber en GPU de consumo, permite generar lotes grandes de imágenes en servidores modestos o en local.
- Servicio de API de generación de imágenes: la model card documenta un endpoint `POST /api/image` con parámetros `prompt`, `steps` y `size`, lo que facilita su exposición como microservicio.
- Prototipado de interfaces y materiales de marketing: generación rápida de imágenes de estilo fotográfico coherente para maquetas y pruebas de concepto antes de encargar fotografía real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pipeline completo en fp16 ocupa 6,46 GB en disco; en GPU se requiere aproximadamente esa cantidad más overhead de activaciones, por lo que se estima un mínimo de 8 GB de VRAM para 512×512.
- GPU recomendadas: Tesla T4 (el propio autor entrenó en una T4), RTX 3090, RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti).
- Opciones de despliegue: Diffusers (`AutoPipelineForText2Image`), el Space `MagmaStudios/VERO-3.0-Models` con endpoint `POST /api/image`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión).
- Latencia y throughput estimados: no disponibles de forma explícita; el entrenamiento reporta 1,68 s por paso en T4, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO-Flare | 2,57B | 512 px nativo (768 px opcional) | sin benchmarks publicados | apache-2.0 con restricciones del autor | Hugging Face, Diffusers |
| stabilityai/sdxl-turbo | no disponible en la informacion | 512 px | sin datos en esta ficha | Apache-2.0 / Stability AI Community License | Hugging Face, Diffusers |
| Otros LoRA de estilo sobre SDXL-Turbo | no disponible | 512 px | no disponible | variable | Hugging Face |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de otros modelos de la misma familia VERO en la información proporcionada.

## Limitaciones y advertencias

- Afinado para el look fotográfico cinematográfico; no es adecuado para ilustración, anime ni generación de texto dentro de la imagen (el texto sale mal, como en cualquier SDXL-Turbo).
- Resolución nativa de 512 px; a 768 px funciona pero con menos detalle fino.
- Con solo 30 fotos de entrenamiento, el estilo es amplio y no reproduce caras reales de las fotos del dataset.
- Hereda los sesgos de la base y del dataset de entrenamiento.
- La licencia apache-2.0 se acompaña de una restricción del autor: el LoRA y los pesos fusionados se publican solo para uso con la familia VERO, con atribución de las fotos en el `CREDITS.md` del dataset. Verificar esta restricción antes de uso comercial.
- Riesgo de alucinación visual y artefactos propios de la difusión en pocos pasos (1 a 4); se recomienda 4 pasos como punto dulce.
- El modelo base `stabilityai/sdxl-turbo` tiene su propia licencia (Apache-2.0 / Stability AI Community License según el caso de uso), que puede imponer condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Magma-Studios/VERO-Flare
- Dataset: https://huggingface.co/datasets/MagmaStudios/VERO-Flare-Dataset
- Space asociado: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
- Modelo base: https://huggingface.co/stabilityai/sdxl-turbo
