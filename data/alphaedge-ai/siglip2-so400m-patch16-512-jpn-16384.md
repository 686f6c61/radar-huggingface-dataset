# alphaedge-ai/siglip2-so400m-patch16-512-jpn-16384

## Resumen

`siglip2-so400m-patch16-512-jpn-16384` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por `alphaedge-ai` y optimizada para japones mediante reduccion de vocabulario. El modelo conserva la arquitectura SigLIP 2 original (pares de torres de vision y texto con atencion por parches de 16x16 a 512 px) pero reduce el vocabulario de 256.000 a 16.384 tokens, lo que elimina un 93,60% de las entradas del vocabulario y reduce el total de parametros un 24,29%, de 1.136.555.698 a 860.518.066.

El recorte se realizo con el metodo de trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar que tokens son relevantes en japones y descartar el resto. El resultado es un modelo de embeddings imagen-texto y clasificacion zero-shot con una huella de memoria notablemente menor, pensado para despliegues en produccion donde el japones es el idioma principal.

Es relevante ahora porque demuestra una via practica de comprimir codificadores multimodales sin reentrenar desde cero: se mantiene la capacidad de similitud imagen-texto y clasificacion zero-shot del modelo base con un 24% menos de parametros y un 93% menos de vocabulario, a costa de perder cobertura en otros idiomas. La licencia Apache 2.0 y la region EU declarada en metadatos lo hacen apto para uso comercial dentro de la Union Europea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje de dos torres, transformer con atencion por parches) |
| Parametros totales | 860.518.066 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 3,4 GB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano de vocabulario | 16.384 tokens (original: 256.000) |
| Resolucion de entrada | 512 px, parches de 16x16 |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Relacion con el base | quantized (trimming de vocabulario) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un codificador de imagenes y un codificador de texto entrenados conjuntamente con una funcion de perdida sigmoide sobre pares imagen-texto, en lugar del contraste softmax clasico de CLIP. SigLIP 2 anade mejoras de comprension semantica, localizacion y caracteristicas densas respecto a SigLIP 1, segun el paper arXiv:2502.14786. El modelo base procesa imagenes a 512 px con parches de 16x16 y fue entrenado de forma multilingue.

Sobre ese base, `alphaedge-ai` aplico el metodo de trimming descrito en el blog de Hugging Face: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar la frecuencia de uso de tokens en japones, se conservaron los 16.384 tokens mas relevantes y se eliminaron los 239.616 restantes. Esto reduce el vocabulario un 93,60% y los parametros totales un 24,29%. No se indica en la informacion disponible si hubo reentrenamiento posterior de las capas afectadas ni que estrategia de inicializacion se uso para los embeddings recortados. Tampoco se detallan datos sobre RLHF, DPO ni decodificacion especulativa, que no aplican a un modelo de embeddings.

## Capacidades

- Clasificacion zero-shot de imagenes: permite etiquetar imagenes contra un conjunto arbitrario de etiquetas candidatas en japones sin entrenamiento adicional.
- Similitud imagen-texto: genera embeddings de imagen y de texto comparables mediante producto escalar, aptos para busqueda multimodal y recuperacion.
- Recuperacion multimodal (image-text retrieval): indexacion de imagenes por descripciones textuales en japones.
- Comprension semantica y localizacion: hereda las mejoras de SigLIP 2 en caracteristicas densas y localizacion de objetos.
- Soporte multilingue limitado: solo japones; el recorte de vocabulario elimina tokens de otros idiomas.
- Integracion con sentence-transformers y con el pipeline `zero-shot-image-classification` de Transformers.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni modo thinking: es un codificador, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en catalogo japones: el modelo permite asignar categorias a fotos de producto sin entrenar un clasificador especifico, pasando la lista de etiquetas en japones al pipeline zero-shot; es adecuado porque conserva la capacidad del base con un 24% menos de parametros.
- Busqueda visual en e-commerce japones: se indexan embeddings de imagenes y se consulta con descripciones textuales en japones; el modelo es adecuado porque su vocabulario esta optimizado para ese idioma y reduce el coste de almacenamiento de embeddings.
- Moderacion de contenido con etiquetas en japones: clasificacion zero-shot de imagenes subidas por usuarios contra etiquetas de politicas; la menor huella de memoria facilita desplegarlo en infraestructura propia en la UE.
- Organizacion de archivos fotograficos: agrupacion y etiquetado de imagenes por texto en japones en sistemas de gestion documental, usando los embeddings para similitud y clustering.
- Filtrado de datasets para entrenamiento: seleccion de imagenes relevantes para un dominio concreto mediante similitud texto-imagen en japones, reduciendo el coste de anotacion manual.
- Sistemas de recomendacion visual: generacion de embeddings de imagen y de descripcion de producto para calcular afinidad en japones, con un modelo de 860M parametros que cabe en una GPU consumer.
- Accesibilidad y descripcion: emparejamiento de imagenes con descripciones candidatas en japones para validar o priorizar etiquetas generadas por otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de reduccion (vocabulario de 256.000 a 16.384 tokens, 93,60% de reduccion; parametros de 1.136.555.698 a 860.518.066, 24,29% de reduccion) y afirma que el modelo deberia rendir de forma similar al original en japones, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,4 GB en fp32 para los pesos del repo; en fp16/bf16 aproximadamente 1,7 GB; en int8 aproximadamente 0,9 GB (estimacion a partir del numero de parametros, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para fp16; A100, H100 o L4 para despliegues de mayor throughput.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores con al menos 4 GB de VRAM en fp16.
- Opciones de despliegue: Transformers (`pipeline` con `zero-shot-image-classification`), sentence-transformers para embeddings, y servidores de inferencia compatibles con modelos de embeddings; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-jpn-16384 | 860.518.066 | 16.384 | japones | Apache 2.0 | Version trimmed del base, 24,29% menos parametros |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingue | Apache 2.0 | Modelo base original, mayor cobertura idiomatica |
| Otros modelos SigLIP 2 trimmed | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La comparativa principal es frente al modelo base: el trimmed reduce parametros y vocabulario a cambio de perder cobertura fuera del japones. No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en japones; el modelo puede rendir mal en otros idiomas, incluido el castellano.
- No se han publicado benchmarks que confirmen que el rendimiento en japones se mantiene respecto al base; la model card solo lo afirma como expectativa.
- Riesgo de sesgo heredado del modelo base y de los datos de minado (`lbourdois/fineweb-2-trimming`), no evaluado en la informacion disponible.
- Al ser un codificador de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas en zero-shot cuando las etiquetas candidatas son ambiguas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y del dataset de minado.
- El modelo tiene pocas descargas (75) y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso en produccion.
- No se detalla si hubo reentrenamiento tras el trimming, lo que introduce incertidumbre sobre la calidad de los embeddings recortados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-jpn-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
