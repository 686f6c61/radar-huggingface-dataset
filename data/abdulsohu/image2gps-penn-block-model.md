# abdulsohu/image2gps-penn-block-model

## Resumen

Image2GPS es un modelo de geolocalización visual desarrollado por el usuario abdulsohu como proyecto final del curso CIS 4190/5190 (Fall 2026). Su función es estimar las coordenadas GPS de una fotografía tomada en el campus de la Universidad de Pensilvania, concretamente en el bloque delimitado por las calles 33rd, 34th, Walnut y Spruce en Filadelfia. No es un modelo generativo ni un LLM: es un regresor de coordenadas construido sobre un backbone de visión DINOv3 ViT-Large.

El modelo parte de `timm/vit_large_patch16_dinov3.lvd1689m` y afina sus últimas 8 capas sobre un conjunto de 5.217 fotografías propias más 10 imágenes de partida del curso. La predicción combina dos estrategias: una regresión directa de latitud y longitud y una búsqueda de los tres vecinos más cercanos en el espacio de características, promediando ambos resultados.

Es relevante como ejemplo de fine-tuning eficiente de un backbone de visión auto-supervisado para una tarea de regresión geoespacial de dominio muy restringido. Sobre el leaderboard oculto del curso alcanza un error medio de 28,90 m frente a la línea base de 63,41 m. El repositorio pesa 0,7 GB y la inferencia corre en CPU a unos 64 ms por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16) DINOv3 con cabeza de regresion y recuperacion por vecinos cercanos |
| Parametros totales | no disponible (backbone ViT-L, del orden de 300 M; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32 dentro de `model.pth`) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | DINOv3 License (`dinov3-license`) |
| Formato de pesos | `.pth` (PyTorch, 0,65 GB) |

## Arquitectura y entrenamiento

El modelo es un ViT-Large con parches de 16x16 preentrenado con DINOv3 (variante `lvd1689m` de timm) y afinado en las últimas 8 capas sobre un dataset propio de 5.217 fotografías del bloque del campus, más 10 imágenes iniciales del curso. El dataset de entrenamiento está publicado como `abdulsohu/image2gps-penn-block` e incluye un `metadata.csv` con columnas `file_name`, `Latitude` y `Longitude`.

La innovación principal es la estrategia de predicción dual: para cada imagen nueva, el modelo produce (1) una regresión directa de las coordenadas y (2) una estimación por k-vecinos más cercanos (k=3) sobre las características almacenadas de las fotos de entrenamiento, que se guardan junto a los pesos en `model.pth`. La predicción final es el punto medio entre ambas salidas. No se documentan detalles sobre número de tokens de entrenamiento, composición del dataset, aumentos de datos ni uso de RLHF/DPO (no aplicable en esta tarea).

## Capacidades

- Estimación de coordenadas GPS (latitud y longitud) a partir de una imagen.
- Geolocalización restringida al bloque entre 33rd, 34th, Walnut y Spruce en el campus de Pensilvania.
- Regresión directa de coordenadas mediante la cabeza del ViT afinado.
- Recuperación por similitud: búsqueda de los 3 vecinos más cercanos en el espacio de características.
- Inferencia en CPU (unos 64 ms por foto en el equipo del autor).
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües.
- No tiene modo de razonamiento ni procesamiento de audio.

## Casos de uso

- Geolocalización de fotos del campus: dado un conjunto de imágenes tomadas en el bloque objetivo, el modelo devuelve coordenadas con un error medio de 28,90 m, útil para etiquetar automáticamente archivos fotográficos.
- Verificación de metadatos EXIF: contrastar la posición GPS declarada en una foto con la estimación del modelo para detectar inconsistencias o manipulaciones.
- Organización de archivos fotográficos: agrupar imágenes por ubicación estimada dentro del bloque cuando no hay geotag disponible.
- Docencia e investigación en visión por computador: servir como caso de estudio reproducible de fine-tuning de DINOv3 para regresión geoespacial.
- Prototipado de sistemas de localización visual: usar el pipeline (regresión + k-NN) como base para experimentos en otros recintos con datasets propios.
- Evaluación comparativa de backbones: medir el rendimiento de DINOv3 ViT-L frente a otras arquitecturas en una tarea de regresión con ground truth conocido.
- Aplicaciones de realidad aumentada a pequeña escala: estimar la posición del usuario dentro del bloque para superponer información contextual.

## Benchmarks y rendimiento

| Metrica | Image2GPS | Linea base del curso |
|---|---|---|
| Error medio en leaderboard oculto (m) | 28,90 | 63,41 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica que corre en CPU de portátil a unos 64 ms por foto.
- GPU recomendadas: cualquier GPU con suficiente memoria para un ViT-Large en FP32 (del orden de 1,2 GB de pesos); no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se confirma en la model card.
- Opciones de despliegue: inferencia directa con PyTorch usando `model.py` y `preprocess.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia: aproximadamente 64 ms por foto en CPU según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Error medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Image2GPS (este modelo) | ViT-L DINOv3 afinado + k-NN | no disponible | no aplica | 28,90 m (leaderboard del curso) | DINOv3 License | Hugging Face |
| Baseline del curso | no disponible | no disponible | no aplica | 63,41 m | no disponible | no disponible |
| DINOv3 ViT-L (base) | ViT-L auto-supervisado | no disponible | no aplica | no disponible | DINOv3 License | timm / Meta |

No se dispone de información sobre otros modelos comparables de geolocalización visual en la documentación proporcionada.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo conoce el bloque entre 33rd, 34th, Walnut y Spruce; fuera de esa zona la predicción carece de significado.
- Riesgo de alucinación geográfica: para imágenes ajenas al bloque, el modelo devolverá coordenadas plausibles pero incorrectas sin señal de confianza.
- Sesgos potenciales derivados del dataset de 5.217 fotos: condiciones de iluminación, ángulos y estaciones representadas pueden no cubrir toda la variabilidad real.
- El error medio de 28,90 m está medido en el leaderboard oculto del curso; no hay validación externa independiente.
- Licencia DINOv3: los pesos heredan la DINOv3 License de Meta, con posibles restricciones para uso comercial; conviene revisar el enlace de licencia antes de desplegar en producción.
- El código propio está en un repositorio de GitHub separado; el modelo no incluye una API de servicio ni documentación de integración más allá del script de evaluación del curso.
- No apto para tareas de texto, código, matemáticas ni razonamiento; es exclusivamente un regresor de coordenadas sobre imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdulsohu/image2gps-penn-block-model
- Dataset de entrenamiento: https://huggingface.co/datasets/abdulsohu/image2gps-penn-block
- Código y documentación del proyecto: https://github.com/akiran703/img2geolocation
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Modelo base en timm: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
