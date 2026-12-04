# chandranarvind/qwen3-1.7b-call-analyst

## Resumen

Qwen3-1.7B call analyst es un ajuste fino mediante LoRA del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario chandranarvind como parte de una serie de autoaprendizaje sobre ajuste fino y destilación de modelos pequenos. El modelo está especializado en una única tarea: leer la transcripción de una llamada de atención al cliente y devolver ocho campos analíticos en formato JSON, incluyendo la intención detectada (entre diez categorías posibles), el sentimiento al inicio y al final de la llamada, si la incidencia quedó resuelta y cuatro comprobaciones de calidad (saludo, verificación de identidad, empatía y divulgación de cumplimiento normativo).

Se trata de un modelo de 1.700 millones de parámetros con una ventana de contexto heredada de la familia Qwen3, entrenado sobre 1.400 llamadas sintéticas etiquetadas por Claude Haiku con un coste total de 0,39 dólares en API. El autor reporta una puntuación media de 0,90 sobre los ocho campos en 100 llamadas de validación, frente al 0,40 del modelo base sin entrenar, con un 100% de JSON válido y un coste de inferencia de 0,82 segundos por llamada en una GPU T4.

La relevancia del modelo es doble: por un lado demuestra que un ajuste fino pequeño y barato puede superar a alternativas más costosas (destilación de razonamiento o un modelo base de 4B con la misma receta); por otro, sirve como plantilla reproducible para equipos que quieran construir analítica de conversaciones sin depender de APIs propietarias. La licencia Apache 2.0 y el formato safetensors facilitan su integración en producción, aunque el entrenamiento exclusivamente con datos sintéticos en inglés limita su validez fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA sobre base Qwen3-1.7B |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; el autor no la especifica) |
| Tipos de cuantizacion | Base entrenada en 4 bits (QLoRA); pesos publicados en safetensors; cuantizaciones GGUF no disponibles |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA; repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se ajusta mediante QLoRA con la librería Unsloth: base cuantizada a 4 bits, rango LoRA 16, 2 épocas, tasa de aprendizaje 2e-4, batch de 8 y cálculo de la pérdida únicamente sobre la respuesta (no sobre el prompt). El entrenamiento completo se ejecutó en 27 minutos sobre una única GPU Kaggle T4, con coste de cómputo cero. El conjunto de datos consiste en 1.400 llamadas de soporte sintéticas generadas y etiquetadas por Claude Haiku, con un desembolso de 0,39 dólares en API.

Una innovación destacable del trabajo es de tipo negativo: el autor probó dos alternativas y ambas rindieron peor que el etiquetado plano. La destilación de razonamiento (entrenar con las justificaciones del profesor además de las etiquetas) bajó la media de 0,90 a 0,88 y duplicó el tiempo de inferencia (2,22 s frente a 0,82 s por llamada). Un Qwen3-4B con la misma receta tampoco superó al 1.7B (0,89 frente a 0,90), lo que sugiere que para esta tarea concreta el cuello de botella está en la calidad y el equilibrio de los datos, no en la capacidad del modelo. El prompt de entrenamiento debe replicarse exactamente, con la plantilla de chat y el modo de razonamiento desactivado (etiquetas think desactivadas) y decodificación greedy.

## Capacidades

- Generación de texto estructurado: devuelve siempre un objeto JSON con ocho campos, con un 100% de validez JSON reportado en el conjunto de prueba.
- Clasificación de intención en diez categorías cerradas: billing_dispute, cancel_service, refund_request, technical_issue, plan_upgrade, address_change, payment_failed, delivery_status, account_locked y general_inquiry.
- Análisis de sentimiento en dos puntos temporales de la llamada (inicio y final), con tres valores posibles: positive, neutral, negative.
- Detección de resolución de la incidencia (campo booleano resolved).
- Auditoría de calidad de la conversación: cuatro comprobaciones booleanas de saludo, verificación de identidad, empatía y divulgación de cumplimiento.
- Procesamiento de transcripciones de llamadas en inglés; no soporta otros idiomas.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; el autor recomienda explícitamente desactivar el pensamiento.

## Casos de uso

- Analítica automática de llamadas de atención al cliente: el modelo procesa cada transcripción y devuelve un JSON con intención, sentimiento y resolución, que puede volcarse directamente a un data warehouse para construir dashboards de motivos de contacto y evolución del sentimiento. Su coste de 0,82 s por llamada en T4 lo hace viable para volúmenes medios en lote.
- Control de calidad de agentes humanos: las cuatro comprobaciones booleanas (saludo, verificación, empatía, cumplimiento) permiten puntuar automáticamente cada llamada y generar informes de cumplimiento de protocolo sin revisión manual, con una precisión reportada del 0,98 en saludo y 0,89 en cumplimiento.
- Enrutamiento posterior a la llamada: la intención clasificada (macro-F1 de 0,87) puede alimentar sistemas de ticketing para asignar el caso al equipo correcto (facturación, técnico, retenciones) y priorizar según el sentimiento final.
- Detección de incidencias no resueltas: el campo resolved (precisión 0,94) permite identificar llamadas que requieren seguimiento o segunda contactación, reduciendo el riesgo de clientes que abandonan tras una interacción fallida.
- Investigación sobre ajuste fino eficiente: sirve como caso de estudio reproducible de QLoRA con Unsloth, con receta, prompt e hiperparámetros publicados, útil para equipos que quieran replicar el pipeline con sus propios datos.
- Prototipado rápido de analítica conversacional: al ser un adaptador LoRA de 0,1 GB con licencia Apache 2.0, puede desplegarse en entornos de desarrollo o en una sola GPU consumer para validar un producto antes de invertir en datos y modelos mayores.
- Extracción de motivos de cancelación: la categoría cancel_service junto con el sentimiento final permite construir informes de churn y detectar patrones en las llamadas de baja.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 100 llamadas de validación (10 por intención):

| Modelo | Media de 8 campos | Intent | Intent macro-F1 | Verification | Empathy | Compliance | s/llamada (T4) |
|---|---|---|---|---|---|---|---|
| Qwen3-1.7B sin entrenar | 0,40 | 0,61 | 0,595 | 0,47 | 0,44 | 0,12 | 0,91 |
| Este modelo (solo etiquetas) | 0,90 | 0,89 | 0,87 | 0,82 | 0,92 | 0,89 | 0,82 |
| 1.7B entrenado con razonamiento + etiquetas | 0,88 | 0,84 | 0,779 | 0,77 | 0,90 | 0,87 | 2,22 |
| Qwen3-4B, misma receta | 0,89 | 0,90 | 0,878 | 0,79 | 0,87 | 0,90 | 1,69 |

Otros campos de este modelo: sentiment_start 0,86, sentiment_end 0,91, resolved 0,94, greeting 0,98; JSON válido 100%. El autor advierte que con 100 llamadas de prueba las diferencias inferiores a 3 puntos están dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantización de 4 bits (el adaptador se carga con load_in_4bit=True según el ejemplo del autor); en FP16 serían unos 3,5 GB para el modelo base más el adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para 4 bits. El autor validó la inferencia en una T4; también cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque en estas últimas el modelo estará infrautilizado.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 4 GB o más en 4 bits.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (FastLanguageModel); al ser un adaptador LoRA sobre Qwen3-1.7B, puede servirse con vLLM, TGI o llama.cpp fusionando previamente el adaptador con el modelo base y convirtiendo a GGUF (no se proporcionan artefactos GGUF en el repositorio).
- Latencia y throughput: 0,82 segundos por llamada en T4 con decodificación greedy, según el autor; el throughput agregado no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B call analyst) | 1,7B | No disponible | Media 0,90 en 8 campos; macro-F1 0,87 | Apache 2.0 | Hugging Face, safetensors |
| Qwen3-1.7B sin ajustar | 1,7B | No disponible | Media 0,40; macro-F1 0,595 | Apache 2.0 | Hugging Face |
| Qwen3-4B con la misma receta | 4B | No disponible | Media 0,89; macro-F1 0,878; 1,69 s/llamada | Apache 2.0 | No publicado como modelo específico |
| Claude Haiku (profesor de etiquetas) | No disponible | No disponible | Etiquetas de referencia del conjunto de prueba | Propietaria | API de Anthropic |

No se dispone de comparaciones con otros modelos especializados en analítica de llamadas; el autor no incluye alternativas de terceros y advierte que comparar contra Haiku sería circular, ya que las etiquetas de prueba derivan de ese mismo modelo.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con llamadas sintéticas generadas por Claude Haiku; las llamadas reales incluyen solapamiento de voces, errores de ASR y silencios largos, por lo que el rendimiento puede degradarse. El autor recomienda probar con datos propios antes de usarlo.
- Las etiquetas de prueba se construyeron a partir de las etiquetas de Haiku, con Claude Sonnet arbitrando desacuerdos; la model card no reclama superioridad frente a Haiku.
- Los datos de entrenamiento están desequilibrados (394 disputas de facturación frente a 25 consultas generales), por lo que las intenciones raras son menos fiables.
- Con solo 100 llamadas de prueba, las diferencias inferiores a 3 puntos están dentro del ruido estadístico.
- Solo soporta inglés; no hay soporte multilingüe ni de otros idiomas.
- No soporta tool calling, agentes, visión ni audio; es un modelo de una sola tarea y no debe usarse como asistente general.
- Riesgo de alucinación en la clasificación: al ser un modelo de 1,7B, puede asignar intenciones plausibles pero incorrectas en transcripciones ambiguas o fuera de dominio.
- El prompt de entrenamiento debe replicarse exactamente, con el modo de razonamiento desactivado y decodificación greedy; desviarse de esa configuración puede degradar la validez del JSON.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene cero descargas y cero likes, por lo que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chandranarvind/qwen3-1.7b-call-analyst
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
- Unsloth (librería de ajuste fino): https://github.com/unslothai/unsloth
- Familia Qwen3: https://huggingface.co/Qwen
