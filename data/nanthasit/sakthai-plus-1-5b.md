# Nanthasit/sakthai-plus-1.5b

## Resumen

sakthai-plus-1.5b es un ajuste fino (SFT + fusión de pesos) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario Nanthasit dentro de la familia "SakThai" (House of Sak). El modelo está especializado en generación de llamadas a herramientas (tool calling / function calling) y en comportamiento de asistente conversacional, con salida estructurada en formato JSON para invocar funciones. Se distribuye como pesos completos en safetensors y está publicado con licencia Apache 2.0.

El modelo parte de una arquitectura transformer decoder-only de 1.543.714.304 parámetros (aproximadamente 1,5B), con soporte de contextos largos heredado de Qwen2.5 (hasta 32K tokens en la familia base) y entrenado principalmente para inglés. Su interés práctico reside en ofrecer una alternativa ligera (apta para inferencia en CPU o GPUs de gama media) orientada a pipelines de agentes y automatización de herramientas, con buen resultado en selección de herramientas pero con margen de mejora claro en la precisión de los argumentos.

En el momento de la consulta, el modelo aparece marcado como **DEPRECATED** por su propio autor, que recomienda otros modelos de la misma familia (por ejemplo, `sakthai-context-1.5b-tools-sft-v7` para 1,5B o `sakthai-context-3b-merged-v8.1` como flagship). Aun así, sigue disponible para descarga y despliegue con 1.355 descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con rsLoRA y fusión de pesos |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32K tokens; no confirmado para este fine-tune) |
| Tipos de cuantizacion | No se detalla en la model card. Se menciona evaluación con `q4_k_m` en llama.cpp, lo que indica compatibilidad con cuantizaciones GGUF de llama.cpp |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos fusionados); también se menciona llama.cpp para inferencia con GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5 (transformer decoder-only con atención estándar) y ha sido ajustado mediante SFT y técnica rsLoRA sobre Qwen2.5-1.5B-Instruct, con posterior fusión de los adaptadores a los pesos base. La model card incluye los tags `rsLoRA`, `sft`, `merged` y `finetuned`, consistente con un proceso de fine-tuning supervisado seguido de merge.

Los datasets declarados son `Nanthasit/sakthai-combined-v13` y `Nanthasit/sakthai-irrelevance-supplement`. El segundo nombre sugiere un corpus diseñado para entrenar al modelo a reconocer preguntas irrelevantes o fuera de dominio (rechazo de invocación innecesaria). No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre RLHF/DPO. No se declara innovación técnica específica más allá de la fusión de adaptadores y del formato de salida de tool calling con un bloque `<tool_call>...` a continuación de JSON.

## Capacidades

- Generación de texto conversacional en inglés como asistente.
- Tool calling y function calling con salida estructurada en un bloque `<tool_call>` seguido de JSON con `name` y `arguments`.
- Detección de rechazo de invocación cuando la consulta es irrelevante (dataset de suplemento de irrelevancia).
- Razonamiento de sentido común y aritmética básica (evaluado en lighteval).
- Ejecución de tareas de un solo paso de tool call, con soporte de agentes básicos.
- Capacidad de ejecutarse en CPU (tag `cpu-inference`) y con llama.cpp.
- No se declara visión, audio, ni capacidades multimodales.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar consultas de soporte y traducirlas en llamadas a APIs internas (consulta de pedido, envío de correo, recuperación de datos) gracias a su formato de tool calling estructurado y a su capacidad de rechazo de consultas irrelevantes.
- **Asistentes de voz/texto para pequeñas aplicaciones**: su tamaño de 1,5B y la posibilidad de ejecutarlo con llama.cpp lo hacen apto para despliegues en edge, incluso sobre CPU, en aplicaciones de tipo "wizard" o comandos de voz.
- **Automatización de tareas de calendario y correo**: la model card incluye ejemplos literales de `send_email` y `get_weather`, que se trasladan a integraciones reales con Gmail, Google Calendar o APIs de clima.
- **Agentes en pipelines de automatización (RPA + LLM)**: integración con n8n, Zapier o frameworks similares donde el modelo selecciona la función adecuada según el mensaje del usuario y produce los argumentos JSON esperados.
- **Prototipado de agentes en entornos de desarrollo**: dado que el modelo se puede ejecutar localmente con llama.cpp/transformers, sirve como base para validar prompts, herramientas y flujos de agentes antes de migrar a modelos más grandes.
- **Clasificación de intenciones y enrutamiento de peticiones**: el modelo puede seleccionar la herramienta correcta (selection accuracy 90,4%) y servir como router ligero entre distintos servicios.
- **Filtrado de consultas fuera de dominio**: gracias al dataset de irrelevancia, puede usarse como filtro previo para ignorar preguntas que no correspondan a la suite de herramientas expuestas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados externamente salvo donde se indica):

| Benchmark | Métrica | Valor | Verificado |
|---|---|---|---|
| llama.cpp tool-calling (3-trial, q4_k_m) | Tool Call Success Rate | 1,0 (100%) | sí |
| llama.cpp tool-calling (3-trial, q4_k_m) | Valid JSON Arguments | 1,0 (100%) | sí |
| llama.cpp tool-calling (3-trial, q4_k_m) | Correct Answer Rate | 1,0 (100%) | sí |
| llama.cpp tool-calling (2026-12-15) | Selection Accuracy | 90,4% | no |
| llama.cpp tool-calling (2026-12-15) | Arguments Accuracy | 50,0% | no |
| llama.cpp tool-calling (2026-12-15) | Strict Accuracy | 50,0% | no |
| lighteval | WinoGrande (WSC) | 59,6% | no |
| lighteval | HellaSwag | 34,0% | no |
| lighteval | GSM8K | 50,9% | no |

Interpretación honesta: el modelo selecciona la herramienta correcta en el 90,4% de los casos, pero solo produce argumentos correctos en el 50%. La precisión strict (tool correcta + argumentos correctos) cae al 50%. Esto indica que, para producción, la generación de argumentos es el principal punto débil y requeriría validación o post-procesado adicional.

## Requisitos de hardware

- **VRAM en FP16/BF16**: aproximadamente 3,1 GB de pesos + overhead; unos 4 GB de VRAM totales, adecuados para una RTX 3060/4060 o superior.
- **VRAM en Q4_K_M (GGUF)**: en torno a 1 GB de pesos; debería caber en cualquier GPU consumer moderna e incluso en CPU con 4-8 GB de RAM.
- **GPU recomendadas**: cualquier RTX 3060/4060/4090; también funciona en GPUs de datacenter (A10, L4, A100, H100) sin problemas por tamaño. Para uso serio en producción, una L4 o A10 con varios GB de VRAM es suficiente.
- **CPU**: etiquetado como `cpu-inference`; funciona en CPU con llama.cpp, aunque con latencia mayor.
- **Motores de despliegue**: transformers, llama.cpp, y compatibilidad con Text Generation Inference y endpoints compatibles (tags `text-generation-inference`, `endpoints_compatible`). No se menciona vLLM explícitamente, aunque al tratarse de un modelo Qwen2.5 debería ser compatible.
- **Latencia y throughput**: no disponibles en la información proporcionada. Se recomienda, para tool calling, usar temperatura 0,3, `max_new_tokens` 256 y top_p 0,9 según la model card.

## Comparativa con modelos similares

Dentro de la misma familia SakThai (datos proporcionados por la model card del autor):

| Modelo | Tamaño | Tipo | Estado | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|---|
| 3b-merged-v8.1 | 3B | Pesos completos | Flagship | 86,5% | no ejecutado | no ejecutado |
| 1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | Mejor 1,5B | 65,6% | 90,6% | 32,3% |
| sakthai-plus-1.5b (este) | 1,5B | Pesos completos | Deprecated | no disponible | 90,4% | 50,0% |
| 0.5b-merged-v8 | 0,5B | Pesos completos | Edge | 47,6% | 84,4% | no disponible |

Comparación con alternativas fuera de la familia: no se dispone de datos comparables publicados en la información proporcionada para modelos como Qwen2.5-1.5B-Instruct base o Llama-3.2-1B-Instruct en las mismas métricas.

Notas: el autor marca este modelo como DEPRECATED y recomienda `sakthai-context-1.5b-tools-sft-v7` como mejor opción en 1,5B y `sakthai-context-3b-merged-v8.1` como flagship. Aunque sakthai-plus-1.5b logra strict accuracy superior (50% vs 32,3%) en la evaluación bench-v2, el autor prioriza otros modelos en su recomendación por motivos no explicitados en la información disponible.

## Limitaciones y advertencias

- **Estado deprecado**: el autor marca el modelo como DEPRECATED y sugiere otros modelos de la familia. Considerar el uso de `sakthai-context-1.5b-tools-sft-v7` o `3b-merged-v8.1`.
- **Argumentos frágiles**: la accuracy de argumentos es del 50% y strict accuracy del 50%; el modelo acierta la herramienta en el 90,4% pero falla frecuentemente los argumentos JSON. En producción, es imprescindible validar y/o corregir la salida antes de ejecutar la herramienta.
- **Idioma**: soporte declarado únicamente en inglés. El uso en castellano u otros idiomas no está validado y puede degradar el rendimiento en tool calling.
- **Sesgos**: no se aporta información sobre evaluación de sesgos ni análisis de seguridad.
- **Alucinación**: como modelo de 1,5B, el riesgo de alucinación en texto libre y en la generación de argumentos es real; especialmente en campos de tipo fecha, números o entidades.
- **HellaSwag 34%**: puntuación baja en razonamiento de sentido común; no es un modelo apto para tareas complejas de razonamiento abierto. GSM8K en 50,9% sugiere capacidad matemática limitada.
- **Licencia Apache 2.0**: permite uso comercial con las obligaciones habituales (incluir el fichero de licencia y avisos de copyright). No hay restricciones adicionales declaradas en la información proporcionada.
- **Tamaño del repo**: 18,5 GB, inusualmente grande para un modelo de 1,5B, probablemente por contener múltiples checkpoints/ficheros; conviene revisar el repo antes de descargar completo.
- **Contexto**: no confirmado en la model card; no asumir 32K sin verificar. Para tool calling con contexto grande, validar empíricamente.
- **Formato de salida propietario**: usa una etiqueta especial de tool call (etiqueta think no documentada); el parser debe adaptarse al formato exacto de la familia SakThai.

## Enlaces

- [Modelo en Hugging Face: Nanthasit/sakthai-plus-1.5b](https://huggingface.co/Nanthasit/sakthai-plus-1.5b)
- [Modelo base: Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [Dataset: Nanthasit/sakthai-combined-v13](https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13)
- [Dataset: Nanthasit/sakthai-irrelevance-supplement](https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement)
- [Leaderboard de la familia SakThai](https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard)
- [Modelo recomendado en 1,5B: sakthai-context-1.5b-tools-sft-v7](https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7)
- [Flagship de la familia: sakthai-context-3b-merged-v8.1](https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1)
- [Edge de la familia: sakthai-context-0.5b-merged-v8](https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8)
