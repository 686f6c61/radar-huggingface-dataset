# metallurgical/ai-generated-detector-clip-v22

## Resumen

`metallurgical/ai-generated-detector-clip-v22` es un detector binario de imagenes y fotogramas de video generados por IA desarrollado por el usuario de Hugging Face `metallurgical`. No es un modelo generativo, sino un clasificador: combina la torre de vision congelada de `openai/clip-vit-base-patch16` (copia en fp16) con una regresion logistica lineal entrenada sobre el vector `pooler_output` normalizado. La salida es una probabilidad P(IA) aplicada mediante sigmoide, con umbral de decision calibrado en 0,3308.

El modelo resuelve un problema de creciente relevancia practica: distinguir contenido sintetico de contenido real en un ecosistema donde los generadores de imagen y video evolucionan cada pocos meses (Flux, Midjourney, GPT-Image, Veo, Sora, Kling, Wan, HunyuanVideo). Al mantener la torre CLIP congelada y entrenar solo una cabeza lineal, el coste de entrenamiento es minimo y el artefacto resultante ocupa aproximadamente 0,2 GB, lo que facilita su despliegue en entornos con recursos limitados.

La version v22 se presenta explicitamente como un ajuste disenado tras observar los resultados de test de la version 1, por lo que el autor advierte que los conjuntos de test no son completamente ciegos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 congelado (torre de vision) + regresion logistica lineal sobre `pooler_output` normalizado |
| Parametros totales | No disponible de forma explicita; la torre ViT-B/16 ronda los 86 M de parametros y el repo pesa 0,2 GB en fp16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en fp16 (`clip_vision.safetensors`) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (torre CLIP en fp16) y `ai_head.json` (cabeza lineal) |

## Arquitectura y entrenamiento

La arquitectura es un extractor de caracteristicas visuales congelado seguido de un clasificador lineal. La torre de vision es una copia en fp16 de `openai/clip-vit-base-patch16`, con parches de 16x16 y resolucion de entrada de 224x224. El preprocesado consiste en redimensionar el lado corto a 224 con interpolacion bicubica, recorte central y normalizacion con media y desviacion tipica de CLIP, replicando el pipeline de `core/ai_detector.py` del repositorio del proyecto. La cabeza es una regresion logistica sobre el vector `pooler_output` normalizado: P(IA) = sigmoide(w · normalize(pooler_output) + b).

El entrenamiento se limita a la cabeza lineal, con seleccion de hiperparametro C mediante validacion sobre generadores de imagen y video no vistos y fotos y videos reales reservados. La tabla de seleccion de modelo reporta para el backbone B16 con todas las capas y C = 10,0 un AUC de validacion de 0,9948 en imagen y 0,9990 en video, con una puntuacion combinada de 0,9969. El umbral de decision de 0,3308 se obtiene maximizando el estadistico J de Youden sobre validacion. El autor indica que el diseno se hizo despues de ver los resultados de test de la version 1, de modo que los conjuntos de test no son totalmente ciegos.

## Capacidades

- Clasificacion binaria de imagenes: devuelve una probabilidad de que una imagen haya sido generada por IA.
- Clasificacion de fotogramas de video: el mismo pipeline se aplica a frames individuales.
- Clasificacion a nivel de video: el autor reporta evaluacion agregando predicciones por video, con resultados ligeramente superiores a los de fotograma.
- Deteccion de imagenes generadas por modelos de difusion modernos (Flux, SDXL, SD 1.5, DALL-E 3, Midjourney, Ideogram, Recraft, Seedream, GPT-Image) y de video (Veo, Sora, Kling, Wan, HunyuanVideo, LTX, Grok Imagine).
- Entrada de imagen con preprocesado CLIP estandar; no requiere texto ni prompt.
- No dispone de tool calling, generacion de texto, razonamiento multi-paso ni capacidades de agente: es un clasificador puro.
- No soporta vision multimodal conversacional ni audio.

## Casos de uso

- Moderacion de contenido en plataformas: filtrar imagenes subidas por usuarios con una probabilidad de IA y aplicar umbrales por politica; el modelo ocupa 0,2 GB y puede ejecutarse en CPU o GPU modesta, lo que permite desplegarlo en el borde del pipeline de subida.
- Verificacion de autenticidad en medios: periodistas y verificadores pueden pasar fotos y fotogramas de video por el detector para obtener una senal cuantitativa antes de la revision humana, especialmente util en imagenes de estilo fotorrealista donde los generadores modernos obtienen recall alto (por ejemplo, illustrious con recall 1,000 y AUC 0,996).
- Deteccion de fraude en KYC: comprobar si las fotos de documento o selfies presentadas en un proceso de alta han sido sintetizadas, usando el umbral 0,3308 calibrado por el autor como punto de partida y ajustandolo segun la tasa de falsos positivos tolerada.
- Analisis forense de video: extraer fotogramas de un video sospechoso y agregar las probabilidades por fotograma para obtener una puntuacion a nivel de video; los resultados de DF26 muestran AUC de 0,772 a nivel de video frente a 0,763 por fotograma.
- Filtrado de datasets de entrenamiento: eliminar imagenes sinteticas de un corpus antes de entrenar otro modelo generativo, reduciendo contaminacion y sesgos de distribucion; la precision alta (0,964 en DF26) permite usar el detector como filtro conservador.
- Monitorizacion de campanas de desinformacion: procesar lotes de imagenes y videos difundidos en redes para cuantificar la proporcion de contenido sintetico por fuente y por periodo, aprovechando el rendimiento en generadores recientes como Veo 3.1 (recall 0,880) o Wan 2.6 (recall 0,878).
- Control de calidad en pipelines de generacion: detectar si una imagen supuestamente real usada como referencia en un flujo de edicion ha sido ya sintetizada, evitando acumulacion de artefactos.

## Benchmarks y rendimiento

Resultados de test reportados por el autor (conjuntos no completamente ciegos, segun su propia advertencia):

| Conjunto de evaluacion | Nivel | Real / Fake | Accuracy | Balanced acc. | Precision | Recall | F1 | ROC-AUC | FPR | FNR |
|---|---|---|---|---|---|---|---|---|---|---|
| OpenFake test: generadores de imagen no vistos | imagen | 2999 / 3000 | 0,823 | 0,823 | 0,779 | 0,902 | 0,836 | 0,924 | 0,256 | 0,098 |
| DF26: generadores de video no vistos (2026) | fotograma | 2168 / 19360 | 0,577 | 0,684 | 0,964 | 0,550 | 0,700 | 0,763 | 0,182 | 0,450 |
| DF26: generadores de video no vistos (2026) | video | 271 / 2420 | 0,594 | 0,692 | 0,965 | 0,569 | 0,716 | 0,772 | 0,184 | 0,431 |
| 140k faces: StyleGAN vs FFHQ | imagen | 2000 / 2000 | 0,506 | 0,506 | 0,791 | 0,017 | 0,033 | 0,682 | 0,004 | 0,983 |
| OpenFake validacion: generadores vistos | imagen | 1497 / 1500 | 0,910 | 0,910 | 0,868 | 0,968 | 0,915 | 0,982 | 0,148 | 0,032 |
| FF++ videos reales de test (solo falsas alarmas) | fotograma | 1120 / 0 | 0,990 | 0,495 | 0,000 | 0,000 | 0,000 | n/a | 0,010 | 0,000 |
| FF++ videos reales de test (solo falsas alarmas) | video | 140 / 0 | 0,993 | 0,496 | 0,000 | 0,000 | 0,000 | n/a | 0,007 | 0,000 |
| TIP-I2V Pika + I2VGen-XL (validacion, no vistos) | fotograma | 0 / 2400 | 0,995 | 0,497 | 1,000 | 0,995 | 0,997 | n/a | 0,000 | 0,005 |
| TIP-I2V Pika + I2VGen-XL (validacion, no vistos) | video | 0 / 600 | 0,997 | 0,498 | 1,000 | 0,997 | 0,998 | n/a | 0,000 | 0,003 |

Recall por generador en OpenFake test (generadores de imagen no vistos):

| Generador | Imagenes fake | Recall | ROC-AUC vs real |
|---|---|---|---|
| flux.2-klein-9b | 360 | 0,731 | 0,814 |
| gpt-image-1.5 | 360 | 0,969 | 0,973 |
| illustrious | 360 | 1,000 | 0,996 |
| midjourney-7 | 360 | 0,803 | 0,850 |
| z-image-turbo | 360 | 0,917 | 0,933 |
| veo-3 | 312 | 0,981 | 0,976 |
| wan-video-2.5 | 164 | 0,994 | 0,986 |
| recraft-v3 | 141 | 0,688 | 0,777 |
| sora-2 | 83 | 0,988 | 0,973 |
| ernie-image-turbo | 82 | 0,902 | 0,935 |
| lumina-17-2-25 | 74 | 0,946 | 0,957 |
| gpt-image-2 | 60 | 0,917 | 0,949 |
| nano-banana-pro | 47 | 0,979 | 0,965 |
| seedream-v5.0 | 46 | 1,000 | 0,980 |
| aurora-20-1-25 | 42 | 0,952 | 0,959 |
| recraft-v2 | 38 | 1,000 | 0,949 |
| ernie-image | 34 | 0,971 | 0,959 |
| ideogram-2.0 | 33 | 0,879 | 0,889 |
| frames-23-1-25 | 24 | 1,000 | 0,967 |
| halfmoon-4-4-25 | 20 | 0,600 | 0,761 |

Recall por generador en DF26 (video no visto, 2026):

| Generador | Videos fake | Recall | ROC-AUC vs real |
|---|---|---|---|
| HunyuanVideo_1.5_14b_i2v | 271 | 0,262 | 0,608 |
| HunyuanVideo_1.5_14b_t2v | 271 | 0,638 | 0,809 |
| LTX_2.3_distilled_i2v | 271 | 0,373 | 0,685 |
| LTX_2.3_distilled_t2v | 271 | 0,553 | 0,788 |
| Wan_2.2_14b_i2v | 271 | 0,199 | 0,557 |
| Wan_2.2_14b_t2v | 271 | 0,598 | 0,819 |
| Veo_3.1 | 200 | 0,880 | 0,908 |
| Grok_Imagine | 199 | 0,854 | 0,903 |
| Kling_3.0 | 198 | 0,742 | 0,862 |
| Wan_2.6 | 197 | 0,878 | 0,917 |

En el conjunto 140k faces (StyleGAN vs FFHQ) el recall es de 0,017 con AUC 0,682, lo que indica que el modelo practicamente no detecta caras generadas por StyleGAN.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para la torre ViT-B/16 (aproximadamente 170 MB de pesos) mas el overhead de activaciones de una imagen 224x224; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4090, T4, L4 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU con latencia aceptable para procesamiento por lotes.
- Opciones de despliegue: `transformers` (libreria declarada en la model card), exportacion a ONNX o TensorRT para latencia baja, y ejecucion en CPU mediante PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un ViT-B/16 a 224x224, el coste por imagen es bajo y el throughput en GPU es alto, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con otros detectores de imagenes generadas por IA. Como referencia estructural, el modelo se apoya en `openai/clip-vit-base-patch16` (licencia MIT, aproximadamente 86 M de parametros en la torre de vision), que es el unico componente comparable documentado en la ficha.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| metallurgical/ai-generated-detector-clip-v22 | Torre ViT-B/16 (~86 M) + cabeza lineal | Imagen 224x224 | AUC 0,924 en OpenFake test (imagen), 0,772 en DF26 (video) | MIT | Hugging Face, 0 descargas |
| openai/clip-vit-base-patch16 | ~86 M (torre de vision) | Imagen 224x224 | No es un detector; es el backbone congelado | MIT | Hugging Face |
| Otros detectores de IA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente que el diseno de la v22 se hizo tras ver los resultados de test de la v1, por lo que los conjuntos de test no son completamente ciegos y las metricas pueden estar optimistamente sesgadas.
- Rendimiento muy bajo en caras generadas por StyleGAN: recall 0,017 y AUC 0,682 en el conjunto 140k faces. No es fiable para detectar deepfakes faciales de ese tipo.
- Rendimiento bajo en generadores de video no vistos de 2026, especialmente en modos imagen-a-video: recall 0,199 en Wan_2.2_14b_i2v, 0,262 en HunyuanVideo_1.5_14b_i2v y 0,373 en LTX_2.3_distilled_i2v. El modelo tiende a clasificar estos videos como reales.
- Tasa de falsos positivos del 25,6 % en OpenFake test (imagen), lo que implica que una de cada cuatro imagenes reales se marca como generada por IA con el umbral 0,3308. En aplicaciones con consecuencias legales o de moderacion automatica esto exige revision humana.
- El umbral 0,3308 esta calibrado para el equilibrio entre sensibilidad y especificidad del conjunto de validacion; en produccion conviene recalibrarlo segun la politica de cada aplicacion.
- El modelo solo clasifica imagenes y fotogramas; no genera texto ni ofrece explicaciones, por lo que no puede justificar sus decisiones.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrece ninguna garantia sobre el rendimiento en dominios no cubiertos por los conjuntos de evaluacion.
- No se documentan sesgos por demografia, estilo artistico o tipo de contenido mas alla de los conjuntos evaluados; el rendimiento varia fuertemente por generador (recall 0,600 en halfmoon-4-4-25 frente a 1,000 en illustrious).
- El repositorio tiene 0 descargas y 0 likes, sin senales de adopcion ni mantenimiento continuado; la fecha de creacion es el 17 de diciembre de 2026 y la actualizacion tres segundos despues, lo que sugiere una publicacion unica sin iteraciones posteriores registradas.

## Enlaces

- Hugging Face: https://huggingface.co/metallurgical/ai-generated-detector-clip-v22
- Backbone CLIP: https://huggingface.co/openai/clip-vit-base-patch16 (referenciado en la model card)
- Repositorio del proyecto con `core/ai_detector.py` y `training/ai_train_eval.py`: no disponible como URL en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
