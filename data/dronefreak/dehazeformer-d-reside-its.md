# dronefreak/dehazeformer-d-reside-its

## Resumen

DehazeFormer-D es un modelo de vision transformer disenado para la eliminacion de niebla en imagenes individuales (single image dehazing). Lo desarrolla el autor independiente conocido como dronefreak, que publica un espejo no oficial de los pesos originales de DehazeFormer del repositorio IDKiro/DehazeFormer, presentados en el paper "Vision Transformers for Single Image Dehazing" (IEEE TIP 2023). Este checkpoint concreto ha sido entrenado sobre el subconjunto ITS del dataset RESIDE.

El modelo resuelve la tarea de image-to-image de restaurar una imagen limpia a partir de una entrada con niebla. La variante D es una de las dos variantes extra (-W y -D) que el release oficial incluye pero que el paper no describe: usa el layout de DehazeFormer-B con la profundidad duplicada. Cuenta con 5.376.284 parametros segun los tensores de safetensors, aunque la model card cita 4,98M.

Su relevancia es practica: ofrece pesos verificados, un fichero safetensors sin el prefijo `module.` de DataParallel, configuracion y evaluacion independiente. En SOTS indoor mide 39,43 dB de PSNR y 0,995 de SSIM, cifras que no se pueden comparar con el paper porque la variante no esta descrita alli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer, variante D (layout de -B con profundidad duplicada, Swin-style U-shaped Transformer) |
| Parametros totales | 5.376.284 (safetensors); la model card cita 4,98M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, admite cualquier tamano de imagen con padding interno) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; pesos en fp32) |
| Idiomas soportados | no disponible (modelo de imagen, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y pytorch (`dehazeformer-d.pth`) |

## Arquitectura y entrenamiento

DehazeFormer es un transformer con forma de U al estilo Swin adaptado a dehazing. Sustituye LayerNorm por RescaleNorm (RLN en el codigo), usa ReLU en lugar de GELU, anade una convolucion en paralelo a la window attention y fusiona las skip connections mediante selective-kernel (SK) fusion. La red predice un mapa por pixel de `K` y `B` y produce la salida como `K * I - B + I`, una forma aprendida del modelo de scattering atmosferico.

El entrenamiento se realizo sobre el subconjunto ITS de RESIDE-Standard: 13.990 pares hazy/clean procedentes de 1.399 escenas de interior, durante 300 epocas. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de restauracion de imagen. La innovacion destacable es la propia formulacion del modelo de scattering aprendido y la fusion SK de skip connections.

## Capacidades

- Restauracion de imagen: elimina la niebla de una fotografia y devuelve una imagen limpia en RGB.
- Procesamiento image-to-image con cualquier resolucion de entrada (la red aplica padding interno).
- Inferencia determinista en modo evaluacion, sin muestreo estocastico.
- Trabajo en rango de valores [-1, 1] en la entrada y salida, con recorte a ese rango.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Restauracion de fotografias de interior con niebla: el modelo esta entrenado sobre ITS, con escenas de interior, y es adecuado para limpiar imagenes de habitaciones o pasillos con niebla sintetica o ligera.
- Preprocesado en pipelines de vision por computador: aplicar dehazing antes de deteccion de objetos o segmentacion en entornos con baja visibilidad mejora la entrada de los modelos posteriores.
- Vigilancia y camaras de interior: limpiar fotogramas con condensacion o calima antes de analitica, dado el bajo coste computacional de 5,4M de parametros.
- Prototipado e investigacion en restauracion de imagen: servir como baseline reproducible con pesos verificados y evaluacion independiente en SOTS indoor.
- Educacion y demos: el modelo se carga en pocas lineas con el codigo oficial y permite ilustrar tecnicas de transformers para vision.
- Integracion en herramientas de edicion fotografica: como paso de preprocesado para recuperar contraste y color en imagenes con velo atmosferico.
- Evaluacion comparativa de variantes: la familia de espejos (T, S, B, M, L, D) permite medir el compromiso entre parametros y PSNR/SSIM en el mismo dataset.

## Benchmarks y rendimiento

Resultados medidos por el autor del espejo sobre SOTS indoor (500 pares):

| Metrica | Valor |
|---|---|
| PSNR (dB) | 39,43 |
| SSIM | 0,995 |
| Reportado en el paper | no reportado (variante no descrita) |

Comparativa dentro de la familia de espejos sobre RESIDE-ITS:

| Variante | Parametros | PSNR / SSIM |
|---|---|---|
| DehazeFormer-T | 0,69M | 35,15 / 0,989 |
| DehazeFormer-S | 1,28M | 36,79 / 0,992 |
| DehazeFormer-B | 2,52M | 37,84 / 0,994 |
| DehazeFormer-M | 4,64M | 38,46 / 0,994 |
| DehazeFormer-D | 5,38M | 39,43 / 0,995 |
| DehazeFormer-L | 25,45M | 40,05 / 0,996 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB en fp32 para una imagen de tamano moderado; el modelo tiene 5,4M de parametros.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o A100 lo ejecutan con holgura, pero tambien una GPU integrada o CPU.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3060 o superiores, y en CPU con latencia aceptable.
- Opciones de despliegue: PyTorch nativo con el codigo oficial de IDKiro/DehazeFormer; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tamano).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DehazeFormer-D (este) | 5,38M | no aplica | 39,43 | MIT | Hugging Face (espejo) |
| DehazeFormer-B | 2,52M | no aplica | 37,84 | MIT | Hugging Face (espejo) |
| DehazeFormer-L | 25,45M | no aplica | 40,05 | MIT | Hugging Face (espejo) |

No se dispone de datos de otros modelos de dehazing (por ejemplo, FFA-Net o AECR-Net) en la informacion proporcionada, por lo que la comparativa se limita a la propia familia DehazeFormer.

## Limitaciones y advertencias

- Entrenado sobre niebla sintetica de interiores (ITS); puede no transferir bien a fotografias reales con niebla, como advierte el propio autor.
- No hay resultados publicados en el paper para esta variante, por lo que la cifra de 39,43 dB es una medicion independiente sin referencia oficial.
- Riesgo de artefactos y sobrecorreccion en imagenes fuera de la distribucion de entrenamiento.
- El modelo no procesa texto ni mantiene conversacion; cualquier uso linguistico queda fuera de su alcance.
- La licencia MIT permite uso comercial, pero al ser un espejo no oficial conviene verificar la procedencia de los pesos originales.
- La discrepancia entre los 4,98M de la model card y los 5.376.284 parametros reales conviene tenerla en cuenta al documentar el modelo.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/dehazeformer-d-reside-its
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Codigo oficial: https://github.com/IDKiro/DehazeFormer
- Paper: https://doi.org/10.1109/TIP.2023.3256763
- Espejo DehazeFormer-T: https://huggingface.co/dronefreak/dehazeformer-t-reside-its
- Espejo DehazeFormer-S: https://huggingface.co/dronefreak/dehazeformer-s-reside-its
- Espejo DehazeFormer-B: https://huggingface.co/dronefreak/dehazeformer-b-reside-its
- Espejo DehazeFormer-M: https://huggingface.co/dronefreak/dehazeformer-m-reside-its
- Espejo DehazeFormer-L: https://huggingface.co/dronefreak/dehazeformer-l-reside-its
- Libreria SSIM usada: https://github.com/VainF/pytorch-msssim
