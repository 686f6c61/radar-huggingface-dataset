# gatheluck/siglip2-giant-coco2017-finetune

## Resumen

SigLIP 2 Giant fine-tuneado para deteccion de objetos sobre COCO 2017 es un checkpoint publicado por el equipo Vision Model Baselines (cuenta `gatheluck`) que parte del codificador visual de `google/siglip2-giant-opt-patch16-384`. No se trata de un modelo generativo ni de un modelo vision-language completo: es un detector de objetos Faster R-CNN construido sobre las representaciones del encoder visual de SigLIP 2, con 91 categorias de salida correspondientes al etiquetado de COCO.

El objetivo del artefacto es servir como referencia reproducible de fine-tuning: el autor publica tres semillas independientes con sus resultados de evaluacion en `val2017` y enlaza el protocolo exacto de entrenamiento (`BASIC5_FINETUNE_v1`). Cada fichero contiene unicamente el estado completo de inferencia de un modelo; se excluyen explicitamente las imagenes de entrenamiento, las anotaciones, el estado del optimizador y la torre de texto de SigLIP 2.

Es relevante para quien necesite un baseline de deteccion de objetos con pesos abiertos bajo licencia Apache 2.0, con resultados documentados de variabilidad entre semillas, y para quien investigue la transferencia del encoder SigLIP 2 a tareas densas de vision. El repositorio ocupa 7,2 GB y aloja tres ficheros safetensors (uno por semilla).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con feature pyramid y region proposals sobre encoder visual SigLIP 2 Giant (ViT, patch 16, resolucion 384) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen con lado corto a 800 px y tope de 1.333 px en el lado largo) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el formato original) |
| Idiomas soportados | no aplica (sin torre de texto; las etiquetas de clase son las 91 categorias de COCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tres ficheros, uno por semilla: `weights/seed-0.safetensors`, `seed-1`, `seed-2`) |

## Arquitectura y entrenamiento

El modelo combina el encoder visual de SigLIP 2 Giant (`opt-patch16-384`, ViT con parches de 16 px y entrada a 384 px) con una cabeza de deteccion Faster R-CNN que incluye feature pyramid network, generacion de propuestas de region y 91 salidas de clase. El entrenamiento consistio en fine-tuning del encoder visual junto con la cabeza de deteccion durante 12 epocas sobre COCO 2017. La torre de texto de SigLIP 2 no forma parte del checkpoint exportado.

El estado exportado tiene exactamente 684 entradas de estado y debe cargarse con `strict=True` sobre una instancia construida con la configuracion visual original de SigLIP 2 Giant. El autor verifico la integridad de la exportacion comparando, para cada semilla, las salidas del checkpoint original y del modelo recargado desde el fichero exportado sobre tres imagenes reales: coincidencia exacta en coordenadas de caja, etiquetas, puntuaciones y su orden. Esa comprobacion no repite la evaluacion completa.

## Capacidades

- Deteccion de objetos en imagenes con 91 categorias de COCO (cajas, etiquetas y puntuaciones de confianza).
- Salida de cajas delimitadoras con puntuaciones por clase, apta para post-procesado con NMS estandar.
- Extraccion de caracteristicas visuales densas mediante el encoder SigLIP 2 Giant subyacente.
- Reproducibilidad entre semillas: tres checkpoints con resultados documentados y desviacion tipica reportada.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no incluye torre de texto.
- No soporta vision-language, VQA, captioning ni grounding por texto en el estado publicado.

## Casos de uso

- Baseline de deteccion en investigacion: punto de partida reproducible (tres semillas, protocolo publicado) para comparar tecnicas de fine-tuning sobre encoders SigLIP 2 en tareas densas.
- Anotacion asistida de datasets: pre-etiquetar imagenes con las 91 clases de COCO para revision humana posterior, aprovechando la escala del encoder Giant para objetos pequenos.
- Deteccion de objetos en pipelines de vision industrial: integracion como etapa de localizacion sobre imagenes redimensionadas a 800 px de lado corto, con tope de 1.333 px.
- Evaluacion de encoders visuales: medir la calidad de las representaciones de SigLIP 2 Giant frente a variantes menores (Base, Large, So400m) en tareas de deteccion.
- Moderacion de contenido visual basada en categorias: deteccion de personas, vehiculos y objetos cotidianos en imagenes subidas por usuarios antes de un filtro adicional.
- Analisis de imagenes satelitales o de trafico con clases COCO (vehiculos, personas, senalizacion): el modelo generaliza razonablemente a dominios cercanos a COCO, aunque requiere validacion propia.
- Generacion de datos sinteticos de deteccion: usar las predicciones como pseudo-etiquetas para entrenar modelos mas ligeros de despliegue en el borde.

## Benchmarks y rendimiento

Evaluacion sobre COCO 2017 `val2017` (5.000 imagenes), AP en escala 0–100 con umbrales IoU 0,50–0,95. Resultados de la epoca final original, tal como se reportan en la tabla suplementaria 26:

| Semilla | box AP |
|---|---:|
| 0 | 47,203160 |
| 1 | 47,219716 |
| 2 | 47,431936 |
| Media ± desv. tip. (n = 3) | 47,28 ± 0,13 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparaciones numericas con detectores alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 7,2 GB para tres checkpoints, lo que sugiere aproximadamente 2–3 GB por checkpoint en precision original; a ello hay que sumar activaciones del encoder ViT Giant y de la FPN, que elevan el consumo real.
- GPU recomendadas: A100, H100 o L40S para inferencia por lotes; el encoder Giant con entrada 384 px y la FPN a 800 px exigen memoria considerable.
- GPU de consumo: probablemente ejecutable en RTX 4090 (24 GB) en precision reducida y lotes pequenos; en GPUs de 8–12 GB no es viable sin cuantizacion, y no se documentan pesos cuantizados.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y la arquitectura de deteccion correspondiente; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-coco2017-finetune | no disponible | Imagen, lado corto 800 px, tope 1.333 px | box AP 47,28 ± 0,13 en COCO val2017 | Apache 2.0 | Hugging Face (3 semillas) |
| google/siglip2-giant-opt-patch16-384 (base) | no disponible | Imagen 384 px | No es detector; no reporta AP de deteccion | Apache 2.0 | Hugging Face |
| Detectores COCO clasicos (p. ej. Faster R-CNN ResNet-50 FPN de torchvision) | no disponible | Imagen | Referencia habitual en torno a 37 AP en COCO val2017 | BSD-3 / Apache 2.0 segun implementacion | torchvision / detectron2 |

La comparacion con detectores clasicos se ofrece solo como referencia de categoria; no se dispone de una evaluacion directa en las mismas condiciones dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta las 91 categorias de COCO; cualquier clase fuera de ese vocabulario no se reconoce.
- No incluye torre de texto: no admite prompts textuales, grounding por lenguaje natural ni captioning.
- El checkpoint contiene solo el estado de inferencia; no es reentrenable a partir del repositorio sin reconstruir el pipeline de datos y el estado del optimizador.
- La validacion de la exportacion se limito a tres imagenes por semilla; no se repitio la evaluacion completa sobre la exportacion.
- Riesgo de sesgos heredados de COCO: desequilibrio de clases, sesgo geografico y demografico del dataset, y peor rendimiento en objetos pequenos u ocluidos.
- Riesgo de falsos positivos y negativos en dominios alejados de COCO (imagenes medicas, satelitales de alta resolucion, escenas nocturnas).
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un fichero NOTICE con atribucion a Google SigLIP 2 que debe conservarse.
- No se documentan pesos cuantizados ni recetas de despliegue en produccion; el usuario debe validar latencia y memoria en su propio hardware.
- Fecha de creacion del repositorio muy reciente (diciembre de 2026) y sin descargas ni likes: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-coco2017-finetune
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Configuracion visual original: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Protocolo de fine-tuning BASIC5: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_FINETUNE_v1.md
- Dataset COCO: https://cocodataset.org/
- Referencia: Lin et al., Microsoft COCO: Common Objects in Context, ECCV 2014.
