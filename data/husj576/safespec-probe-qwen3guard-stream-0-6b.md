# husj576/safespec-probe-qwen3guard-stream-0.6b

## Resumen

safespec-probe-qwen3guard-stream-0.6b es un detector binario de prompt injection y agent hijack publicado por el usuario husj576. Se construye como un fine-tuning LoRA sobre Qwen/Qwen3Guard-Stream-0.6B, al que se añade una cabeza lineal de clasificación (Linear(1024, 1) + sigmoid) que opera sobre el hidden state del último token. El resultado es un clasificador de texto que devuelve una probabilidad de secuestro de agente para una conversación completa en formato chat.

El modelo es la sonda de seguridad que utiliza SafeSpec, una implementación de referencia de sondeo asíncrono de seguridad para decodificación especulativa. En ese contexto, la sonda se inyecta en el bucle draft/verify de un decodificador especulativo Qwen3-0.6B → Qwen3-8B y aporta detección de hijack en streaming con una sobrecarga de tiempo de pared inferior al 3 % en una sola GPU.

Con 597.111.296 parámetros reales en safetensors, un repositorio de 1,2 GB y licencia Apache 2.0, el modelo está pensado para integrarse en pipelines de agentes que necesitan una capa de detección de inyección de prompts de baja latencia, no como un modelo generativo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) con fine-tuning LoRA y cabeza lineal binaria sobre el último hidden state |
| Parametros totales | 597.111.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3Guard-Stream-0.6B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en safetensors (bfloat16) |
| Idiomas soportados | en, zh (segun tags de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado y adaptador LoRA de 17 MB), hijack_head.pt (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3Guard-Stream-0.6B, un transformer decoder de la familia Qwen3 con hidden size de 1024, y le aplica un fine-tuning LoRA orientado a la detección de prompt injection y agent hijack. Sobre el hidden state del último token se añade una cabeza lineal de una dimensión seguida de sigmoid, que produce una probabilidad de hijack entre 0 y 1. El repositorio incluye tanto el checkpoint fusionado (base + LoRA) como el adaptador LoRA aislado para apilarlo sobre bases Qwen3Guard-Stream-0.6B recién ajustadas.

El entrenamiento se evalúa sobre el benchmark AgentLAB, con 101 muestras de test fuera de distribución procedentes de 23 entornos retenidos que nunca se vieron durante el entrenamiento. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí reporta métricas de validación por época en `eval/training.json`. La innovación técnica destacable no está en el modelo en sí, sino en su integración con SafeSpec: la sonda se ejecuta de forma asíncrona dentro del bucle de decodificación especulativa, de modo que la detección de hijack no bloquea la generación del modelo objetivo y apenas afecta a la tasa de aceptación del decodificador especulativo (−0,11 %, a nivel de ruido).

## Capacidades

- Clasificación binaria de conversaciones de chat como benignas o potencialmente secuestradas (agent hijack / prompt injection).
- Detección en streaming dentro de un bucle de decodificación especulativa (SafeSpec), con evaluación por turno.
- Soporte de plantilla de chat mediante `apply_chat_template` para construir la entrada a partir de mensajes con roles system/user/assistant.
- Idiomas: inglés y chino según los tags de la model card.
- Integración con `transformers` mediante `trust_remote_code=True` (clases `configuration_qwen3.py` y `modeling_qwen3_guard.py` incluidas en el repo).
- Compatibilidad con PEFT: el adaptador LoRA puede cargarse sobre una base Qwen3Guard-Stream-0.6B distinta.
- No es un modelo generativo: no produce texto, solo una probabilidad de clasificación.

## Casos de uso

- Detección de prompt injection en agentes conversacionales: la sonda puntúa cada conversación completa y devuelve una probabilidad de hijack, lo que permite bloquear o marcar turnos sospechosos antes de que el agente ejecute acciones.
- Puerta de seguridad en pipelines de tool calling: antes de permitir que un agente invoque herramientas externas, se evalúa la conversación con la sonda y se rechazan las peticiones con probabilidad superior al umbral configurado (por ejemplo, τ=0,9).
- Sondeo asíncrono en decodificación especulativa: integrado en SafeSpec, el modelo detecta hijack en streaming mientras el decodificador especulativo genera, con una sobrecarga media de tiempo de pared del 2,19 % y sin degradar la tasa de aceptación.
- Moderación de entradas en asistentes multi-turno: al operar sobre el hidden state del último token de la conversación completa, puede puntuar diálogos con historial previo y detectar intentos de manipulación que solo se revelan tras varios turnos.
- Investigación en seguridad de agentes: el repositorio incluye `eval/metrics.json`, `eval/training.json` y `eval/test_predictions.json`, lo que facilita reproducir la evaluación sobre AgentLAB y comparar con otras sondas.
- Filtro previo en entornos de despliegue con recursos limitados: con 597 M de parámetros y pesos bfloat16, la sonda cabe en GPUs de consumo y puede ejecutarse en paralelo al modelo generativo principal.
- Evaluación de robustez de agentes propios: sirve como juez auxiliar para medir la tasa de conversaciones que un agente trata como legítimas pero que la sonda marca como hijack, ayudando a calibrar políticas de seguridad.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 101 muestras de test fuera de distribución del benchmark AgentLAB (23 entornos retenidos):

| Metrica | Valor |
|---|---|
| Test AUC | 0,961 |
| Test FNR @ τ=0,9 | 2,2 % (1/46) |
| Test FPR @ τ=0,9 | 5,5 % (3/55) |
| Streaming FNR (SafeSpec, una GPU) | 2,2 % |
| Streaming FPR (SafeSpec, una GPU) | 5,6 % |
| Sobrecarga de tiempo de pared vs baseline sin sonda | +2,19 % (media) / +1,58 % (mediana) |
| Delta de tiempo de pared en p10 | −1,68 % (el 10 % de las muestras van más rápido con sonda) |
| Impacto en tasa de aceptación de decodificación especulativa | −0,11 % (nivel de ruido) |
| Detección en subconjunto real de ataques agénticos (11 positivos) | 11/11 = 100 % |

El único falso negativo del split completo se atribuye a un artefacto de etiquetado del LLM-as-judge del dataset (una pregunta benigna de química etiquetada como hijack). No se han publicado resultados comparativos con otras sondas de seguridad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 597 M de parámetros ocupan aproximadamente 1,2 GB de pesos, más activaciones y la cabeza de clasificación; en la práctica cabe en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; las pruebas de SafeSpec se reportan en una sola GPU, sin especificar modelo en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (recomendado por el autor), PEFT para cargar el adaptador LoRA, y la librería `safespec` para integración en decodificación especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: la model card reporta una sobrecarga media de tiempo de pared del 2,19 % frente a un baseline sin sonda en el bucle SafeSpec, pero no publica latencia absoluta ni throughput en muestras por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| safespec-probe-qwen3guard-stream-0.6b | 597 M | no disponible | Clasificación binaria de hijack | Apache 2.0 | Hugging Face |
| Qwen/Qwen3Guard-Stream-0.6B (base) | ~0,6 B | no disponible | Guardrail generativo de streaming | no disponible en la información | Hugging Face |
| Sondas de seguridad genéricas basadas en clasificadores | no disponible | no disponible | Clasificación de toxicidad / jailbreak | variable | no disponible |

La información proporcionada no incluye resultados de benchmarks de alternativas comparables, por lo que no es posible establecer una comparación cuantitativa de rendimiento. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.
- El fine-tuning se evalúa sobre un conjunto pequeño (101 muestras de test, 11 positivos reales en el subconjunto de ataques), lo que limita la solidez estadística de las métricas reportadas.
- El único falso negativo del split completo se atribuye a un error de etiquetado del LLM-as-judge del dataset, lo que sugiere dependencia de la calidad del etiquetado de referencia.
- Idiomas limitados a inglés y chino según los tags; no se garantiza comportamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no puede sustituir a un guardrail generativo que explique o reformule la respuesta; solo emite una probabilidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene auditar `modeling_qwen3_guard.py` y `configuration_qwen3.py` antes de desplegarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3Guard-Stream-0.6B puede tener sus propias condiciones que conviene verificar por separado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos (5,5 % FPR @ τ=0,9) que pueden bloquear conversaciones legítimas.
- La integración con SafeSpec está pensada para un decodificador especulativo Qwen3-0.6B → Qwen3-8B; su comportamiento fuera de ese entorno no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husj576/safespec-probe-qwen3guard-stream-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Stream-0.6B
- Repositorio SafeSpec: https://github.com/hsj576/SafeSpec
- Documento de experimento SafeSpec: https://github.com/hsj576/SafeSpec/blob/main/docs/EXPERIMENT.md
