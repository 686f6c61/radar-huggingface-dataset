# abdoul-A/qwen3-0.6b-dpo-credit-fr

## Resumen

El modelo `abdoul-A/qwen3-0.6b-dpo-credit-fr` es un adaptador LoRA sobre el modelo base Qwen3-0.6B, desarrollado por Cheick Abdoul Aziz BOUGOUM (usuario de Hugging Face abdoul-A) en el contexto de un programa de formación en IA. Su propósito es generar, en francés, explicaciones breves y prudentes del resultado de un modelo de riesgo de crédito (scoring de impago) para agentes de microfinanzas, a partir del perfil del cliente, la probabilidad de impago y los tres factores SHAP más influyentes.

El adaptador se ha alineado mediante DPO (Direct Preference Optimization) con un término adicional de SFT (supervised fine-tuning) sobre la respuesta preferida, usando TRL. Resuelve un problema muy concreto: transformar una salida numérica de un modelo de scoring en un texto legible, correcto en cuanto al sentido de los factores y con el recordatorio explícito de que la decisión final recae en el agente de crédito.

Es relevante porque ilustra un caso de alineación de un modelo pequeño (0,6 mil millones de parámetros) para una tarea regulada y sensible, con métricas de conformidad evaluadas automáticamente sobre 200 prompts. El adaptador se usa en el Space "Credit Copilot Africa" y su licencia Apache 2.0 permite reutilización comercial, aunque con las cautelas propias de un modelo entrenado con datos sintéticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3-0.6B (adaptador PEFT) |
| Parámetros totales | 0,6 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-0.6B; el entrenamiento usó longitud máxima 512) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones propias de Qwen3) |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer causal de 0,6 mil millones de parámetros. El ajuste es un LoRA con rango r = 16, alpha = 32, dropout = 0,05, aplicado a todas las proyecciones de atención y del MLP. El entrenamiento usó 1.000 pares de respuestas preferida/rechazada sintéticas (800 para entrenamiento, 200 para test), con el `DPOTrainer` de TRL y `loss_type=["sigmoid", "sft"]`, lo que combina la pérdida DPO estándar con la verosimilitud de las respuestas preferidas. Se fijó beta = 0,1, 2 épocas, tasa de aprendizaje 5e-5, batch de 4 y longitud máxima de 512 tokens. El modo de razonamiento de Qwen3 se desactiva explícitamente en la generación mediante `enable_thinking=False`.

La innovación principal no está en la arquitectura, sino en el diseño del objetivo: el adaptador aprende a reformular una explicación ya calculada (valores SHAP en log-odds) sin inventar variables, sin recopiar los log-odds brutos y recordando siempre que la decisión es del agente. La combinación de DPO con SFT sobre la respuesta preferida es la que eleva la conformidad de reglas del 0 % (base y DPO solo) al 97,5 %.

## Capacidades

- Generación de texto en francés orientada a explicaciones de riesgo de crédito.
- Reformulación de una explicación precalculada (probabilidad de impago + factores SHAP) en un máximo de 5 frases.
- Interpretación correcta del sentido de los factores (aumenta o reduce el riesgo).
- Reproducción del porcentaje exacto de probabilidad de impago.
- Recordatorio explícito de que la decisión final recae en el agente de crédito.
- Modo conversacional mediante plantilla de chat de Qwen3, con el modo de razonamiento desactivado.
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.
- Multilingüe limitado al francés (idioma declarado en la model card).

## Casos de uso

- Explicación de scoring en microfinanzas: el adaptador recibe el perfil del cliente, la probabilidad de impago y los tres factores SHAP, y devuelve un texto de hasta 5 frases que el agente de crédito puede leer antes de decidir. Es adecuado porque respeta el formato y el tono prudente exigidos.
- Asistencia a agentes de crédito en oficina: integrado en el flujo de trabajo del agente, genera la justificación textual del resultado del modelo de riesgo para que el agente la revise y firme la decisión.
- Generación de explicaciones auditables: al no recopiar log-odds brutos y recordar la autoría humana de la decisión, el texto puede archivarse como justificación documental del proceso.
- Prototipado rápido en el Space "Credit Copilot Africa": el adaptador ya se usa en ese Space, por lo que sirve como referencia para integrar explicaciones en una aplicación web.
- Formación de personal: el texto generado puede usarse como ejemplo de cómo interpretar los factores de riesgo en programas de capacitación de analistas.
- Investigación en alineación de modelos pequeños: el par DPO+SFT con métricas de conformidad automática es un caso reproducible para estudiar cómo un modelo de 0,6B puede cumplir reglas estrictas de formato y contenido.
- Evaluación de conformidad en producción: las reglas verificadas (porcentaje exacto, sentido de factores, recordatorio de decisión humana, no copiar log-odds) pueden reutilizarse como tests automáticos de calidad del texto generado.

## Benchmarks y rendimiento

Evaluación sobre 200 prompts de test con decodificación voraz (datos de la model card):

| Regla verificada automáticamente | Modelo base | DPO solo | DPO + SFT (este adaptador) |
|---|---|---|---|
| Respuesta conforme a todas las reglas | 0 % | 0 % | 97,5 % |
| Sentido de los factores correcto | 1 % | 15 % | 98 % |
| Recordatorio de que la decisión es del agente | 0 % | 0,5 % | 100 % |
| Sin valores brutos de log-odds recopiados | 1,5 % | 9,5 % | 100 % |
| Porcentaje exacto | 86,5 % | 81,5 % | 99,5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,6B en precisión completa ocupa aproximadamente 1,2 GB; en cuantización de 8 bits, en torno a 0,6-0,8 GB; en 4 bits, alrededor de 0,4-0,6 GB. El adaptador LoRA añade una fracción mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el base cuantizado; para precisión completa, 8 GB o más (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU con llama.cpp u Ollama para el base.
- Opciones de despliegue: transformers + PEFT (como en la model card), vLLM (para el base con el adaptador fusionado), llama.cpp u Ollama (para el base cuantizado, aunque el adaptador requiere conversión), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-dpo-credit-fr (este) | 0,6B + LoRA | no disponible | Explicación de scoring de crédito en francés | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| Alternativas de explicabilidad de crédito | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de la misma categoría (explicación de scoring de crédito en francés sobre modelos pequeños).

## Limitaciones y advertencias

- Entrenado con perfiles sintéticos (importes en FCFA, 4 variables). Con otras variables o monedas, como ocurre en el Space con datos reales de Kenia, hay que verificar las respuestas.
- Modelo de 0,6 mil millones de parámetros: reformula una explicación ya calculada (SHAP), no razona sobre el expediente ni calcula el riesgo.
- Herramienta de ayuda a la decisión únicamente: no debe conceder ni denegar un préstamo por sí sola.
- Riesgo de alucinación: aunque las métricas de conformidad son altas, el modelo puede inventar variables o interpretar mal factores fuera de la distribución de entrenamiento.
- Idioma limitado al francés; no se declara soporte para otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el contexto de crédito está sujeto a regulación financiera y a requisitos de explicabilidad que deben verificarse externamente.
- El modo de razonamiento de Qwen3 debe desactivarse explícitamente en la generación; de lo contrario, el formato de salida puede degradarse.
- Sin descargas ni likes en el momento de la consulta: modelo de nicho, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdoul-A/qwen3-0.6b-dpo-credit-fr
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Space asociado: https://huggingface.co/spaces/abdoul-A/credit-copilot-africa
