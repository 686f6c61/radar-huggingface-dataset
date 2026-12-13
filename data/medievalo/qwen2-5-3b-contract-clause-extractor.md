# medievalo/Qwen2.5-3B-Contract-Clause-Extractor

## Resumen

Qwen2.5-3B-Contract-Clause-Extractor es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct de Alibaba, publicado por el usuario medievalo en Hugging Face. El modelo está especializado en la extracción de cláusulas de contratos, una tarea de procesamiento de lenguaje natural orientada al ámbito legal. Se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M, lo que lo hace desplegable en hardware modesto mediante llama.cpp u Ollama.

El modelo parte de la arquitectura transformer de Qwen2.5, con 3.085.938.688 parámetros totales (aproximadamente 3.000 millones). El ajuste fino se realizó con Unsloth, una biblioteca optimizada para entrenamiento y conversión a GGUF. El repositorio ocupa 1,9 GB e incluye un Modelfile de Ollama para facilitar el despliegue.

La relevancia de este modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, se orienta a una tarea concreta de extracción estructurada de información legal. Sin embargo, la información pública disponible es muy limitada: no se especifican datos de entrenamiento, licencia, idiomas ni resultados de benchmarks, lo que condiciona su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5), ajuste fino supervisado |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se ofrecen otros formatos en el repo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Qwen2.5-3B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen2.5-3B-Instruct, un modelo denso de aproximadamente 3.000 millones de parámetros desarrollado por Alibaba. Sobre esta base, el autor aplicó un ajuste fino supervisado utilizando Unsloth, que acelera el entrenamiento y facilita la exportación a GGUF. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales.

La única innovación técnica documentada es el uso de Unsloth para el entrenamiento y la conversión a GGUF, lo que reduce el coste computacional del ajuste fino. No se mencionan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas. La información sobre el proceso de entrenamiento es insuficiente para evaluar la calidad o el sesgo del ajuste.

## Capacidades

- Extracción de cláusulas contractuales: el modelo está especializado en identificar y extraer cláusulas de documentos legales, presumiblemente devolviendo texto estructurado.
- Generación de texto conversacional: hereda las capacidades del modelo base Qwen2.5-3B-Instruct, incluyendo diálogo multi-turno.
- Razonamiento y código: al derivar de Qwen2.5-3B-Instruct, conserva capacidades generales de razonamiento, matemáticas y generación de código, aunque no se han validado tras el ajuste fino.
- Soporte de tool calling: no confirmado en la información disponible; el modelo base Qwen2.5 lo soporta, pero no se documenta en esta ficha.
- Capacidades multilingües: no disponibles; el modelo base Qwen2.5 soporta múltiples idiomas, pero no se especifica qué idiomas conserva el ajuste fino.
- Modo thinking: no disponible.
- Visión o audio: no disponible; el modelo es solo texto.

## Casos de uso

- Extracción automatizada de cláusulas en contratos de adhesión: el modelo puede procesar contratos de servicios o préstamos y devolver las cláusulas relevantes (penalizaciones, renovación, jurisdicción) en formato estructurado, adecuado para pipelines de revisión legal.
- Revisión de contratos en bufetes pequeños: dado su tamaño (3B) y cuantización Q4_K_M, puede ejecutarse en un portátil con GPU consumer, permitiendo a abogados sin infraestructura propia automatizar la primera pasada de revisión documental.
- Enriquecimiento de repositorios documentales: integrado en un sistema de gestión documental, el modelo puede etiquetar cláusulas y alimentar un índice de búsqueda semántica sobre contratos históricos.
- Preprocesamiento para due diligence: en procesos de fusión o adquisición, el modelo puede extraer cláusulas de cambio de control, indemnización o confidencialidad de cientos de contratos, reduciendo el trabajo manual preliminar.
- Generación de resúmenes de cláusulas para cumplimiento normativo: el modelo puede identificar cláusulas que requieran revisión por regulaciones específicas (protección de datos, consumo), sirviendo como filtro inicial.
- Despliegue en local con Ollama: gracias al Modelfile incluido, el modelo puede levantarse con `ollama run` en entornos sin conexión, útil para despachos que manejan documentación confidencial y no pueden enviar datos a la nube.
- Prototipado rápido de asistentes legales: desarrolladores pueden usar el modelo como base para experimentar con extracción de información legal antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M de un modelo de 3B ocupa aproximadamente 1,9 GB; la inferencia completa requiere en torno a 2,5-3,5 GB de VRAM o RAM, dependiendo del contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060). Para mayor throughput, RTX 4090 o A100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en la mayoría de GPUs consumer modernas con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. En una RTX 4060, un modelo 3B Q4_K_M suele generar decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| Qwen2.5-3B-Contract-Clause-Extractor | 3.085.938.688 | no disponible | no disponible | GGUF Q4_K_M | Extracción de cláusulas |
| Qwen2.5-3B-Instruct (base) | ~3.000 millones | 32.768 tokens | Apache 2.0 (según el modelo base) | safetensors, GGUF | Propósito general |
| Llama 3.2 3B Instruct | ~3.200 millones | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Propósito general |
| Phi-3.5-mini | ~3.800 millones | 128.000 tokens | MIT | safetensors, GGUF | Propósito general |

La comparativa se limita a modelos de tamaño similar, ya que no se dispone de información sobre otros ajustes finos especializados en extracción de cláusulas con los que comparar directamente. El modelo de medievalo no documenta licencia ni contexto, lo que dificulta una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo crítico para producción.
- Idiomas no especificados: no se sabe si el ajuste fino conserva el multilingüismo del modelo base o se ha degradado a un solo idioma.
- Sin benchmarks: no hay evidencia publicada de precisión en extracción de cláusulas, lo que impide validar su calidad frente a alternativas.
- Riesgo de alucinación: como todo modelo generativo, puede inventar cláusulas o interpretar erróneamente texto legal; requiere validación humana en contextos críticos.
- Datos de entrenamiento desconocidos: no se documenta el dataset, por lo que no se puede evaluar el sesgo ni la cobertura de tipos contractuales.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, no se garantiza que el ajuste fino preserve esa ventana; contratos largos podrían truncarse.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- Formato único GGUF Q4_K_M: no se ofrecen pesos en safetensors ni otras cuantizaciones, lo que limita la experimentación con precisión completa.
- Fecha de creación futura (2026-12-13): el repositorio muestra una fecha anómala, lo que puede indicar un error de metadatos o un artefacto de publicación; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/medievalo/Qwen2.5-3B-Contract-Clause-Extractor
- Unsloth (herramienta de entrenamiento y conversión): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct (referencia, no enlazado en la model card): no disponible en la información proporcionada
- Paper o blog del ajuste fino: no disponible
- Demo: no disponible
