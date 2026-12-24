# metallurgical/ai-generated-detector-clip

## Resumen

`metallurgical/ai-generated-detector-clip` es un detector binario de imágenes y fotogramas de vídeo generados por IA, publicado por el usuario `metallurgical` en Hugging Face el 14 de diciembre de 2026. No es un modelo entrenado de cero: combina el vision tower congelado de `openai/clip-vit-base-patch16` (copia en fp16 empaquetada como `clip_vision.safetensors`) con una cabeza lineal de regresión logística almacenada en `ai_head.json`. La puntuación se calcula como `sigmoid(w · normalize(pooler_output) + b)` con un umbral de decisión de 0,3696, ajustado mediante el estadístico J de Youden sobre validación.

El modelo resuelve la tarea de clasificación real frente a sintético tanto en imágenes sueltas como en vídeo (evaluando fotograma a fotograma y agregando a nivel de clip). Su relevancia práctica está en la evaluación publicada: el autor reporta resultados detallados por generador en conjuntos como OpenFake, DF26 (vídeo 2026), caras StyleGAN/FFHQ y FF++, incluyendo generadores no vistos durante el ajuste, lo que permite calibrar expectativas reales de precisión antes de desplegarlo.

El repositorio ocupa 0,2 GB, se distribuye bajo licencia MIT y es compatible con el pipeline de `transformers`, aunque no declara pipeline ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer CLIP ViT-B/16 congelado (parche 16x16, 224x224) + cabeza lineal de regresión logística sobre `pooler_output` normalizado |
| Parámetros totales | no disponible (backbone `openai/clip-vit-base-patch16` más una cabeza lineal de dimensión 512) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de 224x224 píxeles tras redimensionado y recorte central) |
| Tipos de cuantización | no disponible; el vision tower se publica en fp16 (`clip_vision.safetensors`) y la cabeza en JSON |
| Idiomas soportados | no disponible (tarea de visión, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | `clip_vision.safetensors` (fp16) y `ai_head.json` (cabeza lineal); librería `transformers` |

## Arquitectura y entrenamiento

El componente de visión es el tower de `openai/clip-vit-base-patch16` en versión fp16, congelado durante todo el proceso. Sobre su `pooler_output` normalizado se ajusta una regresión logística (vector de pesos `w` y sesgo `b` en `ai_head.json`) que produce la probabilidad de que la entrada sea sintética. El preprocesado replicado del repositorio del proyecto (`core/ai_detector.py`) consiste en redimensionar el lado corto a 224 píxeles con interpolación bicúbica, aplicar recorte central y normalizar con la media y desviación típica estándar de CLIP.

La selección de hiperparámetros se realizó sobre validación con generadores de imagen y vídeo no vistos y fotos y vídeos reales reservados, usando el estadístico J de Youden para fijar el umbral en 0,370 (0,3696 en la model card). La tabla de selección compara B16 con todas las capas y C=10,0 (AUC de imagen 0,9947, AUC de vídeo 0,9995, score 0,9971) frente a L14 con capas alternas y pooled y C=3,0 (AUC de imagen 0,9985, AUC de vídeo 1,0000, score 0,9992); el autor indica que el diseño se hizo tras ver los resultados de test de la versión 1, por lo que los conjuntos de test no son completamente ciegos. No se menciona RLHF, DPO ni datos de entrenamiento adicionales más allá del ajuste de la cabeza lineal.

## Capacidades

- Clasificación binaria imagen real frente a imagen generada por IA, con salida probabilística y umbral configurable.
- Detección en fotogramas de vídeo generado, con agregación posterior a nivel de vídeo (los resultados de DF26 y TIP-I2V se reportan tanto por fotograma como por vídeo).
- Evaluación por generador: la model card desglosa recall y ROC-AUC frente a reales para más de 20 generadores de imagen (flux.2-klein-9b, gpt-image-1.5, illustrious, midjourney-7, sora-2, veo-3, wan-video-2.5, etc.) y 10 de vídeo (HunyuanVideo 1.5, LTX 2.3, Wan 2.2/2.6, Veo 3.1, Grok Imagine, Kling 3.0).
- Compatibilidad con `transformers` y con endpoints alojados (etiqueta `endpoints_compatible`).
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Moderación de contenido en plataformas: clasificar imágenes subidas por usuarios con el umbral de 0,3696 y revisión humana en la franja de probabilidad intermedia, dado el FPR de 0,233 en generadores de imagen no vistos de OpenFake.
- Verificación de autenticidad en prensa y fact-checking: usar la probabilidad como señal preliminar sobre imágenes candidatas a ser sintéticas, complementada con metadatos y análisis forense, teniendo en cuenta el recall del 88,8 % en el test de OpenFake.
- Detección de deepfakes en vídeo: procesar fotogramas con el detector y agregar a nivel de clip; los resultados de TIP-I2V (Pika e I2VGen-XL), con recall de 0,996 y 0,997 en fotogramas y vídeos no vistos, indican buen comportamiento en generadores de imagen-a-vídeo de ese tipo.
- Filtrado de datos de entrenamiento: descartar imágenes sintéticas de un corpus antes de entrenar modelos generativos, con la ventaja de que el backbone congelado de 86 M de parámetros y la cabeza lineal permiten procesar lotes grandes en GPU modesta.
- Auditoría de datasets académicos: replicar la evaluación por generador de la model card (OpenFake, DF26, FFHQ/StyleGAN) para medir el sesgo del detector frente a generadores concretos antes de adoptarlo.
- Control de calidad en pipelines de vídeo generativo: marcar automáticamente fotogramas anómalos o generar alertas cuando un flujo de contenido deba ser etiquetado como sintético, con la salvedad de los falsos positivos en vídeos reales de FF++ (FPR de 0,010 por fotograma y 0,007 por vídeo).

## Benchmarks y rendimiento

Resultados de test publicados en la model card (umbral 0,370):

| Conjunto de evaluación | Nivel | Real / Falso | Accuracy | Balanced acc. | Precision | Recall | F1 | ROC-AUC | FPR | FNR |
|---|---|---|---|---|---|---|---|---|---|---|
| OpenFake test: generadores de imagen no vistos | imagen | 2999 / 3000 | 0,828 | 0,828 | 0,792 | 0,888 | 0,838 | 0,923 | 0,233 | 0,112 |
| DF26: generadores de vídeo no vistos (2026) | fotograma | 2168 / 19360 | 0,509 | 0,655 | 0,963 | 0,472 | 0,634 | 0,745 | 0,162 | 0,528 |
| DF26: generadores de vídeo no vistos (2026) | vídeo | 271 / 2420 | 0,525 | 0,659 | 0,962 | 0,491 | 0,650 | 0,753 | 0,173 | 0,509 |
| 140k faces: StyleGAN vs FFHQ | imagen | 2000 / 2000 | 0,505 | 0,505 | 0,788 | 0,013 | 0,026 | 0,686 | 0,004 | 0,987 |
| OpenFake validación: generadores vistos | imagen | 1497 / 1500 | 0,920 | 0,920 | 0,886 | 0,963 | 0,923 | 0,983 | 0,124 | 0,037 |
| FF++ vídeos reales de test (solo falsas alarmas) | fotograma | 1120 / 0 | 0,990 | 0,495 | 0,000 | 0,000 | 0,000 | no aplica | 0,010 | 0,000 |
| FF++ vídeos reales de test (solo falsas alarmas) | vídeo | 140 / 0 | 0,993 | 0,496 | 0,000 | 0,000 | 0,000 | no aplica | 0,007 | 0,000 |
| TIP-I2V Pika + I2VGen-XL (validación, no vistos) | fotograma | 0 / 2400 | 0,996 | 0,498 | 1,000 | 0,996 | 0,998 | no aplica | 0,000 | 0,004 |
| TIP-I2V Pika + I2VGen-XL (validación, no vistos) | vídeo | 0 / 600 | 0,997 | 0,498 | 1,000 | 0,997 | 0,998 | no aplica | 0,000 | 0,003 |

Selección de backbone en validación:

| Backbone | Capas | Mejor C | AUC imagen | AUC vídeo | Score |
|---|---|---|---|---|---|
| B16 | todas | 10,0 | 0,9947 | 0,9995 | 0,9971 |
| L14 | alternas + pooled | 3,0 | 0,9985 | 1,0000 | 0,9992 |

Recall y ROC-AUC por generador en OpenFake test (generadores de imagen no vistos, selección):

| Generador | Imágenes falsas | Recall | ROC-AUC vs real |
|---|---|---|---|
| flux.2-klein-9b | 360 | 0,683 | 0,808 |
| gpt-image-1.5 | 360 | 0,967 | 0,976 |
| illustrious | 360 | 1,000 | 0,997 |
| midjourney-7 | 360 | 0,778 | 0,849 |
| z-image-turbo | 360 | 0,903 | 0,928 |
| veo-3 | 312 | 0,974 | 0,977 |
| wan-video-2.5 | 164 | 0,994 | 0,986 |
| recraft-v3 | 141 | 0,667 | 0,777 |
| sora-2 | 83 | 0,976 | 0,976 |
| nano-banana-pro | 47 | 0,979 | 0,974 |
| seedream-v5.0 | 46 | 1,000 | 0,981 |
| halfmoon-4-4-25 | 20 | 0,550 | 0,752 |

Recall por generador en DF26 (vídeo no visto, 2026):

| Generador | Vídeos falsos | Recall | ROC-AUC vs real |
|---|---|---|---|
| HunyuanVideo_1.5_14b_i2v | 271 | 0,229 | 0,589 |
| HunyuanVideo_1.5_14b_t2v | 271 | 0,546 | 0,796 |
| LTX_2.3_distilled_i2v | 271 | 0,284 | 0,659 |
| LTX_2.3_distilled_t2v | 271 | 0,369 | 0,740 |
| Wan_2.2_14b_i2v | 271 | 0,177 | 0,530 |
| Wan_2.2_14b_t2v | 271 | 0,491 | 0,788 |
| Veo_3.1 | 200 | 0,850 | 0,907 |
| Grok_Imagine | 199 | 0,794 | 0,906 |
| Kling_3.0 | 198 | 0,677 | 0,858 |
| Wan_2.6 | 197 | 0,802 | 0,906 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,2 GB y el backbone ViT-B/16 en fp16 ronda los 86 M de parámetros, por lo que cabe holgadamente en cualquier GPU con 4 GB o más, y en CPU con latencias mayores.
- GPU recomendadas: no se publican datos específicos; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) puede ejecutarlo, con el límite práctico en el número de imágenes por segundo.
- Cabe en GPU consumer: sí, en todas las actuales; el cuello de botella será el preprocesado y el tamaño de lote.
- Opciones de despliegue: `transformers` con `clip_vision.safetensors` y la cabeza en JSON, endpoints compatibles de Hugging Face; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplica a un clasificador de visión de este tamaño).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| metallurgical/ai-generated-detector-clip | CLIP ViT-B/16 congelado + regresión logística | no disponible (~86 M en el backbone) | 224x224 píxeles | MIT | Hugging Face, 0 descargas, 0 likes |
| Detector basado en el mismo backbone con cabeza alternativa | no disponible | no disponible | 224x224 | no disponible | no disponible |
| L14 + capas alternas + pooled (candidato de la propia model card) | CLIP ViT-L/14 congelado + regresión logística | no disponible | 224x224 | MIT (backbone) | solo evaluado, no publicado en el repo |

No se dispone de datos públicos de otros detectores de imagen sintética en la información proporcionada para una comparativa cuantitativa (por ejemplo, MMLU o HumanEval no aplican a esta tarea).

## Limitaciones y advertencias

- Sesgo por generador muy marcado: el recall en StyleGAN frente a FFHQ es de 0,013 (ROC-AUC 0,686), es decir, el detector prácticamente no detecta caras generadas con StyleGAN; en DF26, generadores como Wan_2.2_14b_i2v (recall 0,177) o HunyuanVideo_1.5_14b_i2v (0,229) quedan muy por debajo.
- Falsos positivos elevados en generadores de imagen no vistos: FPR de 0,233 en OpenFake test, con precisión de 0,792, por lo que en producción se recomienda umbral más conservador o doble verificación humana.
- El umbral 0,3696 está calibrado con el estadístico J de Youden sobre validación; cambiarlo altera el equilibrio precision/recall y debe recalibrarse para cada dominio.
- Riesgo de que generadores nuevos o versiones futuras evadan el detector: el propio informe muestra caídas drásticas de recall en generadores de 2026 no vistos frente a los vistos (0,963 en validación con generadores vistos frente a 0,472 en DF26 por fotograma).
- El diseño del modelo se hizo tras observar resultados de test de la versión 1, por lo que los conjuntos de test no son completamente ciegos según el autor.
- No hay información de idiomas ni de sesgos demográficos en la model card; el repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.
- Licencia MIT: permite uso comercial, pero sin garantía de idoneidad forense; no debe usarse como prueba pericial únicamente con la salida del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metallurgical/ai-generated-detector-clip
- Backbone original: https://huggingface.co/openai/clip-vit-base-patch16
- Repositorio del proyecto con `core/ai_detector.py` y `training/ai_train_eval.py`: no disponible (no se enlaza en la información proporcionada)
- Paper o blog técnico: no disponible
- Demos: no disponible
