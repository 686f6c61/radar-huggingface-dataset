# BullAIDestiny/bull-senuna-czech-pii-qwen35-0.8b

## Resumen

Bull-senuna-czech-pii-qwen35-0.8b es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario BullAIDestiny y publicado en Hugging Face. Su propósito declarado es la detección y anonimización de información personal identificable (PII) en checo y eslovaco, con orientación explícita al cumplimiento del RGPD (GDPR). El modelo se distribuye con licencia Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en la plataforma.

Con 873.438.784 parámetros (aproximadamente 0,87 mil millones), se trata de un modelo compacto pensado para despliegue en entornos con recursos limitados. Hereda la arquitectura qwen3_5 del modelo base, que según los tags del repositorio admite entrada de imagen y texto (image-text-to-text), además de generación de texto conversacional. El pipeline declarado es text-generation.

La relevancia de este modelo reside en su especialización: en lugar de un modelo generalista, se ofrece una herramienta enfocada a una tarea concreta (NER y anonimización de PII) en dos idiomas minoritarios dentro del ecosistema de modelos abiertos. Sin embargo, la información publicada es muy escasa: no se documentan datos de entrenamiento, benchmarks ni detalles de la metodología de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, según tag del repositorio); detalles no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | checo (cs), eslovaco (sk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales: tamaño del repositorio 1,8 GB; acceso restringido (gated); modelo base Qwen/Qwen3.5-0.8B; tags de tarea: pii, anonymization, gdpr, ner, czech, private.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,8 mil millones de parámetros. Los tags del repositorio incluyen qwen3_5 e image-text-to-text, lo que sugiere que la familia base incorpora capacidad de procesamiento conjunto de imagen y texto; no obstante, la información proporcionada no detalla si el ajuste fino conserva o explota esa modalidad. El pipeline declarado es text-generation, orientado a generación conversacional.

No se dispone de información sobre el corpus de entrenamiento (número de tokens, composición del dataset, proporción de textos checos y eslovacos), ni sobre si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del ajuste (por ejemplo, decodificación especulativa o atención lineal). Todo ello debe considerarse "no disponible" a partir de la información publicada.

## Capacidades

- Generación de texto conversacional en checo y eslovaco.
- Detección de entidades con información personal identificable (tag ner, pii): presumiblemente nombres, direcciones, identificadores y similares, aunque la model card no detalla las categorías exactas.
- Anonimización de texto (tag anonymization), orientada a flujos de cumplimiento del RGPD (tag gdpr).
- Procesamiento de imagen y texto según el tag image-text-to-text heredado de la familia Qwen3.5; el alcance real en este fine-tune no está documentado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades multilingües: limitadas a cs y sk según los metadatos.

## Casos de uso

- Anonimización de expedientes clínicos en checo: el modelo puede procesar informes médicos y sustituir nombres, fechas de nacimiento y números de seguro antes de compartirlos con terceros, apoyándose en su especialización en PII y en el idioma.
- Cumplimiento del RGPD en atención al cliente: integrado en un pipeline previo al almacenamiento de transcripciones, permite enmascarar datos personales en conversaciones en checo y eslovaco antes de persistirlas en bases de datos.
- Preparación de datasets para investigación: permite limpiar corpus checos y eslovacos de PII antes de su publicación o uso en entrenamiento de otros modelos, reduciendo el riesgo legal.
- Redacción de documentos legales: detección de identificadores personales en contratos y escritos judiciales en checo para su pseudonimización en procesos de revisión documental.
- Moderación y publicación de contenido: filtrado de datos personales en comentarios o formularios enviados por usuarios en plataformas checas y eslovacas.
- Prototipado en local: con menos de mil millones de parámetros, puede ejecutarse en estaciones de trabajo modestas para pruebas de concepto de anonimización sin depender de APIs externas, lo que encaja con el tag "private" del repositorio.
- Extracción de entidades para sistemas de RR. HH.: identificación de nombres y datos de contacto en currículos y comunicaciones internas en eslovaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 2-3 GB según longitud de contexto.
- En cuantización de 8 bits: en torno a 1 GB de pesos; en 4 bits, alrededor de 0,5 GB (estimaciones teóricas, no verificadas con variantes publicadas).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) debería ser suficiente; también A100/H100 para despliegues por lotes de alto rendimiento.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 6 GB o más.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, y la ausencia de pesos GGUF publicados limita el uso directo en llama.cpp/Ollama sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| bull-senuna-czech-pii-qwen35-0.8b | 873 M | no disponible | cs, sk | Apache 2.0 | Restringido (gated) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingüe (según modelo base) | no disponible en esta ficha | Público (presumiblemente) |
| Alternativas especializadas en PII para checo/eslovaco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables especializados en PII para checo y eslovaco en la documentación proporcionada.

## Limitaciones y advertencias

- Información muy escasa: no hay model card detallada, datos de entrenamiento ni evaluación publicada; la fiabilidad del ajuste no puede verificarse a partir de los metadatos.
- Riesgo de alucinación inherente a los modelos generativos: podría inventar entidades o pasar por alto PII real, lo que en un contexto de cumplimiento normativo exige validación humana o reglas adicionales.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no es posible evaluar sesgos lingüísticos, geográficos o demográficos.
- Cobertura limitada a checo y eslovaco: no debe esperarse un rendimiento fiable en otros idiomas, incluido el castellano.
- Licencia Apache 2.0 permite uso comercial, pero el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- No se documentan límites de contexto ni comportamiento en conversaciones largas; conviene probar empíricamente antes de producción.
- El tag "private" y la escasez de documentación sugieren un proyecto incipiente o experimental; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Fecha de creación indicada como 2026-12-08, posterior a la fecha habitual de referencia; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-czech-pii-qwen35-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
