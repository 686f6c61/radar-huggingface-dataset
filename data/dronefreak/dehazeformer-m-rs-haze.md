# dronefreak/dehazeformer-m-rs-haze

## Resumen

DehazeFormer-M es un modelo de vision transformer disenado especificamente para la eliminacion de niebla (dehazing) en imagenes individuales. Lo desarrolla el autor IDKiro y esta basado en la arquitectura DehazeFormer, publicada en el paper "Vision Transformers for Single Image Dehazing" (IEEE TIP 2023). Esta ficha concreta corresponde a un espejo no oficial mantenido por el usuario dronefreak, que reproduce exactamente los pesos oficiales y anade un archivo `model.safetensors`, un `config.json` y una evaluacion independiente. El checkpoint esta entrenado sobre el dataset RS-Haze, orientado a imagenes de teledeteccion (remote sensing).

El modelo resuelve el problema de restaurar imagenes aereas o satelitales afectadas por niebla atmosferica, un paso critico en pipelines de teledeteccion donde la visibilidad condiciona tareas posteriores de segmentacion, deteccion o clasificacion. Con 4,78 millones de parametros, es un modelo compacto que puede ejecutarse en hardware modesto.

Su relevancia actual radica en que ofrece un rendimiento verificado (PSNR 39,71 dB y SSIM 0,971 sobre el test de RS-Haze, coincidiendo con lo reportado en el paper) con una licencia MIT permisiva y un formato de pesos directamente cargable, lo que facilita su integracion en produccion sin dependencias de frameworks pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer (variante M), transformer U-shaped estilo Swin adaptado para dehazing |
| Parametros totales | 4.783.408 (4,64 M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen; admite cualquier resolucion, con padding interno) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`dehazeformer-m.pth`) |

## Arquitectura y entrenamiento

DehazeFormer es un transformer con forma de U al estilo Swin, adaptado especificamente para dehazing. Introduce varias modificaciones respecto al transformer convencional: sustituye LayerNorm por RescaleNorm (RLN en el codigo), emplea ReLU en lugar de GELU, anade una convolucion en paralelo a la atencion por ventanas y fusiona las conexiones skip mediante selective-kernel (SK) fusion. La red predice un mapa por pixel de `K` y `B` y genera la salida como `K * I - B + I`, una forma aprendida del modelo de dispersion atmosferica.

El checkpoint fue entrenado sobre la particion de entrenamiento de RS-Haze, compuesta por 51.300 imagenes con niebla procedentes de 5.700 escenas Landsat-8, cubriendo niebla ligera, moderada y densa. La evaluacion se realizo sobre el test de RS-Haze (2.700 imagenes con niebla de 300 escenas). No se documentan en la informacion disponible detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO (tecnicas no aplicables a este tipo de modelo de regresion de imagen).

## Capacidades

- Restauracion de imagenes: elimina niebla atmosferica de imagenes individuales, devolviendo una version limpia de la escena.
- Teledeteccion: entrenado especificamente sobre imagenes Landsat-8, por lo que esta optimizado para escenas aereas y satelitales.
- Resolucion arbitraria: admite cualquier tamano de imagen, ya que la red aplica padding interno.
- Inferencia determinista: modelo de regresion de imagen a imagen, sin generacion estocastica ni modo de razonamiento.
- Sin soporte de tool calling, function calling ni agentes: no es un modelo de lenguaje.
- Sin capacidades multilingues: no procesa texto.
- Sin capacidades especiales de vision mas alla del dehazing (no hace deteccion, segmentacion ni captioning).

## Casos de uso

- Preprocesado en pipelines de teledeteccion: limpiar imagenes Landsat-8 antes de tareas de segmentacion de cultivos, deteccion de cambios o clasificacion de cobertura del suelo, mejorando la calidad de la entrada a los modelos posteriores.
- Monitorizacion agricola: restaurar imagenes satelitales con niebla para calcular indices de vegetacion (NDVI, etc.) sobre escenas que de otro modo quedarian descartadas por baja visibilidad.
- Analisis de zonas costeras y masas de agua: eliminar la neblina atmosferica que degrada la deteccion de limites costeros o calidad del agua en imagenes opticas.
- Generacion de datasets limpios: usar el modelo para aumentar o limpiar conjuntos de imagenes aereas de entrenamiento, reduciendo el sesgo introducido por la niebla.
- Despliegue en edge o hardware modesto: con menos de 5 M de parametros, puede ejecutarse en CPU o GPUs de consumo para procesar lotes de imagenes en estaciones locales.
- Investigacion en restauracion de imagen: servir como baseline reproducible (pesos verificados, metrica reproducida) para comparar nuevos metodos de dehazing en el dominio de teledeteccion.
- Integracion en visores o sistemas de alerta: preprocesar imagenes en tiempo casi real antes de mostrarlas a operadores o de alimentar sistemas de alerta temprana.

## Benchmarks y rendimiento

Resultados sobre el test de RS-Haze (2.700 imagenes con niebla de 300 escenas):

| Metrica | Reportado en el paper (Tabla IV) | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 39,71 | 39,71 |
| SSIM | 0,971 | 0,971 |

La evaluacion se realizo con el codigo oficial, inferencia a resolucion completa, PSNR sobre la salida recortada (clamped) y SSIM (pytorch-msssim) sobre imagenes con average pooling de `round(min(H, W) / 256)`, siguiendo el criterio de los autores. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que no aplican a un modelo de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 4,78 M de parametros (unos 19 MB en FP32), el modelo cabe holgadamente en cualquier GPU, incluso en tarjetas integradas.
- GPU recomendadas: cualquier GPU moderna es suficiente; para procesar lotes grandes o imagenes de alta resolucion se recomienda una RTX 3060 o superior, o una A100/H100 para volumen alto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU para imagenes individuales.
- Opciones de despliegue: al ser un modelo de imagen con codigo en un unico archivo sin dependencia de framework, se ejecuta con PyTorch directamente; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con otras variantes de la familia DehazeFormer (espejos del mismo autor), segun los datos medidos recogidos en la model card:

| Repositorio | Variante | Entrenado en | Parametros | PSNR / SSIM |
|---|---|---|---|---|
| dehazeformer-t-reside-its | DehazeFormer-T | RESIDE-ITS | 0,69 M | 35,15 / 0,989 |
| dehazeformer-s-reside-its | DehazeFormer-S | RESIDE-ITS | 1,28 M | 36,79 / 0,992 |
| dehazeformer-b-reside-its | DehazeFormer-B | RESIDE-ITS | 2,52 M | 37,84 / 0,994 |
| dehazeformer-m-reside-its | DehazeFormer-M | RESIDE-ITS | 4,64 M | 38,46 / 0,994 |
| dehazeformer-l-reside-its | DehazeFormer-L | RESIDE-ITS | 25,45 M | 40,05 / 0,996 |
| dehazeformer-w-reside-its | DehazeFormer-W | RESIDE-ITS | 9,69 M | 39,19 / 0,995 |
| dehazeformer-m-rs-haze (este) | DehazeFormer-M | RS-Haze | 4,64 M | 39,71 / 0,971 |

Las variantes entrenadas en RESIDE-ITS se evaluan sobre SOTS indoor, por lo que sus cifras no son directamente comparables con las de RS-Haze (dominio distinto). No se dispone en la informacion proporcionada de comparativas con modelos de dehazing de otros autores.

## Limitaciones y advertencias

- Transferencia a imagenes reales: los modelos entrenados con niebla sintetica pueden no generalizar bien a fotografias reales con niebla; los propios autores lo advierten en su README.
- Dominio especifico: entrenado sobre imagenes Landsat-8 de teledeteccion; su rendimiento en fotografias terrestres o de otro tipo de sensor no esta garantizado.
- Sesgos del dataset: el comportamiento del modelo hereda los sesgos y la distribucion de RS-Haze (escenas Landsat-8, tipos de niebla concretos); escenas fuera de esa distribucion pueden degradarse.
- Riesgo de artefactos: al ser un modelo de restauracion, puede introducir artefactos, sobrecorreccion o perdida de detalle fino en zonas con niebla densa.
- Licencia: MIT, permisiva para uso comercial, pero el espejo es no oficial y los pesos originales provienen del repositorio de IDKiro/DehazeFormer.
- Sin garantias de produccion: el repositorio es un espejo comunitario con 0 descargas en el momento de la consulta; conviene validar el modelo en el caso de uso concreto antes de desplegarlo.
- Ausencia de cuantizaciones documentadas: no se ofrecen variantes cuantizadas ni formatos optimizados para inferencia acelerada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/dehazeformer-m-rs-haze
- Dataset RS-Haze (espejo): https://huggingface.co/datasets/dronefreak/RS-Haze
- Repositorio oficial de codigo: https://github.com/IDKiro/DehazeFormer
- Paper: https://doi.org/10.1109/TIP.2023.3256763 (Vision Transformers for Single Image Dehazing, IEEE TIP 2023)
- Libreria SSIM usada en la evaluacion: https://github.com/VainF/pytorch-msssim
- Otros espejos de la familia: https://huggingface.co/dronefreak/dehazeformer-t-reside-its, https://huggingface.co/dronefreak/dehazeformer-s-reside-its, https://huggingface.co/dronefreak/dehazeformer-b-reside-its, https://huggingface.co/dronefreak/dehazeformer-m-reside-its, https://huggingface.co/dronefreak/dehazeformer-l-reside-its, https://huggingface.co/dronefreak/dehazeformer-w-reside-its
