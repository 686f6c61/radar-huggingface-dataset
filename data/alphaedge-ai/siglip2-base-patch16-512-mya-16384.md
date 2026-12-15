# alphaedge-ai/siglip2-base-patch16-512-mya-16384

## Resumen

`siglip2-base-patch16-512-mya-16384` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-base-patch16-512`, publicada por el usuario `alphaedge-ai`. El recorte consiste en reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens, seleccionando los que cubren el idioma birmano (codigo `my`), lo que reduce el tamano del modelo un 48,97 % (de 375.823.874 a 191.798.786 parametros) y el peso en disco a unos 0,8 GB.

El modelo conserva la arquitectura SigLIP 2 original (dos torres, una de vision con ViT base y parches de 16x16 a 512 px, y otra de texto) y se distribuye en formato safetensors compatible con `sentence-transformers` y con el pipeline `zero-shot-image-classification` de Transformers. Su proposito es ofrecer una alternativa ligera para tareas de alineacion imagen-texto y clasificacion zero-shot en birmano, manteniendo un comportamiento cercano al modelo original segun el autor.

Es relevante porque demuestra una tecnica de compresion sencilla y reproducible (trimming de vocabulario guiado por un corpus de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`) que permite desplegar encoders multimodales en entornos con menos memoria, a costa de perder cobertura en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder dual vision-texto, ViT base con patch 16 y resolucion 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | birmano (`my`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-base-patch16-512`, un encoder vision-lenguaje de SigLIP 2 con torre de vision basada en ViT-B/16 a 512 px y torre de texto tipo transformer. Sobre esa base se aplica una reduccion de vocabulario: el tokenizador pasa de 256.000 a 16.384 tokens (reduccion del 93,60 %), lo que elimina la matriz de embeddings correspondiente a los tokens descartados y reduce el total de parametros en un 48,97 %.

La seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` orientados al birmano, siguiendo el metodo de trimming descrito en el blog de Hugging Face. No se documenta en la informacion disponible si hubo reentrenamiento adicional de las torres tras el recorte, ni detalles sobre el dataset de preentrenamiento original de SigLIP 2, ni si se aplicaron tecnicas como RLHF o DPO (en un encoder de este tipo no son habituales).

## Capacidades

- Clasificacion zero-shot de imagenes mediante etiquetas candidatas en birmano.
- Calculo de embeddings conjuntos imagen-texto para similitud y recuperacion.
- Alineacion semantica imagen-texto heredada de SigLIP 2.
- Extraccion de caracteristicas visuales y textuales por separado (encode de imagenes y de textos).
- Soporte de la libreria `sentence-transformers` y del pipeline `zero-shot-image-classification` de Transformers.
- Capacidad multilingue limitada al birmano: los tokens de otros idiomas fueron eliminados del vocabulario.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni modo de razonamiento; es un encoder, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en birmano: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en birmano para etiquetar fotos sin entrenamiento especifico, aprovechando la alineacion imagen-texto de SigLIP 2.
- Busqueda multimodal en birmano: indexar imagenes con `model.encode(images)` y consultas textuales en birmano con `model.encode(texts)`, y recuperar por similitud coseno mediante `model.similarity`.
- Moderacion de contenido visual con etiquetas en birmano: definir categorias candidatas y puntuar imagenes para filtrar contenido, con un modelo de menos de 200 millones de parametros.
- Sistemas de recomendacion o etiquetado de catalogo: generar embeddings de imagenes de producto y descripciones en birmano para agrupar o recomendar articulos.
- Despliegue en entornos con memoria limitada: al ocupar unos 0,8 GB en safetensors y 191,8 millones de parametros, cabe en GPUs de gama media y en CPU para inferencia por lotes.
- Investigacion sobre compresion de vocabulario: servir como referencia reproducible para evaluar el impacto del trimming en tareas de vision-lenguaje en idiomas de bajos recursos.
- Filtrado de datasets multilingues: usar la similitud imagen-texto para detectar pares mal alineados en corpus birmanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en precision completa (fp32, ~0,77 GB de pesos) y menos de 0,5 GB en fp16/bf16; el repo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin problemas, y tambien en CPU para cargas moderadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en equipos integrados con suficiente RAM.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, y servidores de inferencia compatibles con modelos de embeddings; no se documentan variantes GGUF para llama.cpp ni soporte explicito en Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-mya-16384` | 191.798.786 | 16.384 | birmano (`my`) | Apache 2.0 | no disponible |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingue | Apache 2.0 | no disponible |
| Otros modelos SigLIP 2 recortados por idioma | no disponible | no disponible | segun idioma | Apache 2.0 | no disponible |

La comparativa directa mas relevante es con el modelo base original: el recortado reduce parametros un 48,97 % y vocabulario un 93,60 %, a cambio de perder cobertura fuera del birmano. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del birmano sera previsiblemente pobre.
- El autor advierte de que el modelo "deberia" comportarse de forma similar al original, pero no se aportan metricas que lo confirmen; el riesgo de degradacion en tareas especificas existe.
- Es un encoder de alineacion imagen-texto, no un modelo generativo: no produce texto ni responde preguntas de forma abierta.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al heredar el preentrenamiento de SigLIP 2, puede arrastrar sesgos del dataset original.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base.
- No se documentan requisitos de contexto, cuantizaciones alternativas ni soporte en motores de inferencia distintos de Transformers y sentence-transformers.
- El modelo tiene muy pocas descargas (28) y ningun "like", por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-mya-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
