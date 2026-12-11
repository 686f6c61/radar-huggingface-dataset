# BigFire66/C-RADIOv4-H

## Resumen

C-RADIOv4-H es un modelo de extraccion de caracteristicas visuales (visual feature extraction) desarrollado por NVIDIA dentro de la familia C-RADIO, sucesora de RADIOv2.5. Se trata de un Vision Transformer de 653 millones de parametros que genera embeddings de imagen listos para ser consumidos por modelos posteriores (clasificacion, segmentacion semantica, estimacion de profundidad o integracion en un VLM). No es un modelo generativo: su salida es un par de tensores, un vector resumen global y un mapa de caracteristicas espaciales.

El modelo se entrena mediante destilacion aglomerativa de multiples profesores (multi-teacher distillation), en esta version actualizada con SigLIP2-g, DINOv3-7B y SAM3 como modelos docentes. Esta tecnica, junto con las mejoras de PHI-S y FeatSharp, permite que un unico backbone concentre las capacidades de varios modelos fundacionales de vision sin multiplicar el coste de inferencia.

Es relevante ahora porque la version H se publica junto a una variante optimizada en forma (SO400M, 431M parametros) bajo la NVIDIA Open Model License, lo que facilita su uso comercial y su despliegue en pipelines de vision por computador sobre hardware NVIDIA desde Pascal hasta Blackwell. El modelo acepta resoluciones de hasta 2048x2028 en incrementos de 16 pixeles y devuelve caracteristicas espaciales con patch size de 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) |
| Parametros totales | 651.645.448 (653M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License Agreement, junio 2024) |
| Formato de pesos | safetensors |
| Entrada | imagen RGB 2D, resolucion hasta 2048x2028 en incrementos de 16 px |
| Salida | embeddings: tensor resumen (B,C) y caracteristicas espaciales (B,T,D) |
| Patch size | 16 |
| Tamano del repo | 4,3 GB |
| Libreria | transformers (requiere trust_remote_code) |
| Runtime soportado | TAO-6.1 |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer que procesa la imagen en parches de 16x16 pixeles y devuelve dos salidas: un vector `summary` de forma (B,C) analogo al token CLS de un ViT, que representa el concepto global de la imagen, y un conjunto de `spatial_features` de forma (B,T,D) con T tokens espaciales aplanados, adecuados para tareas densas. En general C no es igual a D, y las caracteristicas espaciales se pueden reordenar a formato (B,D,H,W) usando el patch size y la resolucion de entrada.

El entrenamiento sigue el paradigma aglomerativo de RADIO: destilacion desde varios profesores hacia un unico estudiante. En C-RADIOv4 los docentes actualizados son SigLIP2-g, DINOv3-7B y SAM3, lo que aporta capacidades complementarias de alineamiento imagen-texto, representacion semantica densa y segmentacion. La destilacion se apoya en tecnicas descritas en PHI-S (equilibrado de distribuciones para destilacion multi-profesor sin etiquetas) y FeatSharp (mejora de la nitidez de las caracteristicas). El dataset de entrenamiento es NV-CC-Img-Text-Dataset, con aproximadamente 700 millones de imagenes de recoleccion automatizada y sin etiquetas. No se especifica en la informacion disponible el numero exacto de tokens ni si hubo fases de RLHF o DPO (no aplicables a un extractor de caracteristicas).

## Capacidades

- Extraccion de caracteristicas visuales globales (embedding resumen) para clasificacion y curacion de imagenes.
- Extraccion de caracteristicas espaciales densas para segmentacion semantica, estimacion de profundidad y tareas por pixel.
- Integracion como encoder visual en modelos vision-lenguaje (VLM).
- Procesamiento de imagenes de alta resolucion (hasta 2048x2028) en incrementos de 16 pixeles.
- Destilacion multi-profesor que combina capacidades de SigLIP2-g, DINOv3-7B y SAM3 en un unico backbone.
- Soporte de tool calling / function calling: no aplica (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica (entrada exclusivamente de imagen).
- Capacidades especiales: variante Shape-Optimized (SO400M, 431M) con la misma interfaz; ejecucion en hardware NVIDIA Ampere, Blackwell, Hopper, Lovelace, Pascal, Turing, Volta y Jetson.

## Casos de uso

- Clasificacion y curacion de imagenes a gran escala: el embedding `summary` de 653M parametros sirve como entrada a un clasificador ligero, permitiendo filtrar y etiquetar catalogos de cientos de millones de imagenes sin entrenar un backbone desde cero.
- Segmentacion semantica: las `spatial_features` reordenadas a (B,D,H,W) alimentan una cabeza de segmentacion por pixel; el patch size de 16 y el soporte de alta resolucion permiten delimitar objetos pequenos.
- Estimacion de profundidad monocular: las caracteristicas densas conservan informacion geometrica util para una cabeza de regresion de profundidad en pipelines de vision 3D.
- Encoder visual de un VLM: el modelo se integra como torre de vision en un modelo vision-lenguaje, aportando representaciones alineadas con SigLIP2-g y DINOv3-7B que facilitan el ajuste con el proyector y el LLM.
- Deteccion y seguimiento en video: al procesar fotogramas de forma independiente y con coste fijo, se puede usar como extractor por frame en pipelines de analitica de video industrial.
- Preprocesamiento para busqueda visual y deduplicacion: los embeddings resumen permiten indexar imagenes en un motor de similitud vectorial para busqueda por contenido o deteccion de duplicados.
- Despliegue en el borde: la variante SO400M (431M) y la compatibilidad con Jetson permiten ejecutar el extractor en dispositivos embebidos para inspeccion en fabrica o robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,6 GB solo para pesos (653M parametros); en fp16/bf16 alrededor de 1,3 GB. Con overhead de activaciones para resoluciones altas se recomienda al menos 4-6 GB.
- GPU recomendadas: NVIDIA Ampere (A100), Hopper (H100), Lovelace (RTX 4090, L40S), Blackwell y Jetson para despliegue en el borde.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en fp16 (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4090). La variante SO400M reduce aun mas el requisito.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, runtime TAO-6.1 de NVIDIA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un extractor de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada. NVIDIA indica que el modelo esta optimizado para ejecutarse en sistemas acelerados por GPU NVIDIA (CUDA) con tiempos de inferencia menores que en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C-RADIOv4-H (este) | 653M | ViT extractor | Imagen hasta 2048x2028 | NVIDIA Open Model License | Hugging Face (nvidia/C-RADIOv4-H) |
| C-RADIOv4-SO400M | 431M | ViT extractor | Imagen hasta 2048x2028 | NVIDIA Open Model License | Hugging Face (nvidia/C-RADIOv4-SO400M) |
| SigLIP2-g | no disponible | ViT + texto | Imagen + texto | no disponible | Hugging Face (google/siglip2-giant-opt-patch16-384) |
| DINOv3-7B | 7B | ViT | Imagen | no disponible | Hugging Face (facebook/dinov3-vit7b16-pretrain-lvd1689m) |
| SAM3 | no disponible | Segmentacion | Imagen | no disponible | Hugging Face (facebook/sam3) |

Los tres ultimos son los profesores usados en la destilacion, no alternativas directas de mismo tamano; C-RADIOv4-H busca condensar sus capacidades en un unico modelo de 653M. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni de lenguaje: no produce texto, codigo ni respuestas conversacionales; requiere un modelo posterior para cualquier tarea final.
- Riesgo de sesgo heredado de los datos de entrenamiento (NV-CC-Img-Text-Dataset, recoleccion automatizada de aproximadamente 700 millones de imagenes) y de los profesores SigLIP2-g, DINOv3-7B y SAM3; no se documentan evaluaciones de sesgo en la informacion disponible.
- La calidad de las caracteristicas depende de la resolucion y del contenido de la imagen; no se especifican limites de rendimiento por dominio.
- La licencia NVIDIA Open Model License permite uso comercial y no comercial, pero impide usar el modelo para entrenar modelos competidores y exige conservar los avisos de licencia; conviene revisar el texto completo antes de desplegar en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; auditar el codigo antes de usarlo en entornos sensibles.
- No se documentan tipos de cuantizacion soportados ni idiomas (no aplica), y no hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.
- El repositorio `BigFire66/C-RADIOv4-H` es un espejo no oficial (0 descargas, 0 likes); para produccion se recomienda usar el repositorio oficial `nvidia/C-RADIOv4-H`.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/BigFire66/C-RADIOv4-H
- Hugging Face (oficial): https://huggingface.co/nvidia/C-RADIOv4-H
- Variante SO400M: https://huggingface.co/nvidia/C-RADIOv4-SO400M
- Coleccion RADIO de NVIDIA: https://huggingface.co/collections/nvidia/radio-669f77f1dd6b153f007dd1c6
- Licencia: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Paper AM-RADIO: https://arxiv.org/abs/2312.06709
- Paper PHI-S: https://arxiv.org/abs/2410.01680
- Paper RADIOv2.5: https://arxiv.org/abs/2412.07679
- Paper FeatSharp: https://arxiv.org/abs/2502.16025
- Tech report C-RADIOv4: https://arxiv.org/abs/2601.17237
- Profesor SigLIP2-g: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Profesor DINOv3-7B: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Profesor SAM3: https://huggingface.co/facebook/sam3
