# alphaedge-ai/siglip2-base-patch16-512-san-16384

## Resumen

`siglip2-base-patch16-512-san-16384` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 y el numero de parametros de 375.823.874 a 191.798.786 (un 48,97 % menos), manteniendo la arquitectura y los pesos del modelo base. El objetivo es especializarlo en sanscrito (codigo de idioma `sa`) para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen.

La poda se realizo mediante la tecnica de trimming documentada por Hugging Face, que elimina del vocabulario los tokens poco frecuentes en el idioma objetivo y recorta las filas correspondientes de la matriz de embeddings. El resultado es un checkpoint de 0,8 GB, compatible con `sentence-transformers` y con el pipeline `zero-shot-image-classification` de Transformers, con licencia Apache 2.0.

Su relevancia es practica: reduce a la mitad el peso en disco y memoria de un SigLIP 2 base sin reentrenar, a costa de perder cobertura multilingue. Es util para despliegues en sanscrito con recursos limitados, pero no debe emplearse como sustituto general del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje tipo transformer, patch 16, resolucion 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible; pesos en safetensors (posible cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | sanscrito (`sa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint `google/siglip2-base-patch16-512`: dos torres (vision y texto) entrenadas con perdida sigmoidea, con parches de 16x16 y entrada de imagen a 512 px. SigLIP 2 se describe en el paper arXiv:2502.14786 (Tschannen et al., 2025) como un codificador vision-lenguaje multilingue con mejoras en comprension semantica, localizacion y caracteristicas densas.

No se ha realizado un reentrenamiento completo. La adaptacion consiste en una reduccion de vocabulario (trimming): se minaron 14.725 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en sanscrito, se conservaron 16.384 tokens y se recortaron las filas correspondientes de la matriz de embeddings. El vocabulario pasa de 256.000 a 16.384 tokens (reduccion del 93,60 %). No hay datos publicados sobre RLHF, DPO ni ajuste fino adicional en esta ficha.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en sanscrito.
- Calculo de embeddings de imagen y de texto, y similitud coseno entre ambos.
- Recuperacion texto-imagen y imagen-texto en sanscrito.
- Integracion con `sentence-transformers` (`encode`, `similarity`) y con el pipeline de Transformers.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento multi-paso.
- No soporta tool calling ni uso como agente.
- Capacidad multilingue limitada al sanscrito; el resto de idiomas queda degradado por la poda del vocabulario.

## Casos de uso

- Clasificacion automatica de imagenes con etiquetas en sanscrito: el pipeline `zero-shot-image-classification` permite pasar una lista de etiquetas candidatas y obtener probabilidades sin entrenamiento adicional.
- Recuperacion multimodal en corpus sanscritos: indexar embeddings de imagen y consultar con descripciones textuales en sanscrito mediante similitud coseno.
- Etiquetado de archivos digitalizados de manuscritos o ilustraciones: asignar categorias predefinidas a imagenes de colecciones sanscritas.
- Moderacion o filtrado de contenido visual con taxonomias en sanscrito: clasificar imagenes contra un conjunto cerrado de clases definidas por el equipo.
- Sistemas de busqueda visual en aplicaciones culturales o educativas en sanscrito: emparejar consultas textuales con un catalogo de imagenes.
- Despliegue en entornos con memoria limitada: al ocupar 0,8 GB y la mitad de parametros que el modelo original, cabe en GPUs de consumo y en CPU para inferencia por lotes.
- Generacion de embeddings para analisis de similitud entre imagenes y textos en pipelines de investigacion linguistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" en sanscrito, sin cifras concretas de MMLU, ImageNet, retrieval u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB de pesos mas activaciones; en fp16/bf16 alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia por lotes pequenos; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, en GTX 1060 6 GB, RTX 3060, RTX 4060 y superiores; tambien en CPU para inferencia por lotes.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, y exportacion a ONNX o cuantizacion con herramientas estandar; no se documentan integraciones especificas con vLLM, Ollama o TGI (no aplicables a un codificador de embeddings).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / uso |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-san-16384` | 191.798.786 | 16.384 | sanscrito | Apache 2.0 | embeddings y zero-shot |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingue | Apache 2.0 | embeddings y zero-shot |
| SigLIP 2 base (otras variantes podadas) | no disponible | no disponible | segun poda | Apache 2.0 | embeddings y zero-shot |

La comparativa directa es con el modelo base: el podado reduce parametros un 48,97 % y vocabulario un 93,60 %, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del vocabulario degrada el rendimiento en idiomas distintos del sanscrito; no usar como modelo multilingue general.
- Riesgo de alucinacion en clasificacion: al ser un modelo de similitud, puede asignar etiquetas incorrectas con alta confianza si las clases candidatas no cubren bien la imagen.
- No es un modelo generativo; no debe emplearse para tareas de texto libre, codigo o razonamiento.
- Los datos de minado (14.725 textos de fineweb-2) pueden introducir sesgos propios del corpus; no se documenta analisis de sesgos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datasets de minado tienen sus propias condiciones que deben verificarse.
- No hay benchmarks publicados que validen el rendimiento tras la poda; conviene evaluar en el dominio concreto antes de produccion.
- El modelo fue creado en 2026-03-16 y actualizado en 2026-12-14; verificar si existen revisiones posteriores en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-san-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
