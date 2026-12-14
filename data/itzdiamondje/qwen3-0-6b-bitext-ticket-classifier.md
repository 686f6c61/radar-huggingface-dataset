# ItzDiamondje/Qwen3-0.6B-bitext-ticket-classifier

## Resumen

Qwen3-0.6B-bitext-ticket-classifier es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-0.6B para clasificar mensajes de atención al cliente en una etiqueta de intención (*intent*). Lo publica el usuario ItzDiamondje en Hugging Face y se distribuye como adaptador, no como modelo completo: el repositorio ocupa aproximadamente 0,1 GB y requiere cargar el modelo base Qwen3-0.6B junto con los pesos LoRA.

El adaptador se ha afinado mediante SFT con PEFT/LoRA sobre 4000 ejemplos del dataset Bitext-customer-support-llm-chatbot-training-dataset, con 800 pasos de entrenamiento, learning rate de 0,0002, warmup ratio de 0,03 y longitud máxima de 512 tokens, ejecutado en una GPU NVIDIA T4 (Google Colab). La model card reporta una mejora de precisión del 24 % (modelo base) al 99 % (adaptador) sobre los mismos 100 ejemplos de evaluación, lo que lo hace relevante como ejemplo práctico de clasificación de tickets con un modelo de menos de 1.000 millones de parámetros y recursos de consumo.

Se trata de un artefacto experimental de un autor individual, sin licencia declarada, sin idiomas declarados y sin resultados de benchmarks públicos más allá de la evaluación interna reportada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-0.6B |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador, ~0,1 GB; el modelo base Qwen3-0.6B tiene ~0,6B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el entrenamiento usó max_length=512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El adaptador se ha entrenado con SFT (supervised fine-tuning) usando la librería PEFT, sobre 4000 ejemplos del dataset Bitext-customer-support-llm-chatbot-training-dataset, que contiene mensajes de soporte al cliente etiquetados por intención. La configuración de entrenamiento reportada es max_steps=800, learning_rate=0.0002, warmup_ratio=0.03 y max_length=512, ejecutada en una NVIDIA T4 en Google Colab.

La tarea es de clasificación de texto: el adaptador mapea un mensaje de cliente a una etiqueta de intención. No se documenta el número de etiquetas, la composición exacta del conjunto de entrenamiento ni si hubo técnicas adicionales como RLHF, DPO o decodificación especulativa. Tampoco se especifica el rango (rank) del adaptador LoRA ni los módulos objetivo.

## Capacidades

- Clasificación de mensajes de atención al cliente en etiquetas de intención (*intent*).
- Ajuste específico sobre el dominio de soporte al cliente (dataset Bitext).
- Hereda las capacidades del modelo base Qwen3-0.6B, aunque el adaptador está orientado a la tarea de clasificación.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingüe específica (los idiomas aparecen como no disponibles).
- No se documenta modo de razonamiento (*thinking mode*), visión ni audio.
- No se documenta generación de texto libre como capacidad principal del adaptador.

## Casos de uso

- Enrutamiento de tickets de soporte: el adaptador clasifica cada mensaje entrante en una intención y permite dirigirlo automáticamente al equipo o cola correspondiente, aprovechando la precisión del 99 % reportada sobre 100 ejemplos de evaluación.
- Triaje previo en un chatbot: antes de invocar un modelo generativo mayor, se clasifica la intención del usuario para seleccionar la respuesta o el flujo adecuado, reduciendo coste y latencia.
- Etiquetado automático de correos y formularios: procesar mensajes de clientes de forma masiva para asignar categorías y priorizar incidencias.
- Análisis de volumen de soporte: agregar las intenciones clasificadas para obtener métricas de demanda por tipo de consulta en un periodo.
- Filtrado y derivación a agentes humanos: detectar intenciones que requieren escalado (reclamaciones, cancelaciones) y enrutarlas a personal especializado.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 0,6B, puede desplegarse en GPU de consumo o incluso en entornos de desarrollo modestos para validar un pipeline de clasificación antes de escalar.
- Clasificación dentro de un pipeline de CI/CD o batch: integrar el adaptador en un script de Python (la model card menciona `ticket_classifier.py`) para procesar lotes de tickets de forma reproducible.

## Benchmarks y rendimiento

La model card reporta una evaluación interna sobre los mismos 100 ejemplos:

| Modelo | Precisión |
|---|---|
| Modelo base (Qwen3-0.6B) | 24/100 = 24 % |
| Fine-tuned (LoRA) | 99/100 = 99 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación reportada es interna, sobre 100 ejemplos, sin detalle de la metodología ni del conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre Qwen3-0.6B, la huella es la del modelo base más el adaptador (~0,1 GB).
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA T4 (Google Colab).
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del modelo base (0,6B) y el tamaño del adaptador, aunque no se documenta explícitamente.
- Opciones de despliegue: no disponible; la librería declarada es PEFT, y la model card menciona un script `ticket_classifier.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución del adaptador.
- Idiomas no declarados: no se puede garantizar el comportamiento en castellano u otros idiomas distintos del usado en el dataset Bitext.
- Evaluación limitada: los resultados (24 % → 99 %) proceden de 100 ejemplos internos, sin conjunto de test independiente ni metodología detallada; el 99 % no debe extrapolarse sin validación propia.
- Riesgo de sobreajuste al dominio Bitext: el adaptador se entrenó sobre 4000 ejemplos de un dataset concreto de soporte al cliente, por lo que su generalización a otros dominios o estilos de mensaje es incierta.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no aplica directamente a una tarea de clasificación, pero el adaptador hereda el comportamiento del modelo base si se usa para generación.
- No se documenta el número de etiquetas ni el esquema de intenciones, lo que dificulta su integración directa en producción sin inspeccionar el script y los archivos de resultados.
- Artefacto de autor individual con 0 descargas y 0 likes en el momento de la consulta: sin mantenimiento ni soporte documentado.
- Requiere cargar el modelo base Qwen/Qwen3-0.6B además del adaptador; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/ItzDiamondje/Qwen3-0.6B-bitext-ticket-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
