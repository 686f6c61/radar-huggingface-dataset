# alphaedge-ai/mbart-large-50-zho-32768

## Resumen

mbart-large-50-zho-32768 es una version reducida del modelo multilingue facebook/mbart-large-50, desarrollada por alphaedge-ai mediante la tecnica de *trimming* de vocabulario. El modelo original, presentado por el equipo de Facebook AI en el articulo "Multilingual Translation with Extensible Multilingual Pretraining and Finetuning" (Tang et al., 2020), es un transformer encoder-decoder preentrenado con objetivos de denoising y entrenado para traduccion multilingue en 50 idiomas. Esta variante conserva la arquitectura pero recorta el vocabulario de 250.054 a 32.768 tokens, eliminando los tokens poco frecuentes en chino, con el objetivo de reducir el peso del modelo y el consumo de memoria en despliegues centrados en ese idioma.

La reduccion reportada por el autor es del 86,90% en tamano de vocabulario y del 36,42% en numero de parametros, pasando de aproximadamente 611 millones a 388 millones. El repositorio ocupa 2,0 GB y los metadatos del Hub indican 489.074.688 parametros de pesos completos, cifra que difiere de la reportada en la model card. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers, con licencia MIT.

Su relevancia practica es acotada: se trata de un modelo de traduccion especializado en chino que prioriza eficiencia de memoria frente a cobertura multilingue. Es util para pipelines donde solo se necesita traduccion hacia o desde chino y se quiere evitar cargar el vocabulario completo de 250.000 tokens del mBART original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART) |
| Parametros totales | 388.378.624 segun model card; 489.074.688 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-large-50 original: 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via transformers/bitsandbytes) |
| Idiomas soportados | chino (zh); el resto de idiomas del mBART original pueden degradarse por el recorte de vocabulario |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es mBART-large-50, un transformer encoder-decoder con atencion completa, preentrenado con un objetivo de denoising (reconstruccion de texto enmascarado y permutado) sobre corpus multilingues y posteriormente ajustado para traduccion en 50 idiomas. El modelo base fue publicado en 2020 y su articulo de referencia es arXiv:2008.00401.

Esta variante no introduce cambios arquitectonicos: aplica *trimming* de vocabulario, un procedimiento que identifica los tokens mas frecuentes en un corpus del idioma objetivo y elimina el resto del embedding y de la capa de salida. Segun la model card, el corpus de minado consta de 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se documentan fases adicionales de ajuste fino, RLHF ni DPO especificas para esta version, ni el numero de tokens de entrenamiento empleados en el recorte. El recorte reduce las matrices de embedding y de proyeccion de salida, que en mBART representan una fraccion significativa de los parametros totales.

## Capacidades

- Generacion de texto condicionada (text2text-generation) orientada a traduccion.
- Traduccion entre chino y otros idiomas, con la salvedad de que los idiomas distintos del chino pueden degradarse por la eliminacion de tokens.
- Generacion de resumenes y parafrasis en chino, heredada del preentrenamiento denoising del mBART base.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al chino por diseno del recorte.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Traduccion chino-ingles en pipelines de preprocesamiento de datos: el modelo puede traducir lotes de documentos en chino antes de alimentar otros sistemas, con menor huella de memoria que el mBART completo.
- Traduccion de documentacion tecnica: util para convertir manuales o articulos en chino a otros idiomas en entornos con recursos limitados, aceptando la perdida de cobertura en idiomas minoritarios.
- Normalizacion de texto chino en buscadores: generar variantes o reformulaciones de consultas en chino para indexacion, aprovechando el preentrenamiento denoising.
- Generacion de resumenes de noticias en chino: el modelo puede producir resumenes extractivos o abstractivos de articulos, aunque requiere validacion por la tendencia a la alucinacion del mBART base.
- Prototipado rapido en entornos de bajo presupuesto: al pesar aproximadamente 2 GB, cabe en GPUs de consumo y permite experimentar con traduccion chino sin infraestructura dedicada.
- Servicio de traduccion por lotes en CPU: con cuantizacion o ejecucion en CPU, puede procesar volumenes moderados de texto chino donde la latencia no es critica.
- Filtrado y clasificacion indirecta de contenido chino: usar la perplejidad o la salida generada para detectar textos anomalos en pipelines de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (reduccion de vocabulario del 86,90% y de parametros del 36,42%), sin evaluaciones de BLEU, MMLU ni otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6-2,0 GB para los pesos; en fp16 alrededor de 0,8-1,0 GB.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y similares con holgura.
- GPU recomendadas para produccion: T4, L4, A10G o A100 para alto throughput; cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Despliegue compatible con transformers, Text Generation Inference (TGI) y vLLM; llama.cpp y Ollama no tienen soporte nativo documentado para mBART.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-zho-32768 | 388 M (card) / 489 M (Hub) | no disponible | chino | MIT | Hugging Face |
| facebook/mbart-large-50 | 611 M | 1024 tokens | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611 M | 1024 tokens | 50 idiomas | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-zh-en | no disponible | no disponible | chino-ingles | CC-BY-4.0 | Hugging Face |

La ventaja principal frente al mBART original es el menor consumo de memoria y un vocabulario mas compacto para chino; la desventaja es la perdida de cobertura multilingue y la ausencia de evaluaciones publicadas que confirmen la calidad de traduccion tras el recorte.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en chino, por lo que el rendimiento en otros idiomas puede degradarse de forma significativa.
- No hay benchmarks publicados que validen la calidad de traduccion frente al modelo original.
- Existe discrepancia entre el numero de parametros de la model card (388 M) y los metadatos del Hub (489 M); conviene verificar el tamano real antes de planificar recursos.
- El mBART base tiende a la alucinacion en generacion libre; se recomienda validacion humana en produccion.
- La longitud de contexto no esta documentada en esta variante; se asume la del mBART original (1024 tokens), insuficiente para documentos largos.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de minado pueden tener condiciones adicionales que conviene revisar.
- El modelo tiene muy poca adopcion (25 descargas, 0 likes) y no hay evidencia de uso en produccion.
- No se documentan sesgos especificos, pero hereda los del corpus multilingue de mBART.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-zho-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo mBART: https://arxiv.org/abs/2008.00401
