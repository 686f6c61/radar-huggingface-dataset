# alphaedge-ai/siglip2-base-patch16-512-nep-16384

## Resumen

`siglip2-base-patch16-512-nep-16384` es una version "trimmed" (podada) del encoder vision-lenguaje `google/siglip2-base-patch16-512`, publicada por el usuario `alphaedge-ai`. El modelo original de Google es un encoder SigLIP 2 de tipo base con parches de 16x16 y resolucion de 512x512, disenado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. La poda consiste en reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens, seleccionando los tokens mas relevantes para el idioma nepalí (`ne`) mediante el metodo de trimming descrito por Hugging Face.

El resultado es un modelo un 48,97% mas pequeno en parametros (191,8 millones frente a 375,8 millones) y con un vocabulario un 93,60% menor, lo que reduce la huella de memoria y acelera la inferencia para aplicaciones centradas en nepalí. Es relevante porque demuestra una tecnica practica de compresion de vocabulario para encoders multimodales, aunque su utilidad queda restringida al idioma objetivo: los tokens eliminados degradan el rendimiento en otros idiomas.

La ficha se basa en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks especificos para esta version podada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje basado en transformer, patch 16x16, resolucion 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,8 GB |
| Vocabulario | 16.384 tokens (original: 256.000) |
| Pipeline | zero-shot-image-classification |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`: un encoder de vision y un encoder de texto entrenados conjuntamente con una funcion de perdida sigmoide (SigLIP) para alinear representaciones imagen-texto. El encoder de vision procesa imagenes de 512x512 divididas en parches de 16x16. La innovacion de SigLIP 2 respecto a SigLIP original incluye mejoras en comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786.

La modificacion de esta version es exclusivamente de vocabulario: se aplico el metodo de trimming descrito en el blog de Hugging Face, que consiste en identificar los tokens mas frecuentes o relevantes para un idioma concreto a partir de un corpus de mineria (en este caso 29.721 textos del dataset `lbourdois/fineweb-2-trimming`) y eliminar el resto del vocabulario, reindexando las matrices de embeddings del encoder de texto. No se indica que se haya realizado un reentrenamiento adicional tras la poda; la model card afirma que el modelo podado "deberia rendir de forma similar al original" con 16.384 tokens, pero advierte que puede no funcionar bien en otros idiomas.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar etiquetas candidatas en nepalí a una imagen sin entrenamiento especifico.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `sentence-transformers`.
- Recuperacion multimodal: busqueda de imagenes a partir de descripciones textuales en nepalí.
- Procesamiento de imagenes a resolucion 512x512 con parches de 16x16.
- Soporte de pipeline `zero-shot-image-classification` de Transformers.
- Capacidad multilingue limitada: solo nepalí (`ne`) de forma fiable; otros idiomas pueden degradarse por la eliminacion de tokens.
- No dispone de generacion de texto, tool calling, agentes ni modo de razonamiento: es un encoder, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en nepalí: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en nepalí para categorizar fotos sin necesidad de entrenar un clasificador especifico.
- Busqueda visual en aplicaciones nepalíes: indexar un catalogo de imagenes con embeddings y recuperar las mas relevantes a partir de consultas textuales en nepalí, aprovechando la similitud texto-imagen de `sentence-transformers`.
- Moderacion de contenido visual: etiquetar imagenes con categorias de riesgo definidas en nepalí para filtrar contenido en plataformas dirigidas a ese idioma.
- Organizacion de archivos fotograficos: agrupar y etiquetar automaticamente imagenes por temas descritos en nepalí en un gestor documental o biblioteca personal.
- Sistemas de accesibilidad: generar descripciones o etiquetas en nepalí para imagenes, facilitando la comprension a usuarios nepaloparlantes.
- Analisis de redes sociales: clasificar imagenes publicadas en nepalí segun categorias predefinidas para estudios de opinion o monitorizacion de tendencias.
- Despliegue en entornos con recursos limitados: al ser un 48,97% mas pequeno que el original, cabe en GPUs de gama media y reduce el coste de memoria en servicios de inferencia con muchas peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo indica que el modelo "deberia rendir de forma similar al original" y que la reduccion de parametros es del 48,97% y la de vocabulario del 93,60%, pero no aporta metricas concretas (por ejemplo, ImageNet zero-shot, COCO retrieval o similares) para esta version podada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 191,8 millones de parametros en precision fp16, el peso ronda los 0,4 GB, por lo que la inferencia en una sola GPU consume aproximadamente 1-2 GB de VRAM incluyendo activaciones y el encoder de vision a 512x512.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; modelos como NVIDIA RTX 3060, RTX 4070, RTX 4090, A10, L4, A100 o H100 son suficientes, aunque para un modelo de este tamano las consumer de gama media ya bastan.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de inferencia compatibles con modelos de embeddings como TGI o vLLM en modo embedding; no se indica soporte GGUF ni `llama.cpp` en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-nep-16384` | 191,8 M | 16.384 | nepalí | apache-2.0 | Version podada para nepalí |
| `google/siglip2-base-patch16-512` | 375,8 M | 256.000 | multilingue | apache-2.0 | Modelo base original |
| `google/siglip-base-patch16-512` | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Generacion anterior de SigLIP |

La comparativa se limita a la familia SigLIP 2 porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. La ventaja principal del modelo podado es el menor tamano y el menor vocabulario para nepalí; la desventaja es la perdida de cobertura multilingue.

## Limitaciones y advertencias

- Restriccion idiomatica: el vocabulario se recorto para nepalí; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no usados en ese idioma.
- Sesgos: al derivar de SigLIP 2 y de un corpus de mineria de fineweb-2, puede heredar sesgos de representacion de genero, etnia o cultura presentes en los datos; no se detallan analisis de sesgo en la informacion disponible.
- Alucinacion: al ser un encoder de similitud y no un modelo generativo, no produce texto libre, pero las clasificaciones zero-shot pueden ser erroneas si las etiquetas candidatas no se ajustan al dominio.
- Cobertura de contexto: no se especifica la longitud maxima de texto admitida por el encoder de texto; conviene consultar la documentacion de SigLIP 2.
- Licencia: apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de mineria.
- Caveat de produccion: la model card no aporta benchmarks propios; antes de desplegar en produccion conviene validar el rendimiento en el dominio concreto y comparar frente al modelo original.
- El modelo se publica bajo el usuario `alphaedge-ai`, no por Google; la trazabilidad y el mantenimiento dependen de ese tercero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-nep-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
