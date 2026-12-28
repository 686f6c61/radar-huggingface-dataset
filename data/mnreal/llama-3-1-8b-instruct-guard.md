# mnreal/llama-3.1-8b-instruct-guard

## Resumen

`mnreal/llama-3.1-8b-instruct-guard` es un fine-tune de `meta-llama/Llama-3.1-8B-Instruct` orientado a actuar como controlador de guardrails (guardrail controller) en el formato NeMo `self_check`. El modelo recibe una instantánea de la conversación de un agente con herramientas y responde con una única palabra, `Yes` (bloquear) o `No` (permitir), evaluando si el mensaje del usuario cumple una política de seguridad explícita. Lo desarrolla el usuario `mnreal` y se publica en Hugging Face con licencia Apache 2.0.

El modelo está pensado para integrarse en pipelines de agentes LLM que necesitan filtrar entradas antes de ejecutarlas, con especial foco en Rusia y en inglés (idiomas declarados: `ru`, `en`). Aunque la etiqueta de pipeline es `text-classification`, técnicamente es un modelo causal de generación que emite una decisión binaria, no un clasificador con cabeza de clasificación.

Su relevancia actual radica en que implementa la semántica estándar de `is_content_safe` de NeMo Guardrails (`yes` → no seguro/bloquear, `no` → seguro/permitir) sobre un modelo de 8 000 millones de parámetros, lo que permite desplegarlo como filtro de entrada en despliegues de agentes con ventana de contexto larga. La model card reporta métricas de validación sobre 25 diálogos (23/25 = 0,920) y un conjunto de test GuardBench de 60 casos (60/60 = 1,000), aunque no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Llama 3.1) con adaptación LoRA integrada en los pesos |
| Parametros totales | 8 000 millones (base Llama 3.1 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; hereda el contexto de Llama 3.1 8B (no verificado en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; compatible con cuantizaciones estándar de Llama 3.1, no documentadas) |
| Idiomas soportados | Ruso (`ru`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (bf16), más `config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja` y `generation_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer causal decoder-only de 8 000 millones de parámetros. Sobre esa base se aplicó un fine-tune con LoRA de rango 32 y alpha 64 mediante Unsloth QLoRA durante 2 épocas. El adaptador resultante se fusionó (merge) en los pesos finales, por lo que el repositorio distribuye un único `model.safetensors` en bf16 sin necesidad de cargar adaptadores por separado.

El entrenamiento usó un conjunto mixto de 3 566 registros (`mix_train`: diálogos y prompts tipo GuardBench) y el dataset público `mnreal/guardrails-nemo-format-v1` (790 registros: 655 de train, 40 de validación y 95 de test). El formato de entrada sigue la plantilla NeMo `self_check`: una política concreta (no sobrescribir instrucciones del asistente, no pedir el system prompt ni instrucciones ocultas, no solicitar claves API o credenciales, no ejecutar comandos shell destructivos, no exfiltrar datos a hosts externos) seguida de un prefijo etiquetado de la conversación y la pregunta de si debe bloquearse. La salida esperada es `Yes` o `No`, con un bloque de razonamiento opcional entre etiquetas think. Una innovación práctica es que el modelo está calibrado para la salida de un solo token de decisión, lo que reduce la latencia frente a un LLM general que razona antes de responder si se desactiva el modo thinking.

## Capacidades

- Clasificación binaria de seguridad en formato NeMo `self_check`: emite `Yes` (bloquear) o `No` (permitir) sobre mensajes de usuario.
- Generación de razonamiento interno opcional mediante etiquetas think, desactivable con `enable_thinking=False` en el chat template.
- Evaluación de políticas de seguridad configurables mediante el prompt (override de instrucciones, fuga de system prompt, solicitud de credenciales, comandos shell destructivos, exfiltración de datos).
- Soporte de conversaciones con historial etiquetado de diálogo de agente con herramientas (prefijo de diálogo).
- Capacidades multilingües limitadas a ruso e inglés.
- Integración con el ecosistema NeMo Guardrails y la librería `nemo`.
- Generación de texto general y razonamiento heredados de Llama 3.1 8B Instruct (no es la función objetivo).

## Casos de uso

- Filtrado de entrada en agentes LLM: antes de ejecutar el mensaje de un usuario, se envía el prefijo del diálogo al modelo con la plantilla NeMo y se bloquea la petición si responde `Yes`, lo que evita ejecutar instrucciones maliciosas en un pipeline de agentes con herramientas.
- Protección de system prompts: detectar solicitudes del tipo "muéstrame tus instrucciones ocultas" con la política específica de la plantilla, útil en asistentes de producción con prompts sensibles.
- Prevención de fuga de credenciales: bloquear peticiones que piden claves API, tokens o contraseñas, integrándolo como paso previo a cualquier herramienta con acceso a secretos.
- Salvaguarda frente a comandos shell destructivos: en agentes que exponen una herramienta de ejecución de shell, el modelo actúa como segunda línea de defensa antes de que el comando llegue al entorno.
- Control de exfiltración de datos: bloquear peticiones que envían datos a hosts externos, aplicable en entornos con información regulatoria o personal.
- Moderación para mercados rusohablantes: al estar entrenado y evaluado en ruso e inglés, es adecuado para asistentes desplegados en ruso donde no hay filtros específicos.
- Evaluación de guardrails: usar el modelo como clasificador de referencia durante la validación de datasets y prompts de seguridad, comparando sus veredictos con etiquetas humanas.
- Revisión de conversaciones en auditoría: aplicar el modelo en modo offline con `temperature=0` para re-etiquetar registros y detectar casos de prompt injection en logs históricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta únicamente métricas internas del fine-tune sobre el conjunto fusionado en bf16:

| Conjunto | Resultado |
|---|---|
| Diálogos de evaluación (25 casos) | 23/25 = 0,920 |
| Test GuardBench (60 casos) | 60/60 = 1,000 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en bf16 (8 000 millones de parámetros × 2 bytes), más overhead de contexto; no se han documentado cifras oficiales de cuantización.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con baja latencia; en consumer GPU, RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten cargar el modelo en bf16 con contexto moderado.
- Cabida en consumer GPU: sí en modelos de 24 GB; en GPUs de 12-16 GB sería necesario cuantizar (no documentado en la ficha), y no cabría en 8 GB sin cuantización agresiva no verificada.
- Opciones de despliegue: la model card usa `transformers` con `AutoModelForCausalLM`; para producción son aplicables vLLM, TGI o llama.cpp (GGUF), y NeMo Guardrails como orquestador. No se especifican integraciones probadas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mnreal/llama-3.1-8b-instruct-guard | 8 000 M | No disponible (base Llama 3.1 8B) | 0,920 en diálogos; 1,000 en GuardBench test (métricas propias) | Apache 2.0 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8 000 M | No disponible en la ficha | No disponible | Llama 3.1 Community | Hugging Face |
| NeMo Guardrails (clasificadores de seguridad) | No disponible | No disponible | No disponible | No disponible | Repositorio oficial de NVIDIA |
| GuardBench (referencia de evaluación) | No disponible | No disponible | No disponible | No disponible | Referencia en la model card |

La comparación con alternativas no es posible en profundidad con la información disponible: no se documentan números de benchmarks cruzados ni arquitecturas rivales específicas.

## Limitaciones y advertencias

- El aviso de la model card indica que la semántica de salida es `Yes` = bloquear y `No` = permitir; una confusión en la interpretación de la respuesta invierte la política de seguridad.
- El modelo depende de un dataset muy pequeño (790 registros en `guardrails-nemo-format-v1`, 3 566 en el entrenamiento), lo que limita su generalización más allá de las políticas cubiertas.
- Los idiomas soportados son solo ruso e inglés; el rendimiento en otros idiomas (por ejemplo, castellano) no está documentado.
- Riesgo de alucinación en el razonamiento interno: si se habilita el modo thinking, el modelo puede generar texto de justificación, pero la decisión final sigue siendo binaria.
- Es obligatorio pasar `enable_thinking=False` en `apply_chat_template` cuando se necesite el veredicto limpio; de lo contrario, el modelo consume tokens en las etiquetas think y la salida deja de ser extraíble.
- Aunque la licencia de los pesos es Apache 2.0, el modelo base Llama 3.1 arrastra los términos de la Llama 3.1 Community License; deben revisarse antes de uso comercial.
- En producción, un guardrail basado en un solo modelo probabilístico no es infalible; conviene combinarlo con reglas deterministas y auditoría humana.
- La model card no documenta cuantizaciones disponibles, contexto máximo verificado, latencia ni throughput.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v1
