# alphaedge-ai/siglip2-large-patch16-512-mya-16384

## Resumen

`siglip2-large-patch16-512-mya-16384` es una version podada (trimmed) del modelo de vision-lenguaje `google/siglip2-large-patch16-512`, publicada por `alphaedge-ai`. El modelo original es un codificador SigLIP 2 de tipo ViT-Large con parches de 16x16 a resolucion 512, disenado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. La poda consiste en reducir el vocabulario del tokenizador de texto de 256.000 a 16.384 tokens, seleccionando los tokens mas relevantes para el idioma birmano (codigo `my`).

El resultado es un modelo un 27,81% mas pequeno en numero de parametros (636.946.434 frente a 882.313.218) y con una huella de memoria notablemente menor, manteniendo la misma arquitectura de doble torre (codificador de imagenes y codificador de texto). La reduccion del vocabulario es del 93,60%. El modelo se distribuye en formato safetensors con licencia Apache 2.0 y es compatible con las librerias `transformers` y `sentence-transformers`.

Es relevante porque demuestra una tecnica practica de compresion de modelos multimodales para idiomas de bajos recursos: al eliminar tokens poco frecuentes en birmano se reduce el coste de despliegue sin reentrenar la arquitectura completa. La contrapartida es que el modelo degrada su rendimiento en otros idiomas distintos del birmano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (doble torre: ViT-Large patch16-512 para imagen + codificador de texto) |
| Parametros totales | 636.946.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | birmano (`my`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,5 GB |
| Vocabulario | 16.384 tokens (frente a 256.000 del original) |
| Resolucion de imagen | 512 px, parches 16x16 |
| Libreria | sentence-transformers / transformers |
| Tarea (pipeline) | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-large-patch16-512`: un codificador de vision tipo ViT-Large con parches de 16x16 procesando imagenes a 512 px y un codificador de texto acoplado mediante una funcion de perdida sigmoidea (en lugar de softmax contrastivo). SigLIP 2 introduce mejoras en comprension semantica, localizacion y caracteristicas densas respecto a SigLIP original, segun el paper arXiv:2502.14786.

Sobre ese base, `alphaedge-ai` aplica la tecnica de trimming descrita en el blog de Hugging Face: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes del birmano y se recorta el vocabulario a 16.384 entradas. No se especifica en la informacion disponible si hubo reentrenamiento adicional de los embeddings recortados, ni datos sobre el proceso de destilacion o ajuste. El modelo se etiqueta como `base_model_relation: quantized`, lo que indica que la reduccion se trata como una forma de cuantizacion estructural del vocabulario.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar etiquetas arbitrarias en birmano a una imagen sin entrenamiento especifico.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `sentence-transformers`.
- Recuperacion multimodal: busqueda de imagenes por descripciones textuales en birmano y viceversa.
- Codificacion de caracteristicas visuales densas (heredadas de SigLIP 2).
- Soporte de pipeline `zero-shot-image-classification` en `transformers`.
- Integracion con `sentence-transformers` para calculo de similitudes por lotes.
- Capacidad multilingue limitada al birmano; no se garantiza rendimiento en otros idiomas.

## Casos de uso

- Clasificacion automatica de imagenes en birmano: etiquetar fotos de productos, documentos o escenas con categorias definidas en birmano sin necesidad de entrenar un clasificador especifico, usando el pipeline zero-shot.
- Busqueda visual en aplicaciones para usuarios birmanos: indexar un catalogo de imagenes con embeddings y recuperarlas a partir de consultas de texto en birmano mediante similitud coseno.
- Moderacion de contenido visual con etiquetas en birmano: definir categorias de contenido no deseado en birmano y filtrar imagenes por puntuacion de similitud.
- Organizacion automatica de archivos fotograficos: agrupar imagenes por temas descritos en birmano aprovechando la similitud texto-imagen.
- Sistemas de recomendacion visual: calcular embeddings de imagenes de productos y emparejarlos con descripciones textuales en birmano para sugerir articulos similares.
- Accesibilidad y descripcion de imagenes: generar representaciones vectoriales que permitan a un sistema posterior emparejar imagenes con frases en birmano, util en asistentes para personas con discapacidad visual.
- Analisis de documentos escaneados en birmano: clasificar tipos de documento (facturas, formularios, cartas) mediante etiquetas zero-shot en birmano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de compresion (reduccion de vocabulario del 93,60% y de parametros del 27,81%) y afirma que el modelo "deberia rendir de forma similar al original" en birmano, sin cifras concretas de exactitud o recuperacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,5 GB solo de pesos, mas activaciones; en la practica se recomienda al menos 4-6 GB de VRAM.
- VRAM en fp16/bf16: aproximadamente 1,3 GB de pesos, con margen para activaciones; cabe en GPUs consumer de gama media.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070, RTX 4090); A100/H100 para despliegues por lotes a gran escala.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en fp16; en CPU es posible pero con latencia alta.
- Opciones de despliegue: `transformers` (pipeline zero-shot-image-classification), `sentence-transformers`, y servidores de inferencia compatibles con modelos de `transformers`; no se documenta soporte especifico para vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-mya-16384` | 636.946.434 | 16.384 | no disponible | Apache 2.0 | birmano | Version podada para birmano |
| `google/siglip2-large-patch16-512` | 882.313.218 | 256.000 | no disponible | Apache 2.0 | multilingue | Modelo base original, mayor huella |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | no disponible | Apache 2.0 | segun idioma | Familia de variantes trimming por idioma |

El modelo base `google/siglip2-large-patch16-512` es la alternativa directa: ofrece mayor cobertura multilingue y el mismo rendimiento esperado en birmano, a cambio de un 27,81% mas de parametros y mayor consumo de memoria. Las variantes podadas de la misma familia siguen el mismo esquema de trimming para otros idiomas.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en birmano; el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo base.
- No hay benchmarks publicados que confirmen la afirmacion de rendimiento similar al original; conviene validar en el caso de uso concreto antes de produccion.
- Riesgo de alucinacion en la asignacion de etiquetas: la clasificacion zero-shot puede producir puntuaciones altas para etiquetas incorrectas si las categorias son ambiguas o muy cercanas semanticamente.
- Sesgos heredados del modelo base SigLIP 2 y de los 200.000 textos usados para el minado de tokens; no se documenta analisis de sesgos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no se documentan garantias ni soporte del autor.
- El modelo es un codificador multimodal, no un generador de texto: no debe usarse para tareas de generacion o razonamiento textual.
- La informacion sobre cuantizacion y despliegue en servidores de inferencia de alto rendimiento es escasa; habria que verificar compatibilidad con vLLM/TGI antes de escalar.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-mya-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
