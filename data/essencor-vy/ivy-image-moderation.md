# essencor-vy/Ivy-Image-Moderation

## Resumen

Ivy-Image-Moderation es un clasificador de imagenes para moderacion de contenido desarrollado por essencor-vy. Se construye sobre el encoder de vision google/siglip2-base-patch16-224 y esta especializado en detectar tres categorias: contenido gore, pornografia y simbolos de odio. El modelo se distribuye en formato ONNX cuantizado a int8, lo que reduce el peso del repositorio a unos 0,2 GB y facilita el despliegue en entornos de baja latencia.

La propuesta de valor es un filtro de seguridad ligero y rapido: segun el autor, la clasificacion se resuelve habitualmente en menos de 100 ms por imagen, con umbral de activacion de 0,50 para cada clase. Es relevante ahora porque los modelos SigLIP 2 han demostrado buena transferencia en tareas de clasificacion de imagenes y porque el formato ONNX int8 lo hace apto para pipelines de moderacion en produccion, tanto en servidor como en GPU de gama media.

La ficha recoge unicamente los datos presentes en la informacion proporcionada (metadatos de Hugging Face y model card del autor). Aquellos campos no publicados se marcan explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision derivado de google/siglip2-base-patch16-224 con cabecera de clasificacion multiclase (3 clases) |
| Parametros totales | No disponible (el modelo base SigLIP 2 base patch16-224 ronda los ~86 M de parametros, dato no indicado por el autor) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen con parches de 16x16 y resolucion base 224x224) |
| Tipos de cuantizacion | int8 (formato ONNX) |
| Idiomas soportados | No disponible (las etiquetas de salida estan en ingles: Gore, Porn, Hate Symbol) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX cuantizado a int8 (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-224, un encoder de vision basado en Vision Transformer que procesa imagenes en parches de 16x16 pixeles a resolucion 224x224. Sobre esta representacion, Ivy-Image-Moderation anade una cabecera de clasificacion de tres clases indexadas: 0 = Gore (violencia grafica, sangre, lesiones graves o imagenes perturbadoras), 1 = Porn (contenido sexual o pornografico) y 2 = Hate Symbol (simbolos de grupos de odio, emblemas extremistas o simbolos discriminatorios). Cada clase se activa con un umbral de salida mayor que 0,50.

El autor no detalla en la model card el proceso de entrenamiento: no se especifica el dataset, el numero de imagenes, si hubo ajuste fino completo o solo de la cabecera, ni si se emplearon tecnicas de regularizacion o equilibrio de clases. Tampoco consta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en una tarea puramente discriminativa. La innovacion practica del paquete es la exportacion a ONNX con cuantizacion int8, que comprime el modelo hasta el repositorio de 0,2 GB citado y permite inferencia rapida.

## Capacidades

- Clasificacion de imagenes en tres categorias de moderacion: Gore, Porn y Hate Symbol, con umbral de activacion de 0,50.
- Inferencia rapida: el autor indica que la clasificacion se completa habitualmente en menos de 100 ms.
- Salida de pipeline image-classification compatible con el ecosistema Hugging Face.
- Ejecucion ONNX int8 con bajo uso de memoria en comparacion con pesos en punto flotante de 32 bits.
- No se reportan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision generativa ni audio: el modelo es exclusivamente un clasificador.
- Capacidades multilingues: no aplicables a la salida; las etiquetas estan en ingles.

## Casos de uso

- Moderacion de subidas de usuarios en redes sociales y foros: cada imagen enviada se pasa por el modelo y, si alguna de las tres clases supera 0,50, se encola para revision humana o se bloquea automaticamente antes de su publicacion.
- Filtrado previo en plataformas de contenido generado por usuarios (UGC): el clasificador actua como tamiz de primera linea en la cola de ingest, reduciendo el volumen de imagenes que llegan al revisor y bajando el coste operativo de moderacion.
- Proteccion de chat y mensajeria: antes de renderizar una imagen adjunta, el cliente o el backend la evalua con el modelo para evitar la difusion de material sexual explícito o simbolos extremistas en entornos con menores o comunidades moderadas.
- Moderacion en plataformas de juegos y comunidades: deteccion de emblemas de grupos de odio subidos como avatares o capturas, con la clasificacion Hate Symbol y el umbral de 0,50 como senal de escalado.
- Filtrado en mercados y anuncios clasificados: cribar imagenes de anuncios antes de su aprobacion, usando la salida Porn y Gore para marcar publicaciones que vulneran las politicas del portal.
- Integracion en pipelines de dataset curation para entrenamiento de IA: uso del modelo como filtro de calidad y seguridad para descartar imagenes no aptas al construir conjuntos de datos de investigacion, sobre todo en entornos con GPU limitada gracias al formato ONNX int8.
- Gateway de seguridad en arquitecturas de API: el clasificador se expone como microservicio (por ejemplo, con ONNX Runtime) que cada aplicacion consulta antes de almacenar o mostrar la imagen, con los menos de 100 ms declarados como objetivo de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara una latencia inferior a 100 ms por imagen, sin especificar hardware, ni aportar metricas como precision, recall o F1 por clase, ni una matriz de confusion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 0,2 GB en ONNX int8, por lo que la huella de memoria en GPU deberia ser del orden de unos cientos de MB, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponibles. Para un modelo de ~0,2 GB en int8 cabe en cualquier GPU consumer reciente (RTX 3060/4060 o superiores); se trata de una estimacion basada en el tamano del artefacto, no de una recomendacion del autor.
- Cabe en GPU consumer: si, segun el tamano del repositorio (0,2 GB). No hay datos de latencia por tarjeta.
- Opciones de despliegue: al estar en formato ONNX, es desplegable con ONNX Runtime (CPU o GPU) y con infraestructura compatible con ONNX; no se indica soporte verificado de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un clasificador de imagenes de este tipo.
- Latencia y throughput: el autor cita menos de 100 ms por imagen; no se especifican el hardware de referencia ni el throughput en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ivy-Image-Moderation | Clasificador de imagen (SigLIP 2 base patch16-224) | Gore, Porn, Hate Symbol | ONNX int8 | Apache-2.0 | Hugging Face, repositorio de 0,2 GB |
| google/siglip2-base-patch16-224 | Modelo base multimodal de vision-lenguaje (zero-shot) | Abiertas; requiere prompts | Pesos originales | Apache-2.0 (segun el base model) | Hugging Face |
| CLIP (ViT-B/32 y similares) | Encoder de vision-lenguaje zero-shot | Abiertas; requiere prompts | Pesos originales | MIT / Apache-2.0 segun variante | Hugging Face |

No hay en la informacion proporcionada cifras comparativas de rendimiento entre Ivy-Image-Moderation y estas alternativas. Los modelos comparables citados son el propio SigLIP 2 base (del que deriva) y variantes CLIP; no constan benchmarks de terceros para el clasificador.

## Limitaciones y advertencias

- No se publican metricas de precision, recall ni F1 por clase: sin estas cifras no se puede estimar de forma fiable la tasa de falsos positivos y falsos negativos en produccion.
- El umbral de 0,50 indicado por el autor es fijo y no se aporta calibracion ni recomendaciones por contexto de uso.
- Riesgo de alucinacion o de clasificacion erronea en imagenes ambiguas, ilustraciones, caricaturas o contenido parcialmente oculto; no hay datos oficiales del comportamiento en esos casos.
- Sesgos conocidos: no disponibles. No se documenta la composicion del dataset de entrenamiento ni si se equilibraron las tres clases.
- El tag de Hugging Face incluye "not-for-all-audiences": el propio modelo maneja contenido gore y pornografico, lo que puede ser relevante para politicas internas de despliegue.
- Idiomas: no se especifican idiomas soportados; las etiquetas de salida estan en ingles y no se documenta si los simbolos de odio se detectan igual en distintos contextos culturales.
- Licencia Apache-2.0: en principio permite uso comercial, pero conviene verificar los terminos del modelo base google/siglip2-base-patch16-224 y cualquier condicion adicional del autor. La model card no documenta restricciones especificas mas alla de la licencia.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta; la validacion externa es practicamente inexistente, por lo que se recomienda evaluacion propia antes de llevarlo a produccion.
- No se documentan tecnicas de robustez frente a adversarial attacks (por ejemplo, perturbaciones que evadan el clasificador), algo critico en moderacion en abierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/essencor-vy/Ivy-Image-Moderation
- Modelo base google/siglip2-base-patch16-224: https://huggingface.co/google/siglip2-base-patch16-224
- Imagen referenciada en la model card: https://cdn-uploads.huggingface.co/production/uploads/6b23248a3a483c86d30b5e30/ZUKIfJjZ6xYYvEtNMsgxQ.png
