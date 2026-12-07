# mradermacher/Agentic-LongLive-Planner-Qwen3-8B-i1-GGUF

## Resumen

Agentic-LongLive-Planner-Qwen3-8B es un modelo de lenguaje de 8.190 millones de parámetros derivado de la familia Qwen3, ajustado específicamente para tareas de planificación de memoria en entornos agénticos de larga duración. El modelo original fue desarrollado por Efficient-Large-Model y combina un ajuste fino mediante LoRA con entrenamiento por refuerzo (reinforcement learning), orientado a que el modelo actúe como planificador de memoria dentro de sistemas de agentes que mantienen contexto a lo largo de interacciones prolongadas. La versión aquí descrita es una cuantización GGUF publicada por mradermacher.

Esta ficha cubre la variante i1-GGUF, que emplea cuantización con matriz de importancia (imatrix) para preservar la calidad en los rangos de compresión más agresivos. El repositorio incluye un amplio abanico de cuantizaciones que van desde 2,2 GB (IQ1_S) hasta 6,0 GB (Q5_K_M), lo que permite desplegar el modelo en hardware de consumo con distintas restricciones de memoria. El modelo base conserva la arquitectura transformer de Qwen3-8B y hereda su tokenizador y ventana de contexto.

La relevancia de este modelo radica en su especialización: no es un modelo de propósito general, sino un componente diseñado para decidir qué información retener, resumir o descartar en la memoria de un agente. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y su formato GGUF lo hace compatible con llama.cpp y Ollama, entre otros motores de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) con ajuste LoRA y entrenamiento por refuerzo |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3-8B, un modelo denso de 8.190 millones de parámetros. Sobre esta base, Efficient-Large-Model aplicó un ajuste fino mediante LoRA (Low-Rank Adaptation) seguido de un proceso de entrenamiento por refuerzo, orientado a la tarea específica de planificación de memoria en agentes de larga duración. Los tags de la model card indican explícitamente `lora`, `reinforcement-learning`, `agentic-longlive` y `memory-planner`, lo que confirma la especialización del ajuste.

La cuantización i1-GGUF realizada por mradermacher utiliza una matriz de importancia (imatrix) para ponderar la compresión de los tensores según su relevancia, lo que mejora la calidad de las cuantizaciones de baja precisión frente a las cuantizaciones estáticas equivalentes. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RL (algoritmo, función de recompensa, número de pasos) en la documentación proporcionada.

## Capacidades

- Planificación de memoria para agentes: el modelo está especializado en decidir qué información retener, resumir o descartar en la memoria de un agente que opera a lo largo de múltiples turnos o sesiones.
- Generación de texto conversacional: hereda la capacidad de generación de texto de Qwen3-8B, con soporte para conversaciones multi-turno.
- Razonamiento agéntico: diseñado para integrarse en bucles de agentes que requieren planificación de estado y gestión de contexto prolongado.
- Capacidades multilingües: limitadas al inglés según la model card; no se documentan capacidades multilingües adicionales.
- Tool calling / function calling: no documentado explícitamente en la información disponible; probablemente heredado del modelo base Qwen3, pero no confirmado.
- Modo de razonamiento (thinking): no documentado para esta variante específica.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Gestión de memoria en agentes conversacionales de larga duración: el modelo actúa como planificador que decide qué fragmentos de la conversación deben persistir en la memoria a largo plazo y cuáles pueden descartarse, permitiendo agentes que mantienen coherencia a lo largo de sesiones extensas.
- Sistemas de atención al cliente multi-sesión: integrado en un agente de soporte, el modelo puede resumir y priorizar el historial de interacciones previas de un cliente para que el agente recupere el contexto relevante en cada nueva sesión sin sobrecargar la ventana de contexto.
- Agentes autónomos de investigación: en pipelines donde un agente realiza búsquedas y acumula hallazgos, el planificador de memoria decide qué resultados conservar y cómo estructurarlos para consultas posteriores, reduciendo la degradación del contexto.
- Asistentes personales persistentes: el modelo permite que un asistente recuerde preferencias y hechos relevantes del usuario a lo largo del tiempo, seleccionando qué información almacenar y cómo resumirla.
- Orquestación de agentes multi-paso: en arquitecturas con múltiples subagentes, el planificador puede gestionar un estado compartido de memoria, decidiendo qué información transmitir entre pasos y qué descartar para mantener la eficiencia.
- Despliegue en hardware de consumo: gracias a las cuantizaciones de 2,2 a 6,0 GB, el modelo puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB o superiores) mediante llama.cpp u Ollama, lo que facilita prototipado y despliegue local de agentes con memoria persistente.
- Investigación en sistemas agénticos: sirve como componente evaluable en experimentos sobre planificación de memoria, permitiendo comparar estrategias de retención y descarte de información en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,2 GB (i1-IQ1_S) y 6,0 GB (i1-Q5_K_M) para los pesos cuantizados, más el espacio para el contexto KV cache, que depende de la longitud de contexto utilizada.
- GPU recomendadas: el modelo cabe en GPUs de consumo como la RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB), RTX 4080 (16 GB) y RTX 4090 (24 GB). Para despliegues de mayor throughput, se puede usar A100 o H100, aunque el tamaño del modelo no las requiere.
- Cabe en consumer GPU: sí, en la mayoría de GPUs con 8 GB o más de VRAM para las cuantizaciones Q4 y superiores; las cuantizaciones IQ1 e IQ2 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF. Para la versión safetensors del modelo base, se puede usar transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Agentic-LongLive-Planner-Qwen3-8B (i1-GGUF) | 8,19 B | no disponible | Planificación de memoria agéntica | Apache 2.0 | GGUF |
| Qwen3-8B (base) | 8,19 B | no disponible | Propósito general | Apache 2.0 | safetensors, GGUF |
| Modelos de planificación de memoria alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks comparativos ni sobre otros modelos especializados en planificación de memoria con los que contrastar el rendimiento. La comparación con Qwen3-8B base es estructural (mismo tamaño y arquitectura), pero no se han publicado métricas que cuantifiquen la mejora en tareas de planificación de memoria.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para planificación de memoria; su rendimiento en tareas de propósito general puede ser inferior al de Qwen3-8B base.
- Idioma: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información falsa o inventada, especialmente en tareas de resumen o planificación donde debe decidir qué retener.
- Sesgos: no se documentan sesgos específicos, pero hereda los del modelo base Qwen3-8B y los de los datos de entrenamiento del ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y de los datos de entrenamiento del ajuste.
- Contexto: no se ha confirmado la longitud máxima de contexto en la información disponible; para uso agéntico de larga duración es crítico verificar este dato.
- Cuantizaciones agresivas: las cuantizaciones IQ1 e IQ2 pueden degradar significativamente la calidad; se recomienda Q4_K_M o superior para producción.
- Formato GGUF: requiere motores compatibles; no es directamente utilizable con transformers sin convertir o usar la versión safetensors del modelo base.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/Agentic-LongLive-Planner-Qwen3-8B-i1-GGUF
- Modelo base: https://huggingface.co/Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Agentic-LongLive-Planner-Qwen3-8B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Agentic-LongLive-Planner-Qwen3-8B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
