# dronefreak/dehazeformer-b-rs-haze

## Resumen

DehazeFormer-B (RS-Haze) es un checkpoint de restauracion de imagen especializado en eliminacion de niebla (dehazing) sobre imagenes de teledeteccion. Lo desarrolla el autor original IDKiro en el repositorio oficial DehazeFormer, y esta ficha corresponde a un espejo no oficial publicado por el usuario dronefreak en Hugging Face. El modelo resuelve la tarea de image-to-image: recibe una imagen con niebla y devuelve la misma escena sin ella, prediciendo parametros de dispersion atmosferica por pixel.

Se trata de una variante "basic" (B) de la arquitectura DehazeFormer, un transformer con forma de U al estilo Swin adaptado especificamente al dehazing. Con solo 2,52 millones de parametros (2.714.220 en el fichero safetensors), es un modelo muy ligero que cabe holgadamente en cualquier GPU consumer y permite inferencia en tiempo real sobre imagenes de gran tamano.

Su relevancia actual radica en que esta entrenado sobre RS-Haze, un conjunto de 51.300 imagenes con niebla derivadas de 5.700 escenas Landsat-8, cubriendo niebla ligera, moderada y densa. Alcanza 39,87 dB de PSNR y 0,971 de SSIM en el split de test, cifras que reproducen exactamente las del paper original (IEEE TIP 2023). El espejo anade pesos en safetensors, config.json y una evaluacion independiente, lo que facilita su uso sin depender del formato original de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer-B (transformer U-shaped estilo Swin con RescaleNorm, ReLU y convolucion en paralelo a la atencion por ventanas) |
| Parametros totales | 2,52 M (2.714.220 en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, acepta cualquier resolucion de imagen; el padding es interno) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y PyTorch original (dehazeformer-b.pth) |

## Arquitectura y entrenamiento

DehazeFormer es un transformer con estructura encoder-decoder en forma de U inspirado en Swin. Introduce tres modificaciones clave respecto al transformer visual estandar: sustituye LayerNorm por RescaleNorm (RLN en el codigo), emplea ReLU en lugar de GELU, y anade una convolucion en paralelo a la atencion por ventanas para capturar contexto local. Las conexiones skip se fusionan mediante selective-kernel (SK) fusion, lo que permite combinar caracteristicas de distintas escalas de forma adaptativa. La red no predice directamente la imagen limpia, sino un mapa por pixel de K y B, y compone la salida como K * I - B + I, una forma aprendida del modelo de dispersion atmosferica.

El entrenamiento se realizo sobre el split de entrenamiento de RS-Haze: 51.300 imagenes con niebla procedentes de 5.700 escenas Landsat-8, con niveles de niebla ligera, moderada y densa. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de esa descripcion, ni si hubo tecnicas de RLHF o DPO (no aplicables en un modelo de restauracion de imagen). El checkpoint es el original del autor, sin modificaciones en los pesos; el espejo solo elimina el prefijo `module.` introducido por DataParallel y anade metadatos.

## Capacidades

- Restauracion de imagen: eliminacion de niebla en imagenes RGB, devolviendo una estimacion de la escena limpia.
- Prediccion del modelo de dispersion atmosferica: genera mapas K y B por pixel que explican la atenuacion y la luz atmosferica.
- Procesamiento a resolucion completa: acepta cualquier tamano de imagen, con padding interno, sin necesidad de redimensionar.
- Especializacion en teledeteccion: entrenado sobre imagenes Landsat-8, adecuado para escenas aereas y satelitales.
- Manejo de distintos niveles de niebla: ligera, moderada y densa, segun la composicion del dataset de entrenamiento.
- Inferencia ligera: 2,52 M de parametros, ejecutable en CPU y GPU consumer.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni audio: es exclusivamente un modelo image-to-image.

## Casos de uso

- Preprocesado de imagenes satelitales: limpiar escenas Landsat-8 con niebla antes de tareas de segmentacion, clasificacion de cultivos o deteccion de cambios, mejorando la calidad de los datos de entrada a pipelines de teledeteccion.
- Monitorizacion medioambiental: recuperar visibilidad en imagenes aereas para seguimiento de incendios, inundaciones o deforestacion en regiones con alta presencia de niebla.
- Agricultura de precision: aplicar dehazing a imagenes de satelite para estimar indices de vegetacion (NDVI y similares) en zonas afectadas por niebla, donde la reflectancia se ve distorsionada.
- Restauracion de archivos historicos de teledeteccion: procesar lotes de imagenes Landsat-8 almacenadas con niebla para su reutilizacion en estudios retrospectivos.
- Generacion de datasets de entrenamiento: usar el modelo para limpiar pares hazy/clear y aumentar la cantidad de datos utiles para entrenar otros modelos de vision.
- Despliegue en dispositivos con recursos limitados: al tener 2,52 M de parametros, puede ejecutarse en CPU o en GPUs de gama baja para procesamiento por lotes en entornos sin aceleradores dedicados.
- Integracion en pipelines de vision por computador: como etapa de preprocesado previa a modelos de deteccion de objetos o segmentacion semantica en imagenes aereas.

## Benchmarks y rendimiento

Resultados en el test de RS-Haze (2.700 imagenes con niebla de 300 escenas), segun la model card:

| Metrica | Paper (Tabla IV) | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 39,87 | 39,87 |
| SSIM | 0,971 | 0,971 |

La evaluacion se realizo con el codigo oficial, inferencia a resolucion completa, PSNR sobre la salida clampada y SSIM con pytorch-msssim sobre imagenes promediadas por round(min(H, W) / 256). No se han publicado en la informacion disponible resultados comparativos con otros modelos de dehazing en el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con fp32 para imagenes de tamano moderado; el modelo en si ocupa unos 11 MB en fp32 (2,52 M de parametros), por lo que la memoria dominante es la de las activaciones de la imagen.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y similares. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en modelos integrados.
- Opciones de despliegue: inferencia directa con PyTorch y el codigo oficial del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 2,52 M de parametros se espera baja latencia, pero no se aportan cifras medidas.

## Comparativa con modelos similares

La model card incluye una tabla de otros espejos de DehazeFormer con sus resultados medidos. Se comparan aqui las variantes de la misma familia:

| Modelo | Variante | Entrenado en | Parametros | PSNR / SSIM |
|---|---|---|---|---|
| dehazeformer-t-reside-its | DehazeFormer-T | RESIDE-ITS | 0,69 M | 35,15 / 0,989 |
| dehazeformer-s-reside-its | DehazeFormer-S | RESIDE-ITS | 1,28 M | 36,79 / 0,992 |
| dehazeformer-b-reside-its | DehazeFormer-B | RESIDE-ITS | 2,52 M | 37,84 / 0,994 |
| dehazeformer-m-reside-its | DehazeFormer-M | RESIDE-ITS | 4,64 M | 38,46 / 0,994 |
| dehazeformer-w-reside-its | DehazeFormer-W | RESIDE-ITS | 9,69 M | 39,19 / 0,995 |
| dehazeformer-l-reside-its | DehazeFormer-L | RESIDE-ITS | 25,45 M | 40,05 / 0,996 |
| dehazeformer-b-rs-haze (este) | DehazeFormer-B | RS-Haze | 2,52 M | 39,87 / 0,971 |

No se dispone en la informacion proporcionada de comparaciones con arquitecturas de dehazing alternativas (por ejemplo, AOD-Net, FFA-Net o DCP), por lo que la comparativa se limita a la propia familia DehazeFormer.

## Limitaciones y advertencias

- Generalizacion limitada: los modelos entrenados con niebla sintetica pueden no transferir bien a fotografias reales con niebla; los propios autores lo advierten en su README.
- Dominio restringido: entrenado exclusivamente sobre imagenes Landsat-8 de teledeteccion; su rendimiento en fotografia convencional, escenas urbanas o interiores no esta garantizado.
- Riesgo de artefactos: al predecir K y B por pixel, puede introducir artefactos o sobrecorreccion en zonas con niebla muy densa o con estructuras complejas.
- Sin capacidades linguisticas ni multimodales: no procesa texto, audio ni video; es unicamente image-to-image.
- Licencia MIT: permite uso comercial y modificacion, pero el espejo no ofrece garantias sobre los pesos originales mas alla de la licencia del repositorio oficial.
- Es un espejo no oficial: aunque los pesos son identicos al original, la responsabilidad del mantenimiento recae en el autor del espejo, no en los autores del paper.
- Sin cuantizaciones documentadas: no se ofrecen variantes en fp16, int8 ni GGUF, lo que limita su uso en frameworks de inferencia optimizada.
- Idiomas: no aplica, pero conviene senalar que no hay soporte de metadatos multilingues ni de descripciones textuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/dehazeformer-b-rs-haze
- Dataset RS-Haze (espejo): https://huggingface.co/datasets/dronefreak/RS-Haze
- Codigo oficial: https://github.com/IDKiro/DehazeFormer
- Paper: https://doi.org/10.1109/TIP.2023.3256763
- Espejo DehazeFormer-T (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-t-reside-its
- Espejo DehazeFormer-S (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-s-reside-its
- Espejo DehazeFormer-B (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-b-reside-its
- Espejo DehazeFormer-M (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-m-reside-its
- Espejo DehazeFormer-L (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-l-reside-its
- Espejo DehazeFormer-W (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-w-reside-its
- Libreria pytorch-msssim: https://github.com/VainF/pytorch-msssim
