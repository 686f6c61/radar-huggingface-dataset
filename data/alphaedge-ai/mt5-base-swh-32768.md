# alphaedge-ai/mt5-base-swh-32768

## Resumen

mt5-base-swh-32768 es una version recortada (trimmed) de google/mt5-base, publicada por alphaedge-ai y optimizada para el idioma suajili (codigo swh). El modelo reduce el vocabulario original de mT5 de 250.112 a 32.768 tokens mediante la tecnica de trimming, lo que elimina los tokens poco frecuentes en suajili y conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

El resultado es un modelo un 57,32 % mas pequeno en parametros (248.560.896 frente a 582.401.280) y con una huella de memoria notablemente inferior, manteniendo la arquitectura encoder-decoder de mT5 y la licencia Apache 2.0. Esta pensado para tareas de generacion texto-a-texto y fill-mask en suajili, no para otros idiomas.

Su relevancia radica en que permite desplegar un modelo multilingue de base en entornos con recursos limitados para un unico idioma, a costa de perder cobertura en el resto de lenguas del vocabulario original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el trimming no es cuantizacion) |
| Idiomas soportados | suajili (swh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de google/mt5-base: un transformer encoder-decoder preentrenado de forma masiva y multilingue (paper arXiv:2010.11934). No se ha reentrenado desde cero; se trata de una reduccion del vocabulario del modelo base aplicada mediante la tecnica de trimming documentada en el blog de Hugging Face.

El proceso de minado del vocabulario utilizo 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en suajili. Se conservaron los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. El vocabulario final es de 32.768 tokens, una reduccion del 86,90 % respecto al original. No se dispone de informacion sobre datos de RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Generacion de texto texto-a-texto (pipeline text2text-generation).
- Rellenado de mascaras (fill-mask), etiqueta de pipeline declarada.
- Procesamiento de texto en suajili como idioma principal.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidad multilingue muy limitada: el propio autor advierte que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens de su vocabulario.

## Casos de uso

- Traduccion y parafraseo en suajili: el modelo puede usarse como base para tareas seq2seq en suajili con una huella de memoria reducida, adecuado para entornos de inferencia con GPU modestas.
- Rellenado de texto (fill-mask) en suajili: util para autocompletado o correccion de texto en aplicaciones de edicion en suajili.
- Clasificacion y etiquetado de texto en suajili: mediante fine-tuning sobre la cabeza encoder, para moderacion de contenido o categorizacion de documentos.
- Resumen de documentos en suajili: fine-tuning para resumen extractivo o abstractivo en corpus de noticias o documentos administrativos en suajili.
- Generacion aumentada por recuperacion (RAG) en suajili: como generador ligero en pipelines RAG de bajo coste para consultas en suajili.
- Investigacion sobre trimming de vocabularios: como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en modelos multilingues.
- Despliegue en entornos con recursos limitados: al reducir los parametros un 57,32 %, es apto para servidores con poca VRAM o incluso CPU para tareas por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (248,5 M de parametros). En fp16/bf16, alrededor de 500 MB.
- El tamano del repositorio es de 2,0 GB, lo que incluye pesos y ficheros auxiliares.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPUs de gama baja y en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (libreria declarada), y en principio cualquier runtime compatible con safetensors (vLLM, TGI, Ollama mediante conversion a GGUF). No se documentan configuraciones especificas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-swh-32768 | 248,5 M | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | 250.112 | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M | 250.112 | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia mT5, ya que no se dispone de datos de modelos alternativos especificos para suajili en la informacion proporcionada. Frente a google/mt5-base, este modelo reduce parametros un 57,32 % y vocabulario un 86,90 %, a cambio de perder cobertura multilingue. Frente a google/mt5-small, tiene menos parametros pero un vocabulario mucho mas reducido y especifico de suajili.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de mT5, puede heredar sesgos del corpus de preentrenamiento original.
- Riesgo de alucinacion: presente como en cualquier modelo generativo seq2seq; no se han publicado evaluaciones especificas.
- Limitacion de idioma: el modelo esta optimizado solo para suajili; el rendimiento en otros idiomas puede degradarse significativamente, segun advierte el propio autor.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias.
- Caveat de produccion: el modelo no ha sido ajustado para tareas concretas; requiere fine-tuning para uso en produccion. No se documentan datos de contexto maximo ni de cuantizacion.
- El pipeline declarado es fill-mask, aunque la tarea principal de mT5 es text2text-generation; conviene verificar la configuracion antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-swh-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
