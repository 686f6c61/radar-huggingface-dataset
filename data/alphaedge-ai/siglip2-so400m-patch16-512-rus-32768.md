# alphaedge-ai/siglip2-so400m-patch16-512-rus-32768

## Resumen

`siglip2-so400m-patch16-512-rus-32768` es una version recortada (trimmed) del codificador vision-lenguaje SigLIP 2 de Google, especializada en ruso y publicada por alphaedge-ai. El modelo reduce el vocabulario original de 256.000 tokens a 32.768, lo que disminuye el numero de parametros de 1.136.555.698 a 879.392.434 (un 22,63% menos) y reduce el tamano del repositorio a 3,5 GB. Se distribuye en formato safetensors y se integra con las librerias `sentence-transformers` y `transformers`.

El modelo resuelve tareas de clasificacion de imagenes zero-shot y de similitud texto-imagen en ruso, manteniendo un comportamiento cercano al del modelo base gracias a que los tokens eliminados son los menos frecuentes en el idioma seleccionado. Es relevante porque permite desplegar un codificador SigLIP 2 con menor huella de memoria en entornos con recursos limitados, a costa de perder cobertura multilingue.

La ficha se basa en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks ni detalles de entrenamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje, patch 16, resolucion 512) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint `google/siglip2-so400m-patch16-512`, un codificador de vision y texto con atencion tipo transformer y parches de 16x16 a resolucion 512. La modificacion aplicada es el recorte de vocabulario (trimming): se seleccionaron los 32.768 tokens mas relevantes para ruso a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando el 87,20% del vocabulario original. Esto reduce el tamano del modelo un 22,63% y su huella en memoria.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni sobre si se aplicaron tecnicas de RLHF o DPO. El modelo base SigLIP 2 se describe en el paper arXiv:2502.14786.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en ruso.
- Generacion de embeddings de imagen y de texto para calcular similitud texto-imagen.
- Recuperacion multimodal (image-text retrieval) en ruso.
- Integracion con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers`.
- Soporte de inferencia sobre imagenes a resolucion 512 con parches de 16x16.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento multi-paso.
- No dispone de tool calling ni capacidades de agente.
- Cobertura multilingue limitada al ruso tras el recorte de vocabulario.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos en ruso: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en ruso para asignar categorias sin entrenamiento adicional.
- Moderacion de contenido visual: comparar embeddings de imagenes con descripciones textuales de politicas para detectar contenido no permitido en plataformas en ruso.
- Busqueda semantica texto-imagen: indexar embeddings de imagenes y consultar con descripciones en ruso mediante similitud coseno con `sentence-transformers`.
- Etiquetado de datasets de vision: generar etiquetas zero-shot para acelerar la anotacion de imagenes en proyectos con corpus en ruso.
- Sistemas de recomendacion visual: calcular similitud entre imagenes de producto y descripciones textuales en ruso para ordenar resultados.
- Filtrado de imagenes en pipelines de datos: descartar imagenes que no coincidan con categorias definidas antes de alimentar otros modelos.
- Clasificacion en dispositivos con recursos limitados: el recorte del 22,63% en parametros reduce la memoria necesaria frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" con 32.768 tokens, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,5 GB solo para pesos, mas memoria para activaciones y procesamiento de imagenes a 512.
- VRAM estimada en fp16/bf16: aproximadamente 1,8 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 para lotes grandes y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en fp16 (por ejemplo RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, servidores de embeddings compatibles con sentence-transformers; no se han publicado variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / tarea |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-rus-32768 | 879.392.434 | 32.768 | ru | apache-2.0 | zero-shot image classification |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingue | apache-2.0 | zero-shot image classification |
| SigLIP 2 so400m (otras variantes trimmed) | no disponible | no disponible | segun variante | apache-2.0 | zero-shot image classification |

El modelo recortado reduce parametros un 22,63% y vocabulario un 87,20% respecto al base, a cambio de perder cobertura multilingue y quedarse solo en ruso.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en ruso; el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas incorrectas cuando las categorias candidatas no cubren el contenido de la imagen.
- No es un modelo generativo; no debe usarse para tareas de texto libre, codigo o razonamiento.
- Licencia apache-2.0: permite uso comercial con las obligaciones de atribucion correspondientes.
- No se han publicado benchmarks que confirmen el rendimiento tras el recorte; conviene validar en el dominio de aplicacion antes de produccion.
- El modelo solo declara soporte para ruso; no se garantiza comportamiento en castellano ni en otros idiomas.
- No hay variantes cuantizadas publicadas (GGUF, ONNX) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-rus-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
