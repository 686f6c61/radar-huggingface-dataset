# Be-Un-Merre-Human/Anime-Character-Embedder

## Resumen

Anime-Character-Embedder es un modelo de extraccion de caracteristicas de imagen especializado en re-identificacion de personajes de anime en modalidad open-set. Lo desarrolla el usuario Be-Un-Merre-Human y parte del backbone DINOv3 ViT-B/16 de Meta (facebook/dinov3-vitb16-pretrain-lvd1689m), sobre el que se han fusionado adaptadores LoRA y anadido una cabeza de proyeccion de 512 dimensiones. El resultado es un encoder que, dada una imagen recortada de un personaje, devuelve un embedding L2-normalizado cuya similitud coseno permite decidir si dos recortes corresponden al mismo personaje.

El modelo resuelve un problema concreto: la verificacion y agrupacion de personajes en contenido de animacion, donde los rasgos faciales y de vestuario son estilizados y los modelos genericos de re-identificacion fallan. Al estar entrenado con objetivos de metric learning (SubCenterArcFace y XBMSupCon) sobre un split open-set de 284 clases de entrenamiento, 35 de validacion y 36 de test, esta disenado para reconocer personajes no vistos durante el entrenamiento.

Es relevante porque integra el LoRA en los pesos base (no requiere instalar peft ni descargar el modelo base por separado), expone un umbral de decision calibrado en config.json y se distribuye con licencia MIT, lo que facilita su despliegue en pipelines de indexado y busqueda de personajes. Con 86,7 millones de parametros y un repositorio de 1,0 GB, es ligero para inferencia en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-B/16 (12 capas, parche 16x16, rejilla 24x24) con LoRA fusionado y cabeza de proyeccion a 512 dimensiones |
| Parametros totales | 86.713.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 384x384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (sujeta ademas a los terminos de la licencia upstream de DINOv3) |
| Formato de pesos | safetensors |
| Dimension del embedding | 512 (L2-normalizado) |
| Metrica de similitud | similitud coseno (producto escalar de vectores normalizados) |
| Umbral de decision | almacenado en config.json como `threshold` |
| Tamano de entrada | 384x384 con letterbox (relleno gris 128) |
| Tamano del repositorio | 1,0 GB |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

El backbone es un DINOv3 ViT-B/16 de 12 capas con entrada de 384x384 y rejilla de parches de 24x24. Sobre el se aplicaron adaptadores LoRA con rango 16 y alpha 32 en las proyecciones q_proj, k_proj, v_proj y o_proj, posteriormente fusionados en los pesos base para que la inferencia no dependa de peft ni de una descarga separada del modelo original. El pooling concatena el token [CLS] (pooler_output) con la media de los tokens de parche, excluyendo los tokens de registro. La cabeza de proyeccion sigue la secuencia LayerNorm, Linear(2*hidden, 512), LayerNorm, GELU, Dropout(0,10) y Linear(512, 512, bias=False), con normalizacion L2 final.

El entrenamiento se realizo con un split open-set (personajes disjuntos entre particiones): 284 clases de entrenamiento, 35 de validacion y 36 de test. El muestreo por lotes es P x K balanceado con P=16 y K=4, con ponderacion de clases suavizada por temperatura de 0,5. Los objetivos combinados son SubCenterArcFace (3 subcentros, margen de 20 grados incrementado a lo largo de 6 epocas, escala 32), XBMSupCon (peso 2,0, temperatura 0,1, memoria de 8192) y una perdida de anclaje coseno con profesor congelado (peso 0,75). Como regularizacion se aplicaron desbloqueo progresivo de LoRA en 4 etapas con decaimiento de LR por capa de 0,75, EMA con decaimiento 0,995, recorte con preservacion de aspecto y letterbox (relleno gris 128), color jitter que preserva el tono (hue=0,0), compresion JPEG aleatoria, desenfoque y erasing.

## Capacidades

- Extraccion de embeddings de imagen de 512 dimensiones L2-normalizados para recortes de personajes de anime.
- Verificacion de identidad entre dos recortes mediante similitud coseno y umbral calibrado en config.json.
- Re-identificacion open-set: el modelo esta entrenado para distinguir personajes no presentes en el conjunto de entrenamiento.
- Agrupacion y clustering de recortes por personaje a partir de la matriz de similitudes.
- Busqueda por similitud (image retrieval) en una base de embeddings precalculados.
- Inferencia por lotes en GPU con soporte de TTA opcional mediante flip horizontal (promediado y renormado de embeddings).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de audio.
- No se documentan capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Indexado de personajes en catalogos de anime: extraer embeddings de recortes de personajes de cada episodio y almacenarlos en una base vectorial para permitir busqueda por similitud y agrupacion posterior por personaje. El modelo es adecuado porque devuelve vectores normalizados de 512 dimensiones directamente comparables con producto escalar.
- Verificacion de continuidad de personaje entre fotogramas: dado un recorte de referencia, comprobar si los recortes de otros fotogramas superan el umbral calibrado para confirmar que pertenecen al mismo personaje, util en tareas de seguimiento y anotacion.
- Deduplicacion de personajes en datasets de entrenamiento: agrupar recortes con similitud coseno alta para detectar personajes repetidos o etiquetas duplicadas antes de entrenar otros modelos.
- Etiquetado asistido de escenas: asignar automaticamente el personaje identificado a cada recorte de un episodio, reduciendo el trabajo manual de anotacion en proyectos de vision.
- Busqueda visual en aplicaciones de fans y archivos: permitir que un usuario suba un recorte y recupere imagenes o fotogramas del mismo personaje a partir de la similitud de embeddings.
- Control de calidad en pipelines de generacion de imagen: comprobar que las imagenes generadas de un personaje mantienen consistencia de identidad frente a una referencia, usando el umbral como criterio de aceptacion.
- Analisis de presencia y tiempo en pantalla: contar apariciones de un personaje en una serie combinando deteccion de recortes con la verificacion de identidad del embedder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 86,7 millones de parametros; en precision completa (fp32) ocupa aproximadamente 350 MB de pesos, y en fp16/bf16 alrededor de 175 MB. Con activaciones para lotes pequenos de imagenes de 384x384, el uso de VRAM se situa en el rango de 0,5-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; cabe en RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 y H100. En CPU tambien es viable para lotes pequenos, aunque con mayor latencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; el cuello de botella sera el preprocesado de imagenes y el tamano de lote, no la memoria.
- Opciones de despliegue: carga mediante transformers con AutoModel.from_pretrained y trust_remote_code=True (requiere torch, transformers, safetensors, torchvision y Pillow). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. Puede servirse con un servidor propio (FastAPI, TorchServe) o exportarse a ONNX si se necesita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card menciona TTA opcional con flip horizontal, que duplica el coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Embedding | Licencia | Enfoque |
|---|---|---|---|---|---|
| Anime-Character-Embedder | 86,7 M | 384x384 | 512-d L2 | MIT (sujeta a DINOv3) | Re-ID open-set de personajes de anime |
| DINOv3 ViT-B/16 (base) | ~86 M | 224x224 o 384x384 | 768-d (CLS) | Licencia DINOv3 | Features visuales generales |
| CLIP ViT-B/32 | ~150 M | 224x224 | 512-d | MIT (variantes) | Vision-lenguaje zero-shot |
| ArcFace sobre ResNet50 | ~25 M | 112x112 | 512-d | Variable | Re-ID facial generico |

La comparativa se basa en caracteristicas publicas conocidas de los modelos alternativos; no se dispone de datos de rendimiento comparativo del modelo evaluado frente a ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizo sobre un conjunto de 284 clases de personajes de anime; el rendimiento puede degradarse en estilos artisticos, franquicias o disenos muy alejados de la distribucion de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la verificacion de identidad, especialmente con personajes visualmente similares o con cambios de vestuario y peinado.
- Limitaciones de contexto o idioma: no tiene capacidades linguisticas; no se documenta el idioma ni el origen de los datos de entrenamiento. La entrada esta fijada a 384x384 con letterbox, por lo que recortes muy pequenos o con mucho fondo pueden perder informacion.
- Restricciones de licencia: el modelo se publica con licencia MIT, pero al derivar de DINOv3 ViT-B/16 su uso y redistribucion quedan sujetos tambien a los terminos de la licencia upstream de DINOv3, ademas de las restricciones del dataset de entrenamiento (no detalladas en la model card).
- Caveats para produccion: es necesario usar trust_remote_code=True porque incluye codigo personalizado (configuration_anime_embedder.py y modeling_anime_embedder.py); conviene fijar la misma version mayor de transformers usada en la exportacion para garantizar la coincidencia de los prefijos de capas del backbone. El umbral de decision esta calibrado en validacion y transferido a test, por lo que deberia revalidarse en el dominio de produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia publica de uso en produccion ni de evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Be-Un-Merre-Human/Anime-Character-Embedder
- Modelo base: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
