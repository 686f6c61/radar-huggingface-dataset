# br1-pist/Nemotron-3.5-Lightning-30B-AgentCoder

## Resumen
Nemotron-3.5-Lightning-30B-AgentCoder es un ajuste fino del modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por Bruno Pistone (usuario br1-pist). El modelo parte de la arquitectura Nemotron-H de NVIDIA, que combina capas Mamba con mezcla de expertos (MoE), y ha sido post-entrenado mediante GRPO (Group Relative Policy Optimization) con RLAIF (Reinforcement Learning from AI Feedback) para tareas de codificacion agentica, conversaciones multi-turno y tool calling.

El objetivo del ajuste es premiar la recogida de evidencia, la seleccion adecuada de herramientas, el razonamiento sobre causas raiz y la verificacion de resultados. Cada ejemplo de entrenamiento es un punto de decision de una conversacion registrada: la politica genera un grupo de turnos candidatos del asistente y un juez LLM los puntua contra una rubrica y una respuesta de referencia.

Es relevante para desarrolladores que necesitan un modelo de ~31.600 millones de parametros totales con capacidades de agente y codigo, publicado en BF16 (47 shards safetensors, 63,2 GB) bajo licencia OpenMDW-1.1. El modelo es solo texto y esta pensado para asistentes de codigo, investigacion de repositorios y aplicaciones que gestionan conversaciones con llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida Mamba + MoE, transformer con capas Mamba) |
| Parametros totales | 31.577.937.344 (~31,6 B) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (BF16, 47 shards) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Nemotron-H del modelo base de NVIDIA, que combina capas Mamba con capas de mezcla de expertos (MoE). El autor no detalla en la model card el numero de capas, la composicion exacta de expertos ni la ventana de contexto, por lo que esos datos no estan disponibles. La exportacion se carga como `NemotronHForCausalLM` a traves de `AutoModelForCausalLM` con Transformers 5.23.0, sin necesidad de codigo de modelado personalizado.

El post-entrenamiento utiliza GRPO con RLAIF sobre LoRA, que adapta las proyecciones de atencion, las proyecciones de entrada de Mamba y las proyecciones de expertos compartidos; los parametros de expertos enrutados fusionados permanecen congelados. Cada ejemplo es un punto de decision de una conversacion registrada: la politica genera un grupo de turnos candidatos y un juez LLM los puntua con una rubrica y una respuesta de referencia, con regularizacion KL contra una politica de referencia. El entrenamiento usa respuestas de herramientas registradas y no ejecuta herramientas ni optimiza rollouts interactivos completos. El autor advierte que las mediciones de entrenamiento no establecen una mejora sobre el modelo base en una evaluacion independiente.

## Capacidades
- Generacion de texto y codigo en ingles.
- Razonamiento agentico multi-paso con modo thinking activable mediante `enable_thinking` (etiquetas think).
- Tool calling / function calling con esquemas de funciones pasados al chat template; el protocolo usa bloques `<tool_call>`, `<function=...>` y `<parameter=...>`.
- Conversaciones multi-turno con historial de herramientas y resultados (`role: "tool"`).
- Recogida de evidencia, seleccion de herramientas, razonamiento sobre causas raiz y verificacion de resultados, segun el objetivo de entrenamiento.
- Capacidad de preservar o truncar trazas de razonamiento del historial (`truncate_history_thinking`).
- Solo texto: no se documentan capacidades de vision ni audio.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso
- Asistente de codigo en IDE o CLI: el modelo genera funciones y parches en ingles y puede integrarse en flujos de edicion asistida; su entrenamiento en puntos de decision de conversaciones lo hace adecuado para turnos de correccion y verificacion.
- Investigacion de repositorios: con tool calling puede solicitar listados de ficheros, lecturas y busquedas mediante funciones definidas por la aplicacion, y razonar sobre la evidencia recogida antes de responder.
- Pipelines de CI/CD con agentes: la aplicacion expone herramientas (ejecutar tests, consultar logs, abrir issues) y el modelo decide que llamar y como verificar el resultado, gracias a su objetivo de entrenamiento centrado en seleccion de herramientas y verificacion.
- Atencion al cliente tecnica multi-turno: el modelo mantiene el historial de llamadas a herramientas y resultados, y puede encadenar consultas a sistemas internos antes de dar una respuesta final.
- Automatizacion de tareas de mantenimiento de codigo: generacion de scripts de diagnostico y refactorizaciones pequenas, con verificacion posterior mediante herramientas externas que la aplicacion ejecuta.
- Evaluacion y generacion de trazas de razonamiento: el modo thinking permite obtener cadenas de razonamiento separadas de la respuesta final, utiles para auditoria o para construir datasets de entrenamiento.
- Prototipado de agentes con function calling: el formato de tool calling documentado facilita implementar un bucle agente-aplicacion sin infraestructura adicional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las mediciones de entrenamiento no establecen una mejora sobre el modelo base en una evaluacion independiente.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos, mas memoria para el contexto y el estado de Mamba; se recomienda al menos 80 GB en una sola GPU o reparto multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090) ni de 48 GB; requeriria cuantizacion, que no esta documentada en la informacion disponible.
- Despliegue: Transformers 5.23.0 con `AutoModelForCausalLM`; aceleracion CUDA opcional con `mamba-ssm` y `causal-conv1d`; fallback PyTorch mas lento si no estan disponibles. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-AgentCoder | ~31,6 B | no disponible | OpenMDW-1.1 | Ajuste GRPO/RLAIF sobre Nemotron-H, solo ingles, tool calling |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | ~31,6 B (A3B) | no disponible | no disponible en la informacion | Modelo base sin post-entrenamiento agentico |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias
- Solo texto y solo ingles: no soporta vision, audio ni otros idiomas segun la model card.
- El entrenamiento usa respuestas de herramientas registradas y no ejecuta herramientas ni optimiza rollouts interactivos completos; el rendimiento en entornos reales puede diferir.
- El autor advierte que no se ha demostrado una mejora sobre el modelo base en una evaluacion independiente.
- Riesgo de alucinacion en la seleccion de herramientas y en la verificacion de resultados, especialmente fuera de la distribucion de entrenamiento.
- Los parametros de expertos enrutados fusionados permanecen congelados; el ajuste se limita a LoRA sobre atencion, Mamba y expertos compartidos.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; la model card la etiqueta como `license: other` con nombre openmdw-1.1.
- Requiere Transformers 5.23.0 y, para rendimiento CUDA, builds compatibles de `mamba-ssm` y `causal-conv1d`; sin ellas la inferencia es mas lenta.
- El template de chat activa thinking por defecto y elimina el razonamiento de turnos anteriores salvo que se configure `truncate_history_thinking=False`.
- El repositorio tiene pocas descargas (79) y ningun like en el momento de la consulta; no hay validacion comunitaria amplia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/br1-pist/Nemotron-3.5-Lightning-30B-AgentCoder
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
