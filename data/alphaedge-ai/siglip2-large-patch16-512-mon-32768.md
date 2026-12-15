# alphaedge-ai/siglip2-large-patch16-512-mon-32768

## Resumen

`alphaedge-ai/siglip2-large-patch16-512-mon-32768` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-large-patch16-512` de Google, optimizada para el idioma mongol mediante reduccion del vocabulario. El modelo pasa de 256.000 tokens a 32.768 tokens, lo que reduce el numero de parametros un 25,91% (de 882.313.218 a 653.723.650) y el tamano del repositorio a 2,6 GB. Lo publica el usuario `alphaedge-ai` bajo licencia Apache 2.0.

SigLIP 2 es una familia de encoders vision-lenguaje que combinan un encoder de imagen (ViT con patches de 16x16 a resolucion 512) y un encoder de texto, entrenados con una funcion de perdida sigmoide en lugar de softmax (de ahi "SigLIP"). El modelo resultante sirve tanto para clasificacion de imagenes zero-shot como para calcular similitud texto-imagen mediante embeddings. La version recortada mantiene la arquitectura y los pesos del modelo original salvo por la eliminacion de filas de la matriz de embeddings de texto correspondientes a tokens poco frecuentes en mongol.

La relevancia de esta ficha radica en que ilustra una tecnica de compresion de vocabulario (trimming) que reduce el coste de memoria y almacenamiento de un modelo multimodal sin reentrenar, a cambio de degradar el rendimiento en idiomas distintos del objetivo. Es util para despliegues en produccion con restricciones de VRAM o para aplicaciones centradas exclusivamente en contenido en mongol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder de vision ViT patch16-512 + encoder de texto, perdida sigmoide) |
| Parametros totales | 653.723.650 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el recorte de vocabulario no es cuantizacion numerica) |
| Idiomas soportados | mongol (mn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,6 GB |
| Pipeline | zero-shot-image-classification |
| Libreria | sentence-transformers |
| Modelo base | google/siglip2-large-patch16-512 |
| Vocabulario | 32.768 tokens (original: 256.000; reduccion del 87,20%) |
| Resolucion de imagen | 512x512 (patch 16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un encoder de vision basado en Vision Transformer con patches de 16x16 y resolucion de entrada 512x512, emparejado con un encoder de texto tipo transformer. El entrenamiento original de SigLIP 2 utiliza una perdida sigmoide sobre pares imagen-texto (en lugar de la softmax de CLIP), lo que permite entrenar con lotes mas grandes y mejora la calidad de los embeddings. SigLIP 2 anade ademas mejoras de comprension semantica, localizacion y caracteristicas densas respecto a SigLIP 1, segun el paper arXiv:2502.14786.

La innovacion concreta de esta variante es el proceso de **trimming** descrito en el blog de Hugging Face "Introduction to Trimming". Se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes en mongol, se conservaron los 32.768 tokens mas frecuentes y se eliminaron las filas correspondientes de la matriz de embeddings de texto del modelo base. No hay reentrenamiento ni ajuste fino posterior: los pesos restantes son los del modelo original. Como consecuencia, el modelo conserva la capacidad de representar imagenes y texto en mongol, pero pierde vocabulario de otros idiomas.

## Capacidades

- Clasificacion de imagenes zero-shot: dado un conjunto de etiquetas candidatas en mongol, devuelve la probabilidad de cada etiqueta para una imagen.
- Calculo de similitud texto-imagen mediante embeddings (uso con `sentence-transformers`).
- Generacion de embeddings de imagen y de texto por separado para busqueda multimodal o recuperacion.
- Soporte de inferencia con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers`.
- Capacidad multilingue limitada: solo mongol; el vocabulario recortado elimina tokens de otros idiomas.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; no soporta tool calling ni agentes.

## Casos de uso

- **Clasificacion automatica de imagenes en mongol**: en un sistema de moderacion o catalogacion de contenido, el modelo permite etiquetar imagenes con categorias definidas en mongol sin necesidad de entrenar un clasificador especifico, usando el pipeline zero-shot.
- **Busqueda multimodal en mongol**: indexar un corpus de imagenes con embeddings y permitir consultas en texto mongol, recuperando las imagenes mas similares por similitud coseno. Adecuado porque el modelo genera embeddings alineados texto-imagen.
- **Filtrado de imagenes para datasets**: en la construccion de un dataset en mongol, usar el modelo para descartar imagenes que no correspondan a las etiquetas esperadas, reduciendo el coste de anotacion manual.
- **Despliegue en entornos con VRAM limitada**: al tener un 25,91% menos de parametros que el modelo base, cabe en GPUs consumer de gama media (por ejemplo, RTX 3060 de 12 GB) con margen para procesar lotes pequenos, algo mas ajustado con el modelo original.
- **Sistemas de recomendacion visual**: calcular similitud entre descripciones de producto en mongol e imagenes de catalogo para recomendar articulos relacionados.
- **Accesibilidad y descripcion de imagenes**: generar etiquetas o palabras clave en mongol para imagenes sin metadatos, utiles en plataformas de contenido local.
- **Prototipado rapido de pipelines vision-lenguaje**: al cargarse con `sentence-transformers` en pocas lineas, sirve para validar ideas de clasificacion o recuperacion antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia rendir de forma similar al original" con 32.768 tokens y una huella de memoria mucho menor, pero no aporta cifras de MMLU, ImageNet zero-shot, retrieval ni comparativas numericas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 653,7 M de parametros en fp32, los pesos ocupan aproximadamente 2,6 GB; en fp16/bf16, unos 1,3 GB. A esto hay que sumar activaciones y el coste del encoder de vision a 512x512, por lo que se recomienda al menos 4 GB de VRAM para inferencia en fp16 con lotes pequenos.
- **GPU recomendadas**: cualquier GPU con 4 GB o mas de VRAM es suficiente; RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) o GPUs de datacenter como A100/H100 para procesamiento por lotes a gran escala.
- **Cabe en GPU consumer**: si, en la mayoria de GPUs consumer modernas con 6 GB o mas; en GPUs de 4 GB puede requerir fp16 y lotes de 1.
- **Opciones de despliegue**: `transformers` (pipeline), `sentence-transformers`, y exportacion a ONNX o TensorRT para produccion. No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion disponible (son herramientas orientadas a modelos generativos, no a encoders de este tipo).
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-mon-32768 | 653,7 M | 32.768 | mongol | Apache 2.0 | Version recortada del base; 25,91% menos parametros |
| google/siglip2-large-patch16-512 | 882,3 M | 256.000 | multilingue | Apache 2.0 | Modelo original; mayor huella de memoria, mejor cobertura multilingue |
| google/siglip2-base-patch16-512 | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Variante base de la familia SigLIP 2, menor capacidad |
| google/siglip-so400m-patch14-384 | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Generacion anterior SigLIP; referencia de la familia |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- **Rendimiento degradado en otros idiomas**: el recorte de vocabulario elimina tokens no frecuentes en mongol; el modelo puede fallar o dar resultados pobres con texto en castellano, ingles u otros idiomas. La model card lo advierte explicitamente.
- **No es un modelo generativo**: no produce texto, codigo ni respuestas; solo embeddings y puntuaciones de similitud. No debe usarse para tareas de generacion, razonamiento o agentes.
- **Riesgo de alucinacion**: no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas incorrectas con alta confianza si las etiquetas candidatas no se corresponden con el contenido de la imagen.
- **Sesgos**: hereda los sesgos del modelo base SigLIP 2 y de los datos de entrenamiento originales; no se documentan analisis de sesgo especificos para esta variante.
- **Licencia**: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- **Caveat de produccion**: al no haberse publicado benchmarks, conviene validar el rendimiento en el dominio concreto de uso antes de desplegarlo, especialmente si se compara con el modelo base sin recortar.
- **Dependencia de la libreria**: la model card muestra uso con `transformers` y `sentence-transformers`; otras librerias (ONNX Runtime, TensorRT) requieren conversion manual no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-mon-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadisticas del recorte: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-large-patch16-512-32768.png
