# EIDORA/CLIP_ViTB32_Image

## Resumen

CLIP ViT-B/32 Image es un paquete ONNX que contiene unicamente el codificador visual del modelo CLIP ViT-B/32 de OpenAI, empaquetado por EIDORA para su uso dentro de su plataforma de gestion de colecciones de imagenes. El modelo recibe una imagen de 224 x 224 pixeles y devuelve un vector de 512 dimensiones alineado con el espacio imagen-texto de CLIP, lo que permite comparar imagenes entre si mediante similitud coseno y explorar colecciones visuales a partir de caracteristicas aprendidas de asociaciones imagen-caption.

El modelo subyacente es un Vision Transformer con parches de 32 pixeles entrenado por OpenAI con supervision contrastiva sobre 400 millones de pares imagen-texto recogidos de internet. EIDORA distribuye solo la rama de imagen en formato ONNX (opset 17), con normalizacion L2 incluida en la salida y soporte declarado para los execution providers CUDA, CoreML y CPU. El paquete esta pensado para catalogacion, busqueda visual y agrupacion de materiales graficos, no para generacion ni para tareas multimodales completas.

La relevancia de este paquete es practica: ofrece un encoder CLIP estandar en un contenedor ONNX reproducible, con preprocesado documentado y controles ajustables, lo que simplifica el despliegue en pipelines de recuperacion visual sin depender de PyTorch. No obstante, la licencia de los pesos no esta establecida de forma inequivoca y el paquete no incluye el codificador de texto, lo que limita su uso a comparaciones imagen-imagen dentro de la plataforma EIDORA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Base, parches de 32 pixeles (rama visual de CLIP ViT-B/32) |
| Parametros totales | no disponible (el paquete contiene solo el codificador visual) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de una sola imagen de 224 x 224) |
| Tipos de cuantizacion | no disponible (pesos en float32 en el grafo ONNX) |
| Idiomas soportados | no disponible (el encoder visual no procesa texto; el entrenamiento fue mayoritariamente en ingles) |
| Licencia | `other` (codigo CLIP MIT; licencia de los pesos preentrenados no establecida) |
| Formato de pesos | ONNX (opset 17), entrada `pixel_values` float32 `[batch, 3, 224, 224]`, salida `embedding` float32 `[batch, 512]` |

## Arquitectura y entrenamiento

El paquete expone la rama de imagen de CLIP ViT-B/32: un Vision Transformer con tamano de parche 32, entrada de 224 x 224 pixeles y pooling tipo `cls_projection`, que proyecta la representacion del token CLS a un vector de 512 dimensiones en el espacio compartido imagen-texto de CLIP. El preprocesado esta fijado en la configuracion: redimensionado del lado corto a 224, recorte central de 224 x 224, interpolacion bicubica, formato NCHW, normalizacion con media `[0.48145466, 0.4578275, 0.40821073]` y desviacion estandar `[0.26862954, 0.26130258, 0.27577711]`, con reescalado previo por 0.00392156862745098. La salida se normaliza con L2 y la comparacion recomendada es similitud coseno.

El entrenamiento original de CLIP combino un codificador de imagen y uno de texto con supervision contrastiva sobre 400 millones de pares imagen-texto recogidos de internet, con un corpus centrado en ingles. El corpus completo no fue liberado por OpenAI y su composicion a nivel de item no puede verificarse. EIDORA no aporta informacion sobre reentrenamiento, ajuste fino ni cuantizacion adicional: el paquete se limita a exportar el checkpoint fijado en la revision `b97b0100e55e367c057773c2a614676470b0d575` de `openai/clip-vit-base-patch32`.

## Capacidades

- Extraccion de embeddings visuales: una imagen de 224 x 224 produce un vector float32 de 512 dimensiones.
- Recuperacion y agrupacion de imagenes por similitud coseno en el espacio alineado imagen-texto de CLIP.
- Exploracion de colecciones fotograficas, catalogos e ilustraciones digitalizadas.
- Procesamiento por lotes mediante el eje `batch` del tensor de entrada.
- Preprocesado integrado en la plataforma EIDORA (orientacion EXIF, conversion a RGB, fondo negro para transparencias).
- Controles ajustables de preparacion: modo de redimensionado, interpolacion, posicion de recorte, tamano del lado corto y fondo de transparencia.
- Ejecucion en CUDA, CoreML y CPU segun el runtime instalado (lista declarada, no necesariamente probada en todos los casos).
- No soporta entrada de texto, generacion, tool calling, razonamiento multi-paso ni capacidades de agente.

## Casos de uso

- Catalogacion de archivos fotograficos: generar un vector de 512 dimensiones por imagen y agrupar por similitud para detectar series, duplicados o variantes dentro de una coleccion digitalizada.
- Busqueda visual por ejemplo: usar una imagen de consulta como semilla y recuperar las mas cercanas en el espacio de embeddings, util en bibliotecas de imagenes y fondos documentales.
- Deteccion de duplicados y near-duplicates: comparar embeddings con similitud coseno para identificar reproducciones de una misma obra o fotografia con recortes y ajustes distintos.
- Organizacion de catalogos de producto: agrupar imagenes de e-commerce por apariencia visual para control de calidad, deduplicacion de fichas o generacion de clusters tematicos.
- Analisis de colecciones de ilustracion: explorar material grafico por caracteristicas visuales aprendidas de asociaciones imagen-caption, como composicion, paleta o tipo de objeto.
- Prefiltrado en pipelines de vision: usar el embedding como representacion compacta para alimentar clasificadores ligeros o sistemas de recomendacion visual sin reentrenar un backbone.
- Moderacion y triaje visual: agrupar imagenes similares para revision humana por lotes en lugar de una a una, reduciendo coste de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion, precision@k ni comparaciones cuantitativas con otros encoders.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 0.4 GB en el repositorio; la inferencia en float32 requiere aproximadamente 0.5-1 GB de VRAM, dependiendo del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: ONNX Runtime con execution providers CUDA, CoreML o CPU; integracion nativa en la plataforma EIDORA (version minima 0.1.0, paquete 0.2.0).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EIDORA/CLIP_ViTB32_Image | Solo rama visual ViT-B/32 | Imagen 224 x 224 | Vector 512 dims | `other` (pesos sin licencia clara) | ONNX en Hugging Face |
| openai/clip-vit-base-patch32 | ViT-B/32 + text encoder | Imagen 224 x 224 + texto | Vectores 512 dims imagen y texto | MIT (codigo); pesos con terminos propios | PyTorch en Hugging Face |
| openai/clip-vit-base-patch16 | ViT-B/16 + text encoder | Imagen 224 x 224 + texto | Vectores 512 dims | MIT (codigo); pesos con terminos propios | PyTorch en Hugging Face |
| SigLIP base patch16-224 | ViT-B + text encoder | Imagen 224 x 224 + texto | Vectores alineados | Apache 2.0 | PyTorch en Hugging Face |

La diferencia principal frente a los checkpoints originales es el empaquetado: EIDORA entrega solo el encoder visual en ONNX con preprocesado documentado, mientras que los modelos de OpenAI y SigLIP incluyen ambas modalidades y se distribuyen en PyTorch. Para tareas de recuperacion imagen-texto, este paquete no es suficiente por si solo.

## Limitaciones y advertencias

- Solo acepta imagenes: no incluye el codificador de texto, por lo que no permite busquedas texto-a-imagen ni zero-shot classification con prompts.
- Sesgos de los datos de entrenamiento: los 400 millones de pares imagen-texto provienen de internet y pueden reflejar sesgos sociales, culturales y de representacion; no estan orientados a terminologia archivistica especializada.
- Riesgo de similitudes enganosas: imagenes visualmente parecidas pueden no compartir sujeto, autoria, fecha ni procedencia; la agrupacion por embedding no constituye evidencia de esos atributos.
- Sensibilidad al preprocesado: cambios en recorte, interpolacion o fondo de transparencia alteran los embeddings; el recorte central de 224 x 224 puede eliminar partes relevantes de la imagen.
- Formatos limitados: solo se procesa el primer frame de imagenes animadas y la primera pagina de TIFF multipagina; el resto debe exportarse como archivos independientes.
- Licencia ambigua: el paquete declara `license: other`; el codigo CLIP es MIT pero la licencia de los pesos preentrenados no esta establecida, lo que exige revisar los terminos upstream antes de redistribuir o usar comercialmente.
- Dependencia de la plataforma: el paquete esta disenado para EIDORA (version minima 0.1.0) y los execution providers declarados no garantizan haber sido probados en todas las combinaciones de hardware y sistema operativo.
- Sin datos de rendimiento: no hay benchmarks publicados que permitan estimar precision de recuperacion ni latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/CLIP_ViTB32_Image
- Configuracion del paquete: https://huggingface.co/EIDORA/CLIP_ViTB32_Image/blob/main/config.yaml
- Checkpoint upstream: https://huggingface.co/openai/clip-vit-base-patch32
- Revision fijada del checkpoint: https://huggingface.co/openai/clip-vit-base-patch32/blob/b97b0100e55e367c057773c2a614676470b0d575/README.md
- Paper CLIP (ICML 2021): https://proceedings.mlr.press/v139/radford21a.html
- Paper CLIP (arXiv): https://arxiv.org/abs/2103.00020
- Sitio web de EIDORA: https://www.eidora.org/
