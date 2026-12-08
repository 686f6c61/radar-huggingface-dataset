# AbhishekG711/Qwen3-0.6B-Insight-Extractor

## Resumen

Qwen3-0.6B-Insight-Extractor es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-0.6B, desarrollado por AbhishekG711. Su proposito es convertir un ticket de soporte al cliente en bruto en un unico objeto JSON estructurado con nueve campos, lo que permite automatizar la clasificacion, el enrutamiento y la extraccion de entidades en flujos de atencion al cliente. No es un asistente conversacional: su funcion es la extraccion determinista de informacion.

El modelo hereda la arquitectura del Qwen3-0.6B original: un transformer decoder-only denso con 28 capas, atencion de consulta agrupada (16 cabezas de consulta y 8 de clave-valor) y una longitud de contexto nativa de 32.768 tokens. El ajuste se realizo con Unsloth y el SFTTrainer de TRL sobre el dataset AbhishekG711/processed_support_tickets, con rango LoRA 32 y una unica epoca de entrenamiento.

Es relevante por su tamano reducido (596.049.920 parametros) combinado con una tarea muy acotada, lo que permite desplegarlo en hardware modesto para tareas de triaje a gran escala. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, causal, con Grouped-Query Attention |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (nativa del modelo base) |
| Tipos de cuantizacion | No especificados en la informacion disponible; el entrenamiento se realizo sin cuantizacion (`load_in_4bit=False`) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 28 |
| Cabezas de atencion | 16 de consulta / 8 de clave-valor (GQA) |
| Longitud maxima de secuencia en entrenamiento | 4.096 tokens |
| Metodo de ajuste | LoRA (r=32, alpha=64, dropout=0.0) sobre modulos q, k, v, o, gate, up, down |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer causal decoder-only denso con 28 capas y atencion de consulta agrupada que reduce el numero de cabezas de clave-valor a 8 frente a las 16 de consulta. El modelo base soporta modos de razonamiento hibridos mediante el parametro `enable_thinking`; el ajuste fino se ha realizado en modo no-thinking, segun el ejemplo de inferencia de la model card.

El entrenamiento consistio en un ajuste LoRA supervisado (SFT) con Unsloth y TRL. Se utilizo rango 32, alpha 64, dropout 0.0, tasa de aprendizaje 2e-4 con scheduler lineal, 10 pasos de calentamiento, weight decay 0.01, optimizador adamw_8bit, precision bf16 o fp16 segun disponibilidad, y una sola epoca sobre el split de entrenamiento del dataset processed_support_tickets. Se aplico perdida solo sobre los tokens de completado (completion-only loss), sin empaquetado de secuencias, con evaluacion cada 25 pasos y guardado cada 50 pasos. La semilla fue 3407 y no se uso tracker de experimentos.

## Capacidades

- Extraccion estructurada: genera un objeto JSON con nueve claves fijas (`is_actionable`, `summary`, `sentiment`, `category`, `intent`, `aspect`, `urgency`, `reported_cause`, `entities`) a partir de texto de tickets.
- Clasificacion y triaje de tickets: determina categoria, intencion, urgencia y accionabilidad.
- Analisis de sentimiento y causas reportadas.
- Extraccion de entidades mencionadas en el ticket.
- Generacion determinista: el prompt de sistema lo instruye a no conversar ni explicar, solo emitir el JSON.
- Soporte de plantilla de chat mediante `apply_chat_template` con `enable_thinking=False`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni matematicas avanzadas.

## Casos de uso

- Triaje automatizado de tickets: el modelo clasifica cada ticket entrante en categoria, intencion y urgencia, permitiendo enrutarlo al equipo adecuado sin intervencion humana.
- Enrutamiento por urgencia: el campo `urgency` permite priorizar tickets criticos en colas de atencion y activar alertas cuando el valor supera un umbral.
- Paneles de sentimiento: el campo `sentiment` alimenta dashboards de satisfaccion del cliente y deteccion temprana de deterioro en la percepcion del servicio.
- Extraccion de entidades para CRM: el campo `entities` permite poblar automaticamente registros con numeros de pedido, productos o fechas mencionados en el ticket.
- Deteccion de tickets no accionables: el campo `is_actionable` filtra mensajes de agradecimiento o ruido antes de que lleguen a un agente.
- Analisis de causa raiz: los campos `reported_cause` y `aspect` permiten agregar motivos de incidencia y detectar patrones recurrentes en el soporte.
- Generacion de resumenes operativos: el campo `summary` produce una sintesis breve del ticket util para vistas compactas de bandeja de entrada.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los del model-index de la model card:

| Metrica | Dataset | Valor |
|---|---|---|
| Validation loss | processed_support_tickets (val) | 0,233829 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El valor de perdida de validacion no es verificado (`verified: false`) y corresponde a una unica metrica de ajuste, no a una evaluacion de calidad de la extraccion JSON.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB solo para pesos, mas memoria para el contexto y las activaciones; en la practica, entre 2 y 4 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 0,6 GB de pesos; a 4 bits: alrededor de 0,3 GB.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para volumenes moderados.
- Despliegue posible con transformers, vLLM, llama.cpp u Ollama si se generan pesos GGUF (no se proporcionan en el repositorio).
- No se dispone de datos de latencia ni throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Qwen3-0.6B-Insight-Extractor | 596 M | 32.768 | Extraccion JSON de tickets | Apache 2.0 |
| Qwen/Qwen3-0.6B (base) | 596 M | 32.768 | Generacion de texto general | Apache 2.0 |
| Modelos de extraccion JSON de mayor tamano (p. ej. variantes de 7B) | 7 B o mas | Variable | Extraccion estructurada | Variable |

No se dispone de comparativas de rendimiento con alternativas en la informacion proporcionada. Frente al modelo base, el ajuste esta especializado en una unica tarea y no conserva necesariamente las capacidades generales de conversacion o razonamiento del original.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- El modelo esta disenado exclusivamente para extraccion JSON; no debe usarse como asistente conversacional.
- Riesgo de alucinacion en los valores extraidos, especialmente en entidades o causas no presentes en el texto.
- El unico dato de evaluacion es la perdida de validacion; no hay evaluacion de precision de campos, exactitud del JSON ni tasas de error por campo.
- El ajuste se realizo con una sola epoca y un dataset especifico; puede generalizar mal a dominios de soporte distintos del dataset de entrenamiento.
- Requiere respetar estrictamente el prompt de sistema y la plantilla de usuario para obtener el formato esperado.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantias del autor sobre el rendimiento en produccion.
- El formato de salida no esta garantizado como JSON valido en todos los casos; conviene validar y parsear con tolerancia a errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbhishekG711/Qwen3-0.6B-Insight-Extractor
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/AbhishekG711/processed_support_tickets
- Unsloth: https://github.com/unslothai/unsloth
