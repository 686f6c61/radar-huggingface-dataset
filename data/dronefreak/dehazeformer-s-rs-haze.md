# dronefreak/dehazeformer-s-rs-haze

## Resumen

DehazeFormer-S entrenado sobre RS-Haze es un modelo de restauracion de imagen especializado en eliminacion de niebla (dehazing) en imagenes de teledeteccion. Lo desarrolla el autor original IDKiro en el repositorio oficial IDKiro/DehazeFormer, y esta ficha corresponde a un espejo no oficial publicado por el usuario dronefreak que replica los pesos sin modificar y anade un archivo `model.safetensors`, un `config.json` y una evaluacion independiente. Resuelve el problema de recuperar la reflectancia de escenas Landsat-8 afectadas por niebla ligera, moderada o densa.

Se trata de una variante pequena (S) de la familia DehazeFormer, un transformer de vision con forma de U al estilo Swin adaptado especificamente para dehazing. Con solo 1,28 millones de parametros (1.383.188 segun el archivo safetensors), es un modelo extremadamente ligero pensado para inferencia rapida y despliegue en entornos con recursos limitados.

Su relevancia actual radica en que demuestra que una arquitectura transformer muy compacta puede alcanzar 39,57 dB de PSNR y 0,970 de SSIM en el conjunto de test de RS-Haze, igualando los numeros reportados en el paper IEEE TIP 2023. El espejo anade trazabilidad (hash SHA-256 del checkpoint original) y reproducibilidad de metricas, lo que facilita su uso en investigacion de restauracion de imagenes satelitales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer-S (transformer de vision con forma de U, estilo Swin) |
| Parametros totales | 1.383.188 (1,28 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y pth, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`dehazeformer-s.pth`) |

## Arquitectura y entrenamiento

DehazeFormer es un transformer de vision con estructura encoder-decoder en forma de U inspirado en Swin Transformer, adaptado especificamente para la tarea de dehazing. Introduce varias modificaciones respecto al Swin original: sustituye LayerNorm por RescaleNorm (RLN en el codigo), emplea ReLU en lugar de GELU, anade una convolucion en paralelo a la atencion por ventanas y fusiona las conexiones skip mediante selective-kernel (SK) fusion. La red predice un valor por pixel de K y B y produce la salida como `K * I - B + I`, una forma aprendida del modelo de dispersion atmosferica. Esta variante S es la version pequena de la familia.

El checkpoint se entreno sobre el split de entrenamiento de RS-Haze, compuesto por 51.300 imagenes con niebla procedentes de 5.700 escenas Landsat-8, cubriendo niebla ligera, moderada y densa. No se dispone de informacion sobre el numero exacto de tokens, la composicion detallada del dataset ni sobre el uso de RLHF o DPO, ya que es un modelo de restauracion de imagen y no de lenguaje. La evaluacion se realizo sobre el split de test de RS-Haze (2.700 imagenes con niebla de 300 escenas), con inferencia a resolucion completa, PSNR sobre la salida recortada y SSIM calculado con pytorch-msssim sobre imagenes promediadas por `round(min(H, W) / 256)`, siguiendo el procedimiento de los autores.

## Capacidades

- Restauracion de imagen: eliminacion de niebla en imagenes individuales, devolviendo una version limpia de la escena.
- Teledeteccion: entrenado especificamente sobre escenas Landsat-8, por lo que esta optimizado para imagenes satelitales con niebla.
- Procesamiento a resolucion completa: acepta cualquier tamano de imagen, ya que la red rellena internamente (padding) y produce la salida a la misma resolucion.
- Modelo imagen-a-imagen: pipeline `image-to-image` con entrada y salida RGB normalizadas en el rango [-1, 1].
- Sin capacidades de texto: no soporta generacion de lenguaje, tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: no procesa lenguaje natural.
- Sin modo thinking, vision general, audio ni otras capacidades especiales mas alla del dehazing.

## Casos de uso

- Preprocesado de imagenes satelitales: aplicar el modelo a escenas Landsat-8 antes de tareas de segmentacion, clasificacion de cultivos o deteccion de cambios, de modo que la niebla no degrade las metricas posteriores. Su entrenamiento especifico en RS-Haze lo hace adecuado para este dominio.
- Monitorizacion medioambiental: limpiar series temporales de imagenes con niebla para analizar la evolucion de masas de agua, vegetacion o zonas urbanas en regiones con cobertura nubosa frecuente.
- Agricultura de precision: mejorar la visibilidad de parcelas en imagenes satelitales con niebla ligera o moderada para estimar indices de vegetacion (NDVI) con mayor fiabilidad.
- Restauracion de archivos de teledeteccion: procesar lotes de imagenes historicas con niebla para su publicacion en catalogos o su uso en modelos de aprendizaje automatico que requieran entradas limpias.
- Pipeline de vision por computador: integrar el modelo como etapa de preprocesado en sistemas de deteccion de objetos o segmentacion semantica sobre imagenes aereas, aprovechando su bajo coste computacional (1,28 M de parametros).
- Investigacion en restauracion de imagen: usar el checkpoint como linea base reproducible en experimentos de dehazing, gracias a la evaluacion independiente publicada y a los pesos verificados con hash.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,28 M de parametros, puede ejecutarse en CPU o en GPUs de gama baja para procesar imagenes individuales o lotes pequenos.

## Benchmarks y rendimiento

Resultados en el test de RS-Haze (2.700 imagenes con niebla de 300 escenas):

| Metrica | Reportado en el paper (Tabla IV) | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 39,57 | 39,57 |
| SSIM | 0,970 | 0,970 |

Los numeros medidos coinciden con los del paper. La evaluacion se realizo con el checkpoint oficial y el codigo oficial, reproduciendo exactamente la metrica de `test.py`: inferencia a resolucion completa, PSNR sobre la salida recortada y SSIM con pytorch-msssim sobre imagenes promediadas por `round(min(H, W) / 256)`.

Comparativa de los espejos de la familia DehazeFormer publicados por el mismo autor (PSNR/SSIM medidos por el en cada conjunto de test):

| Repositorio | Variante | Entrenado en | Parametros | PSNR / SSIM |
|---|---|---|---|---|
| dehazeformer-t-reside-its | DehazeFormer-T | RESIDE-ITS | 0,69 M | 35,15 / 0,989 |
| dehazeformer-s-reside-its | DehazeFormer-S | RESIDE-ITS | 1,28 M | 36,79 / 0,992 |
| dehazeformer-b-reside-its | DehazeFormer-B | RESIDE-ITS | 2,52 M | 37,84 / 0,994 |
| dehazeformer-m-reside-its | DehazeFormer-M | RESIDE-ITS | 4,64 M | 38,46 / 0,994 |
| dehazeformer-l-reside-its | DehazeFormer-L | RESIDE-ITS | 25,45 M | 40,05 / 0,996 |
| dehazeformer-w-reside-its | DehazeFormer-W | RESIDE-ITS | 9,69 M | 39,19 / 0,995 |
| dehazeformer-s-rs-haze (este) | DehazeFormer-S | RS-Haze | 1,28 M | 39,57 / 0,970 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para imagenes de tamano moderado, dado que el modelo tiene 1,28 M de parametros (unos 5,5 MB en fp32). La memoria dominante sera la de las activaciones de la imagen de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 no aportan ventaja significativa frente a GPUs de gama media por el reducido tamano del modelo. Una GTX 1650 o incluso una iGPU puede ejecutarlo.
- Cabe en cualquier GPU consumer: si, en todas las GPU consumer actuales e incluso en CPU para imagenes individuales.
- Opciones de despliegue: el modelo se carga con PyTorch puro y el codigo oficial del repositorio IDKiro/DehazeFormer (un unico archivo sin dependencias de framework). No se han publicado integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR / SSIM en RS-Haze | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DehazeFormer-S (RS-Haze, este) | 1,28 M | no aplica | 39,57 / 0,970 | MIT | Hugging Face (espejo) |
| DehazeFormer-T (RESIDE-ITS) | 0,69 M | no aplica | no disponible en RS-Haze | MIT | Hugging Face (espejo) |
| DehazeFormer-B (RESIDE-ITS) | 2,52 M | no aplica | no disponible en RS-Haze | MIT | Hugging Face (espejo) |
| DehazeFormer-L (RESIDE-ITS) | 25,45 M | no aplica | no disponible en RS-Haze | MIT | Hugging Face (espejo) |

No se dispone de datos de otros modelos de dehazing comparables evaluados sobre RS-Haze en la informacion proporcionada. Las variantes de la familia DehazeFormer entrenadas en RESIDE-ITS no son directamente comparables porque se evaluan sobre SOTS indoor, no sobre RS-Haze.

## Limitaciones y advertencias

- Transferencia limitada a imagenes reales: los modelos entrenados con niebla sintetica pueden no transferirse bien a fotografias reales con niebla; los autores lo advierten en su README. RS-Haze es un dataset de teledeteccion, por lo que el rendimiento fuera de ese dominio no esta garantizado.
- Dominio restringido: entrenado exclusivamente sobre escenas Landsat-8; su comportamiento en imagenes aereas de dron, camaras terrestres u otros satelites no esta validado.
- Riesgo de artefactos: como todo modelo de restauracion, puede introducir artefactos, sobrecorreccion o perdida de detalle en zonas con niebla muy densa o con estructuras finas.
- Sin capacidades de lenguaje: no es utilizable para tareas de texto, agentes ni razonamiento; cualquier expectativa en ese sentido es erronea.
- Licencia MIT: permite uso comercial y modificacion, pero el espejo es no oficial; para produccion se recomienda verificar el checkpoint original contra el hash SHA-256 incluido en el `config.json`.
- Modelo muy pequeno: su reducido numero de parametros limita la calidad en escenas complejas frente a variantes mayores como DehazeFormer-L (25,45 M), que alcanza 40,05 dB en RESIDE-ITS.
- Sin datos de sesgo: no se han publicado analisis de sesgos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/dehazeformer-s-rs-haze
- Dataset RS-Haze (espejo): https://huggingface.co/datasets/dronefreak/RS-Haze
- Repositorio oficial de codigo: https://github.com/IDKiro/DehazeFormer
- Paper (IEEE TIP 2023): https://doi.org/10.1109/TIP.2023.3256763
- Espejo DehazeFormer-T (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-t-reside-its
- Espejo DehazeFormer-S (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-s-reside-its
- Espejo DehazeFormer-B (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-b-reside-its
- Espejo DehazeFormer-M (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-m-reside-its
- Espejo DehazeFormer-L (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-l-reside-its
- Espejo DehazeFormer-W (RESIDE-ITS): https://huggingface.co/dronefreak/dehazeformer-w-reside-its
- Libreria pytorch-msssim: https://github.com/VainF/pytorch-msssim
