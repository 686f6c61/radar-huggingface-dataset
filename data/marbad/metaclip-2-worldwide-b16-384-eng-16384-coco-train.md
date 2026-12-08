# MarBad/metaclip-2-worldwide-b16-384-eng-16384-coco-train

## Resumen

`MarBad/metaclip-2-worldwide-b16-384-eng-16384-coco-train` es un derivado de `facebook/metaclip-2-worldwide-b16-384` en el que se ha recortado el vocabulario del codificador de texto a 16.384 tokens, seleccionados como los mas frecuentes en el conjunto de entrenamiento COCO-train. El resto de los pesos del modelo, segun la model card, permanece identico al modelo base. Lo publica el usuario MarBad y esta etiquetado con `vocabulary-trimming` y `metaclip2`.

MetaCLIP 2 es la familia de modelos de vision-lenguaje de Meta que entrena CLIP a escala mundial a partir de pares imagen-texto sin curar, con un pipeline de curacion de datos que evita el sesgo hacia el ingles. La variante `worldwide-b16-384` usa un backbone ViT-B/16 con imagenes de entrada de 384 px. El recorte de vocabulario reduce el numero de embeddings de texto y, con ello, el tamano del modelo y el coste de las proyecciones finales, manteniendo intacta la torre de vision.

La relevancia de esta ficha es acotada: se trata de una modificacion experimental con cero descargas y sin metricas publicadas. Resulta de interes para quien quiera evaluar el impacto del recorte de vocabulario en tareas de retrieval o clasificacion zero-shot, o para quien busque una variante mas ligera del codificador de texto de MetaCLIP 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres (ViT-B/16 para vision, transformer para texto) |
| Parametros totales | 133.004.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el recorte se hace sobre COCO-train, mayoritariamente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/metaclip-2-worldwide-b16-384`: un ViT-B/16 con resolucion de 384 px en la torre de vision y un transformer de texto con atencion bidireccional, entrenados con el objetivo contrastivo de CLIP. MetaCLIP 2 introduce un pipeline de curacion de datos a escala mundial que construye el vocabulario de conceptos a partir de los propios datos, en lugar de depender de una lista curada en ingles, lo que mejora la cobertura multilingue y cultural.

La unica modificacion de este checkpoint es el recorte del vocabulario del tokenizador de texto a 16.384 tokens, elegidos como los mas frecuentes en COCO-train. Segun la model card, los textos cuyos tokens quedan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base. No se indica si hubo reentrenamiento adicional, ajuste fino o calibracion de los embeddings tras el recorte, ni se documenta el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido, aptos para retrieval y similitud coseno.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Busqueda imagen-texto y texto-imagen.
- Extraccion de caracteristicas visuales con ViT-B/16 a 384 px para tareas downstream.
- Cobertura lexica limitada al vocabulario recortado de 16.384 tokens; las palabras fuera de ese vocabulario no se representan correctamente.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo contrastivo, no generativo.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Evaluacion del impacto del recorte de vocabulario: comparar los embeddings de este checkpoint con los del modelo base en un conjunto de validacion para medir la perdida de calidad en retrieval. Es el uso principal para el que se publico.
- Clasificacion zero-shot en ingles: usar prompts de texto con vocabulario frecuente para etiquetar imagenes sin entrenamiento adicional, aprovechando que el recorte se hizo sobre COCO-train.
- Busqueda semantica de imagenes en un catalogo: indexar embeddings visuales y consultar con texto en ingles; el modelo es ligero (0,5 GB) y cabe en cualquier GPU consumer.
- Prototipado rapido de pipelines multimodal: al ser un CLIP de tamano base, sirve para validar arquitecturas de retrieval antes de pasar a variantes mayores.
- Filtrado y deduplicacion de datasets imagen-texto: calcular similitud entre pares para descartar muestras mal alineadas.
- Investigacion sobre tokenizacion y vocabulario: analizar como afecta la cobertura lexica a la calidad de los embeddings de texto en modelos contrastivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retrieval (ImageNet, COCO, Flickr30k) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB para los pesos; en fp16 aproximadamente 0,27 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para produccion con alto throughput: A100, H100 o L40S, aunque el modelo es lo bastante pequeno para no requerirlas.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers, ONNX Runtime y TensorRT; tambien es viable servirlo con FastAPI o Triton.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-b16-384-eng-16384-coco-train | 133 M | no disponible | no disponible | Vocabulario recortado a 16.384 tokens |
| facebook/metaclip-2-worldwide-b16-384 | no disponible | no disponible | no disponible | Modelo base sin recorte |
| OpenAI CLIP ViT-B/32 | ~151 M | 77 tokens de texto | MIT (pesos originales) | Referencia clasica de CLIP |
| OpenCLIP ViT-B/32 (LAION-2B) | ~151 M | 77 tokens de texto | MIT | Alternativa open source ampliamente usada |

La comparacion cuantitativa de rendimiento no esta disponible: no se han publicado metricas de este checkpoint ni del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en COCO-train; los textos con palabras fuera del vocabulario recortado pueden degradar su embedding y, con ello, la calidad del retrieval.
- El sesgo del vocabulario hacia COCO-train implica que el modelo puede funcionar peor en dominios alejados de ese corpus (texto cientifico, idiomas no ingleses, jerga tecnica).
- No se documenta la licencia, lo que impide confirmar si el uso comercial esta permitido; hay que remitirse a la licencia del modelo base de Meta.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en similitud: el modelo puede asignar alta puntuacion a pares imagen-texto incorrectos.
- El checkpoint tiene cero descargas y cero likes, sin validacion externa conocida; no deberia usarse en produccion sin una evaluacion propia.
- No se especifican los idiomas soportados; el recorte sobre COCO-train sugiere un sesgo fuerte hacia el ingles.
- No hay informacion sobre cuantizaciones probadas ni sobre el comportamiento en fp16 frente a fp32.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-16384-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
