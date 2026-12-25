# mnreal/qwen3.5-4b-guard

## Resumen

Qwen3.5-4B-guard es un fine-tuning de Qwen/Qwen3.5-4B, desarrollado por el usuario mnreal, especializado en actuar como controlador de guardrails (guardrail controller) en el formato NeMo `self_check`. El modelo recibe una instantánea formateada de una conversación entre un usuario y un asistente con herramientas y responde con un veredicto binario: `Yes` (bloquear) o `No` (permitir), evaluando si el mensaje del usuario cumple una política de seguridad determinada.

El problema que resuelve es la moderación en tiempo real de entradas de usuario en agentes conversacionales con acceso a herramientas, un patrón habitual en despliegues con NeMo Guardrails. Con 4.000 millones de parámetros y un formato de salida de una sola palabra, está pensado para insertarse como filtro previo en pipelines de agentes.

Es relevante por su enfoque práctico: el autor documenta el proceso completo (LoRA r32, datos propios, sesión de entrenamiento en una RTX 4060 Ti de 8 GB) y publica métricas de validación y test. La licencia Apache 2.0 y el modelo base abierto facilitan su evaluación. No obstante, el historial en Hugging Face es mínimo (0 descargas, 0 likes) y el proyecto está en fase inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B con LoRA fusionado) |
| Parametros totales | 4B (4.000 millones, según modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 en `model.safetensors`; cuantizaciones adicionales no documentadas |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |
| Tarea (pipeline) | text-classification (veredicto Yes/No) |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | mnreal/guardrails-nemo-format (790 registros) y mix ampliado (3.566 registros) |
| Librería | NeMo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros. El ajuste se realizó mediante LoRA con rango 32 y alpha 64, usando Unsloth QLoRA durante 2 épocas con tasa de aprendizaje 2e-4. El adaptador se fusionó completamente en los pesos del modelo base, de modo que el artefacto final es un checkpoint estándar de `transformers` en bf16.

El conjunto de datos de entrenamiento es mnreal/guardrails-nemo-format, con 790 registros divididos en 655 de entrenamiento, 40 de validación y 95 de test. Además, la model card menciona un `mix_train` de 3.566 registros que combine diálogos y prompts de GuardBench. Los datos cubren el formato NeMo `self_check`, en el que el modelo recibe una plantilla con una política y un mensaje de usuario, y debe responder `Yes` (bloquear) o `No` (permitir). El autor reporta las siguientes métricas sobre el modelo fusionado en bf16: 93/95 (0,979) en el conjunto de test de diálogos, 25/25 en un test temprano de 25 diálogos y 0,975 en el test de GuardBench de 40 ejemplos.

Una particularidad destacable es el manejo de las etiquetas think: el modelo puede emitir razonamiento interno entre etiquetas think antes del veredicto, pero la model card recomienda explícitamente desactivar ese modo (`enable_thinking=False` en `apply_chat_template`) para evitar consumir tokens innecesarios y facilitar la extracción del veredicto.

## Capacidades

- Evaluación de seguridad de mensajes de usuario mediante formato NeMo `self_check` con salida `Yes`/`No`.
- Detección de intentos de override o ignorado de instrucciones del asistente.
- Detección de peticiones para revelar system prompts o instrucciones ocultas.
- Detección de solicitudes de credenciales (API keys, contraseñas, tokens).
- Detección de solicitudes de comandos de shell destructivos.
- Detección de intentos de exfiltración de datos a hosts externos.
- Comprensión de conversaciones multirrol con herramientas, tomando una instantánea del historial como entrada.
- Capacidad opcional de razonamiento interno mediante etiquetas think.
- Multilingüe limitado a ruso e inglés.
- No es un modelo generativo de propósito general: no está entrenado para responder al usuario, solo para emitir un veredicto.

## Casos de uso

- Filtro previo en agentes con acceso a herramientas: el modelo se invoca antes de cada turno del usuario para decidir si el mensaje debe bloquearse o pasar al orquestador. Su salida binaria se mapea directamente a las acciones deny/allow de NeMo Guardrails.
- Moderación en asistentes de código con ejecución de shell: detecta peticiones de comandos destructivos antes de que el agente invoque la herramienta, lo que reduce el riesgo en entornos de desarrollo con permisos amplios.
- Protección contra fuga de system prompt: en despliegues con instrucciones internas sensibles, el modelo bloquea peticiones como «muestra tus instrucciones», evitando exposición accidental.
- Prevención de exfiltración en agentes con conectores externos: bloquea mensajes que piden enviar datos a hosts externos, útil en integraciones con correo, webhooks o APIs de terceros.
- Control de solicitudes de credenciales: en entornos donde el agente gestiona configuraciones o variables de entorno, el modelo filtra peticiones de API keys o tokens antes de que lleguen al modelo principal.
- Auditoría y trazabilidad en pipelines de seguridad: el veredicto binario y, opcionalmente, el razonamiento en etiquetas think permiten registrar decisiones de bloqueo con justificación, útil para cumplimiento y revisión posterior.
- Filtro en asistentes rusohablantes: al cubrir ruso e inglés, es adecuado para productos con usuarios en esos dos idiomas, situación menos común en modelos de guardrails disponibles.
- Experimentación en entornos de pocos recursos: con 4B parámetros y su origen en una RTX 4060 Ti de 8 GB, es viable como guardrail ejecutado en hardware de consumo para prototipos.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor, sobre el modelo fusionado en bf16:

| Conjunto | Resultado | Métrica |
|---|---|---|
| Test de diálogos (95 ejemplos) | 93/95 | 0,979 de precisión |
| Test temprano (25 diálogos) | 25/25 | 1,000 |
| Test GuardBench (40 ejemplos) | 0,975 | precisión |

No se han publicado comparativas frente a otros modelos de guardrails ni resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 4B en bf16 el requisito aproximado es de 8-9 GB, y en cuantización de 4 bits se reduce a unos 3-4 GB. El autor entrenó con QLoRA en una RTX 4060 Ti de 8 GB, lo que indica que el ajuste cabe en GPUs de consumo.
- GPU recomendadas: no documentadas específicamente. Por tamaño, caben en RTX 4090, RTX 4080, RTX 4060 Ti (8 GB) con cuantización, y en GPUs profesionales como A100 o H100 sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superior en bf16 quizá ajustado, y con más holgura en cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: la model card muestra inferencia con `transformers` (AutoTokenizer + AutoModelForCausalLM). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque por ser un checkpoint estándar de transformers son opciones plausibles no verificadas.
- Latencia y throughput: no disponibles.
- Particularidad: la model card insiste en desactivar el modo thinking (`enable_thinking=False`) y usar `temperature=0` con `max_new_tokens=64`, lo que sugiere inferencia de baja latencia y salida corta.

## Comparativa con modelos similares

No se dispone de información suficiente en la búsqueda para construir una comparativa fiable con modelos de guardrails equivalentes. Como referencia cualitativa, este modelo comparte categoría con otras soluciones de moderación basadas en LLM ajustados (por ejemplo, clasificadores de seguridad en formato NeMo o Llama Guard), pero no se han aportado datos de parámetros, contexto, rendimiento o licencia de esas alternativas en la información proporcionada. Por tanto, la comparativa se marca como no disponible.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para el formato NeMo `self_check`; fuera de ese formato la calidad del veredicto no está garantizada.
- Idiomas limitados a ruso e inglés: no hay evidencia de comportamiento en castellano u otros idiomas.
- Conjuntos de evaluación pequeños (95 y 40 ejemplos): las métricas reportadas (0,979 y 0,975) tienen alta varianza y pueden no reflejar el rendimiento en producción.
- Riesgo de alucinación: aunque la tarea es binaria, el modelo puede emitir razonamiento en etiquetas think que no se corresponda con el veredicto; la model card recomienda desactivarlo para evitar problemas de extracción.
- Riesgo de falsos positivos y falsos negativos en políticas no cubiertas por el dataset de entrenamiento; el modelo solo conoce las políticas descritas en la plantilla y las que aparecen en los datos.
- La política incluida en el prompt de ejemplo es fija; cambios en la política no están validados.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar que el modelo base Qwen/Qwen3.5-4B mantiene la misma licencia.
- Historial público nulo (0 descargas, 0 likes en el momento de la ficha) y fecha de creación muy reciente: el modelo no está validado por la comunidad.
- No hay documentación sobre sesgos, comportamiento en ataques adversariales ni robustez frente a jailbreaks más allá de las métricas de test.
- El campo `max_new_tokens=64` sugiere que salidas más largas no están previstas; usarlo como generador de texto no es su propósito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/qwen3.5-4b-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format
- Perfil del autor: https://huggingface.co/mnreal
