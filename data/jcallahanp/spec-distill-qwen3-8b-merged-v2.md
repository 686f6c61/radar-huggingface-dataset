# jcallahanp/spec-distill-qwen3-8b-merged-v2

## Resumen

spec-distill-qwen3-8b-merged-v2 es un ajuste fino por LoRA del modelo Qwen3-8B de Alibaba, desarrollado por el usuario jcallahanp, orientado a una tarea muy concreta: convertir la transcripción de una llamada de descubrimiento comercial (sales discovery call) en un registro de requisitos en formato JSON, donde cada requisito queda respaldado por una cita textual, un hablante y una marca temporal. El modelo forma parte del proyecto call-to-spec, que define el esquema de salida y las comprobaciones deterministas de validación.

El modelo parte de la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros y una ventana de contexto nativa de 32.768 tokens, suficiente para transcribir llamadas completas con decenas de turnos. El ajuste se realizó con LoRA de rango 32 sobre todas las proyecciones de atención y MLP, durante 3 épocas, sobre 410 llamadas ficticias generadas por DeepSeek V4.1 Flash.

Su relevancia radica en la relación coste/prestación: según la model card, alcanza un F1 de requisitos de 0,80 frente a 0,89 de Claude Fable 5.2, pero a un coste estimado de 3,80 dólares por cada 1.000 llamadas en modo batch sobre una A100, frente a 205 dólares del modelo de referencia. Está pensado como extractor de primera pasada dentro de un pipeline con validación y revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 32,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con atención completa estándar y sin mezcla de expertos. Sobre esa base se aplicó un adaptador LoRA con rango 32 y alpha 64 en todas las proyecciones de atención y MLP, entrenado durante 3 épocas con tasa de aprendizaje 1e-4 con decaimiento coseno, pérdida calculada solo sobre la completación (completion-only loss), precisión bf16 y una única GPU A100 mediante Hugging Face Jobs. Posteriormente el adaptador se fusionó con los pesos base, dando lugar a este repositorio de pesos completos.

Los datos de entrenamiento consisten en 410 llamadas ficticias con transcripciones y etiquetas generadas por DeepSeek V4.1 Flash, cuyos términos permiten entrenar con sus salidas. Cada etiqueta pasó las comprobaciones deterministas de call-to-spec, y según el autor no se empleó texto escrito por Claude. No se documenta en la información disponible el uso de RLHF o DPO; el ajuste es supervisado sobre la tarea de extracción.

## Capacidades

- Extracción de requisitos estructurados: dado un transcript de llamada, devuelve un único objeto JSON validable contra el esquema de call-to-spec.
- Trazabilidad de cada requisito mediante cita textual literal, hablante y marca temporal.
- Generación de JSON válido en el 92 % de los casos en el conjunto de prueba bloqueado de 50 llamadas.
- Procesamiento de conversaciones multi-turno de una sola llamada con contexto de hasta 32.768 tokens.
- Decodificación greedy con la plantilla de chat de Qwen3 y modo de razonamiento desactivado (enable_thinking=False).
- Capacidad limitada de seguir un esquema JSON impuesto por el prompt de sistema.
- No soporta tool calling, agentes multi-paso, visión, audio ni funciones multimodales.
- No entrena el modo de fusión de registros (actualización de un registro a partir de una llamada de seguimiento).

## Casos de uso

- Extracción de requisitos en preventa B2B: el modelo recibe la transcripción completa de una llamada de descubrimiento y devuelve el registro JSON con cada requisito citado y localizado en el tiempo, lo que permite al equipo comercial revisar y validar sin releer la llamada entera.
- Primera pasada en pipelines de análisis de llamadas: se ejecuta en batch sobre miles de transcripciones para generar borradores de especificación que después pasan por las comprobaciones deterministas de call-to-spec y una revisión humana, reduciendo el coste frente a APIs propietarias.
- Enriquecimiento de CRM: los requisitos extraídos y sus citas pueden volcarse en el CRM como campos estructurados vinculados al identificador de la llamada, con trazabilidad completa hacia la fuente.
- Auditoría de calidad de descubrimiento: al devolver hablante y timestamp por requisito, permite medir qué proporción de la llamada se dedica a capturar requisitos y detectar lagunas en las preguntas del comercial.
- Generación de documentación de proyecto: el JSON resultante puede transformarse en secciones de una especificación funcional o en tickets de backlog, manteniendo la cita original como referencia.
- Despliegue on-premise con datos sensibles: al ser Apache 2.0 y caber en una única A100, permite procesar transcripciones internas sin enviarlas a servicios externos, algo relevante en entornos con restricciones de privacidad.
- Evaluación comparativa de modelos: sirve como referencia de ajuste fino barato para tareas de extracción estructurada, útil para equipos que quieran replicar el pipeline con sus propios datos.

## Benchmarks y rendimiento

Resultados sobre las mismas 50 llamadas de prueba bloqueadas, primer intento de cada modelo, evaluados contra las etiquetas de Claude Fable 5.2:

| Modelo | F1 de requisitos | JSON valido | Citas inventadas por llamada | Coste por 1.000 llamadas |
|---|---|---|---|---|
| Claude Fable 5.2 | 0,89 | 100 % | 0,00 | 205 USD |
| Claude Sonnet 5.5 | 0,86 | 98 % | 0,00 | 73 USD |
| spec-distill-qwen3-8b-merged-v2 | 0,80 | 92 % | 0,06 | 3,80 USD |
| Qwen3 8B sin entrenar | 0,59 | 56 % | 0,96 | 4,67 USD |

Los costes corresponden a procesamiento batch: Claude a precios de Batch API y este modelo en una A100 a 2,50 USD/hora mantenida ocupada, con un rendimiento aproximado de 658 llamadas por hora. En modo de una llamada a la vez, el coste asciende a unos 36 USD por 1.000 llamadas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16-17 GB solo para pesos, más overhead de KV cache; con contexto de 32.768 tokens se recomienda reservar al menos 24-40 GB según el número de secuencias concurrentes.
- GPU recomendadas: A100 40 GB u 80 GB para el modo batch documentado; H100 para mayor throughput; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto reducido o en cuantización de 8 bits; en GPUs de 16 GB requeriría cuantización a 4 bits, no documentada por el autor.
- Opciones de despliegue: vLLM es el recomendado por el autor, con el comando `vllm serve jcallahanp/spec-distill-qwen3-8b-merged-v2 --max-model-len 32768 --default-chat-template-kwargs '{"enable_thinking": false}' --override-generation-config '{"temperature": 0}'`. También es viable TGI o llama.cpp/Ollama si se generan pesos GGUF, aunque no se proporcionan en el repositorio.
- Latencia y throughput: aproximadamente 658 llamadas por hora en una A100 en modo batch según la model card; no se detalla la latencia por llamada individual.
- Límite de salida: configurar hasta 12.000 tokens de generación para evitar truncamientos en llamadas con muchos requisitos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de requisitos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spec-distill-qwen3-8b-merged-v2 | 8,19 B | 32.768 | 0,80 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen3-8B (base) | 8,19 B | 32.768 | 0,59 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Claude Sonnet 5.5 | no disponible | no disponible | 0,86 | propietaria | API de Anthropic |
| Claude Fable 5.2 | no disponible | no disponible | 0,89 | propietaria | API de Anthropic |

La comparación se limita a la tarea de extracción de requisitos definida por call-to-spec; no se dispone de resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este ajuste. Frente al Qwen3-8B sin entrenar, el ajuste mejora el F1 en 21 puntos y reduce las citas inventadas de 0,96 a 0,06 por llamada. Frente a los modelos Claude, pierde entre 6 y 9 puntos de F1 pero reduce el coste en más de un orden de magnitud.

## Limitaciones y advertencias

- Procesa una sola llamada por invocación; el modo de fusión de registros a partir de llamadas de seguimiento no está entrenado.
- Entrenado y evaluado exclusivamente con llamadas sintéticas; el rendimiento en llamadas reales, con ruido, solapamientos y lenguaje informal, será previsiblemente inferior.
- En 2 de las 50 llamadas de prueba el modelo entra en bucles de repetición cuando la llamada contiene muchos requisitos; conviene imponer límites de longitud y detección de repetición en producción.
- Genera JSON inválido en el 8 % de los casos, por lo que es imprescindible validar contra el esquema y aplicar el reintento único previsto por call-to-spec.
- Produce citas inventadas en aproximadamente 0,06 casos por llamada; las comprobaciones deterministas deben verificar que cada cita aparece literalmente en el transcript.
- Solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Precisión inferior a los modelos Claude de referencia; el autor lo recomienda como extractor de primera pasada con revisión humana, no como sustituto autónomo.
- No se han publicado datos sobre sesgos demográficos o lingüísticos; al entrenarse con datos ficticios generados por otro modelo, puede heredar sesgos de ese generador.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre idoneidad para producción.
- El repositorio tiene un volumen de descargas muy bajo (28) y ningún like, por lo que no cuenta con validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcallahanp/spec-distill-qwen3-8b-merged-v2
- Adaptador LoRA: https://huggingface.co/jcallahanp/spec-distill-qwen3-8b-lora-v2
- Repositorio del proyecto (código, datos y resultados): https://github.com/jcallahanp/spec-distill
- Proyecto call-to-spec: https://github.com/jcallahanp/call-to-spec
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
