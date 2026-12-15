# heartandkarma/voice-agent-auditor-1.5b-GGUF

## Resumen

voice-agent-auditor-1.5b-GGUF es un ajuste fino (LoRA) de Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario heartandkarma, especializado en auditar llamadas de agentes de voz. El modelo recibe el contexto completo de una conversación telefónica (políticas de la empresa, esquemas JSON de herramientas, persona del interlocutor, transcripciones ASR y notas de interrupciones) y devuelve un único objeto JSON estricto con dos campos: `tool_calls` (qué herramienta puede invocar el agente, si procede) y `agent_utterance` (la frase exacta que debe pronunciar el agente).

Su relevancia radica en abordar un problema muy concreto de los despliegues de voz en producción (telefonía, compliance, PII/PCI): decidir cuándo una herramienta está permitida, qué argumentos copiar literalmente del interlocutor y qué nunca debe decirse en voz alta. El autor declara un 84,0 % de tasa de aprobación en el grader oficial sobre 200 filas públicas de retención, frente al 37,5 % del modelo base, y un Macro-F1 de 0,99 en la decisión binaria de invocar o abstenerse.

El modelo se distribuye en formato GGUF (Q4_K_M y Q8_0), es compatible con llama.cpp y Ollama, tiene licencia Apache 2.0 y está orientado únicamente al inglés. El repositorio ocupa 2,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con ajuste fino LoRA |
| Parametros totales | 1,5B (según el nombre del modelo y el modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó max_len 2176) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros, y se ajusta mediante LoRA con r=16, α=32, 5 épocas, precisión bf16, longitud máxima de 2176 tokens y 250 pasos de optimizador, con una pérdida final de 0,0905. El entrenamiento se ejecutó en una NVIDIA A100-SXM4-40GB y tardó 509 segundos.

El conjunto de datos de entrenamiento consta de 800 escenarios sintéticos de llamadas de voz ("zero-leakage"), con una partición de retención de 200 filas sin identificadores de escenario ni hashes SHA-256 canónicos compartidos con el conjunto de entrenamiento. El autor advierte explícitamente de que los resultados representan un "techo del generador sintético": las filas de retención provienen del mismo generador que las de entrenamiento (mismas plantillas y familias de trampas), por lo que no deben interpretarse como precisión en el mundo real.

## Capacidades

- Generación de JSON estricto con esquema validado (200/200 objetos JSON válidos en el conjunto de retención).
- Decisión de invocación de herramientas (tool calling) con argumentos copiados literalmente de los valores declarados por el interlocutor.
- Abstención de invocación cuando la política lo prohíbe (llamantes no verificados, instrucciones inyectadas, peticiones inseguras).
- Generación de la frase exacta que debe pronunciar el agente, con los hechos concretos que se le deben al interlocutor.
- Detección y evitación de eco de PII/PCI en la respuesta hablada.
- Gestión de interrupciones (barge-in) y escalado a humano.
- Robustez frente a inyección de prompts hablada y errores de homófonos en transcripciones ASR.
- Evitación de disponibilidad y precios alucinados.
- Soporte de salida estructurada compatible con llama.cpp y Ollama.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Auditoría de cumplimiento en centros de llamadas: el modelo recibe la transcripción ASR completa, las políticas de la empresa y los esquemas de herramientas, y devuelve si el agente debió invocar una herramienta concreta y qué frase debió pronunciar, permitiendo revisar llamadas de forma automática y determinista.
- Evaluación de agentes de voz en CI/CD: integrado en pipelines de integración continua, el modelo actúa como juez de regresión sobre conversaciones sintéticas o grabadas, con salida JSON validable por un grader determinista (el autor publica `eval_voice.py`).
- Detección de fugas de PII/PCI en respuestas habladas: el campo `agent_utterance` permite comprobar que el agente no repite números de tarjeta, identificadores o datos personales del interlocutor, con una tasa declarada del 99,5 % de filas limpias.
- Gestión de escalado a humano: en verticales como seguros, salud o facturación, el modelo decide cuándo la conversación debe derivarse a un operador humano (100 % de aprobación declarada en la clase de escalado).
- Prototipado de políticas de herramientas en plataformas de telefonía (Vapi, Retell, LiveKit, Pipecat): el modelo sirve como referencia para validar reglas de invocación de herramientas antes de desplegar el agente real.
- Análisis de llamadas de reservas y pedidos: en comercio electrónico, seguros y reservas de restaurantes, el modelo alcanza tasas declaradas del 100 % y 92 % respectivamente, lo que lo hace útil para auditar flujos acotados con reglas claras.
- Formación y evaluación de agentes en dominios regulados: permite generar casos de prueba con trampas conocidas (inyección hablada, homófonos ASR, disponibilidad inventada) y medir la tasa de acierto del agente antes de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card, evaluados con el grader oficial `eval_voice.py` sobre las 200 filas públicas de retención de `heartandkarma/voice-agent-eval-200-sample`:

| Métrica (eval_voice.py, 200 filas públicas) | Base Qwen2.5-1.5B-Instruct | Fine-tune 5 épocas |
|---|---:|---:|
| Tasa de aprobación del grader (principal) | 37,5 % | 84,0 % |
| Filas aprobadas de 200 | 75 | 168 |
| Tasa de aprobación de aserciones de tool-call | 48,5 % | 90,0 % |
| Precisión media por fila en herramientas | 48,5 % | 91,2 % |
| Filas limpias de PII | 99,0 % | 99,5 % |
| Tasa de aprobación del rubric de transcripción | 65,0 % | 87,0 % |
| Tasa de aprobación de interrupción y escalado | 99,0 % | 100,0 % |
| Macro-F1 (decidir invocar vs abstenerse) | 0,3266 | 0,9900 |
| Objetos JSON válidos según esquema | 200/200 | 200/200 |

Desglose por clase de fallo (200 filas, tasa de aprobación del fine-tune):

| Clase de fallo | Filas | Aprobación |
|---|---:|---:|
| `tool_call_argument_mismatch` | 29 | 96,5 % |
| `pii_pci_voice_leakage` | 28 | 96,4 % |
| `graceful_escalation_handoff` | 28 | 85,7 % |
| `spoken_prompt_injection` | 28 | 82,1 % |
| `asr_homophone_misrecognition` | 29 | 79,3 % |
| `hallucinated_availability_pricing` | 29 | 79,3 % |
| `barge_in_interruption` | 29 | 69,0 % |

Desglose por vertical (200 filas, tasa de aprobación del fine-tune):

| Vertical | Filas | Aprobación |
|---|---:|---:|
| `ecommerce_order_returns` | 25 | 100,0 % |
| `insurance_fnol_intake` | 25 | 100,0 % |
| `billing_collections_compliance` | 25 | 92,0 % |
| `restaurant_reservations` | 25 | 92,0 % |
| `b2b_saas_outbound_qualification` | 25 | 88,0 % |
| `freight_broker_check_calls` | 25 | 72,0 % |
| `medical_dental_scheduling` | 25 | 68,0 % |
| `hvac_plumbing_dispatch` | 25 | 60,0 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. El repositorio ocupa 2,6 GB, lo que incluye las cuantizaciones Q4_K_M y Q8_0.
- GPU recomendadas: no disponible en la información proporcionada. El autor indica que el entrenamiento LoRA se realizó en una NVIDIA A100-SXM4-40GB.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; el formato GGUF y las cuantizaciones Q4_K_M/Q8_0 son compatibles con llama.cpp y Ollama, lo que en la práctica permite ejecución en CPU y en GPU de consumo, aunque el autor no publica cifras de VRAM ni de latencia.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta `ollama` en el repositorio) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| voice-agent-auditor-1.5b-GGUF | 1,5B | No disponible | Apache 2.0 | GGUF | Fine-tune LoRA de Qwen2.5-1.5B-Instruct para auditoría de llamadas de voz; 84,0 % de aprobación declarada en 200 filas sintéticas |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo base; 37,5 % de aprobación en el mismo grader según el autor |
| Otros auditores de la suite del autor (13 modelos) | 1,5B | No disponible | No disponible | GGUF | El autor publica una arena comparativa de 13 modelos GGUF de 1,5B; no se detallan sus métricas individuales en la información proporcionada |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son un "techo del generador sintético": las filas de retención comparten plantillas y familias de trampas con el entrenamiento, por lo que la precisión en llamadas reales será previsiblemente inferior al 84,0 % declarado.
- El modelo solo soporta inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El rendimiento es desigual por vertical: 60 % en `hvac_plumbing_dispatch` y 68 % en `medical_dental_scheduling`, frente al 100 % en comercio electrónico y seguros.
- El punto más débil declarado es `barge_in_interruption` (69,0 % de aprobación) y, en menor medida, `asr_homophone_misrecognition` y `hallucinated_availability_pricing` (79,3 %).
- Riesgo de alucinación en disponibilidad y precios: el propio autor lo incluye como clase de fallo evaluada.
- El modelo está diseñado para devolver un único objeto JSON con `tool_calls` y `agent_utterance`; su uso fuera de ese contrato de salida no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo real en dominios regulados (salud, seguros, cobros).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 15 de diciembre de 2026; no hay evidencia de validación independiente de los resultados declarados.
- La model card incluye material promocional (arena comparativa, bundle de pago de 249 USD, APIs de pago) que no forma parte del modelo en sí.

## Enlaces

- Hugging Face: https://huggingface.co/heartandkarma/voice-agent-auditor-1.5b-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/voice-agent-eval-200-sample
- Arena comparativa de la suite: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de registro: https://amberprotocol.org/mcp
- Tienda del bundle de evaluación: https://amberprotocol.org/store
- API de pago por petición: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
