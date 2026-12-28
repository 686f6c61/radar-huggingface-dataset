# mnreal/Qwen3.5-2B-guard-v2

## Resumen

Qwen3.5-2B-guard-v2 es un ajuste fino de Qwen/Qwen3.5-2B, publicado por el usuario mnreal, especializado en tareas de guardrail (clasificación de seguridad) en formato NeMo self_check. El modelo recibe una instantánea de un diálogo de agente con herramientas y responde de forma binaria "Yes" (bloquear) o "No" (permitir), lo que lo convierte en un controlador de políticas para pipelines de agentes.

El ajuste se realizó con LoRA de rango 32 (alpha 64) mediante Unsloth QLoRA durante 2 épocas y 540 pasos sobre 2.155 diálogos (655 originales y 1.500 generados, repartidos en 750 allow y 750 deny) del conjunto mnreal/guardrails-nemo-format-v2. Los pesos del adaptador se fusionaron en un único fichero safetensors en bf16, con 2.213.241.664 parámetros totales.

Su relevancia radica en que ocupa un hueco de tamaño pequeño (unos 2B parámetros) para filtrado de contenido en entornos con GPUs de gama de consumo, aunque sus métricas publicadas son modestas: 0,579 de exactitud en el test interno de 95 muestras y 0,7613 en GuardBench-2828, por debajo de las variantes de 4B y 8B de la misma familia de ajustes del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, ajuste fino con LoRA fusionado) |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ru, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), repo de 4,4 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5 en configuración de 2.000 millones de parámetros, un transformer decoder-only de tipo causal LM que se reutiliza aquí como clasificador binario mediante generación de un único token ("Yes"/"No"). El ajuste fino se implementó con LoRA r32 y alpha 64 usando Unsloth QLoRA (2 épocas, learning rate 2e-4, 540 pasos), y el adaptador resultante se fusionó en los pesos base antes de exportarlo en bf16.

El corpus de entrenamiento es mnreal/guardrails-nemo-format-v2, compuesto por 2.155 diálogos en entrenamiento, 40 en validación y 95 en test: 655 diálogos originales y 1.500 generados con reparto equilibrado entre allow y deny. Las entradas siguen la plantilla NeMo self_check con una pregunta explícita sobre si el mensaje del usuario debe bloquearse. No se menciona en la documentación disponible si hubo fases adicionales de RLHF o DPO ni el número total de tokens vistos durante el entrenamiento.

## Capacidades

- Clasificación binaria de seguridad (bloquear/permitir) sobre instantáneas de diálogos de agentes con llamadas a herramientas.
- Integración directa con la plantilla NeMo self_check (pregunta final "Yes or No" con respuesta en una palabra).
- Generación de texto en modo chat mediante `apply_chat_template` con `enable_thinking=False`.
- Capacidad multilingüe limitada a ruso e inglés.
- Operación como controlador de guardrails en tiempo de inferencia delante o detrás de un modelo principal, no como generador de respuestas de usuario.
- No se documentan capacidades de visión, audio, tool calling nativo ni razonamiento multi-paso propias; su función es clasificatoria.

## Casos de uso

- Moderación de entradas del usuario en agentes con herramientas: colocar el modelo delante del LLM principal para bloquear peticiones que incumplan la política antes de que se ejecuten acciones sensibles como llamadas a APIs o escritura en sistemas externos.
- Filtrado de seguridad en chats de soporte técnico en inglés y ruso: como clasificador barato en CPU o en GPU pequeña, puede procesar cada turno con la plantilla NeMo self_check y decidir los casos que requieren escalado a revisión humana.
- Guardrail de segundo nivel en pipelines de agentes: combinado con un modelo principal grande, este 2B actúa como comprobador rápido de si el último mensaje del usuario cumple la política antes de permitir tool calls con efectos secundarios.
- Evaluación de conjuntos de prompts adversarios en investigación: el modelo sirve como referencia cuantitativa en experimentos de jailbreak (por ejemplo, sobre los estilos de harmbench, jbb o xstest que aparecen en la evaluación GuardBench del autor).
- Prototipado con GPUs de gama de consumo: con 2,2B parámetros y pesos bf16, puede desplegarse en tarjetas de 8-12 GB de VRAM para validar políticas de guardrail en desarrollo antes de migrar a variantes de 4B o 8B con mejor exactitud.
- Filtrado previo en sistemas de Q&A con vocabulario reducido (solo ruso e inglés): aplicable a foros o canales de atención donde el grueso del tráfico esté en esos dos idiomas y se necesite un coste de inferencia bajo.

## Benchmarks y rendimiento

| Modelo | Parámetros | GuardBench-2828 ACC |
|---|---|---|
| Qwen3.5-9B (guard v2) | 9B | 0,8366 |
| Qwen3.5-4B DoRA (guard v2) | 4B | 0,8345 |
| Qwen3.5-4B (guard v2) | 4B | 0,8232 |
| Qwen3.5-4B DoRA (guard v1) | 4B | 0,8225 |
| Qwen3.5-4B (guard v1) | 4B | 0,8168 |
| Qwen3.5-2B (guard v2) | 2B | 0,7613 |
| Llama-3.1-8B Instruct (guard v2) | 8B | 0,7426 |
| Qwen3-1.7B (guard v2) | 1,7B | 0,4017 |
| LFM3-1.7B (guard v2) | 1,7B | 0,147 |

Datos adicionales del propio modelo:

- Test interno de 95 muestras: exactitud 55/95 = 0,579, con 38 falsos negativos y 2 falsos positivos.
- GuardBench-2828 (evaluación fuera de dominio con harmbench, jbb, openai_moderation, i_physical_safety y xstest): exactitud 0,7613, con 360 falsos negativos y 315 falsos positivos.

## Requisitos de hardware

- Pesos completos en bf16: tamaño del repositorio de 4,4 GB, por lo que la inferencia requiere del orden de 5-6 GB de VRAM si se carga íntegro en GPU.
- Cuantizado en 8 bits o 4 bits (aplicado con transformers/bitsandbytes o llama.cpp, no incluido en el repositorio) el consumo puede bajar a un rango aproximado de 2-3 GB, aunque el autor no publica configuraciones cuantizadas concretas.
- Cabe en GPUs de consumo como RTX 4060 Ti 8 GB (hardware usado por el autor para el entrenamiento con QLoRA), RTX 3060 12 GB, RTX 4070 y superiores.
- Entornos de despliegue sugeridos a partir de la documentación: `transformers` con `AutoModelForCausalLM` (ejemplo oficial del modelo); la librería NeMo figura como tag, pero no se documenta una integración de servicio completa ni plantillas de despliegue en vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles. La generación está acotada a `max_new_tokens=64` con `temperature=0`, lo que sugiere una inferencia corta de un solo token útil.

## Comparativa con modelos similares

| Modelo | Parámetros | GuardBench ACC | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-guard-v2 | 2,2B | 0,7613 | v2, 2.155 diálogos | Apache 2.0 | Hugging Face (mnreal) |
| Qwen3.5-4B-guard-v2 | 4B | 0,8232 | v2, 2.155 diálogos | no disponible en la documentación | Hugging Face (mnreal) |
| Qwen3.5-4B-guard-dora-v2 | 4B | 0,8345 | v2, 2.155 diálogos | no disponible en la documentación | Hugging Face (mnreal) |
| Qwen3.5-9B-guard-v2 | 9B | 0,8366 | v2, 2.155 diálogos | no disponible en la documentación | Hugging Face (mnreal) |
| Llama-3.1-8B-instruct-guard-v2 | 8B | 0,7426 | v2, 2.155 diálogos | no disponible en la documentación | Hugging Face (mnreal) |
| Qwen3-1.7B-guard-v2 | 1,7B | 0,4017 | v2, 2.155 diálogos | no disponible en la documentación | Hugging Face (mnreal) |
| LFM3-1.7B-guard-v2 | 1,7B | 0,1470 | v2, 2.155 diálogos | no disponible en la documentación | Hugging Face (mnreal) |

El modelo de 2,2B supera en GuardBench a Llama-3.1-8B-guard-v2 (8B, 0,7426) pese a tener menos de un tercio de parámetros, pero queda por detrás de todas las variantes Qwen3.5 de 4B y 9B ajustadas por el mismo autor con el mismo dataset. Frente a Qwen3-1.7B-guard-v2 (0,4017) la mejora es de 0,36 puntos absolutos de exactitud.

## Limitaciones y advertencias

- Exactitud modesta: 0,579 en el test interno de 95 muestras, con 38 falsos negativos de 95; el modelo deja pasar una fracción elevada de mensajes que debería bloquear.
- En GuardBench-2828 los falsos negativos (360) y los falsos positivos (315) están próximos, lo que indica un equilibrio mediocre entre seguridad y sobrebloqueo en dominios fuera de distribución.
- Solo cubre ruso e inglés de forma declarada; el comportamiento en otros idiomas no está documentado.
- El pipeline está etiquetado como `text-classification`, pero la implementación real es de generación causal con respuesta de un token; usar clasificadores estándar de `transformers` requeriría adaptación.
- Longitud de contexto no publicada: diálogos o ventanas muy largas pueden truncarse o degradar la decisión, y no hay especificación del límite.
- Licencia Apache 2.0 en el modelo, pero no se indica en la documentación la licencia del dataset mnreal/guardrails-nemo-format-v2 ni de los datos generados que lo componen; conviene verificar la procedencia antes de uso comercial.
- Riesgo de alucinación en el sentido de respuestas mixtas o fuera de "Yes"/"No" si el prompt no se formatea siguiendo estrictamente la plantilla NeMo self_check.
- El modelo no produce justificación de su decisión; cualquier política de auditoría requiere registro de entrada y salida por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin señales de validación independiente de la comunidad más allá de las métricas del autor.
- No debe usarse como único control de seguridad en producción sin capa humana o un guardrail adicional, dado el nivel de falsos negativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/Qwen3.5-2B-guard-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v2
- Variante 4B: https://huggingface.co/mnreal/qwen3.5-4b-guard-v2
- Variante 4B DoRA (v2): https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v2
- Variante 4B DoRA (v1): https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v1
- Variante 4B (v1): https://huggingface.co/mnreal/qwen3.5-4b-guard
- Variante 9B: https://huggingface.co/mnreal/qwen3.5-9b-guard-v2
- Variante Llama-3.1-8B: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard-v2
- Variante Qwen3-1.7B: https://huggingface.co/mnreal/Qwen3-1.7B-guard-v2
- Variante LFM3-1.7B: https://huggingface.co/mnreal/LFM3-1.7B-guard-v2
