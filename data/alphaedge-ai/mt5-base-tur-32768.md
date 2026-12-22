# alphaedge-ai/mt5-base-tur-32768

## Resumen

`alphaedge-ai/mt5-base-tur-32768` es una version recortada (trimmed) de `google/mt5-base`, el modelo text-to-text multilingue de Google presentado en el paper mT5 (Xue et al., 2021). El autor, alphaedge-ai, ha aplicado la tecnica de trimming de vocabulario documentada por Hugging Face para reducir el vocabulario original de 250.112 tokens a 32.768 tokens, orientandolo especificamente al turco.

El resultado es un modelo un 57,32% mas pequeno en parametros (248.560.896 frente a 582.401.280) y con una reduccion del 86,90% en el tamano del vocabulario, manteniendo los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. La motivacion es reducir la huella de memoria y el coste de inferencia para un caso de uso monoidioma, sacrificando cobertura en el resto de idiomas.

Es relevante porque demuestra una via practica de especializacion de modelos multilingues grandes mediante pruning de embeddings, sin reentrenar la arquitectura: util para despliegues en entornos con VRAM limitada o para fine-tuning en turco con un tokenizer mas compacto. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (mT5-base original: 512 tokens de entrada/salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion aplicable via herramientas externas) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con mecanismo de atencion completo (no causal), disenado para tareas text-to-text como traduccion, resumen, generacion condicionada y fill-mask. El modelo original fue preentrenado por Google sobre el corpus mC4 con un objetivo de denoising span-corruption, y no se ha reentrenado aqui: la unica modificacion es el recorte del vocabulario.

El proceso de trimming consistio en seleccionar los tokens mas frecuentes del turco a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, conservando 32.768 tokens en total, incluyendo los 256 byte tokens de fallback y los 100 sentinels `<extra_id_N>`. Esto implica que las matrices de embedding y de proyeccion de salida se han reducido proporcionalmente, lo que explica la caida de 582,4M a 248,6M de parametros. No se menciona en la informacion disponible ningun ajuste fino posterior ni datos de RLHF/DPO.

## Capacidades

- Generacion de texto condicionada (text2text-generation) en turco.
- Rellenado de mascaras (fill-mask), tarea declarada en el pipeline del Hub.
- Tareas encoder-decoder clasicas de mT5: traduccion, resumen, parafraseo y respuesta a preguntas generativa, siempre que se formulen con el formato de prefijos de mT5.
- Procesamiento de texto en turco con un tokenizer reducido, lo que aumenta la proporcion de tokens utiles por frase frente al vocabulario original de 250k.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada al turco: el propio autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en la seleccion.

## Casos de uso

- Fine-tuning para clasificacion o etiquetado de textos en turco: el modelo actua como encoder base con un tokenizer compacto, lo que reduce el coste de la capa de embedding y acelera el ajuste en GPUs de gama media.
- Rellenado de mascaras en herramientas de asistencia de escritura en turco: dado su pipeline `fill-mask`, puede integrarse en correctores o sugeridores de palabras dentro de un editor.
- Resumen extractivo/abstractivo de noticias o documentos en turco: la arquitectura encoder-decoder de mT5 permite condicionar la salida con prefijos del tipo "ozetle:" y generar resumenes con un coste de inferencia menor que el modelo original.
- Traduccion turco a otro idioma en pipelines internos: aunque el vocabulario se ha recortado para turco, el decoder conserva la capacidad de generar tokens de otros idiomas presentes en el vocabulario reducido; conviene validar la calidad antes de produccion.
- Generacion aumentada por recuperacion (RAG) en turco: como generador de respuestas condicionadas a contexto, su menor huella permite desplegarlo junto al retriever en la misma maquina.
- Prototipado e investigacion sobre trimming de vocabulario: sirve como referencia reproducible para estudiar el impacto del recorte de vocabulario en tareas downstream en turco.
- Despliegue en entornos con VRAM limitada: al ocupar aproximadamente 2,0 GB en safetensors (frente a los ~2,3 GB del original en fp32 equivalente), cabe en GPUs consumer de 4-8 GB con cuantizacion o en CPU para inferencia por lotes pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y no incluye evaluaciones en MMLU, HumanEval, GSM8K ni tareas especificas de turco.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,0 GB para los pesos (248,6M parametros x 4 bytes) mas overhead de activaciones y tokenizer; en la practica, entre 1,5 y 2,5 GB segun longitud de secuencia y batch.
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB de pesos, con overhead total en torno a 1-1,5 GB.
- VRAM estimada en int8: aproximadamente 0,25 GB de pesos; en int4, en torno a 0,15 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: `transformers` (libreria declarada en el Hub), y por compatibilidad con el formato safetensors y la arquitectura mT5, tambien es convertible a GGUF para `llama.cpp` u `Ollama`, y desplegable con `vLLM` o `TGI` si se anade soporte de la arquitectura. El tag `endpoints_compatible` indica compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-tur-32768 | 248,6M | 32.768 | no disponible (base: 512) | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4M | 250.112 | 512 | Apache 2.0 | Hugging Face |
| google/mt5-small | 300M aprox. | 250.112 | 512 | Apache 2.0 | Hugging Face |
| google/mt5-base (fine-tuned en turco, p. ej. variantes comunitarias) | 582,4M | 250.112 | 512 | Apache 2.0 | Hugging Face |

El modelo trimmed se situa entre `mt5-small` y `mt5-base` en numero de parametros, pero conserva la profundidad y anchura de `mt5-base` en las capas transformer; la reduccion proviene exclusivamente de las matrices de embedding y de la proyeccion de salida. Frente a `mt5-base`, la ventaja es una huella de memoria un 57% menor y un tokenizer mas eficiente en turco; la desventaja es la perdida de cobertura multilingue. No hay datos de benchmarks que permitan comparar calidad de forma cuantitativa.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del turco puede degradarse notablemente, ya que se eliminaron tokens poco frecuentes en la seleccion; el autor lo advierte explicitamente.
- Es un modelo base preentrenado, no ajustado para instrucciones ni dialogos: no debe esperarse comportamiento de asistente sin fine-tuning.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano, especialmente en tareas abiertas sin contexto.
- La longitud de contexto no se documenta en la informacion proporcionada; el modelo base mT5 soporta 512 tokens, por lo que secuencias mas largas requeriran truncado o estrategias de chunking.
- No hay benchmarks publicados que validen la calidad del modelo trimmed frente al original en turco; conviene evaluar en el conjunto de validacion propio antes de produccion.
- Licencia Apache 2.0: permite uso comercial y modificaciones, con obligacion de conservar avisos de copyright y licencia; al derivar de `google/mt5-base` conviene revisar tambien los terminos del modelo base.
- El modelo tiene muy pocas descargas (14) y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- El pipeline declarado es `fill-mask`, pero la arquitectura mT5 es encoder-decoder; para tareas text2text conviene usar `AutoModelForSeq2SeqLM` en lugar de `AutoModel` como en el ejemplo de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-tur-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5 (arXiv:2010.11934): https://arxiv.org/abs/2010.11934
