# GyrTech/saif-open-0.8b

## Resumen

Saif Open 0.8B es un modelo de decisión tipada desarrollado por GyrTech, construido como un merge de varios modelos de decisión entrenados de forma independiente sobre el backbone Qwen/Qwen3.5-0.8B. No es un modelo generativo: recibe un estado (un correo, ticket, factura, log de chat, traza de agente o fila tabular) junto con una o más preguntas de tipo `choice` o `noul`, y devuelve probabilidades calibradas para cada opción en un único forward pass. El modelo nunca genera texto libre.

El modelo tiene 752.393.024 parámetros totales, un backbone Qwen3.5 de 24 capas y 1024 dimensiones ocultas con embeddings de salida atados, y se distribuye en bfloat16 con licencia Apache-2.0. Su relevancia radica en el enfoque: en lugar de un LLM generativo con prompting, propone un clasificador de decisiones calibrado y evaluable mediante un benchmark propio, el Decision Index 0.3, donde reporta una puntuación pública de 57,38 sobre 140.178 peticiones puntuadas.

La propuesta es deliberadamente acotada: el modelo emite logits de modelado de lenguaje y requiere un motor de decisión externo (incluido en el repositorio, en `engine/`) para convertirlos en decisiones. Esto lo hace adecuado para pipelines de clasificación y enrutamiento deterministas, no para conversación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (24 capas, 1024 dimensiones ocultas, embeddings de salida atados) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-0.8B, un transformer de 24 capas con 1024 dimensiones ocultas y embeddings de salida atados, distribuido en bfloat16. Sobre esa base, GyrTech aplica técnicas avanzadas de merging —extrapolación de task vectors que amplifica la contribución combinada de todas las fuentes más allá de un promedio simple— sobre varios modelos de decisión entrenados de forma independiente. Todos los modelos upstream combinados son Apache-2.0 y están acreditados en el fichero NOTICE del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el propio enfoque de merge: en lugar de entrenar un modelo de decisión desde cero, se combinan varios especialistas mediante extrapolación de task vectors para obtener un único modelo con mayor capacidad agregada. El modelo emite logits de modelado de lenguaje estándar; la conversión a decisiones se realiza mediante un motor incluido en el repositorio (`engine/saif_di_panel_engine.py`), que renderiza un prompt de chat por pregunta, permite que las capas de atención completa lean todo el prompt y puntúa cada opción mediante el logit de su código de opción de un solo token en la última posición.

## Capacidades

- Clasificación de decisiones tipadas: recibe un estado y una o más preguntas de tipo `choice` o `noul`, y devuelve probabilidades calibradas por opción en un único forward pass.
- Procesamiento de estados heterogéneos: correos, tickets, facturas, logs de chat, trazas de agente y filas tabulares.
- Puntuación multi-pregunta: puede responder varias preguntas sobre el mismo estado en una sola pasada.
- No genera texto libre: el modelo solo emite logits; la decisión final la produce el motor externo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa; el modelo puede procesar trazas de agente como estado de entrada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: probabilidades sin calibración adicional (softmax plano sobre los códigos de opción); no se incluyen ficheros de temperatura ni calibración.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta `choice` con las categorías de destino (facturación, técnico, comercial, etc.), y devuelve la probabilidad de cada categoría para asignar el ticket al equipo correspondiente en un único forward pass.
- Clasificación de correos entrantes: dado un correo como estado, se formulan preguntas `choice` sobre intención, urgencia o departamento destinatario, aprovechando que el modelo procesa el estado completo sin truncar (los prompts que exceden el contexto se reportan como no soportados en lugar de responderse).
- Validación de facturas: se pasa una fila tabular o el texto de una factura como estado y se pregunta por la categoría contable o la conformidad, obteniendo probabilidades calibradas para umbralizar decisiones automáticas.
- Análisis de trazas de agente: el modelo puede recibir una traza de agente como estado y responder preguntas `choice` sobre el resultado de la traza (éxito, fallo, tipo de error), útil para monitorización de pipelines de agentes.
- Triage de logs de chat: dado un log de conversación, se formulan preguntas sobre sentimiento, escalado o resolución, con probabilidades por opción para alimentar sistemas de alerta.
- Evaluación reproducible con Decision Index: el repositorio incluye el motor exacto usado en la evaluación pública (57,38 sobre 140.178 peticiones), lo que permite reproducir la puntuación y comparar contra otros modelos del benchmark.
- Clasificación por lotes en pipelines deterministas: al no generar texto y emitir probabilidades en un solo forward pass, es adecuado para procesos batch donde se requiere latencia baja y salida estructurada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Decision Index 0.3, panel publico | 57,38 | Puntuacion publica con el motor incluido en el repositorio |
| Raw score | 68,32 | Puntuacion bruta del mismo run |
| Peticiones puntuadas | 140.178 | `complete: true` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La puntuación del Decision Index es un run propio de GyrTech con el motor que envía el repositorio; cada entrada del benchmark se puntúa con el motor que publica su autor, y los resultados completos por pregunta se publican con la sumisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 752 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 1,5 GB, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM libre debería ser suficiente en bfloat16.
- Cabe en GPU consumer: sí, por el tamaño de los pesos (1,5 GB en bfloat16).
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `AutoTokenizer` (ejemplo oficial con `dtype="bfloat16"` y `device_map="cuda"`); el motor de decisión se ejecuta con `PYTHONPATH=../saif-open-0.8b/engine python -m decision_index run --engine saif_di_panel_engine:Qwen35SoupEngine --model GyrTech/saif-open-0.8b --edition 0.3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo se posiciona como un merge de modelos de decisión sobre Qwen3.5-0.8B, pero no se listan alternativas directas ni sus métricas.

## Limitaciones y advertencias

- Es un merge de modelos existentes y hereda su comportamiento, incluidos los sesgos que estos arrastren.
- No se incluyen ficheros de calibración ni de temperatura: las probabilidades son un softmax plano sobre los códigos de opción, lo que puede afectar a la calibración en producción.
- El modelo no genera texto: requiere el motor de decisión incluido en el repositorio para producir decisiones; sin él, solo emite logits de modelado de lenguaje.
- Los prompts que exceden la longitud de contexto del modelo se reportan como no soportados en lugar de responderse; no hay truncado ni descarte de opciones.
- Solo soporta inglés.
- La licencia Apache-2.0 cubre los pesos, pero los modelos upstream de decisión listados en NOTICE pueden tener términos distintos que apliquen a las partes derivadas de ellos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden ser incorrectas o mal calibradas en dominios fuera de la distribución de entrenamiento.
- Restricciones de licencia para uso comercial: Apache-2.0 permite uso comercial, sujeto a los términos de los modelos upstream indicados en NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/GyrTech/saif-open-0.8b
- Repositorio Decision Index: https://github.com/apolinario/decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
