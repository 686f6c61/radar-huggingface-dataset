# HFeccff/LTX-2.3-uncensored-v1.4-FP8

## Resumen

LTX-2.3-uncensored-v1.4-FP8 es una compilación cuantizada en FP8 del modelo de generación de vídeo LTX-2.3 de Lightricks, publicada por el usuario HFeccff sobre el modelo base TenStrip/LTX2.3-10Eros. Se trata de un DiT (Diffusion Transformer) de 21.005.004.544 parámetros (~21 000 millones) que integra tres ajustes finos fusionados en los pesos: una LoRA NSFW de Eros10 (fuerza 1.0), una LoRA destilada DMD (fuerza 1.0) y la ICLoRA Detailer oficial de LTX Video (fuerza 0.6). El resultado es un modelo "turbo" que genera vídeo en tan solo 4 pasos, con 8 pasos recomendados para máxima calidad.

El modelo soporta múltiples modos de generación: texto a vídeo, imagen a vídeo, vídeo a vídeo, audio a vídeo y referencias de imagen (FL2VA, T2VA, I2VA, REF2VA). Su relevancia radica en la combinación de destilación DMD para acelerar la inferencia (hasta 4 pasos frente a los 20-50 habituales en modelos de difusión de vídeo) con la preservación de identidad en imagen a vídeo y la capacidad de generar secuencias largas de hasta 960 fotogramas (aproximadamente 40 segundos).

El repositorio ocupa 261,1 GB y se distribuye en formato GGUF, aunque el nombre del modelo indica una variante FP8. La licencia figura como "unknown" y el modelo está marcado con la etiqueta "not-for-all-audiences" por su contenido NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), LTX Video 2.3 |
| Parametros totales | 21.005.004.544 (~21 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión de vídeo; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | FP8 y GGUF (repo etiquetado como gguf y quantized) |
| Idiomas soportados | No disponibles |
| Licencia | unknown |
| Formato de pesos | GGUF (tamano del repo: 261,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LTX Video 2.3 de Lightricks, un Diffusion Transformer (DiT) diseñado para generación de vídeo. Sobre este modelo base se han fusionado tres LoRA en los pesos: Eros10 NSFW LoRA (fuerza 1.0), orientada a contenido para adultos con coherencia y calidad; DMD Distilled LoRA (fuerza 1.0), que aplica destilación por matching de distribución para reducir el número de pasos de inferencia y mejorar la preservación facial en imagen a vídeo y el seguimiento de instrucciones; y la ICLoRA Detailer oficial de LTX Video (fuerza 0.6), que mejora la adherencia a imágenes de referencia.

No se dispone de información sobre el número de tokens o datos de entrenamiento originales de LTX-2.3, la composición del dataset ni si se aplicó RLHF o DPO. La innovación técnica destacable es la destilación DMD integrada, que permite generar vídeo en 4 pasos (8 recomendados) con CFG ajustable entre 1.0 y 3.8 según el tipo de contenido, además de la capacidad de generar secuencias de hasta 960 fotogramas (40 segundos) en 9 pasos.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en 4-8 pasos.
- Generación de vídeo a partir de imagen (image-to-video) con preservación de identidad, en 9 pasos.
- Vídeo a vídeo y audio a vídeo (modos T2VA, I2VA, FL2VA, REF2VA).
- Generación de audio sincronizado con el vídeo (el CFG más alto produce más movimiento y más audio).
- Generación de secuencias largas: hasta 960 fotogramas (~40 segundos) en 9 pasos.
- Seguimiento de instrucciones mejorado gracias a la LoRA DMD destilada.
- Adherencia a imágenes de referencia mediante la ICLoRA Detailer.
- Contenido NSFW sin censura (etiqueta not-for-all-audiences), con salvaguardas para contenido ilegal según la model card.
- Resolución de ejemplo: 1280 × 736 con 121 fotogramas (~5 s) en 8 pasos y CFG 3.5.

## Casos de uso

- Producción de vídeo publicitario con imagen a vídeo: el modelo preserva la identidad del sujeto de la imagen inicial y genera movimiento coherente en 9 pasos, adecuado para spots donde un producto o modelo debe mantenerse consistente entre fotogramas.
- Creación de clips de redes sociales de formato corto: con 4-8 pasos y resoluciones de 1280 × 736, se pueden generar vídeos de ~5 segundos con audio sincronizado en tiempos de inferencia reducidos gracias a la destilación DMD.
- Generación de secuencias narrativas largas: la capacidad de 960 fotogramas (~40 s) permite construir escenas continuas con transiciones de cámara (zoom, tracking) especificadas en el prompt, útil para cortometrajes o storyboards animados.
- Doblaje y reanimación de vídeo existente (vídeo a vídeo): el modo video-to-video permite transformar material rodado manteniendo la estructura temporal, aplicable a posproducción y efectos visuales.
- Creación de contenido para adultos: el modelo está explícitamente ajustado para NSFW con la LoRA Eros10, orientado a estudios que generan contenido para plataformas con verificación de edad.
- Prototipado rápido de conceptos audiovisuales: la generación en 4 pasos con CFG 1.0 permite iterar rápidamente sobre ideas de escena (movimiento lento, íntimo) antes de pasar a ajustes de mayor calidad con CFG 3.8 para acción y diálogo.
- Generación de audio a vídeo: el modo audio-to-video permite crear vídeo a partir de una pista de audio, útil para visualizaciones musicales o locuciones animadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 261,1 GB en disco, lo que sugiere requisitos de memoria muy elevados para cargar los pesos completos en FP8/GGUF.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de parámetros (~21 000 millones) y el formato FP8, se requerirían GPU de centro de datos (A100, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio (261,1 GB) hace inviable su carga en GPU de consumo convencionales (RTX 4090 con 24 GB) sin cuantización adicional agresiva.
- Opciones de despliegue: el modelo se distribuye en formato GGUF, compatible con llama.cpp y con flujos de ComfyUI (la model card incluye workflows de ComfyUI en formato JSON). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que la generación puede hacerse en 4 pasos (8 recomendados) y que 960 fotogramas se generan en 9 pasos, pero no aporta tiempos absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.3-uncensored-v1.4-FP8 (este) | ~21 000 M | Hasta 960 fotogramas (~40 s) | No disponible | unknown | Hugging Face (HFeccff) |
| Lightricks/LTX-2.3 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (Lightricks) |
| TenStrip/LTX2.3-10Eros (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (TenStrip) |
| TenStrip/LTX2.3_DMD_Lora (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (TenStrip) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar ajustado con una LoRA NSFW, el modelo está sesgado hacia contenido para adultos.
- Riesgo de alucinación: no aplica en el sentido de texto, pero existe riesgo de artefactos visuales, incoherencias temporales y deriva de identidad en secuencias largas, mitigado parcialmente por la ICLoRA Detailer.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el modelo es de difusión de vídeo, no de texto, por lo que la noción de contexto lingüístico no aplica.
- Restricciones de licencia: la licencia figura como "unknown", lo que impide determinar si el uso comercial está permitido; es un riesgo legal relevante para producción.
- Contenido NSFW: el modelo está etiquetado como "not-for-all-audiences" y genera contenido para adultos; no es apto para despliegues sin control de edad ni para entornos corporativos generales.
- Salvaguardas: la model card menciona que existen salvaguardas para prevenir contenido ilegal, pero su alcance no está detallado.
- Tamaño del repositorio: 261,1 GB dificulta el despliegue en infraestructura convencional y exige almacenamiento y ancho de banda considerables.
- Procedencia: el modelo es una compilación de terceros (HFeccff) sobre modelos base de Lightricks y TenStrip, sin garantías de reproducibilidad ni de soporte oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HFeccff/LTX-2.3-uncensored-v1.4-FP8
- Modelo base Lightricks/LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Modelo base TenStrip/LTX2.3-10Eros: https://huggingface.co/TenStrip/LTX2.3-10Eros
- Modelo base TenStrip/LTX2.3_DMD_Lora: https://huggingface.co/TenStrip/LTX2.3_DMD_Lora
- Workflow de ejemplo (T2AV NSFW): https://huggingface.co/ChrisColeTech/LTX-2.3-uncensored-fp8/resolve/main/workflow_examples/LTXV23_v1.4_T2AV_nsfw.json
- Repositorio relacionado (ChrisColeTech/LTX-2.3-uncensored-fp8): https://huggingface.co/ChrisColeTech/LTX-2.3-uncensored-fp8
