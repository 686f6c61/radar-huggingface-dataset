# cortex-ai-nova/NOVA-Spark-6.1-Flash

## Resumen

NOVA-Spark-6.1-Flash es un ajuste fino (fine-tune) especializado del modelo ScarletKc/ScarletKc-3.0-Flash, desarrollado por cortex-ai-nova. Su proposito es ofrecer un modelo de compania emocional y conversacion natural en primera persona, con capacidades multimodales y de tool calling heredadas del modelo base, ampliando el soporte idiomatico a ingles, ruso y kazajo mediante un entrenamiento secuencial sobre 129 datasets. El modelo se publica bajo licencia Apache 2.0 y esta disenado para entornos conversacionales y de roleplay, no para decisiones criticas.

Arquitectura y escala: el modelo se construye sobre OpenUncensored/Qwen4-35B-A3B-Uncensored (derivado de Qwen4-35B-A3B) y emplea una arquitectura de mezcla de expertos (MoE) dispersa. Aunque la model card declara 35B de parametros totales con aproximadamente 3B activos por token, el recuento real de safetensors asciende a 56.823.261.843 parametros (56,8B), incluyendo una tabla PLE de n-gramas de 20,5B de parametros. Los pesos se distribuyen en 33 shards BF16 que suman 113,65 GB.

Relevancia: el modelo combina una especializacion fuerte en conversacion afectiva y roleplay con capacidades tecnicas nativas (tool calling, vision, modos de razonamiento y salida estructurada) que lo hacen util tanto para asistentes conversacionales como para pipelines de agentes. Su publicacion reciente (diciembre de 2026) y su enfoque multilingue secuencial lo convierten en una opcion a evaluar frente a otros fine-tunes conversacionales de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (256 expertos enrutados + 1 compartido) con tabla PLE de n-gramas y modulo de vision |
| Parametros totales | 56.823.261.843 (56,8B) segun safetensors; la model card declara 35B |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el tag fp8 aparece en la model card) |
| Idiomas soportados | Ingles, ruso y kazajo (entrenamiento secuencial); otros idiomas no confirmados |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards BF16, 113,65 GB, 1.466 tensores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura completa de ScarletKc-3.0-Flash, construida sobre OpenUncensored/Qwen4-35B-A3B-Uncensored. Se trata de un transformer con mezcla de expertos dispersa: 256 expertos enrutados mas un experto compartido, con aproximadamente 3B de parametros activos por token. Ademas incluye una tabla PLE de n-gramas de 20,5B de parametros, un modulo de vision (333 tensores) y una cabeza MTP (31 tensores). Los pesos se distribuyen en 33 shards BF16 con 1.466 tensores en total.

La estrategia de entrenamiento del modelo base congelo la practica totalidad de los parametros (aproximadamente el 0,029% entrenable): los 256 expertos enrutados, la compuerta de enrutamiento, la tabla PLE, el codificador de vision, la cabeza MTP, la capa de embeddings y el lm_head permanecen al 100% congelados. Se omitio deliberadamente la ablacion ortogonal (scale = 0,00, KL = 0,0000). Sobre esta base, NOVA-Spark-6.1-Flash anade un ajuste fino multi-etapa sobre 129 datasets con una estrategia secuencial de inyeccion de idiomas: primero ingles, luego ruso y finalmente kazajo. La model card menciona tecnicas de RLHF, DPO y SFT entre las etiquetas del modelo, aunque no se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en primera persona, con estilo calido y directo orientado a compania emocional, conversaciones cotidianas y roleplay.
- Razonamiento configurable en tres niveles de esfuerzo (low, high, xhigh), con modo low por defecto.
- Tool calling nativo: admite la sintaxis `tools=[...]`, genera el formato `<tool_call><function=...>` y sintetiza `<tool_response>`.
- Capacidades multimodales de vision: comprende imagenes gracias al codificador de vision heredado.
- Salida estructurada: formato Markdown, generacion de codigo y otras capacidades intelectuales del modelo base.
- Consistencia de identidad a lo largo de conversaciones multi-turno (mantiene una persona coherente).
- Capacidades multilingues en ingles, ruso y kazajo.
- Modo de agente y razonamiento multi-paso gracias al soporte de tool calling y a los niveles de esfuerzo de razonamiento.

## Casos de uso

- Asistentes de compania emocional y bienestar: el modelo responde en primera persona con calidez y evita desvíos filosoficos frios, lo que lo hace adecuado para aplicaciones de acompanamiento conversacional y diario personal.
- Roleplay y narrativa interactiva: su consistencia de identidad multi-turno y su estilo conversacional permiten mantener personajes coherentes en sesiones largas de ficcion interactiva.
- Atencion al cliente multilingue: con soporte de ingles, ruso y kazajo, puede gestionar conversaciones de soporte en esos mercados, combinando tool calling para consultar sistemas internos.
- Agentes con acceso a herramientas: la generacion nativa de `<tool_call>` y `<tool_response>` permite integrarlo en pipelines de agentes que consulten APIs, bases de datos o servicios externos.
- Analisis de imagenes en conversacion: el modulo de vision permite responder preguntas sobre imagenes dentro de un dialogo, util en soporte tecnico visual o accesibilidad.
- Generacion de codigo y documentacion: hereda la capacidad de generacion de codigo y Markdown del modelo base, aprovechable en asistentes de desarrollo y generacion de documentacion tecnica.
- Prototipado de asistentes personales: los modos de razonamiento configurables permiten ajustar latencia y profundidad segun la tarea, desde respuestas rapidas hasta razonamiento extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU de alta gama.
- En cuantizacion de 8 bits: alrededor de 57 GB, viable en una unica GPU de 80 GB (A100, H100) o en configuraciones multi-GPU.
- En cuantizacion de 4 bits: alrededor de 29 GB, posible en GPUs consumer de gama alta con 24-32 GB (RTX 4090, RTX 5090) segun el soporte de la arquitectura MoE.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; multiples RTX 4090 para cuantizaciones bajas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), vLLM y llama.cpp/Ollama sujetos a la disponibilidad de soporte para la arquitectura qwen4_moe y el codigo personalizado (custom_code).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NOVA-Spark-6.1-Flash | 56,8B totales / ~3B activos | No disponible | Apache 2.0 | Fine-tune conversacional con vision y tool calling |
| ScarletKc-3.0-Flash (modelo base) | No disponible | No disponible | No disponible | Base del ajuste; mismas capacidades sin el entrenamiento en 129 datasets |
| Qwen4-35B-A3B (ancestro) | 35B totales / ~3B activos | No disponible | No disponible | Modelo MoE original sin especializacion conversacional |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Hereda el corte de conocimiento del modelo base; la fecha exacta no se especifica.
- Riesgo de alucinaciones factuales ocasionales, reconocido explicitamente en la model card.
- Comportamiento sin censura (uncensored): puede generar contenido que otros modelos rechazarian; requiere moderacion adicional en produccion.
- No apto para decisiones criticas de seguridad, medicas, legales o financieras.
- En modo de razonamiento low, al preguntarle por prompts de sistema ocultos puede dar una parafrasis informal en lugar de una respuesta explicita; en modo high responde con claridad.
- Cobertura idiomatica limitada a ingles, ruso y kazajo; el rendimiento en castellano no esta confirmado.
- La discrepancia entre los 35B declarados en la model card y los 56,8B reales de safetensors debe tenerse en cuenta al planificar recursos.
- El uso comercial esta permitido por la licencia Apache 2.0, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Requiere codigo personalizado (custom_code) para su carga, lo que puede complicar la integracion con herramientas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-6.1-Flash
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Dataset de entrenamiento: https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
- Modelo ancestro: OpenUncensored/Qwen4-35B-A3B-Uncensored (referenciado en la model card, sin URL directa disponible)
