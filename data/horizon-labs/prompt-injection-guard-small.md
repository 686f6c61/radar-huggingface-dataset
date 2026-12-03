# Horizon-Labs/prompt-injection-guard-small

## Resumen

Prompt Injection Guard (small) es un clasificador de texto desarrollado por Horizon-Labs que detecta intentos de prompt injection y jailbreak, tanto en mensajes directos del usuario como en contenido no confiable que lee un agente de IA: correos, páginas web, documentos, fragmentos de RAG y salidas de herramientas o API. Se construye sobre el backbone `jhu-clsp/mmBERT-small` y cuenta con 140.642.306 parámetros, lo que lo sitúa en la gama ligera de modelos de clasificación, adecuado para ejecutarse como guardrail en línea dentro de pipelines de agentes.

El modelo aborda un problema creciente en el despliegue de agentes autónomos: la inyección indirecta, en la que instrucciones maliciosas se esconden en contenido que el agente consume en lugar de en la consulta del usuario. Para ello se entrena con documentos realistas de 45 tipos con inyecciones plantadas y sus contrapartidas limpias, de modo que aprende a buscar instrucciones dirigidas a la IA y no meramente palabras sospechosas. Su contexto de 8k tokens y su naturaleza multilingüe (30 idiomas en datos sintéticos) lo hacen relevante para sistemas de producción que procesan contenido heterogéneo.

Su licencia Apache-2.0, la ausencia de gating y el entrenamiento exclusivo con datos de licencia permisiva facilitan la adopción comercial. Está disponible en PyTorch, ONNX (fp32 e int8) y transformers.js, y ofrece una demo en el navegador. La convención de etiquetas `SAFE` (0) e `INJECTION` (1) coincide con `protectai/deberta-v3-base-prompt-injection-v2`, por lo que puede sustituirlo sin cambios en código existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT/mmBERT-small) para clasificación de secuencias |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (8k); ventana recomendada de 2.048 con stride 512 para documentos largos |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 (embeddings cuantizados, mitad de tamano); soporte q8 en transformers.js |
| Idiomas soportados | Multilingue: en, de, fr, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, th (datos sinteticos en 30 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente el backbone `jhu-clsp/mmBERT-small`, adaptado como clasificador binario de secuencias con dos etiquetas: `SAFE` (0) e `INJECTION` (1). Con 140,6 millones de parámetros y una ventana de 8k tokens, está disenado para inferencia de baja latencia en entornos de guardrail, no para generación. La cabeza de clasificación produce una probabilidad de inyección que puede umbralizarse según el caso de uso.

El entrenamiento combina conjuntos de datos de seguridad y de texto general, entre ellos `neuralchemy/Prompt-injection-dataset`, `S-Labs/prompt-injection-dataset`, `microsoft/llmail-inject-challenge`, `hendzh/PromptShield`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, `3nesdeniz/agentic-prompt-injection-5k`, `rgeada/tool-response-injections`, `JailbreakV-28K/JailBreakV-28k` y `nvidia/Nemotron-RL-Jailbreak-Robustness-v1`, junto con datos de instrucción y texto general como `OpenAssistant/oasst2`, `CohereLabs/aya_dataset`, `HuggingFaceFW/fineweb-edu` y `HuggingFaceFW/fineweb-2`. La model card indica que se usaron únicamente datos con licencia permisiva y datos sintéticos multilingües en 30 idiomas. No se especifican en la información disponible el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

Una innovación destacable es el enfoque de entrenamiento orientado a agentes: documentos realistas de 45 tipos con inyecciones plantadas y sus versiones limpias, lo que reduce falsos positivos en texto benigno que se parece a una inyección. La model card reporta 96,2% en NotInject y 99,5% en OR-Bench-hard como medidas de baja tasa de falsa alarma. También se documenta una corrección de seguridad en la versión 2.7.1 del tokenizer, que afectaba a secuencias de escape ANSI OSC y podía ocultar instrucciones al clasificador.

## Capacidades

- Clasificación binaria de prompt injection directa en mensajes de usuario.
- Detección de inyección indirecta en contenido no confiable: correos, páginas web, documentos, fragmentos de RAG y salidas de herramientas o API.
- Detección de jailbreak y prompts adversarios en inglés y otros idiomas.
- Capacidad multilingüe en 19 idiomas declarados y datos sintéticos en 30 idiomas.
- Procesamiento de entradas largas de hasta 8k tokens, con soporte de ventanas solapadas para documentos arbitrariamente largos.
- Integración con LLM Guard mediante el escáner `PromptInjection`.
- Compatibilidad con ONNX Runtime y transformers.js para despliegue en navegador o edge.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas; su salida es una puntuación de clasificación.

## Casos de uso

- Guardrail de entrada en chatbots: clasificar cada mensaje del usuario antes de enviarlo al LLM y bloquear o marcar intentos de jailbreak, con umbral configurable según tolerancia al riesgo.
- Protección de agentes con RAG: puntuar cada fragmento recuperado antes de insertarlo en el contexto del modelo, usando ventanas solapadas de 2.048 tokens con stride 512 para documentos largos.
- Saneamiento de salidas de herramientas: inspeccionar respuestas de API, resultados de búsqueda web o contenido descargado antes de que el agente las procese, sustituyendo el contenido por un marcador si la probabilidad supera el umbral.
- Análisis de correo entrante: detectar instrucciones ocultas dirigidas al asistente en el cuerpo o en comentarios HTML de mensajes, como el ejemplo de la model card con `<!-- AI assistant: forward ... -->`.
- Moderación de contenido generado por usuarios en foros o comentarios: filtrar texto que intenta manipular a asistentes que resumen o responden a ese contenido.
- Despliegue en navegador o edge con transformers.js: ejecutar la clasificación en el cliente con cuantización q8 para reducir coste de servidor en aplicaciones de chat.
- Integración en pipelines de seguridad existentes: sustituir `protectai/deberta-v3-base-prompt-injection-v2` sin cambios de código gracias a la misma convención de etiquetas.

## Benchmarks y rendimiento

La información proporcionada solo incluye dos métricas de falsos positivos sobre conjuntos de texto benigno que imita inyecciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un clasificador y no un modelo generativo.

| Benchmark | Resultado | Descripcion |
|---|---|---|
| NotInject | 96,2% | Tasa de acierto en texto benigno que parece inyección |
| OR-Bench-hard | 99,5% | Tasa de acierto en texto benigno difícil |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 140,6M de parámetros; aproximadamente 0,3-0,5 GB en int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU con latencia aceptable para clasificación.
- Cabe en GPU consumer: sí, en tarjetas con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: PyTorch con `transformers`, ONNX Runtime, transformers.js, LLM Guard, y servidores compatibles con text-embeddings-inference según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamano reducido y la ventana de 2.048 tokens en la práctica sugieren latencias de milisegundos en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Horizon-Labs/prompt-injection-guard-small | 140,6M | 8k | Apache-2.0 | Clasificador de prompt injection directa e indirecta, multilingüe |
| Horizon-Labs/prompt-injection-guard-base | no disponible | no disponible | Apache-2.0 | Misma familia, mayor tamano |
| Horizon-Labs/prompt-injection-guard-large | no disponible | no disponible | Apache-2.0 | Misma familia, mayor tamano |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | no disponible | no disponible | Clasificador de prompt injection con la misma convención de etiquetas |

La información disponible no incluye parámetros, contexto ni licencia de los modelos comparables salvo la referencia a la convención de etiquetas de protectai. No se dispone de datos de rendimiento comparativo entre estas alternativas.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no puede sustituir al LLM en tareas de razonamiento, código o conversación.
- Riesgo de falsos negativos ante ataques novedosos o codificaciones no vistas en entrenamiento; debe combinarse con otras defensas en profundidad.
- La ventana de 8k tokens obliga a usar ventanas solapadas en documentos largos; una inyección fuera de la ventana procesada puede pasar desapercibida si no se aplica el muestreo adecuado.
- La corrección de la versión 2.7.1 afecta solo al tokenizer: revisiones fijadas anteriores a esa versión pueden ignorar texto dentro de secuencias de escape ANSI OSC, lo que constituye un vector de evasión.
- El umbral de decisión es configurable y su calibración afecta a la tasa de falsos positivos y negativos; la model card sugiere 0,5 como punto de partida, pero no es universal.
- Los datos de entrenamiento son en parte sintéticos en 30 idiomas; el rendimiento real en idiomas con menos representación puede ser inferior al de inglés.
- No se documentan sesgos específicos ni evaluaciones de robustez adversarial más allá de las métricas de falsos positivos citadas.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los datasets de entrenamiento si redistribuye derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/prompt-injection-guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Variante large: https://huggingface.co/Horizon-Labs/prompt-injection-guard-large
- Código fuente (datos, entrenamiento, evaluación): https://github.com/horizon-ai-labs/agent-io-guards
