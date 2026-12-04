# ctxlab-c/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino supervisado del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario ctxlab-c para la arena ctx_compress-3b-120k de la plataforma Microtensor. El modelo está especializado en una tarea muy concreta: la compactación de sesiones de agente (agent session compaction), es decir, resumir y comprimir el histórico de una conversación o traza de agente para que quepa en la ventana de contexto de un modelo mayor sin perder información operativa relevante.

El modelo parte de la arquitectura híbrida de Granite 4.0 (granitemoehybrid) y conserva los 3.191.396.096 parámetros del modelo base, pero se ha reentrenado mediante SFT con LoRA de rango 64 fusionado en precisión bf16. Su relevancia es acotada: no es un modelo de propósito general, sino un componente especializado para pipelines de agentes que necesitan gestionar contexto largo de forma económica.

La información pública es escasa: la model card es mínima, no declara idiomas soportados ni benchmarks, y la licencia es propietaria (microtensor-submission), lo que limita seriamente su uso fuera de la plataforma Microtensor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Granite MoE Hybrid (granitemoehybrid) |
| Parámetros totales | 3.191.396.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la variante del nombre sugiere 120k, no confirmado en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other, propietaria) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura granitemoehybrid del modelo base ibm-granite/granite-4.0-h-micro, que combina capas de mezcla de expertos con componentes híbridos (atención y estado recurrente). El ajuste se realizó mediante supervisión fina (SFT) con LoRA de rango 64, posteriormente fusionado en los pesos en bf16. El recetario exacto está declarado en training/recipe.json dentro del repositorio.

Los datos de entrenamiento provienen del conjunto público microtensor-io/ctx-compress-3b-120k (split de entrenamiento), diseñado específicamente para la tarea de compactación de sesiones de agente. No se dispone de información sobre el volumen de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá del ajuste fino.

## Capacidades

- Compactación de sesiones de agente: resumen y compresión de trazas multi-turno para reducir el consumo de contexto.
- Generación de texto y razonamiento general, heredados del modelo base Granite 4.0.
- Capacidad de seguir instrucciones específicas de formato de compactación definidas en el conjunto de estudio de la arena.
- Soporte de tool calling y function calling: no confirmado para este ajuste concreto.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Compactación de histórico en agentes autónomos: el modelo resume trazas largas de conversación y acción para inyectar un contexto condensado en el modelo principal, reduciendo coste de tokens y evitando desbordamiento de ventana.
- Memoria a largo plazo en asistentes: se usaría como paso intermedio que destila sesiones previas en un resumen persistente antes de una nueva interacción.
- Optimización de pipelines RAG conversacionales: comprime el historial acumulado de preguntas y respuestas para mantener la coherencia sin reenviar todo el contexto.
- Reducción de costes en despliegues multiagente: al condensar el estado compartido entre agentes, disminuye el número de tokens procesados por el modelo orquestador.
- Evaluación en la arena ctx_compress-3b-120k: sirve como candidato de referencia para comparar estrategias de compactación dentro de la plataforma Microtensor.
- Preprocesado de logs de agentes para análisis posterior: convierte trazas extensas en resúmenes estructurados aptos para revisión humana o almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 16 GB para contextos moderados.
- Cuantización: no se declaran formatos GGUF ni cuantizaciones oficiales; sería necesario generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción; RTX 4090 o RTX 3090 para pruebas en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bf16; con cuantización a 8 bits podría caber en 12 GB.
- Opciones de despliegue: vLLM, TGI o llama.cpp (previa conversión a GGUF); Ollama requeriría empaquetado manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | no disponible | microtensor-submission (propietaria) | Hugging Face |
| ibm-granite/granite-4.0-h-micro | ~3B | no disponible en la información | Apache 2.0 | Hugging Face |
| Modelos especializados en compactación de contexto | no disponible | no disponible | no disponible | no disponible |

La alternativa más directa es el propio modelo base Granite 4.0 h-micro, con licencia Apache 2.0 y capacidades generales, pero sin el ajuste específico para compactación. No se dispone de información sobre otros modelos comparables en esta tarea concreta.

## Limitaciones y advertencias

- Licencia propietaria microtensor-submission: el uso comercial está restringido por los términos de Microtensor, lo que impide su adopción libre en producción fuera de esa plataforma.
- Especialización estrecha: el ajuste está orientado a una única tarea, por lo que su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sin datos de benchmarks: no hay evidencia pública de calidad ni de comparación con alternativas.
- Idiomas no declarados: se desconoce el soporte multilingüe real del ajuste.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al resumir trazas largas donde puede omitir o distorsionar detalles operativos.
- Contexto máximo no confirmado: el sufijo 120k del nombre no está verificado en la model card.
- Sin garantías de mantenimiento: el repositorio tiene muy pocas descargas y ningún like, lo que sugiere un proyecto incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctxlab-c/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia: https://www.microtensor.cloud/terms
- Conjunto de datos de estudio: https://huggingface.co/microtensor-io/ctx-compress-3b-120k
