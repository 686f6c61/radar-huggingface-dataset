# dronefreak/dehazeformer-b-reside-its

## Resumen

DehazeFormer-B es un modelo de vision transformer diseñado especificamente para la eliminacion de niebla en imagenes individuales (single image dehazing). Lo desarrolla el equipo de IDKiro y se publico originalmente en el articulo "Vision Transformers for Single Image Dehazing" (IEEE TIP 2023). Este repositorio concreto, alojado por el usuario dronefreak, es un espejo no oficial de los pesos oficiales, con los tensores sin modificar y una copia adicional en formato safetensors.

El modelo resuelve el problema de recuperar una imagen limpia a partir de una entrada con niebla, aprendiendo una forma parametrizada del modelo de dispersion atmosferica: predice por pixel los coeficientes K y B y compone la salida como K * I - B + I. Con 2,52 millones de parametros (2.714.220 segun los tensores de safetensors), es un modelo muy compacto orientado a restauracion de imagen, no a generacion de texto ni a tareas multimodales generales.

Es relevante ahora porque ofrece un punto de partida reproducible y ligero para pipelines de vision por computador que necesitan preprocesar imagenes degradadas por niebla, con resultados verificados que igualan los del paper original (37,84 dB de PSNR y 0,994 de SSIM en SOTS indoor) y una licencia MIT permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer, variante B (Swin-style U-shaped Transformer con RescaleNorm, ReLU y convolucion en paralelo a la atencion por ventanas) |
| Parametros totales | 2.714.220 (2,52 M segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; acepta cualquier resolucion, con padding interno) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`dehazeformer-b.pth`) |

## Arquitectura y entrenamiento

DehazeFormer es un transformer con forma de U al estilo Swin adaptado a dehazing. Sustituye LayerNorm por RescaleNorm (RLN en el codigo), usa ReLU en lugar de GELU, anade una convolucion en paralelo a la atencion por ventanas y fusiona las conexiones skip mediante selective-kernel (SK) fusion. La red predice un K y un B por pixel y genera la salida como K * I - B + I, una forma aprendida del modelo de dispersion atmosferica. El codigo del modelo es un unico fichero sin dependencias de framework mas alla de PyTorch.

El checkpoint se entreno sobre el conjunto ITS de RESIDE-Standard, con 13.990 pares imagen con niebla / imagen limpia procedentes de 1.399 escenas de interior, durante 300 epocas. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion adicional del dataset mas alla de RESIDE-ITS. La innovacion tecnica principal es la combinacion de RescaleNorm, atencion por ventanas con convolucion paralela y SK fusion, que permite un modelo muy pequeno (2,52 M de parametros) con resultados competitivos en restauracion.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing) en color RGB.
- Restauracion de imagen de entrada a salida (pipeline image-to-image) con cualquier resolucion, gracias al padding interno.
- Prediccion de coeficientes fisicos por pixel (K y B) integrados en la formulacion del modelo de dispersion atmosferica.
- Inferencia determinista y ligera: no requiere muestreo ni decodificacion generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Preprocesado en pipelines de vision artificial: aplicar el modelo como etapa previa a tareas de deteccion, segmentacion o reconocimiento en escenas con niebla, ya que mejora el contraste y reduce la dispersion atmosferica antes de alimentar el modelo principal.
- Vigilancia y videovigilancia en exteriores: limpiar fotogramas con niebla antes del analisis, aprovechando que el modelo acepta cualquier resolucion y es muy ligero (2,52 M de parametros).
- Fotografia computacional y edicion: restaurar fotografias con niebla como paso de postproduccion, con una licencia MIT que permite integrarlo en herramientas comerciales.
- Vehiculos autonomos y ADAS: mejorar la visibilidad de camaras en condiciones de baja visibilidad como modulo de preprocesado en tiempo real, dado el bajo coste computacional del modelo.
- Teledeteccion y drones: corregir imagenes aereas afectadas por neblina antes de tareas de cartografia o inspeccion, aunque conviene validar la transferencia a dominios aereos.
- Investigacion en restauracion de imagen: servir como baseline reproducible y ligero para comparar nuevas tecnicas de dehazing, con pesos verificados que igualan las metricas del paper.
- Despliegue en dispositivos con recursos limitados: al ser un modelo de 2,52 M de parametros, cabe en CPU y en GPUs de gama baja para procesamiento por lotes.

## Benchmarks y rendimiento

Resultados en SOTS indoor (500 pares), segun la model card:

| Metrica | Reportado en el paper (Tabla IV) | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 37,84 | 37,84 |
| SSIM | 0,994 | 0,994 |

Comparativa entre variantes de DehazeFormer medidas por el autor del espejo (PSNR / SSIM en SOTS indoor para RESIDE-ITS):

| Repositorio | Variante | Entrenado en | Parametros | PSNR / SSIM |
|---|---|---|---|---|
| dehazeformer-t-reside-its | DehazeFormer-T | RESIDE-ITS | 0,69 M | 35,15 / 0,989 |
| dehazeformer-s-reside-its | DehazeFormer-S | RESIDE-ITS | 1,28 M | 36,79 / 0,992 |
| dehazeformer-b-reside-its (este) | DehazeFormer-B | RESIDE-ITS | 2,52 M | 37,84 / 0,994 |
| dehazeformer-m-reside-its | DehazeFormer-M | RESIDE-ITS | 4,64 M | 38,46 / 0,994 |
| dehazeformer-w-reside-its | DehazeFormer-W | RESIDE-ITS | 9,69 M | 39,19 / 0,995 |
| dehazeformer-l-reside-its | DehazeFormer-L | RESIDE-ITS | 25,45 M | 40,05 / 0,996 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, en conjuntos de niebla real) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para una imagen individual en precision FP32, dado el tamano de 2,52 M de parametros; el consumo dominante es el de las activaciones segun la resolucion de entrada.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090, A100 o H100 procesan lotes grandes con holgura, aunque el modelo esta sobredimensionado para ellas.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (incluso integradas o CPU), por su reducido tamano.
- Opciones de despliegue: inferencia directa con PyTorch y el codigo oficial de DehazeFormer (un unico fichero); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (SOTS indoor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DehazeFormer-B (este) | 2,52 M | cualquier resolucion de imagen | 37,84 dB PSNR / 0,994 SSIM | MIT | Hugging Face (espejo) y repo oficial |
| DehazeFormer-S | 1,28 M | cualquier resolucion de imagen | 36,79 dB PSNR / 0,992 SSIM | MIT | Hugging Face (espejo) y repo oficial |
| DehazeFormer-M | 4,64 M | cualquier resolucion de imagen | 38,46 dB PSNR / 0,994 SSIM | MIT | Hugging Face (espejo) y repo oficial |
| DehazeFormer-L | 25,45 M | cualquier resolucion de imagen | 40,05 dB PSNR / 0,996 SSIM | MIT | Hugging Face (espejo) y repo oficial |

No se dispone en la informacion proporcionada de datos de otros modelos de dehazing (por ejemplo, basados en CNN como AOD-Net o MSBDN) para una comparativa cruzada; no disponible.

## Limitaciones y advertencias

- Los modelos entrenados con niebla sintetica pueden no transferirse bien a fotografias reales con niebla; los propios autores lo advierten en su README.
- El entrenamiento se limita a escenas de interior (ITS de RESIDE); el rendimiento en escenas de exterior o aereas no esta verificado.
- Riesgo de artefactos o alucinacion de texturas en zonas muy degradadas, comun en modelos de restauracion.
- No es un modelo linguistico ni multimodal: no procesa texto, audio ni tareas de razonamiento.
- Es un espejo no oficial: aunque los pesos son identicos y la evaluacion es independiente, la procedencia debe verificarse contra el repositorio oficial.
- La licencia MIT permite uso comercial, pero conviene revisar la licencia del codigo y datos originales (RESIDE) para cumplir sus terminos.
- No se documentan sesgos especificos ni cuantizaciones oficiales; el rendimiento en produccion dependera de la resolucion de entrada y del hardware.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/dehazeformer-b-reside-its
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Paper: https://doi.org/10.1109/TIP.2023.3256763
- Codigo oficial: https://github.com/IDKiro/DehazeFormer
- Espejo DehazeFormer-T: https://huggingface.co/dronefreak/dehazeformer-t-reside-its
- Espejo DehazeFormer-S: https://huggingface.co/dronefreak/dehazeformer-s-reside-its
- Espejo DehazeFormer-M: https://huggingface.co/dronefreak/dehazeformer-m-reside-its
- Espejo DehazeFormer-W: https://huggingface.co/dronefreak/dehazeformer-w-reside-its
- Espejo DehazeFormer-L: https://huggingface.co/dronefreak/dehazeformer-l-reside-its
- pytorch-msssim (metrica SSIM): https://github.com/VainF/pytorch-msssim
