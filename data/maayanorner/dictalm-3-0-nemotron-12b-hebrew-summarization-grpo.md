# maayanorner/DictaLM-3.0-Nemotron-12B-Hebrew-Summarization-GRPO

## Resumen

DictaLM-3.0-Nemotron-12B-Hebrew-Summarization-GRPO es un modelo de lenguaje de 12.310.001.152 parámetros especializado en resumen de texto en hebreo, publicado por el usuario maayanorner sobre el checkpoint base dicta-il/DictaLM-3.0-Nemotron-12B-Base. El modelo ha sido sometido a un post-entrenamiento en dos fases: primero un ajuste supervisado con LoRA (SFT) y después un refinamiento mediante GRPO (Group Relative Policy Optimization) empleando DeepSeek-V4.1-Flash como verificador. El conjunto de datos utilizado es un subconjunto auditado de IAHLT HebSummaries con 2.616 ejemplos de entrenamiento, 278 de validación y 294 de prueba.

La relevancia de este modelo radica en que cubre una tarea y un idioma con escasa representación en el ecosistema open source: el resumen abstractivo de calidad en hebreo moderno. Al partir de un checkpoint base de la familia Nemotron (arquitectura nemotron_h, con código personalizado y soporte nativo en transformers), el modelo hereda la eficiencia de esa arquitectura y añade una especialización clara para una tarea concreta, lo que lo hace útil para medios de comunicación, organismos públicos y desarrolladores que necesiten procesar documentación en hebreo sin depender de APIs cerradas.

El modelo se publica en formato safetensors con pesos fusionados en BF16 (el repositorio pesa 24,6 GB) y no dispone de plantilla de chat: el autor documenta un formato de prompt exacto con una instrucción en hebreo y un delimitador final. La licencia no está declarada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer con código personalizado, `custom_code`) |
| Parámetros totales | 12.310.001.152 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos publicados están en BF16) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo se basa en el checkpoint dicta-il/DictaLM-3.0-Nemotron-12B-Base, identificado en los metadatos como arquitectura `nemotron_h` con código personalizado (`custom_code`), lo que implica que requiere `trust_remote_code` o una versión de transformers que reconozca ese tipo de modelo. No se dispone de detalles adicionales sobre el número de capas, dimensión oculta, mecanismo de atención ni sobre el número de tokens con los que se preentrenó el checkpoint base.

El post-entrenamiento se realizó en dos etapas documentadas por el autor: una primera fase de SFT con LoRA sobre un subconjunto auditado de IAHLT HebSummaries (2.616 ejemplos de entrenamiento, 278 de validación y 294 de prueba) y una segunda fase de GRPO en la que se utilizó DeepSeek-V4.1-Flash como verificador para puntuar las salidas. Los pesos finales se publican fusionados en BF16. No se documenta el uso de RLHF, DPO ni de técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en hebreo con foco específico en resumen abstractivo de artículos y documentos.
- Sigue un formato de prompt concreto: instrucción en hebreo, cuerpo del artículo y delimitador `סיכום:` con salto de línea final.
- No dispone de plantilla de chat: no está entrenado para conversación multi-turno ni para roles de sistema/usuario/asistente.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al hebreo según los metadatos (`language: he`).
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Resumen automático de artículos de prensa en hebreo: el modelo está entrenado específicamente sobre IAHLT HebSummaries, un corpus de resúmenes de noticias, por lo que su uso natural es la generación de sumarios de artículos de medios como Globes o Weizmann, tal y como muestran los ejemplos de la model card.
- Boletines y alertas informativas para organismos públicos: permite condensar comunicados y notas de prensa en hebreo para portales institucionales, reduciendo el trabajo manual de redacción de resúmenes.
- Indexación y búsqueda semántica de archivo documental: generar resúmenes cortos de cada documento para alimentar un índice o un motor de búsqueda interna en organizaciones que trabajan en hebreo.
- Moderación y triaje de contenido: resumir hilos largos o reportes extensos antes de que un revisor humano los evalúe, gracias a la capacidad de condensar textos de varios párrafos en una salida controlada.
- Generación de metadatos y descripciones cortas: producir resúmenes de una o dos frases para catálogos de bibliotecas, archivos históricos o repositorios de noticias en hebreo.
- Asistencia editorial en redacciones: ofrecer un primer borrador de sumario a periodistas que escriben en hebreo, que después revisan y editan, aprovechando que el modelo está ajustado con GRPO para alinearse con resúmenes de referencia.
- Procesamiento por lotes de corpus hebreos: al ser un modelo de 12B en BF16, puede desplegarse en una GPU de 40-80 GB para resumir miles de documentos en un pipeline offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 24-26 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomienda una GPU con al menos 32 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 12-14 GB, apta para GPUs consumer de gama alta como RTX 4090 (24 GB).
- VRAM estimada en cuantización de 4 bits: aproximadamente 7-9 GB, apta para RTX 3090, RTX 4080 o RTX 4090.
- GPU recomendadas para BF16: A100 40/80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) si se cuantiza a 8 o 4 bits; en BF16 no cabe en GPUs de 24 GB.
- Opciones de despliegue: transformers con `device_map="auto"` (documentado por el autor), y previsiblemente vLLM o TGI si la arquitectura `nemotron_h` está soportada; llama.cpp y Ollama no están confirmados para esta arquitectura con `custom_code`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictaLM-3.0-Nemotron-12B-Hebrew-Summarization-GRPO | 12,31B | no disponible | Resumen en hebreo | no disponible | Hugging Face |
| dicta-il/DictaLM-3.0-Nemotron-12B-Base | 12,31B (mismo checkpoint base) | no disponible | Modelo base en hebreo | no disponible | Hugging Face |
| Alternativas de resumen en hebreo de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificable en la información proporcionada es el checkpoint base del que deriva, dicta-il/DictaLM-3.0-Nemotron-12B-Base, que no está especializado en resumen y requiere instrucciones explícitas para esa tarea. No se dispone de datos de otros modelos de resumen en hebreo con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor o consultar la licencia del checkpoint base antes de desplegarlo en producción.
- El modelo no tiene plantilla de chat: usar formatos conversacionales o roles de sistema/usuario puede degradar la calidad de las salidas; hay que respetar el prompt exacto documentado, incluido el salto de línea tras `סיכום:`.
- Especialización estrecha: está ajustado para resumen en hebreo; su rendimiento en otras tareas (código, matemáticas, diálogo) no está garantizado y probablemente sea inferior al del checkpoint base.
- Idioma único: los metadatos indican solo hebreo; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: como todo modelo generativo, puede introducir detalles no presentes en el artículo original; en contextos periodísticos o institucionales se recomienda revisión humana.
- Sesgos: el corpus de entrenamiento (IAHLT HebSummaries) proviene de un dominio concreto (noticias y textos divulgativos), por lo que el estilo y los sesgos del modelo reflejan esa distribución.
- Longitud de contexto no documentada: no se puede garantizar el tratamiento correcto de artículos muy largos sin truncado previo.
- Arquitectura con `custom_code`: requiere confiar en código remoto del repositorio o disponer de una versión de transformers que soporte `nemotron_h`; esto puede complicar el despliegue en entornos con restricciones de seguridad.
- Repositorio de 24,6 GB en BF16: implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que la evaluación debe hacerse con el conjunto de prueba propio del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maayanorner/DictaLM-3.0-Nemotron-12B-Hebrew-Summarization-GRPO
- Checkpoint base: https://huggingface.co/dicta-il/DictaLM-3.0-Nemotron-12B-Base
- Corpus IAHLT HebSummaries: no disponible (mencionado en la model card sin enlace directo)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
