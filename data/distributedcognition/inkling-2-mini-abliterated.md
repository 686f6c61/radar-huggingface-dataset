# distributedcognition/Inkling-2-Mini-abliterated

## Resumen

Inkling-2-Mini-abliterated es una variante "abliterated" del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines. Se trata de un modelo de arquitectura MoE (mixture of experts) con pipeline image-text-to-text, es decir, capaz de procesar entradas que combinan imagen y texto y generar respuestas en lenguaje natural. El modelo base Inkling-2-Mini cuenta con aproximadamente 26.400 millones de parametros totales segun los pesos en safetensors, aunque al ser MoE solo una fraccion de ellos se activa por token, lo que reduce el coste computacional en inferencia.

La variante ha sido publicada por el usuario distributedcognition bajo licencia Apache 2.0 y difiere del modelo original en el proceso de abliteration: una tecnica de modificacion de pesos que elimina direcciones de activacion asociadas a rechazos o comportamientos de negativa, de modo que el modelo responde a practicamente cualquier peticion sin filtros de seguridad aprendidos. Esto lo hace relevante para investigadores que estudian alineamiento, seguridad y mecanismos de rechazo en modelos grandes, asi como para casos de uso donde los filtros del modelo base resultan excesivamente restrictivos.

El repositorio ocupa 377,7 GB e incluye pesos en safetensors con cuantizaciones de 8 bits (nvfp4, mxfp8, modelopt) y versiones GGUF, lo que facilita su despliegue en distintos entornos. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. El modelo tiene un volumen de descargas bajo (97) y solo 2 likes en el momento de la consulta, lo que sugiere una publicacion reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), tag `inkling2_loop` |
| Parametros totales | 26.388.646.440 (~26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, nvfp4, mxfp8, modelopt, GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Inkling-2-Mini de Thinking Machines, un transformer con mezcla de expertos (MoE) y capacidad multimodal para entradas de imagen y texto. El tag `inkling2_loop` sugiere un diseno con mecanismos de bucle o iteracion interna, aunque no se dispone de documentacion detallada sobre su funcionamiento exacto en la informacion proporcionada. El modelo incorpora cuantizacion de 8 bits mediante NVIDIA ModelOpt, con variantes nvfp4 y mxfp8, formatos de baja precision orientados a aceleracion en hardware NVIDIA.

El proceso de abliteration aplicado por distributedcognition consiste en identificar las direcciones de activacion que median en los comportamientos de rechazo y proyectar los pesos fuera de ellas, eliminando la capacidad del modelo de negarse a responder. Este procedimiento se realiza tipicamente sin reentrenamiento adicional y preserva en gran medida las capacidades originales del modelo base, aunque puede degradar ligeramente su coherencia en tareas sensibles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detalla si el modelo emplea decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas combinadas de imagen y texto y genera respuestas descriptivas, analiticas o conversacionales.
- Comprension de imagenes: al ser un modelo image-text-to-text, puede describir, analizar y responder preguntas sobre contenido visual.
- Conversacion multi-turno: etiquetado como conversational, adecuado para dialogos con historial.
- Respuesta sin filtros de rechazo: la abliteration elimina los comportamientos de negativa del modelo base, permitiendo respuestas a peticiones que el original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se especifican idiomas soportados.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a los mecanismos de rechazo y a la coherencia general, comparando respuestas con el modelo base para identificar que direcciones de activacion codifican los comportamientos de negativa.
- Analisis de contenido visual sin restricciones: en entornos de investigacion donde el modelo base rechaza describir ciertas imagenes, esta variante permite obtener descripciones completas para tareas de anotacion o analisis forense.
- Generacion de descripciones de imagenes para datasets: util para etiquetar grandes colecciones de imagenes en pipelines de datos, donde los filtros del modelo original interrumpirian el proceso.
- Evaluacion de robustez de sistemas: probar como se comportan pipelines de moderacion y guardrails frente a un modelo que no rechaza peticiones, validando la eficacia de las capas de seguridad externas.
- Asistencia conversacional con contexto visual: dialogos multi-turno donde el usuario adjunta imagenes y espera respuestas sin que el modelo derive la conversacion por motivos de seguridad.
- Experimentacion con cuantizacion de 8 bits: las variantes nvfp4 y mxfp8 permiten evaluar el rendimiento de formatos de baja precision en hardware NVIDIA para modelos MoE multimodales de ~26 B de parametros.
- Fine-tuning sobre comportamiento sin filtros: servir como punto de partida para ajustes posteriores donde se quiera partir de un modelo sin sesgo de rechazo y anadir despues guardrails especificos del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~26,4 B de parametros totales, en precision completa (BF16) se requieren aproximadamente 53 GB solo para pesos, mas memoria para KV cache y activaciones. En cuantizacion de 8 bits, el peso ronda los 26-27 GB; las variantes nvfp4 y mxfp8 reducen aun mas el footprint, aunque el tamano efectivo depende de los parametros activos del MoE.
- GPU recomendadas: para BF16, GPUs con 80 GB (A100, H100) o multi-GPU. Para 8 bits, una A100 40 GB o H100 80 GB resulta comoda; en consumer, una RTX 4090 (24 GB) puede quedarse justa en 8 bits y requeriria cuantizaciones mas agresivas o offloading.
- Cabe en consumer GPU: posiblemente en RTX 4090 con cuantizacion de 4 bits (no listada en los tags) o GGUF cuantizado; en 8 bits probablemente no quepa en 24 GB sin offloading.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp / Ollama mediante los pesos GGUF incluidos, y potencialmente vLLM o TGI si soportan la arquitectura `inkling2_loop` (no confirmado). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated | ~26,4 B (MoE) | no disponible | imagen-texto | Apache 2.0 | Variante sin filtros de rechazo |
| Inkling-2-Mini (base) | ~26,4 B (MoE) | no disponible | imagen-texto | Apache 2.0 | Modelo original con alineamiento intacto |
| Alternativas multimodales MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion directa mas relevante es con su modelo base Inkling-2-Mini: misma arquitectura y parametros, pero con comportamientos de rechazo eliminados. No se dispone de informacion sobre otros modelos comparables de Thinking Machines ni de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente cuestionable sin filtros. No es apto para despliegue en produccion orientado al publico sin guardrails externos robustos.
- Riesgo elevado de alucinacion: no se dispone de datos de evaluacion que confirmen la fidelidad del modelo; la modificacion de pesos puede degradar la coherencia en dominios sensibles.
- La abliteration puede reducir la calidad general del modelo en tareas que dependian de los comportamientos de rechazo para mantener respuestas prudentes.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su uso en investigacion.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del ingles.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros conlleva responsabilidad legal y reputacional para el operador.
- El repositorio es muy grande (377,7 GB) por incluir multiples formatos y cuantizaciones; la descarga y el almacenamiento requieren planificacion.
- Modelo de nicho con pocas descargas (97) y sin validacion comunitaria extensa: no hay garantia de que los pesos esten correctamente publicados o reproducidos.

## Enlaces

- Hugging Face: https://huggingface.co/distributedcognition/Inkling-2-Mini-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper de referencia (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
