# alphaedge-ai/mmBERT-small-bre-32768

## Resumen

mmBERT-small-bre-32768 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada especificamente para el idioma breton. El proceso de trimming reduce el vocabulario original de 256.000 tokens a 32.768, eliminando los tokens poco frecuentes en breton, lo que se traduce en una reduccion del 61,01% en el numero de parametros (de 140.493.696 a 54.772.608) y una huella de memoria mucho menor.

El modelo mantiene la arquitectura ModernBERT del original y esta pensado para tareas de extraccion de caracteristicas y fill-mask en breton. Es relevante porque permite desplegar un encoder multilingue de calidad en entornos con recursos limitados cuando solo se necesita un idioma concreto, a costa de perder capacidad en el resto de idiomas. El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag base_model_relation indica quantized respecto al original) |
| Idiomas soportados | breton (br) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer multilingue presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT incorpora mejoras sobre BERT clasico como atencion con rotatory positional embeddings, atencion alterna local/global y capas de normalizacion modernas.

El entrenamiento del modelo original no se detalla en la informacion disponible. El proceso de trimming aplicado por alphaedge-ai utiliza el metodo descrito en el blog "Introduction to Trimming" de Hugging Face y un dataset de mineria de 54.409 textos procedente de lbourdois/fineweb-2-trimming. El recorte del vocabulario elimina los tokens no frecuentes en breton, reduciendo el vocabulario un 87,20% (de 256.000 a 32.768 tokens) y los parametros un 61,01%. No se indica si hubo reentrenamiento posterior al recorte ni datos sobre RLHF o DPO (no aplica a un encoder de este tipo).

## Capacidades

- Extraccion de caracteristicas (embeddings) para texto en breton.
- Fill-mask: prediccion de tokens enmascarados.
- Codificacion de texto para tareas downstream (clasificacion, NER, similitud semantica) mediante fine-tuning.
- No soporta generacion de texto ni razonamiento generativo (es un encoder).
- No dispone de tool calling ni capacidades de agentes.
- Soporte multilingue limitado: el vocabulario recortado esta optimizado para breton, por lo que el rendimiento en otros idiomas puede degradarse.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de documentos en breton: el modelo puede fine-tunearse para tareas de clasificacion de texto (categorizacion de noticias, analisis de sentimiento) con un coste de memoria muy reducido gracias a sus 54,7 millones de parametros.
- Extraccion de entidades nombradas (NER) en corpus bretones: sirve como backbone para modelos de etiquetado de secuencias en proyectos de preservacion linguistica o archivado documental.
- Busqueda semantica en breton: los embeddings generados permiten construir indices vectoriales para recuperacion de informacion en colecciones de documentos en breton.
- Filtrado y deduplicacion de corpus: puede usarse para calcular similitud entre textos durante la curation de datasets en breton.
- Analisis de redes sociales en breton: clasificacion de publicaciones o deteccion de temas con un modelo ligero desplegable en CPU.
- Prototipado rapido en entornos con recursos limitados: al ocupar 0,2 GB en disco y requerir poca RAM, es adecuado para experimentos en portatiles o entornos sin GPU.
- Fill-mask para asistencia en escritura o correccion: prediccion de palabras enmascaradas en textos bretones para herramientas linguisticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,5 GB en fp32 (54,7 millones de parametros), menos en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque no las necesita.
- Cabe en GPU consumer y tambien en CPU: es un modelo pequeno que puede ejecutarse en CPU sin problemas para inferencia por lotes moderados.
- Opciones de despliegue: transformers (libreria indicada en la model card), y en principio cualquier runtime compatible con safetensors y arquitectura ModernBERT (no se confirman integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bre-32768 | 54,77 M | no disponible | breton | MIT | Version trimmed del mmBERT-small |
| jhu-clsp/mmBERT-small | 140,49 M | no disponible | multilingue | no disponible en la informacion | Modelo base original, vocabulario de 256.000 tokens |
| Otros encoders para breton | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del breton puede degradarse notablemente.
- Al ser un modelo trimmed, puede presentar un rendimiento ligeramente inferior al original incluso en breton, aunque la model card indica que deberia ser similar.
- Es un encoder: no genera texto ni mantiene conversaciones; no sirve para tareas generativas.
- Riesgo de alucinacion no aplica directamente, pero en tareas de fill-mask puede predecir tokens plausibles pero incorrectos.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-small, que no se detalla en la informacion proporcionada.
- No se dispone de datos sobre sesgos, contexto maximo ni benchmarks; cualquier uso en produccion deberia validarse con evaluaciones propias.
- El modelo tiene pocas descargas (27) y 0 likes en el Hub, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bre-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
