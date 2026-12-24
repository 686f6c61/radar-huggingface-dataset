# bharatgenai/MandyaliParam-2

## Resumen

MandyaliParam-2 es un ajuste fino (fine-tune) del modelo base BharatGen Param2-17B-A2.4B-Thinking, desarrollado por bharatgenai, especializado en traducción bidireccional entre hindi y mandyali, un dialecto del grupo lingüístico indoario hablado en el norte de la India. El modelo parte de una arquitectura de mezcla de expertos (MoE) con 17.000 millones de parámetros totales y 2.400 millones activos, y una ventana de contexto de 4.096 tokens.

El ajuste se realizó mediante LoRA (r=8, alpha=16) sobre un conjunto paralelo de 11.086 pares hindi–mandyali, entrenando ambas direcciones de forma conjunta con instrucciones en inglés, y posteriormente fusionando el adaptador en los pesos base. El resultado es un modelo especializado que reporta métricas de traducción automática notables: BLEU de 52,06 y chrF de 73,94 en hindi → mandyali, y BLEU de 68,95 y chrF de 80,31 en mandyali → hindi, evaluados sobre 1.000 pares con decodificación greedy.

Su relevancia radica en cubrir un par lingüístico de bajos recursos (hindi–mandyali) con un modelo de escala media-alta que, gracias a la arquitectura MoE, mantiene un coste de inferencia reducido (2.400 millones de parámetros activos) mientras conserva la capacidad del modelo base. Es una pieza útil para proyectos de preservación lingüística, localización de contenidos y sistemas de traducción en contextos donde el mandyali carece de cobertura en modelos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, heredada de Param2-17B-A2.4B-Thinking |
| Parametros totales | 17.000 millones (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | 2.400 millones (según el nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | 4.096 tokens (entrada más salida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Hindi (etiqueta de idioma `hi`); la tarea principal es hindi ↔ mandyali |
| Licencia | no disponible |
| Formato de pesos | safetensors (con código personalizado, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mezcla de expertos de Param2-17B-A2.4B-Thinking, con 17.000 millones de parámetros totales y 2.400 millones activos por token. El ajuste fino se realizó en dos fases: primero se entrenaron los mismos pesos LoRA (r=8, alpha=16) sobre un conjunto paralelo hindi–mandyali de 11.086 pares, cubriendo ambas direcciones de traducción de forma conjunta y utilizando instrucciones en inglés como prefijo; después, el adaptador LoRA se fusionó en los pesos base para producir un modelo único sin adaptadores externos.

El modelo base, según la información disponible, fue sometido a un entrenamiento continuado de preentrenamiento con textos en inglés (100.000 registros), hindi (100.000 registros), mandyali (100.000 registros) y 21 idiomas indios adicionales (4.762 registros cada uno, totalizando 100.000 registros), antes de una partición 6:2:2. No se dispone de información detallada sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la fase de ajuste fino de este modelo específico.

Una innovación técnica destacable es el uso de código personalizado (custom code) que incluye un módulo `parsers` con la función `parse_model_output` para extraer la respuesta final (`final_answer`) del texto generado, lo que sugiere que el modelo base emplea un formato de salida estructurado con etiquetas de razonamiento propias (etiquetas think) que el ajuste fino preserva parcialmente.

## Capacidades

- Traducción bidireccional hindi → mandyali y mandyali → hindi con instrucciones en inglés.
- Generación de texto en formato conversacional con plantilla de chat (`apply_chat_template`).
- Capacidad de razonamiento heredada del modelo base Param2-17B-A2.4B-Thinking (no reevaluada tras el ajuste fino).
- Soporte de modo "thinking" implícito en el formato de salida del modelo base (etiquetas think), según la referencia al base model Thinking.
- No se ha verificado soporte de tool calling, function calling, agentes o capacidades multimodales tras el ajuste fino.
- Capacidades multilingües limitadas al par hindi–mandyali en la práctica; el modelo base cubría 24 idiomas indios, pero no se ha reevaluado su rendimiento en ellos.

## Casos de uso

- Traducción automática de contenidos editoriales entre hindi y mandyali: el modelo puede traducir artículos, noticias o textos administrativos con una calidad medida de BLEU 52–69 y chrF 74–80, adecuada para borradores que luego revisa un hablante nativo.
- Localización de interfaces y documentación para comunidades mandyali-parlantes: integrado en un pipeline de traducción por lotes, permite generar versiones en mandyali de materiales en hindi con un coste de inferencia reducido gracias a los 2.400 millones de parámetros activos.
- Preservación y documentación lingüística: investigadores pueden usar el modelo para transcribir y traducir corpus orales transcritos en mandyali hacia hindi, facilitando el análisis y la catalogación de la lengua.
- Sistemas de atención ciudadana en regiones donde se habla mandyali: el modelo puede actuar como capa de traducción entre el ciudadano y un sistema backend en hindi, con la ventana de 4.096 tokens suficiente para consultas y respuestas de longitud media.
- Generación de subtítulos y traducción de vídeo: al soportar entradas de hasta 4.096 tokens, puede traducir guiones o subtítulos completos de fragmentos cortos en una sola pasada con decodificación greedy determinista.
- Evaluación comparativa de modelos de traducción para lenguas de bajos recursos: sirve como referencia reproducible (pesos abiertos, dataset de evaluación de 1.000 pares, métricas sacreBLEU) para medir el impacto de técnicas LoRA en pares lingüísticos minoritarios.
- Traducción inversa mandyali → hindi para digitalización de archivos: el rendimiento superior en esta dirección (BLEU 68,95) lo hace especialmente adecuado para convertir documentos históricos o administrativos en mandyali a hindi para su procesamiento posterior.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test de 1.000 pares de frases, decodificación greedy, métricas corpus BLEU y chrF con sacreBLEU, medidas sobre los pesos publicados:

| Dirección | BLEU | chrF |
|---|---|---|
| Hindi → Mandyali | 52,06 | 73,94 |
| Mandyali → Hindi | 68,95 | 80,31 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 34,3 GB, lo que sugiere pesos en bfloat16 de aproximadamente 34 GB. Con cuantización a 8 bits se reduciría a unos 17 GB y a 4 bits a unos 8,5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos, se requeriría una GPU con al menos 40 GB de VRAM (A100 40GB, A100 80GB, H100) para inferencia en bfloat16 sin cuantizar.
- ¿Cabe en GPU de consumo? En bfloat16 no cabe en RTX 4090 (24 GB). Con cuantización a 4 bits podría caber en RTX 4090 o RTX 3090, pero no se ha verificado compatibilidad con llama.cpp ni con formatos GGUF.
- Opciones de despliegue: el autor solo documenta `transformers` 4.56.2 con `trust_remote_code=True` y `device_map="auto"`. No se mencionan vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles. El autor indica que la evaluación usó `use_cache=True` y decodificación greedy, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia es el modelo base del que deriva:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Tarea |
|---|---|---|---|---|---|
| MandyaliParam-2 | 17.000 M (sin verificar) | 2.400 M (sin verificar) | 4.096 | no disponible | Traducción hindi ↔ mandyali |
| Param2-17B-A2.4B-Thinking | 17.000 M (sin verificar) | 2.400 M (sin verificar) | 4.096 | no disponible | Modelo base generalista con modo thinking |

No se han identificado en la información disponible otros modelos especializados en traducción hindi–mandyali para establecer una comparativa adicional.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en hindi ↔ mandyali; las demás capacidades del modelo base no se han reevaluado tras el ajuste fino y podrían haberse degradado.
- La entrada más la salida deben caber en 4.096 tokens, lo que limita la traducción de documentos largos a una sola pasada.
- Sesgos conocidos: no disponibles en la documentación; al ser un ajuste sobre un modelo entrenado con mayoritariamente textos en hindi, inglés y otras lenguas indias, es probable que herede sesgos de esos corpus.
- Riesgo de alucinación: no evaluado específicamente; en tareas de traducción, el riesgo se manifiesta como omisiones o invenciones en frases ambiguas o con vocabulario mandyali poco representado.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial sin contactar al autor.
- Requiere `trust_remote_code=True` y código personalizado (`parsers.parse_model_output`), lo que implica ejecutar código no auditado del repositorio.
- El prompt de sistema y las instrucciones deben usarse exactamente como se muestran, ya que el modelo fue entrenado con ese formato; desviarse de él puede degradar la calidad.
- El recuento de parámetros (17B totales, 2,4B activos) proviene del nombre del modelo base y no está verificado oficialmente.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bharatgenai/MandyaliParam-2
- Modelo base: https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking
- Contacto del autor: rajatverma231097@gmail.com (Rajat Verma)
