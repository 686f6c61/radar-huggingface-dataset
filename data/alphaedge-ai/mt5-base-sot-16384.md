# alphaedge-ai/mt5-base-sot-16384

## Resumen

`alphaedge-ai/mt5-base-sot-16384` es una version recortada (trimmed) de `google/mt5-base`, optimizada para el idioma sesoto (Sotho, codigo `st`). El recorte se ha realizado reduciendo el vocabulario del tokenizador de 250.112 a 16.384 tokens, lo que elimina el 93,45% de las entradas del vocabulario y reduce el numero de parametros del modelo un 61,64%, pasando de 582.401.280 a 223.395.072 parametros. El resultado es un modelo de la familia mT5 (transformer encoder-decoder text-to-text) con una huella de memoria mucho menor.

La relevancia de este modelo reside en su enfoque de eficiencia: mantiene la arquitectura y los pesos del mT5 original en las dimensiones restantes, pero descarta los tokens poco frecuentes en sesoto, lo que permite desplegar un modelo multilingue de la familia mT5 en entornos con recursos limitados. El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato safetensors compatible con la libreria `transformers`.

Es importante senalar que el modelo esta especializado en sesoto: el propio autor advierte que el rendimiento puede degradarse en otros idiomas, ya que se han eliminado tokens que no son frecuentes en el idioma objetivo. El pipeline declarado en el Hub es `fill-mask`, aunque la arquitectura subyacente es text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sesoto (st) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamano del repositorio 0,9 GB, 15 descargas, 0 likes, creado el 2026-03-10 y actualizado el 2026-12-22. Modelo base: `google/mt5-base`.

## Arquitectura y entrenamiento

La arquitectura es la de mT5 (Xue et al., 2021), un transformer encoder-decoder preentrenado de forma masiva y multilingue con un objetivo de denoising tipo span-corruption (text-to-text). El modelo no se ha reentrenado desde cero: es un recorte del checkpoint `google/mt5-base` en el que se ha reducido el vocabulario del tokenizador a 16.384 tokens mediante la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming".

El proceso de seleccion de tokens se realizo minando un corpus de 83.329 textos del dataset `lbourdois/fineweb-2-trimming`, filtrando los tokens mas relevantes para el sesoto. Se conservan los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>` del vocabulario original, necesarios para el funcionamiento del esquema de denoising de mT5. No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, ni sobre si hubo ajuste fino posterior, RLHF o DPO.

La innovacion tecnica principal es precisamente el recorte de vocabulario: al reducir el tamano de la matriz de embeddings y de la capa de salida, se logra una reduccion del 61,64% en parametros y una huella de memoria significativamente menor, manteniendo la arquitectura y los pesos del modelo original en las dimensiones restantes.

## Capacidades

- Generacion de texto text-to-text (encoder-decoder) en sesoto.
- Relleno de mascaras (fill-mask), segun el pipeline declarado en el Hub.
- Tareas de denoising y reconstruccion de texto, heredadas del preentrenamiento de mT5.
- Capacidad multilingue limitada: el vocabulario recortado esta orientado a sesoto, por lo que el rendimiento en otros idiomas puede degradarse.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Procesamiento de texto en sesoto en entornos con recursos limitados: el modelo puede desplegarse en maquinas con poca memoria gracias a sus 223 millones de parametros y un vocabulario de 16.384 tokens, lo que reduce el tamano de la matriz de embeddings y acelera la inferencia.
- Relleno de mascaras y correccion de texto en sesoto: el pipeline `fill-mask` permite reconstruir tokens enmascarados, util para tareas de autocompletado o limpieza de corpus en ese idioma.
- Generacion de texto text-to-text para tareas de resumen o parafraseo en sesoto: al ser un encoder-decoder, puede usarse con un prefijo de tarea y un texto de entrada para producir una salida transformada.
- Investigacion sobre eficiencia de vocabularios: el modelo sirve como caso de estudio para evaluar el impacto del trimming de vocabulario en el rendimiento y la huella de memoria de modelos multilingues.
- Base para ajuste fino en tareas especificas de sesoto: al ser un checkpoint mas ligero que el mT5-base original, es mas facil de ajustar en GPUs de gama media para tareas como clasificacion o generacion controlada.
- Prototipado rapido de aplicaciones NLP en sesoto: su menor tamano permite iterar rapidamente en entornos de desarrollo sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 223.395.072 parametros, en precision FP32 el modelo ocupa aproximadamente 0,9 GB de pesos, y en FP16/BF16 aproximadamente 0,45 GB, a lo que hay que sumar el overhead de activaciones y el tokenizador.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en GPUs consumer de gama media (por ejemplo, RTX 3060 o superiores) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libre, aunque no se han publicado mediciones concretas.
- Opciones de despliegue: compatible con `transformers` (libreria declarada en el Hub). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-sot-16384 | 223.395.072 | no disponible | sesoto (st) | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | no disponible | multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Hugging Face |

La comparativa principal es con `google/mt5-base`, del que deriva: el modelo recortado tiene un 61,64% menos de parametros y un vocabulario un 93,45% menor, a cambio de una especializacion en sesoto y una perdida de cobertura multilingue. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- Especializacion en sesoto: el vocabulario recortado elimina tokens poco frecuentes en ese idioma, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un modelo de generacion de texto, existe riesgo de alucinacion en tareas generativas.
- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero se recomienda revisar los terminos del modelo base `google/mt5-base`.
- Caveat para produccion: el pipeline declarado es `fill-mask`, pero la arquitectura es encoder-decoder text-to-text; conviene verificar la compatibilidad de la carga con `AutoModel` frente a `AutoModelForSeq2SeqLM` segun la tarea.
- El modelo tiene un uso muy bajo en el Hub (15 descargas, 0 likes), lo que puede indicar una validacion limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-sot-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mT5 (arXiv:2010.11934): https://arxiv.org/abs/2010.11934
