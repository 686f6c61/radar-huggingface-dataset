# alphaedge-ai/siglip2-base-patch16-512-tgl-32768

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-tgl-32768` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, especializada en tagalo (codigo de idioma `tl`) mediante reduccion del vocabulario. El recorte lleva el vocabulario de 256.000 a 32.768 tokens (una reduccion del 87,20%) y el numero de parametros de 375.823.874 a 204.381.698 (un 45,62% menos), lo que reduce de forma notable la huella de memoria del modelo.

El modelo mantiene la tarea original de SigLIP 2: clasificacion de imagenes de cero disparos (zero-shot image classification) y calculo de similitud texto-imagen mediante embeddings. Al eliminar los tokens poco frecuentes en tagalo, el modelo deberia comportarse de forma similar al original para ese idioma, pero puede degradarse en otros idiomas cuyos tokens hayan sido eliminados del vocabulario.

Es relevante ahora porque ilustra una tecnica practica de compresion de vocabulario (trimming) aplicada a un modelo multimodal, util para desplegar codificadores vision-lenguaje en entornos con recursos limitados y para un idioma concreto. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje, transformer; patch size 16, resolucion 512) |
| Parametros totales | 204.381.698 (original: 375.823.874) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embedding; no se especifica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo es una version trimmed, no cuantizada a baja precision) |
| Idiomas soportados | tl (tagalo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (original: 256.000) |
| Tamano del repo | 0,8 GB |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-base-patch16-512`, un codificador vision-lenguaje de la familia SigLIP 2 con parches de 16x16 y resolucion de entrada de 512 pixeles. SigLIP 2 se presenta en el articulo arXiv:2502.14786 como un codificador multimodal multilingue con mejoras en comprension semantica, localizacion y caracteristicas densas.

La modificacion respecto al original es el recorte de vocabulario: se reduce el vocabulario de 256.000 a 32.768 tokens para el tagalo. El proceso de minado utilizo 110.351 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni sobre si hubo etapas de RLHF o DPO. Tampoco se detalla si el recorte conlleva reentrenamiento adicional de los embeddings de tokens o solo la seleccion de filas del vocabulario.

## Capacidades

- Clasificacion de imagenes de cero disparos (zero-shot image classification) con etiquetas candidatas en tagalo.
- Calculo de embeddings de imagen y de texto para similitud texto-imagen (via sentence-transformers).
- Recuperacion y emparejamiento imagen-texto en tagalo.
- Capacidades multilingues limitadas al tagalo: los tokens de otros idiomas fueron eliminados del vocabulario.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni otras modalidades adicionales.

## Casos de uso

- Clasificacion automatica de imagenes en tagalo: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en tagalo para categorizar fotos sin entrenamiento especifico.
- Moderacion de contenido visual: etiquetar imagenes con categorias predefinidas en tagalo para filtrar contenido en plataformas dirigidas a hablantes de tagalo.
- Busqueda y recuperacion imagen-texto: generar embeddings de imagenes y consultas en tagalo para un motor de busqueda visual en un catalogo.
- Organizacion de bibliotecas multimedia: agrupar y etiquetar imagenes por similitud semantica con descripciones en tagalo.
- Despliegue en entornos con recursos limitados: al ser un 45,62% mas pequeno que el original, cabe en dispositivos con menor memoria para tareas de embedding y clasificacion.
- Filtrado de datasets: usar la similitud texto-imagen para curar o depurar conjuntos de datos con descripciones en tagalo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,8 GB en safetensors; con 204 millones de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 0,8 GB de pesos, y en fp16/bf16 alrededor de 0,4 GB, mas el coste de activaciones segun el tamano de lote y la resolucion de imagen (512x512).
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) es suficiente; tambien GPU de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, con margen amplio, incluso en GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: Transformers (pipeline `zero-shot-image-classification`), sentence-transformers, y servidores de inferencia compatibles con modelos de embedding.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto/uso |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-tgl-32768 | 204.381.698 | 32.768 | tl | apache-2.0 | Clasificacion zero-shot y embeddings |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | multilingue | no disponible en la informacion | Clasificacion zero-shot y embeddings |
| Otros modelos SigLIP 2 trimmed | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado principal es su base original `google/siglip2-base-patch16-512`, del que reduce parametros (45,62%) y vocabulario (87,20%) a cambio de especializarse en tagalo. No se dispone de datos de benchmarks para comparar el rendimiento numerico entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de SigLIP 2, hereda los sesgos del modelo original y del dataset de minado.
- Riesgo de alucinacion: al ser un modelo de clasificacion y embeddings, no genera texto; el riesgo se limita a etiquetas o similitudes erroneas.
- Limitaciones de contexto o idioma: el modelo esta optimizado unicamente para tagalo; puede degradarse en otros idiomas porque sus tokens fueron eliminados del vocabulario.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de la licencia.
- Caveats para produccion: es un modelo recortado, por lo que conviene validar su rendimiento en el dominio concreto antes de desplegarlo; no se han publicado benchmarks que confirmen la equivalencia con el original.
- No es un modelo generativo ni soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tgl-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo SigLIP 2 (arXiv): https://arxiv.org/abs/2502.14786
