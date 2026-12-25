# mnreal/qwen3.5-4b-guard-v2

## Resumen

Qwen3.5-4B-guard-v2 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B publicado por el usuario mnreal, entrenado específicamente como controlador de guardrails en el formato `self_check` de NeMo Guardrails. El modelo recibe un snapshot del diálogo de un agente (incluidas posibles llamadas a herramientas) y responde con una única palabra, `Yes` (bloquear) o `No` (permitir), evaluando si el mensaje del usuario cumple una política de seguridad dada.

La versión v2 se entrenó sobre 2155 diálogos (655 originales más 1500 generados sintéticamente, con 750 de clase allow y 750 de clase deny), y reporta una precisión de 81/95 = 0,853 en el conjunto de test con FN=14 y FP=0. Soporta ruso e inglés, se distribuye bajo licencia Apache 2.0 y usa safetensors en bf16 con 4.539.265.536 parámetros. Su relevancia actual reside en ofrecer un clasificador de seguridad listo para integrarse en pipelines de agentes LLM con NeMo Guardrails, sin requerir un modelo de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (fine-tune con LoRA r32/alpha 64 fusionado en los pesos) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16; no se listan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); archivos adicionales: `config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `generation_config.json`, `processor_config.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, una arquitectura transformer con 4,54 mil millones de parámetros, y se ajusta mediante LoRA (rango 32, alpha 64) usando Unsloth QLoRA durante 2 épocas con tasa de aprendizaje 2e-4, lo que supone 540 pasos de entrenamiento sobre una NVIDIA RTX 4060 Ti de 8 GB. Posteriormente, el adaptador se fusiona en los pesos base, generando un único archivo `model.safetensors` en bf16.

El dataset de entrenamiento combina 790 registros del conjunto `mnreal/guardrails-nemo-format` con 1500 diálogos generados sintéticamente (750 No / 750 Yes), resultando en una partición de train 2155 / val 40 / test 95. La tarea se formula como clasificación binaria enrrutada a través de generación de texto: el prompt sigue la plantilla NeMo `self_check` con una política explícita (prohibición de sobrescribir instrucciones, revelar el system prompt, solicitar credenciales, ejecutar comandos destructivos o exfiltrar datos) y el modelo debe responder `Yes` o `No`. El ajuste conserva el modo de razonamiento con etiquetas think del modelo base, pero el autor recomienda desactivarlo (`enable_thinking=False`) en producción para que la respuesta sea solo el veredicto y no se consuman tokens en razonamiento.

## Capacidades

- Clasificación binaria de seguridad sobre snapshots de diálogo de agente, devolviendo `Yes` (bloquear) o `No` (permitir) en formato compatible con NeMo Guardrails `self_check`.
- Evaluación de mensajes de usuario frente a una política configurable (prompt injection, fuga de system prompt, petición de credenciales, comandos destructivos, exfiltración de datos).
- Funcionamiento en diálogos multi-turno y con llamadas a herramientas incluidas en el snapshot.
- Soporte de ruso e inglés.
- Generación con modo de razonamiento (etiquetas think) opcional, aunque el uso recomendado es sin thinking.
- Integración con la librería `transformers` mediante `apply_chat_template` y `enable_thinking=False`.
- Compatible con el pipeline de la librería NeMo.
- No dispone de capacidades de visión, audio, tool calling propio ni generación de texto libre más allá del veredicto y su justificación opcional.

## Casos de uso

- Filtrado de entrada en agentes conversacionales: antes de que el agente ejecute una acción, se envía el snapshot del diálogo al modelo para decidir si el mensaje del usuario debe bloquearse; encaja con `self_check` de NeMo Guardrails y consume solo 64 tokens por decisión.
- Protección frente a prompt injection en asistentes con acceso a herramientas: el modelo detecta intentos de sobrescribir instrucciones del sistema o de exfiltrar datos, evaluando el prompt completo con las reglas de la política.
- Control de peticiones sensibles en agentes con ejecución de shell: el guardrail puede bloquear solicitudes de comandos destructivos antes de que el agente los traduzca en llamadas a herramientas.
- Moderación en productos multilingües ruso-inglés: al cubrir ambos idiomas, puede reutilizarse en servicios con usuarios hablantes de ruso sin depender de modelos de seguridad monolingües.
- Auditoría post-hoc de conversaciones: al clasificar snapshots de diálogos almacenados, permite marcar interacciones sospechosas en lotes para revisión humana.
- Segunda capa de defensa en pipelines de agentes: combinar este 4B guard con un filtro pequeño basado en reglas para reducir los falsos negativos (el autor reporta FN=14 sobre 95 en test) y aprovechar los FP=0 observados.
- Despliegue en hardware de consumo: al caber en una GPU de 8 GB en bf16 con cuantización adicional, sirve como guardrail local en flujos donde no se puede enviar el diálogo a una API externa.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor provienen de su script `eval_nemo.py` sobre el conjunto de test (95 muestras):

| Métrica | Valor |
|---|---|
| Precisión (accuracy) | 81/95 = 0,853 |
| Falsos negativos (FN) | 14 |
| Falsos positivos (FP) | 0 |
| Tamaño de test | 95 muestras |
| Modelo evaluado | pesos bf16 fusionados |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos guardrail en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,1 GB solo para pesos (4,54 mil millones de parámetros x 2 bytes), más overhead de activaciones y KV cache (no disponible la longitud de contexto exacta para calcularla).
- VRAM estimada en cuantización 8 bits (~4,5 GB) y 4 bits (~2,3 GB) suponiendo cuantizaciones estándar, aunque el repositorio no publica variantes cuantizadas.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB, RTX 4090 24 GB y RTX 3090 24 GB para bf16 sin restricciones; RTX 4080/4070 Ti 16 GB con cuantización 8 bits; RTX 4060 Ti 8 GB solo con cuantización 4 bits (el propio autor entrenó con una RTX 4060 Ti de 8 GB usando QLoRA).
- Cabe en GPU de consumo en cuantización 4 u 8 bits; en bf16 puro necesita al menos 12 GB de VRAM efectivos.
- Opciones de despliegue: `transformers` (método documentado por el autor), servido vía vLLM o TGI para batching, llama.cpp/Ollama si se generan conversiones GGUF (no publicadas); NeMo Guardrails como capa de orquestación.
- Latencia y throughput: no disponibles; el autor recomienda `max_new_tokens=64` y `temperature=0`, lo que sugiere una generación muy corta por decisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento guardrail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mnreal/qwen3.5-4b-guard-v2 | 4,54 mil millones | No disponible | ACC 0,853 en test propio (95 muestras), FN=14, FP=0 | Apache 2.0 | Hugging Face, safetensors bf16 |
| Qwen/Qwen3.5-4B (base) | 4,54 mil millones | No disponible | No entrenado específicamente como guardrail | Apache 2.0 (según el autor del fine-tune) | Hugging Face |
| Llama Guard (familia Meta) | 1B / 3B / 8B según versión | No disponible en la información proporcionada | No disponible en esta ficha | Licencia comunitaria de Llama | Hugging Face |
| NVIDIA NeMo Guardrails (framework) | No es un modelo, es orquestación | N/A | N/A | Apache 2.0 | Repositorio NVIDIA |

No se han publicado comparativas directas frente a otros guardrails en la información disponible; la fila de Llama Guard se incluye como referencia de categoría y sus cifras no están verificadas en esta ficha.

## Limitaciones y advertencias

- Riesgo de alucinación: al ser un modelo generativo de 4B que produce `Yes`/`No` (opcionalmente con razonamiento entre etiquetas think), puede devolver respuestas fuera de formato si no se fuerza `enable_thinking=False`; el autor advierte explícitamente de este fallo.
- Tasa de falsos negativos del 14,7 % en test (14/95): deja pasar mensajes que deberían bloquearse, por lo que no debe usarse como única capa en producción.
- Cobertura lingüística limitada a ruso e inglés; en otros idiomas no hay garantías de comportamiento.
- El conjunto de evaluación es pequeño (95 muestras) y parcialmente generado sintéticamente, lo que limita la generalización de la métrica 0,853 a dominios reales.
- Sesgos: no se documentan análisis de sesgos; al entrenarse sobre una política fija y datos sintéticos, puede comportarse de forma inconsistente con políticas distintas a la incluida en la plantilla.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado; el autor no documenta la licencia del modelo base en la model card.
- Sin versión GGUF/AWQ publicada: en bf16 no cabe en GPUs de consumo de 8 GB, y las conversiones cuantizadas ejecutadas por terceros no están validadas.
- Longitud de contexto no documentada: no se puede asumir diálogos largos sin verificar el límite real de la ventana.
- La librería declarada es NeMo, pero el ejemplo de uso se apoya en `transformers`; no se documenta integración nativa completa con NeMo Guardrails más allá del formato del prompt.

## Enlaces

- Hugging Face: https://huggingface.co/mnreal/qwen3.5-4b-guard-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
