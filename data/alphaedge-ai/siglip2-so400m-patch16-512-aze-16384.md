# alphaedge-ai/siglip2-so400m-patch16-512-aze-16384

## Resumen

`siglip2-so400m-patch16-512-aze-16384` es una version podada (trimmed) de `google/siglip2-so400m-patch16-512`, un codificador vision-lenguaje de tipo SigLIP 2 desarrollado originalmente por Google. El autor del modelo es `alphaedge-ai`, que ha reducido el vocabulario del tokenizador de 256.000 a 16.384 tokens para optimizarlo al azerbaiyano, lo que reduce el numero total de parametros un 24,29% (de 1.136.555.698 a 860.518.066) y el tamano en disco a 3,4 GB.

El modelo resuelve tareas de clasificacion de imagenes zero-shot y similitud texto-imagen mediante embeddings conjuntos, y es relevante porque permite desplegar un codificador SigLIP 2 con una huella de memoria notablemente menor en entornos donde solo se necesita el azerbaiyano, manteniendo la licencia Apache 2.0 y el formato safetensors.

La arquitectura subyacente es un par de torres transformer (vision y texto) con patch size 16 y resolucion 512, entrenada con la funcion de perdida sigmoidea caracteristica de SigLIP 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (par de torres transformer vision-lenguaje, patch size 16, resolucion 512) |
| Parametros totales | 860.518.066 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | azerbaiyano (az) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/siglip2-so400m-patch16-512`: un codificador de vision y un codificador de texto entrenados conjuntamente con la perdida sigmoidea de SigLIP 2, que mejora la comprension semantica, la localizacion y las caracteristicas densas respecto a SigLIP original. El checkpoint base fue entrenado por Google con datos multilingues; la model card cita el paper arXiv:2502.14786 de Tschannen et al. (2025).

Sobre ese checkpoint, `alphaedge-ai` aplico el metodo de trimming descrito en el blog de Hugging Face "Introduction to Trimming": se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens realmente usados en azerbaiyano y se recorto el vocabulario de 256.000 a 16.384 tokens (reduccion del 93,60%). Esto elimina filas de la matriz de embeddings del torre de texto y reduce el tamano total del modelo un 24,29%. No se indica si hubo reentrenamiento adicional tras el recorte; la model card afirma que el modelo podado deberia comportarse de forma similar al original en azerbaiyano, pero puede degradarse en otros idiomas.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en azerbaiyano.
- Similitud texto-imagen mediante embeddings conjuntos (uso con `sentence-transformers`).
- Generacion de embeddings de imagen y de texto para busqueda o recuperacion multimodal.
- Funciona como pipeline de `zero-shot-image-classification` en la libreria `transformers`.
- Soporte multilingue limitado al azerbaiyano tras el recorte de vocabulario.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Clasificacion automatica de imagenes en azerbaiyano: el modelo permite etiquetar imagenes contra un conjunto de etiquetas candidatas sin entrenamiento adicional, adecuado para catalogos o moderacion de contenido en ese idioma.
- Busqueda visual por texto en azerbaiyano: generando embeddings de imagen y de consultas textuales se puede construir un indice vectorial para recuperacion multimodal.
- Filtrado y organizacion de archivos multimedia: agrupar imagenes por similitud semantica con descripciones en azerbaiyano para gestion documental.
- Sistemas de recomendacion visual: puntuar la afinidad entre imagenes de producto y descripciones textuales en azerbaiyano.
- Verificacion de contenido: detectar si una imagen corresponde a una categoria concreta (por ejemplo, material sensible) usando etiquetas en azerbaiyano.
- Despliegue en entornos con memoria limitada: al ser un 24,29% mas pequeno que el original, cabe en GPUs de gama media para inferencia por lotes de embeddings.
- Integracion en pipelines de anotacion de datasets: preetiquetar imagenes en azerbaiyano antes de revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona estadisticas de reduccion de vocabulario y parametros (vocabulario 256.000 a 16.384, parametros 1.136.555.698 a 860.518.066, reduccion del 24,29%), sin metricas de precision en tareas de clasificacion o recuperacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,4 GB de pesos mas activaciones; en fp16/bf16, alrededor de 1,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en inferencia por lotes pequenos; A100, H100 o RTX 4090 para procesamiento de lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo GTX 1650, RTX 3050, RTX 4060) en fp16.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-so400m-patch16-512-aze-16384 | 860.518.066 | no disponible | az | apache-2.0 | Hugging Face |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | no disponible | multilingue | apache-2.0 | Hugging Face |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | segun recorte | apache-2.0 | Hugging Face |

El modelo comparado mas directo es su base `google/siglip2-so400m-patch16-512`, con un 24,29% mas de parametros y vocabulario completo de 256.000 tokens; el podado sacrifica cobertura multilingue a cambio de menor huella de memoria. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario a 16.384 tokens puede degradar el rendimiento en idiomas distintos del azerbaiyano, segun advierte la propia model card.
- No se han publicado benchmarks que validen la equivalencia de rendimiento frente al modelo original.
- Riesgo de alucinacion en etiquetas: al ser un modelo de similitud, puede asignar etiquetas candidatas con confianza aunque no correspondan; se recomienda umbral de confianza.
- Licencia Apache 2.0: permite uso comercial con atribucion; revisar obligaciones de la licencia.
- Al ser un modelo de embeddings/clasificacion, no genera texto ni soporta razonamiento multi-paso; su uso esta limitado a tareas de vision-lenguaje.
- El modelo se actualizo por ultima vez en diciembre de 2026 y tiene solo 46 descargas, por lo que la validacion comunitaria es escasa.
- No se documenta la longitud de contexto del torre de texto ni el tamano maximo de etiquetas candidatas.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-aze-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
