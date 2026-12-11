# garciarsdiego/qwenjusv1

## Resumen

QwenJusV1 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.8-27B, desarrollado por el usuario garciarsdiego y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo especializado en derecho brasileño (direito brasileiro), orientado a tareas de generación de texto en portugués de Brasil (pt-BR) dentro del ámbito legal, educativo y de asistencia jurídica. El modelo parte de una base de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) y se distribuye principalmente en formato GGUF, lo que facilita su despliegue en entornos con recursos limitados mediante herramientas de inferencia local.

La relevancia del modelo radica en su especialización vertical: en lugar de competir como un modelo generalista, se posiciona como un asistente jurídico para el ecosistema legal brasileño, un nicho con alta demanda de herramientas de automatización documental, consulta normativa y apoyo a la formación. El ajuste se realizó presumiblemente mediante técnicas LoRA y Unsloth, según las etiquetas del repositorio, y se apoya en enfoques de RAG (Retrieval-Augmented Generation) y RAFT (Retrieval-Augmented Fine-Tuning) para mejorar la fidelidad factual en dominios legales.

El acceso al modelo está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 17,9 GB y cuenta con 590 descargas y 1 like en el momento de la consulta. No se dispone de información pública sobre la longitud de contexto, los idiomas soportados más allá del pt-BR ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.8-27B); detalles específicos no disponibles |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones específicas no disponibles) |
| Idiomas soportados | portugués de Brasil (pt-BR) como idioma principal; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 17,9 GB); safetensors referenciados en metadatos de parámetros |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.8-27B, un transformer decoder-only de aproximadamente 27,3 mil millones de parámetros. El ajuste fino se realizó con técnicas de LoRA y la librería Unsloth, según las etiquetas del repositorio, lo que sugiere un entrenamiento eficiente en memoria sobre el modelo base sin reentrenar todos los parámetros. Las etiquetas también indican el uso de RAFT (Retrieval-Augmented Fine-Tuning), una metodología que entrena al modelo para responder preguntas apoyándose en documentos recuperados y para ignorar distractores, lo cual es especialmente adecuado para dominios legales donde la precisión documental es crítica.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición exacta del dataset, la presencia de RLHF/DPO ni innovaciones arquitectónicas adicionales. El enfoque declarado es educativo y de asistencia jurídica, con énfasis en derecho brasileño. No se han publicado detalles sobre la tokenización específica ni sobre posibles modificaciones al tokenizador del modelo base.

## Capacidades

- Generación de texto en portugués de Brasil orientada al dominio legal brasileño.
- Respuesta a preguntas jurídicas y explicación de conceptos de derecho brasileño.
- Soporte de RAG: el modelo está etiquetado para su uso en pipelines de recuperación aumentada, lo que permite fundamentar respuestas en documentos legales.
- Capacidad conversacional multi-turno (etiqueta "conversational").
- Orientación educativa: explicación de normativa, doctrina y procedimientos.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su integración en servicios de inferencia.
- No se dispone de información sobre soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistencia jurídica automatizada: el modelo puede gestionar consultas de ciudadanos o profesionales sobre derecho brasileño (laboral, civil, tributario) en conversaciones multi-turno, apoyándose en su especialización en pt-BR y en su entrenamiento con RAFT para citar fuentes recuperadas.
- Generación de borradores de documentos legales: redacción asistida de contratos, notificaciones y escritos sencillos, con revisión humana obligatoria, aprovechando el ajuste sobre corpus legal brasileño.
- Atención al cliente en despachos de abogados: respuestas iniciales a consultas frecuentes y clasificación de casos, reduciendo la carga de trabajo del personal administrativo.
- Formación jurídica: generación de explicaciones didácticas y casos prácticos para estudiantes de derecho, usando el modelo como tutor conversacional en portugués.
- Pipelines de RAG sobre normativa: integración del modelo en sistemas que recuperan legislación y jurisprudencia de bases de datos y generan respuestas fundamentadas, gracias a su entrenamiento orientado a RAFT.
- Investigación documental: resumen y comparación de textos legales extensos, con la advertencia de que la longitud de contexto no está documentada y debe validarse empíricamente.
- Despliegue local en entornos con recursos limitados: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo, útil para despachos que no pueden enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~27,3 B parámetros en GGUF, se requiere aproximadamente 16-18 GB en cuantización Q4, 20-24 GB en Q5, y 28-32 GB en Q8. En FP16 serían necesarios unos 55 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para FP16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q4/Q5; GPUs con 16 GB solo para cuantizaciones agresivas (Q3 o inferiores) con posible degradación.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización Q4 o Q5; en GPUs de 16 GB con cuantizaciones más bajas y riesgo de pérdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; también es posible usar vLLM o TGI si se dispone de pesos en safetensors (no confirmado en el repo).
- Latencia y throughput: no disponibles; dependerán del hardware y la cuantización. Como referencia orientativa para modelos de este tamaño en una RTX 4090 con Q4, se pueden esperar decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| QwenJusV1 | ~27,3 B | no disponible | Apache 2.0 | Gated en HF | Especializado en derecho brasileño |
| Qwen/Qwen3.8-27B (base) | ~27,3 B | no disponible | Apache 2.0 (presumible) | Público en HF | Modelo generalista sin especialización legal |
| Modelos legales pt-BR comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre alternativas específicas |

No se dispone de datos de rendimiento comparativo entre QwenJusV1 y otros modelos legales en portugués. La comparación se limita a la relación con su modelo base y a la ausencia de alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el modelo requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado o en entornos corporativos.
- Especialización estrecha: está orientado a derecho brasileño y pt-BR; su rendimiento en otros idiomas o jurisdicciones no está documentado y probablemente sea inferior.
- Riesgo de alucinación: como todo modelo generativo, puede inventar normativa, jurisprudencia o citas legales; no debe usarse como fuente única de verdad jurídica.
- Sesgos: no se han publicado evaluaciones de sesgo; el corpus legal brasileño puede contener sesgos históricos y sociales.
- Longitud de contexto no documentada: se desconoce la ventana máxima, lo que dificulta planificar su uso con documentos extensos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas, lo que complica la evaluación objetiva.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de garantías del autor exigen validación propia antes de producción.
- No se dispone de información sobre tool calling, agentes o modo de razonamiento; no asumir estas capacidades sin pruebas.
- El repositorio tiene muy poca tracción (1 like, 590 descargas) y fue creado en diciembre de 2026; la comunidad no ha validado su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/garciarsdiego/qwenjusv1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
