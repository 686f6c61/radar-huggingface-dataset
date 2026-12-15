# metallurgical/ai-generated-detector-clip

## Resumen

`metallurgical/ai-generated-detector-clip` es un detector binario de imagenes y fotogramas de video generados por IA. Lo desarrolla el usuario de Hugging Face `metallurgical` y se publica con licencia MIT. El modelo combina un backbone CLIP congelado (`openai/clip-vit-base-patch16`, copia en fp16) con una cabeza lineal de regresion logistica entrenada para clasificar imagenes reales frente a sinteticas.

La salida del modelo es una probabilidad P(IA) = sigmoid(w · normalize(pooler_output) + b), con un umbral de decision calibrado en 0,4686 (Youden's J sobre validacion con generadores no vistos del conjunto Community Forensics). El repositorio ocupa unos 0,2 GB e incluye el vision tower en `clip_vision.safetensors` y la cabeza en `ai_head.json`.

Su relevancia radica en que aborda un problema practico de moderacion y verificacion de contenido: la deteccion de imagenes y videos sinteticos de generadores recientes. El autor publica una evaluacion extensa con conjuntos como OpenFake y DF26, incluyendo desglose por generador, lo que permite evaluar el rendimiento real frente a generadores no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 congelado (vision tower) + regresion logistica lineal |
| Parametros totales | no disponible (repo de 0,2 GB, vision tower en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en fp16 en `clip_vision.safetensors`) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`clip_vision.safetensors`) + JSON (`ai_head.json`) |

## Arquitectura y entrenamiento

El modelo reutiliza el vision tower de `openai/clip-vit-base-patch16` en version congelada (copia fp16 del original con licencia MIT). Sobre el `pooler_output` normalizado se aplica una cabeza lineal entrenada mediante regresion logistica, con una funcion sigmoide que produce la probabilidad de que la imagen sea generada por IA. El preprocesado sigue el esquema de CLIP: redimensionado del lado corto a 224 con interpolacion bicubica, recorte central y normalizacion con la media y desviacion estandar de CLIP.

La seleccion del backbone se realizo sobre validacion con generadores no vistos del conjunto Community Forensics: ViT-B/16 obtuvo un ROC-AUC de 0,9593 (C=10,0) y ViT-L/14 un ROC-AUC de 0,9791 (C=3,0). El autor eligio B/16 por su menor coste. El umbral de decision (0,469) se fijo con el indice de Youden sobre esa misma validacion. Los conjuntos de test no se usaron para ninguna decision de entrenamiento ni de seleccion.

## Capacidades

- Clasificacion binaria de imagenes: devuelve una probabilidad de que la imagen sea sintetica (generada por IA).
- Deteccion sobre fotogramas de video: el modelo se evalua tambien a nivel de fotograma y de video agregado.
- Generalizacion a generadores no vistos: la evaluacion incluye generadores de imagen (flux.2-klein-9b, gpt-image-1.5, midjourney-7, sora-2, veo-3, entre otros) y de video (HunyuanVideo 1.5, Wan 2.2/2.6, Veo 3.1, Kling 3.0, Grok Imagine).
- Salida calibrada con umbral fijo (0,4686) y puntuacion continua para ajustar el punto de operacion.
- No dispone de generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un clasificador de vision.

## Casos de uso

- Moderacion de contenido en plataformas: clasificar imagenes subidas por usuarios con el umbral 0,4686 para derivar a revision humana las que superen el punto de operacion, ajustando el umbral segun la tolerancia a falsos positivos.
- Verificacion de fotoperiodismo y contenidos informativos: comprobar si una imagen o fotograma de video distribuido en redes sociales es sintetico antes de su publicacion o difusion.
- Deteccion de deepfakes y videos sinteticos en pipelines de video: aplicar el detector fotograma a fotograma y agregar por video; la evaluacion en DF26 muestra ROC-AUC de 0,685 a nivel de video con generadores no vistos.
- Analisis forense de material audiovisual: generar una puntuacion por imagen para priorizar casos en investigaciones de fraude o desinformacion.
- Filtrado en conjuntos de datos de entrenamiento: detectar y eliminar imagenes generadas por IA en datasets recopilados de la web antes de usarlos para entrenar otros modelos.
- Control de calidad en marketplaces y anuncios: marcar imagenes de producto potencialmente generadas por IA para cumplir politicas de transparencia.
- Integracion como componente en un pipeline de moderacion multimodal: al ser un clasificador ligero de 0,2 GB con backbone CLIP estandar, puede ejecutarse en CPU o GPU modesta junto a otros filtros.

## Benchmarks y rendimiento

Resultados de test publicados por el autor (umbral 0,469):

| Conjunto | Nivel | Real / Falso | Accuracy | Balanced acc. | Precision | Recall | F1 | ROC-AUC | FPR | FNR |
|---|---|---|---|---|---|---|---|---|---|---|
| OpenFake test: generadores de imagen no vistos | imagen | 2999 / 3000 | 0,658 | 0,658 | 0,608 | 0,890 | 0,722 | 0,809 | 0,575 | 0,110 |
| DF26: generadores de video no vistos (2026) | fotograma | 2168 / 19360 | 0,363 | 0,589 | 0,955 | 0,306 | 0,463 | 0,679 | 0,129 | 0,694 |
| DF26: generadores de video no vistos (2026) | video | 271 / 2420 | 0,359 | 0,588 | 0,956 | 0,302 | 0,459 | 0,685 | 0,126 | 0,698 |
| OpenFake validacion: generadores vistos | imagen | 1498 / 1500 | 0,828 | 0,828 | 0,781 | 0,911 | 0,841 | 0,921 | 0,256 | 0,089 |
| FF++ videos reales de test (solo falsas alarmas) | fotograma | 1120 / 0 | 0,997 | 0,499 | 0,000 | 0,000 | 0,000 | n/a | 0,003 | 0,000 |
| FF++ videos reales de test (solo falsas alarmas) | video | 140 / 0 | 1,000 | 0,500 | 0,000 | 0,000 | 0,000 | n/a | 0,000 | 0,000 |

Seleccion de backbone en validacion (generadores no vistos de Community Forensics):

| Backbone | Mejor C | ROC-AUC de validacion |
|---|---|---|
| B16 | 10,0 | 0,9593 |
| L14 | 3,0 | 0,9791 |

Rendimiento por generador en OpenFake test (generadores no vistos, extracto):

| Generador | Imagenes falsas | Recall | ROC-AUC vs real |
|---|---|---|---|
| flux.2-klein-9b | 360 | 0,814 | 0,704 |
| gpt-image-1.5 | 360 | 0,972 | 0,922 |
| illustrious | 360 | 0,994 | 0,957 |
| midjourney-7 | 360 | 0,794 | 0,679 |
| z-image-turbo | 360 | 0,883 | 0,781 |
| veo-3 | 313 | 0,920 | 0,837 |
| wan-video-2.5 | 161 | 0,969 | 0,910 |
| recraft-v3 | 136 | 0,559 | 0,516 |
| ernie-image-turbo | 84 | 0,905 | 0,848 |
| sora-2 | 84 | 0,941 | 0,867 |
| lumina-17-2-25 | 74 | 1,000 | 0,929 |
| gpt-image-2 | 63 | 0,889 | 0,844 |
| nano-banana-pro | 48 | 0,958 | 0,855 |
| seedream-v5.0 | 47 | 0,979 | 0,931 |
| aurora-20-1-25 | 41 | 0,829 | 0,700 |
| recraft-v2 | 36 | 0,917 | 0,761 |
| ideogram-2.0 | 35 | 0,829 | 0,691 |
| ernie-image | 34 | 0,971 | 0,860 |
| frames-23-1-25 | 26 | 1,000 | 0,847 |
| halfmoon-4-4-25 | 18 | 0,722 | 0,604 |

Rendimiento por generador en DF26 (generadores de video no vistos, 2026):

| Generador | Videos falsos | Recall | ROC-AUC vs real |
|---|---|---|---|
| HunyuanVideo_1.5_14b_i2v | 271 | 0,140 | 0,542 |
| HunyuanVideo_1.5_14b_t2v | 271 | 0,181 | 0,632 |
| LTX_2.3_distilled_i2v | 271 | 0,114 | 0,524 |
| LTX_2.3_distilled_t2v | 271 | 0,173 | 0,610 |
| Wan_2.2_14b_i2v | 271 | 0,129 | 0,532 |
| Wan_2.2_14b_t2v | 271 | 0,354 | 0,766 |
| Veo_3.1 | 200 | 0,410 | 0,813 |
| Grok_Imagine | 199 | 0,899 | 0,951 |
| Kling_3.0 | 198 | 0,384 | 0,814 |
| Wan_2.6 | 197 | 0,492 | 0,849 |

Rendimiento por generador en OpenFake validacion (generadores vistos, extracto):

| Generador | Imagenes falsas | Recall | ROC-AUC vs real |
|---|---|---|---|
| one-obsession-17-red-sdxl | 37 | 1,000 | 0,981 |
| cyberrealistic-pony-v14.1 | 36 | 0,917 | 0,918 |
| novaanimexl_ilv140 | 35 | 1,000 | 0,995 |
| playground-v2.5-1024px-aesthetic | 35 | 0,971 | 0,958 |
| sdxl-juggernaut | 34 | 0,912 | 0,919 |
| animagine-xl-3.1 | 33 | 0,970 | 0,970 |
| sd-3.5 | 33 | 0,849 | 0,879 |
| seedream-v4.5 | 33 | 0,909 | 0,953 |
| sd-xl-v1.0-vae-fix | 32 | 1,000 | 0,993 |
| dalle-3 | 30 | 0,967 | 0,969 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,2 GB con el vision tower en fp16; la inferencia completa cabe en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y graficas integradas con soporte de inferencia CLIP.
- Opciones de despliegue: la libreria indicada es `transformers`; el autor menciona un modulo `core/ai_detector.py` del repositorio del proyecto, aunque no se enlaza. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables al ser un clasificador de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El autor compara dos backbones CLIP (B/16 y L/14) en validacion, con ROC-AUC de 0,9593 y 0,9791 respectivamente, pero no se incluyen otros detectores de imagenes generadas por IA como referencia.

## Limitaciones y advertencias

- Rendimiento bajo en generadores de video no vistos: en DF26 el recall a nivel de video es 0,302 y el FNR 0,698, con ROC-AUC de 0,685. Generadores como HunyuanVideo 1.5 o LTX 2.3 presentan recall por debajo de 0,20.
- Falsos positivos elevados en imagenes no vistas: en OpenFake test la tasa de falsos positivos es 0,575 con precision 0,608; el umbral 0,4686 no es adecuado para todos los dominios sin recalibracion.
- Riesgo de deriva con generadores nuevos: el umbral se fijo sobre validacion con generadores no vistos de Community Forensics; generadores futuros o dominios distintos pueden degradar el rendimiento.
- Posible sesgo por composicion del dataset de entrenamiento: no se documenta la distribucion de generadores ni de imagenes reales usadas en el entrenamiento.
- Dependencia del preprocesado: el resultado depende de aplicar exactamente el preprocesado CLIP (redimensionado bicubico a 224, recorte central, normalizacion con media y desviacion estandar de CLIP); desviaciones pueden alterar la probabilidad.
- Licencia MIT: permite uso comercial, pero el backbone CLIP original tambien es MIT y se debe conservar la atribucion correspondiente.
- Es un clasificador de vision sin componente de texto: no admite prompts, tool calling ni razonamiento; su uso en produccion debe combinarse con otros filtros.
- No se documentan sesgos demograficos ni de contenido especificos.

## Enlaces

- Hugging Face: https://huggingface.co/metallurgical/ai-generated-detector-clip
- Backbone CLIP ViT-B/16 (referenciado en la model card): https://huggingface.co/openai/clip-vit-base-patch16
- Repositorio del proyecto con `core/ai_detector.py` y `training/ai_train_eval.py`: no disponible (no se enlaza en la informacion proporcionada)
