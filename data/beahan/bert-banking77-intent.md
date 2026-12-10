# Beahan/bert-banking77-intent

## Resumen

Beahan/bert-banking77-intent es un modelo de clasificación de intenciones publicado en Hugging Face por el usuario Beahan. Por su nombre, el modelo deriva de una arquitectura BERT y ha sido ajustado (fine-tuning) sobre el conjunto de datos Banking77, un corpus de referencia para clasificación de intenciones en el dominio de banca y servicios financieros. El número de parámetros registrado en los pesos safetensors (109.541.453) coincide con el de un BERT-base estándar, lo que sugiere un ajuste sobre esa arquitectura.

El modelo resuelve una tarea acotada: asignar una etiqueta de intención a una consulta de un cliente bancario. Es relevante para equipos que construyen asistentes conversacionales o sistemas de enrutamiento de tickets en el sector financiero, donde una clasificación precisa de la intención permite dirigir la consulta al flujo o al agente adecuado. Al ser un modelo pequeño, es barato de desplegar y de ejecutar en CPU.

La información pública disponible es muy limitada: no se especifican licencia, idiomas, pipeline ni métricas de evaluación. El repositorio ocupa 0,4 GB y no registra descargas en el momento de la consulta, por lo que debe tratarse como un modelo de uso experimental hasta validar su calidad con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), presumiblemente BERT-base |
| Parametros totales | 109.541.453 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT-base admite habitualmente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizable a int8/GGUF mediante herramientas externas) |
| Idiomas soportados | no disponible (Banking77 es predominantemente en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT. El recuento de parámetros (109,5 millones) corresponde a BERT-base, con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, más una cabeza de clasificación adaptada al número de clases de Banking77 (77 intenciones). No se dispone de información sobre la configuración exacta ni sobre si se modificó la cabeza de clasificación más allá del ajuste estándar.

No hay datos publicados sobre el proceso de entrenamiento: ni el número de tokens, ni la composición del dataset más allá de la referencia implícita a Banking77, ni si se aplicaron técnicas de regularización, aumento de datos o búsqueda de hiperparámetros. Tampoco se documenta una fase de RLHF o DPO, algo esperable en un modelo de clasificación. La única evidencia del ajuste es el nombre del modelo y el tamaño de los pesos.

## Capacidades

- Clasificación de texto en un conjunto cerrado de 77 intenciones del dominio bancario (Banking77).
- Asignación de una etiqueta de intención a una consulta de cliente de un solo turno.
- No se documenta generación de texto, razonamiento, código ni matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles; el corpus de referencia es en inglés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Enrutamiento de tickets en atención al cliente: el modelo clasifica la consulta entrante en una de las 77 intenciones y la dirige al equipo o flujo correspondiente, reduciendo el tiempo de triaje manual.
- Chatbot de primer nivel en banca: como componente de clasificación previo a un sistema de respuestas, identifica la intención del usuario antes de invocar la lógica de negocio o un modelo generativo.
- Análisis de motivos de contacto: procesar en lote los mensajes recibidos y agregar la distribución de intenciones para detectar picos de incidencias (por ejemplo, bloqueos de tarjeta o cargos no reconocidos).
- Priorización de consultas: combinar la intención detectada con reglas de negocio para marcar como urgentes las categorías sensibles (fraude, pérdida de tarjeta) y escalarlas antes.
- Etiquetado asistido de datos: usar el modelo para preetiquetar nuevos mensajes y acelerar la anotación humana de un corpus propio del banco.
- Filtrado y moderación de formularios: clasificar el contenido de formularios web o correos para descartar consultas fuera de alcance o derivarlas al canal adecuado.
- Integración en pipelines de bajo coste: al ser un modelo de 109 millones de parámetros, puede ejecutarse en CPU o en GPUs de gama baja dentro de un servicio de clasificación con latencias de milisegundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB solo para pesos; en fp16 aproximadamente 0,22 GB. Con overhead de activaciones y tokenizador, un presupuesto de 1-2 GB es suficiente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas GTX 1650, RTX 3060, T4 o superiores. También puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo actual; incluso en CPU la inferencia de una consulta corta es del orden de decenas de milisegundos.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript, o exportación a GGUF para llama.cpp/Ollama si se convierte el modelo. Para serving a escala, un servidor HTTP ligero con batching es suficiente; vLLM o TGI están pensados para modelos generativos y no aportan ventaja aquí.
- Latencia y throughput: no disponibles de forma medida; por el tamaño, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beahan/bert-banking77-intent | 109,5 M | no disponible | Clasificación de intenciones (Banking77) | no disponible | Hugging Face |
| BERT-base (google-bert/bert-base-uncased) | 110 M | 512 tokens | Modelo base, requiere ajuste | Apache 2.0 | Hugging Face |
| DistilBERT-base | 66 M | 512 tokens | Modelo base, requiere ajuste | Apache 2.0 | Hugging Face |
| Modelos ajustados a Banking77 de la comunidad | variable | 512 tokens | Clasificación de intenciones | variable | Hugging Face |

La comparación con alternativas concretas ajustadas a Banking77 no está disponible porque no se han identificado en la información proporcionada. Frente a los modelos base, la ventaja de este checkpoint es que ya incorpora la cabeza de clasificación para 77 intenciones, aunque su calidad no está documentada.

## Limitaciones y advertencias

- No se especifica licencia, lo que impide confirmar si el uso comercial está permitido; es un riesgo legal relevante para producción.
- No hay métricas de evaluación publicadas (accuracy, F1), por lo que la calidad del ajuste es desconocida.
- El modelo está especializado en 77 intenciones de Banking77 y probablemente no generaliza a otras taxonomías ni dominios sin reentrenamiento.
- El corpus Banking77 es en inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será bajo.
- No se documenta el proceso de entrenamiento, lo que dificulta reproducir resultados o auditar sesgos.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas o sobreconfiadas en consultas ambiguas o fuera de distribución.
- El repositorio no registra descargas y tiene un solo like, señal de que no ha sido validado por la comunidad.
- El nombre del autor y la ausencia de documentación sugieren un experimento personal; conviene evaluar con un conjunto de validación propio antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beahan/bert-banking77-intent
- Dataset Banking77 (PolyAI): https://github.com/PolyAI-LDN/task-specific-datasets
- BERT original (paper): https://arxiv.org/abs/1810.04805
