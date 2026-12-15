# alphaedge-ai/siglip2-so400m-patch16-512-sun-32768

## Resumen

`siglip2-so400m-patch16-512-sun-32768` es una version podada (trimmed) del encoder vision-lenguaje `google/siglip2-so400m-patch16-512` de Google, especializada en el idioma sundanés. La desarrolla el usuario `alphaedge-ai` aplicando la tecnica de trimming descrita por Hugging Face, que reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens eliminando aquellos poco frecuentes en el idioma objetivo. El resultado es un modelo un 22,63% mas pequeno en parametros (879,4 M frente a 1.136,6 M) con una huella de memoria notablemente inferior.

El modelo conserva la arquitectura SigLIP 2 (encoder dual imagen-texto con atencion por parches de 16x16 y resolucion de entrada de 512x512) y se distribuye en formato `safetensors` bajo licencia Apache 2.0. Su proposito principal es la clasificacion de imagenes zero-shot y el calculo de similitud texto-imagen en sundanés, tareas en las que el modelo original ya destaca pero cuyo coste de despliegue se reduce aqui de forma sustancial.

Su relevancia radica en que demuestra una via practica para adaptar encoders multimodales de gran vocabulario a idiomas de bajos recursos sin reentrenar los pesos: solo se recorta el vocabulario y se ajustan las matrices de embeddings, manteniendo el rendimiento esperado en el idioma seleccionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder dual vision-lenguaje, ViT con parches 16x16, resolucion 512) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | sundanés (`su`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-so400m-patch16-512`, un encoder vision-lenguaje de la familia SigLIP 2 presentada en el paper arXiv:2502.14786. SigLIP 2 emplea un objetivo de entrenamiento tipo sigmoid loss en lugar de softmax contrastivo, lo que permite entrenar con pares imagen-texto de forma mas eficiente y mejora la comprension semantica, la localizacion y las caracteristicas densas. La variante `so400m` corresponde a un ViT de tamano "shape-optimized 400M" con parches de 16x16 y entrada de 512x512 pixeles.

El proceso de trimming aplicado aqui no reentrena la red: se minan 102.316 textos del dataset `lbourdois/fineweb-2-trimming` en sundanés para identificar los tokens mas frecuentes, se recorta el vocabulario de 256.000 a 32.768 entradas (reduccion del 87,20%) y se eliminan las filas correspondientes de la matriz de embeddings, reduciendo el total de parametros en un 22,63%. No se documenta en la informacion disponible si hubo un ajuste fino posterior de los embeddings recortados.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna una imagen a un conjunto de etiquetas candidatas en sundanés.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables para busqueda y recuperacion multimodal.
- Extraccion de caracteristicas visuales y textuales mediante `sentence-transformers`.
- Integracion con el pipeline `zero-shot-image-classification` de Transformers.
- Soporte multilingue limitado al sundanés: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera de `su` puede degradarse.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de imagenes en sundanés: etiquetar fotos de productos, escenas o documentos con categorias definidas en sundanés usando el pipeline zero-shot, sin necesidad de entrenar un clasificador especifico.
- Busqueda multimodal en aplicaciones locales: indexar un catalogo de imagenes y recuperarlas mediante consultas de texto en sundanés gracias a los embeddings conjuntos de `sentence-transformers`.
- Moderacion de contenido visual con etiquetas en sundanés: definir categorias de riesgo en sundanés y puntuar imagenes entrantes con el modelo, aprovechando su reducido tamano para despliegue en servidores modestos.
- Accesibilidad y descripcion asistida: generar etiquetas y similitudes texto-imagen para ayudar a describir contenido visual a usuarios sundanoparlantes.
- Clasificacion en dispositivos con recursos limitados: el recorte del 22,63% en parametros y del 87,20% en vocabulario reduce la memoria necesaria, facilitando su ejecucion en GPUs de consumo o entornos edge.
- Filtrado de datasets de imagenes: usar similitudes texto-imagen para depurar o etiquetar grandes colecciones de imagenes con descripciones en sundanés antes de entrenar otros modelos.
- Sistemas de recomendacion visual: comparar la similitud entre imagenes de usuario y descripciones de catalogo en sundanés para sugerir productos o contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 3,5 GB para los pesos (tamano del repo 3,5 GB), mas overhead de activaciones; en FP16/BF16 alrededor de 1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; A100, H100 o RTX 4090 ofrecen margen sobrado y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; en GPUs de 4-6 GB puede requerir cuantizacion o procesamiento por lotes pequenos.
- Opciones de despliegue: Transformers (`pipeline`), `sentence-transformers`, y potencialmente ONNX u otras rutas de exportacion no documentadas en la model card; vLLM, llama.cpp, Ollama y TGI no estan indicados para este tipo de encoder en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-sun-32768` | 879,4 M | 32.768 | Imagen 512x512 | Apache 2.0 | Hugging Face |
| `google/siglip2-so400m-patch16-512` | 1.136,6 M | 256.000 | Imagen 512x512 | Apache 2.0 | Hugging Face |
| Otros encoders SigLIP 2 de Google | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo trimmed reduce un 22,63% los parametros y un 87,20% el vocabulario respecto al original, a costa de perder cobertura en idiomas distintos del sundanés. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens no frecuentes en sundanés, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un modelo de embeddings y clasificacion, no genera texto ni mantiene conversaciones; no debe usarse como LLM.
- Riesgo de sesgo heredado del modelo base `google/siglip2-so400m-patch16-512` y de los datos de minado (`lbourdois/fineweb-2-trimming`), no evaluado en la informacion disponible.
- No se documentan evaluaciones de robustez ni de alucinacion (en el sentido de etiquetas erroneas en clasificacion zero-shot).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minado.
- El modelo tiene muy pocas descargas (23) y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- No se especifican requisitos de preprocesado de imagen mas alla de la resolucion 512x512 ni si el tokenizador recortado requiere pasos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-sun-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
