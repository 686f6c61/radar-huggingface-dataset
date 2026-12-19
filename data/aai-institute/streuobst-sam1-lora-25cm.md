# aai-institute/streuobst-sam1-lora-25cm

## Resumen

streuobst-sam1-lora-25cm es un adaptador LoRA de segmentacion de imagenes aerea para la deteccion de Streuobstwiesen (prados de arboles frutales tradicionales) sobre el modelo Segment Anything (SAM) ViT-B de Meta. Lo desarrolla el appliedAI Institute for Europe dentro del proyecto qgis-segment, un plugin de QGIS que localiza estos cultivos en ortofotografias aereas a 0,25 m por pixel.

El modelo no reentrena SAM: congela los pesos base, el prompt encoder y el mask decoder de Meta, y anade adaptadores LoRA de rango 128 sobre las proyecciones query y value del image encoder. La entrada es un tile RGB de 1024 x 1024 px con una unica caja (box) que cubre todo el tile, y la salida es un logit por pixel que el plugin umbraliza en 0 para decidir la clase orquidea. El repositorio pesa 0,4 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia es practica: demuestra que un ajuste LoRA ligero sobre un backbone de segmentacion generalista permite obtener un segmentador especializado de teledeteccion con IoU agrupado de 0,609 en region held-out a 0,5 m de resolucion, comparable al modelo SAM 2.1 por defecto (0,618-0,624) pero con mayor coste de inferencia (2,20 s/km² frente a 1,53 s/km² en V100).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM ViT-B (transformer ViT-B image encoder + prompt encoder + mask decoder) con adaptadores LoRA |
| Parametros totales | no disponible (el repo pesa 0,4 GB; incluye `sam_vit_b.pth` y `lora_rank128.safetensors`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de tile RGB 1024 x 1024 px a 0,25 m/px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (checkpoint base SAM ViT-B) y `.safetensors` (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/sam-vit-base` (checkpoint `sam_vit_b_01ec64.pth` de Meta, sin modificar). Sobre el image encoder se aplican adaptadores LoRA de rango 128 en las proyecciones query y value de las capas de atencion; el prompt encoder y el mask decoder permanecen congelados tal como los publico Meta. La inferencia usa una caja unica sobre el tile completo, tanto en entrenamiento como en uso, y produce un logit de orquidea por pixel.

El entrenamiento se realizo sobre la region de entrenamiento de Benchmark v2 a 0,25 m/px, con una receta seleccionada por un estudio Optuna de 24 trials sobre la region de calibracion: learning rate 1,7e-4 con decaimiento coseno, weight decay 0,031, peso de cross-entropy 8,5 frente a Dice 1, gradient clip 0,1, aumento de datos aereo y un tope del 49% de tiles vacios. Se ejecutaron 37.312 iteraciones con batch 3 en una V100 (seed 123 para el checkpoint final; seeds 456 y 789 para medir la dispersion). Los hiperparametros completos estan en `metadata.json`.

## Capacidades

- Segmentacion binaria por pixel de prados de arboles frutales (Streuobst) en imagenes aereas RGB a 0,25 m/px.
- Segmentacion guiada por prompt: acepta una caja (box) sobre el tile completo.
- Salida como mapa de logits por pixel (orquidea positiva), con umbral configurable (el plugin usa 0; el umbral ajustado en entrenamiento para esta seed es -0,33).
- Deteccion de orquideas pequenas: 79% de las orquideas menores de 0,5 ha en calibracion y 84% en la region held-out.
- Integracion con QGIS mediante el plugin qgis-segment y con un servicio de inferencia y una CLI que exponen el modelo como `sam1-lora-25cm`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni capacidades multilingues.

## Casos de uso

- Cartografia de Streuobstwiesen a escala regional: procesar ortofotografias aereas a 0,25 m/px en tiles de 1024 x 1024 px para generar capas vectoriales de prados de arboles frutales, con IoU agrupado de 0,609 en regiones no vistas.
- Plugin de QGIS para gestores del territorio: el modelo se carga mediante `streuobst.inference.model_specs.load_model("sam1-lora-25cm")` y permite a tecnicos de planificacion identificar parcelas candidatas sobre imagenes que ya manejan en su SIG.
- Monitorizacion de cambios y perdida de superficie: ejecutar el segmentador sobre vuelos de anos distintos y comparar las mascaras para detectar abandono o tala de prados tradicionales.
- Inventario de arboles dispersos para politicas agroambientales: la deteccion del 79-84% de orquideas menores de 0,5 ha permite priorizar inspecciones de campo y solicitudes de subvencion.
- Comparacion y validacion de modelos de segmentacion: al compartir datos, split, tiling y scoring con el modelo SAM 2.1 del proyecto, sirve como referencia para evaluar el impacto de cambiar de backbone o de adaptador.
- Investigacion en adaptacion eficiente de modelos de vision: el ajuste LoRA de rango 128 sobre un backbone congelado es un caso reproducible (receta, seeds y metricas publicadas) para estudiar fine-tuning parametro-eficiente en teledeteccion.
- Procesado por lotes en pipelines de teledeteccion: la CLI y el servicio de inferencia permiten encadenar la segmentacion con recorte de tiles, reescalado a la rejilla comun de 0,5 m y calculo de metricas.

## Benchmarks y rendimiento

IoU agrupado sobre la rejilla comun de 0,5 m, una pasada, sin test-time augmentation:

| Modelo | Calibracion (113 km²) | Region held-out |
|---|---|---|
| streuobst-sam1-lora-25cm (seed 123), cut 0 | 0,658 | 0,609 |
| streuobst-sam1-lora-25cm, tres seeds, cut 0 | 0,657-0,658 | 0,609-0,613 |
| SAM 2.1 modelo por defecto, tres seeds, cut 0 | 0,650-0,660 | 0,618-0,624 |
| streuobst-sam1-lora-25cm con cut ajustado (-0,33) | no disponible | 0,616 |

Con el cut ajustado en tiles de entrenamiento (-0,33 para esta seed), el IoU held-out sube a 0,616, practicamente empatado con SAM 2.1 (0,620). Con el cut 0 que usa el plugin, SAM 2.1 va unos 0,01 por delante. La seed publicada es la mejor de tres en calibracion con cut 0; la region held-out se puntuo una sola vez tras fijar la receta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,4 GB y el backbone es ViT-B con tiles de 1024 x 1024 px, por lo que cabe holgadamente en GPUs consumer de 8-12 GB.
- GPU recomendadas: el entrenamiento se hizo en una V100 con batch 3; para inferencia son adecuadas V100, A100, H100 y GPUs consumer tipo RTX 3090/4090.
- Cabe en GPU consumer: si, con margen amplio dado el tamano del backbone ViT-B y la resolucion de entrada.
- Opciones de despliegue: loader propio del proyecto (`streuobst.inference.model_specs.load_model`), servicio de inferencia y CLI del proyecto qgis-segment, y plugin de QGIS. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: 2,20 s por km² en una V100 para este modelo, frente a 1,53 s/km² del modelo SAM 2.1 del proyecto (datos de la model card de SAM 2.1).

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto / entrada | IoU held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| streuobst-sam1-lora-25cm | SAM ViT-B + LoRA r128 | no disponible (repo 0,4 GB) | tile 1024 x 1024 px a 0,25 m/px | 0,609 (cut 0) / 0,616 (cut -0,33) | Apache-2.0 | Hugging Face (aai-institute) |
| streuobst-sam2.1-25cm | SAM 2.1 | no disponible | mismo tile y resolucion | 0,618-0,624 (tres seeds) | no disponible en la informacion | referenciado en el mismo proyecto |
| SAM ViT-B original (facebook/sam-vit-base) | ViT-B | no disponible | prompts genericos (puntos, cajas, mascaras) | no especializado en orquideas | Apache-2.0 | Hugging Face (Meta) |
| sam_v1_01ec64 (primer modelo de produccion, LoRA r512) | SAM ViT-B + LoRA r512 | no disponible | mismo tile | 0,484 en el path del plugin (calibracion) | Apache-2.0 | sustituido por este modelo |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en Streuobst a 0,25 m/px; no es un segmentador generico y no se ha evaluado en otras clases o resoluciones.
- La region held-out se puntuo una sola vez tras fijar la receta; la seed publicada es la mejor de tres en calibracion, lo que puede introducir un sesgo optimista en las cifras de calibracion.
- Con el umbral por defecto (cut 0) rinde ligeramente por debajo de SAM 2.1 en held-out (0,609 frente a 0,618-0,624); el ajuste del umbral a -0,33 iguala practicamente a SAM 2.1 pero requiere conocer la distribucion de tiles de produccion.
- Es mas lento que el modelo SAM 2.1 del proyecto (2,20 frente a 1,53 s/km² en V100), por lo que el proyecto lo mantiene solo para comparacion.
- No detecta todas las orquideas pequenas: encuentra el 79% de las menores de 0,5 ha en calibracion y el 84% en held-out, por lo que puede infradetectar parcelas pequenas.
- Requiere imagenes aereas RGB a 0,25 m/px; las imagenes de otras resoluciones o sensores deben reescalarse y pueden degradar la precision.
- La licencia Apache-2.0 obliga a conservar `LICENSE` y `NOTICE` con cada copia de los pesos; las imagenes y etiquetas de referencia no se distribuyen con el modelo y su uso esta sujeto a las condiciones de LGL y del Regionalverband Neckar-Alb.
- El codigo del proyecto (config, loader, plugin) aun no es publico segun la model card; las rutas citadas en la documentacion apuntan a un repositorio pendiente de publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/aai-institute/streuobst-sam1-lora-25cm
- Modelo base: https://huggingface.co/facebook/sam-vit-base
- Modelo SAM 2.1 del proyecto (referencia): https://huggingface.co/aai-institute/streuobst-sam2.1-25cm
- Fuente de imagenes: https://www.lgl-bw.de y licencia https://www.govdata.de/dl-de/by-2-0
- Proyecto qgis-segment (repositorio pendiente de publicacion segun la model card): no disponible
- Paper, blog o demo adicionales: no disponible
