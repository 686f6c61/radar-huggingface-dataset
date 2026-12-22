# alphaedge-ai/mt5-base-tha-32768

## Resumen

mt5-base-tha-32768 es una version podada (trimmed) de google/mt5-base, desarrollada por alphaedge-ai y optimizada para el idioma tailandes (codigo `th`). El proceso de trimming reduce el vocabulario original de 250.112 tokens a 32.768, lo que disminuye el numero de parametros de 582.401.280 a 248.560.896 (un 57,32% menos) y el tamano del repositorio a 2,0 GB. Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

El modelo conserva la arquitectura mT5-base (transformer encoder-decoder text-to-text) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia practica reside en que permite desplegar un modelo multilingue de la familia mT5 con una huella de memoria notablemente menor, a costa de perder cobertura en idiomas distintos del tailandes, ya que los tokens poco frecuentes en tailandes fueron eliminados del vocabulario.

La ficha se basa en la informacion publicada en el Hub; no se han publicado resultados de benchmarks especificos para esta version podada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/mt5-base, un transformer encoder-decoder preentrenado de forma masivamente multilingue (paper arXiv:2010.11934). Sobre esa base, alphaedge-ai aplica la tecnica de trimming documentada por Hugging Face: se reduce el vocabulario de 250.112 a 32.768 tokens, recortando tambien las matrices de embedding y de proyeccion de salida asociadas. El resultado es un modelo un 86,90% mas pequeno en vocabulario y un 57,32% mas pequeno en parametros totales.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientada al idioma tailandes. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. No se documenta en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o tecnicas de RLHF/DPO tras el trimming; el modelo base es de preentrenamiento y la model card no indica fine-tuning posterior.

## Capacidades

- Generacion de texto text-to-text (encoder-decoder) en tailandes.
- Rellenado de mascaras (fill-mask), tarea declarada en el pipeline tag.
- Capacidades multilingues limitadas: el vocabulario podado esta orientado a tailandes, por lo que el rendimiento en otros idiomas puede degradarse.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Procesamiento de texto en tailandes con recursos limitados: el modelo permite tareas de generacion y rellenado de mascaras en tailandes con un 57,32% menos de parametros que mT5-base, adecuado para entornos donde la memoria es escasa.
- Rellenado de mascaras para preprocesamiento linguistico: util en pipelines de NLP en tailandes que requieren completar o normalizar texto antes de tareas posteriores.
- Clasificacion y etiquetado de texto en tailandes: al ser un encoder-decoder, puede adaptarse con ajuste fino a tareas de clasificacion o extraccion de informacion en ese idioma.
- Experimentacion academica con tecnicas de trimming: sirve como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en el rendimiento.
- Despliegue en entornos con GPU de gama media: el menor tamano de pesos (2,0 GB en el repositorio) facilita la inferencia en hardware modesto comparado con mT5-base.
- Generacion de texto en tailandes para aplicaciones de bajo trafico: con 13 descargas registradas, el modelo esta orientado a usos experimentales mas que a produccion a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248,56 millones de parametros, los pesos en fp32 ocupan aproximadamente 1 GB y en fp16 aproximadamente 0,5 GB, a lo que hay que sumar la memoria de activaciones y del vocabulario.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPUs consumer de gama media (por ejemplo, RTX 3060 o superiores), aunque no se documenta una recomendacion oficial.
- Cabe en GPU consumer: si, por el reducido numero de parametros (248,56 millones).
- Opciones de despliegue: transformers (libreria declarada en el Hub); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-tha-32768 | 248.560.896 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al tamano de parametros y la licencia, ya que no hay datos de rendimiento publicados para el modelo podado. Frente a google/mt5-base, este modelo reduce parametros en un 57,32% y vocabulario en un 86,90%, a cambio de cobertura restringida a tailandes.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens poco frecuentes en tailandes, por lo que el rendimiento en otros idiomas puede ser deficiente.
- No se han publicado benchmarks que confirmen que el rendimiento en tailandes sea equivalente al del modelo original.
- Riesgo de alucinacion: no documentado en la model card; al ser un modelo de preentrenamiento sin ajuste de instrucciones, su uso generativo libre puede producir salidas poco fiables.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus condiciones.
- Caveat para produccion: el modelo tiene 13 descargas y 0 likes en el Hub, y no se documentan evaluaciones; conviene validarlo en el caso de uso concreto antes de desplegarlo.
- El pipeline tag declarado es fill-mask, aunque la arquitectura es encoder-decoder text-to-text; conviene verificar la tarea objetivo en la implementacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-tha-32768
- Modelo base google/mt5-base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
