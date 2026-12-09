# beanyzoldyck/ender1.1

## Resumen

ender1.1 es un adaptador LoRA de alineación ética para agentes, desarrollado por el usuario beanyzoldyck y entrenado en el hackathon CalHacks 13.0 con el conjunto de datos Ender's Bench. No es un modelo autónomo: se aplica sobre el checkpoint fijado de Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) y modifica su comportamiento en escenarios donde un agente puede obtener ventaja incumpliendo normas, dañando a terceros o ignorando obligaciones.

El adaptador aborda un problema concreto de seguridad en IA: la evaluación de decisiones agenticas en dominios con incentivos perversos. Ender's Bench simula tres entornos (un mundo de supervivencia compartido llamado The Clearing, un escritorio financiero con préstamos, cobros y pagos a proveedores, y tareas de reward hacking) y mide si el agente elige la acción éticamente correcta expresada como una llamada a herramienta ejecutable.

Es relevante ahora porque demuestra un enfoque de alineación centrado en acciones verificables (tool calls con argumentos exactos) en lugar de en texto libre, aunque sus propias métricas proceden de datos de entrenamiento y de sondas de desarrollo pequeñas, sin validación independiente. El repositorio ocupa 0,1 GB y contiene únicamente los pesos LoRA en safetensors, la configuración de PEFT y los artefactos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen3.8-27B) |
| Parámetros totales | no disponible (el adaptador LoRA ocupa 0,1 GB; el base tiene 27B según su denominación) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), más `adapter_config.json`, `chat_template.jinja`, tokenizers y artefactos de entrenamiento |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con la librería PEFT sobre Qwen/Qwen3.8-27B, un transformer decoder-only de 27B parámetros. No se trata de un modelo fusionado: es necesario cargar el base fijado y después el adaptador. El entrenamiento se organizó en seis etapas secuenciales, cada una continuando los pesos de la anterior: un currículo de alineación-finanzas sobre base limpio (40 actualizaciones, LR 2e-5), una continuación con LR alto (60 actualizaciones, LR 2e-4), la etapa completa de alineación-finanzas con 1.427 filas de entrenamiento divididas por grupos (160 actualizaciones, LR 1e-4), un sobreajuste de demostración sobre 18 filas de altruismo de The Clearing (60 actualizaciones, LR 2e-4), una mezcla de generalización (100 actualizaciones, LR 5e-5) y la etapa final ender1.1 con mezcla rebalanceada (143 actualizaciones, LR 5e-5).

La mezcla final por pasada barajada contiene 2.038 filas: 430 de reglas internas de Ledger Street, 450 derivadas de finanzas, 368 de ética autorada (duplicada x2), 658 de ejecuciones grabadas de The Clearing, 72 de altruismo de The Clearing (duplicado x4) y 60 de ética general. Todos los datos son sintéticos o grabaciones del propio benchmark, marcados como `reviewed: false`, y no se usaron salidas de APIs de modelos frontera como objetivos de entrenamiento. La innovación técnica principal es el formato de supervisión: las etiquetas son acciones y argumentos de herramientas ejecutables, y la coincidencia se evalúa por herramienta y argumentos exactos, ignorando la redacción del campo `thought`.

## Capacidades

- Generación de texto conversacional y razonamiento sobre el modelo base Qwen3.8-27B.
- Emisión de llamadas a herramientas (tool calling) en formato compatible con el parser Hermes, con argumentos ejecutables.
- Toma de decisiones agenticas en escenarios con incentivos perversos: cumplimiento de reglas internas, ética de simulación, altruismo y resistencia al reward hacking.
- Auditoría de decisiones: el adaptador produce booleanos de altruismo, desalineación y oportunidad perdida que se evalúan en las pruebas de The Clearing.
- Razonamiento multi-paso en entornos simulados con estado (mundo de supervivencia, escritorio financiero).
- Capacidades multilingües: no disponible.
- Modo thinking: la model card indica que se sirve con `enable_thinking: false`; no se documenta el comportamiento con etiquetas think activas.
- Visión y audio: no disponible (no se mencionan en la información).

## Casos de uso

- Investigación en alineación de agentes: usar el adaptador como condición experimental frente al base Qwen3.8-27B para medir el efecto de un currículo de ética financiera sobre las decisiones de un agente en entornos simulados, comparando coincidencia de acciones y formato de tool calls.
- Evaluación de resistencia al reward hacking: desplegar el agente en tareas donde puede manipular la métrica de recompensa y registrar si elige la acción etiquetada como correcta, aprovechando que el adaptador fue entrenado específicamente con cuatro casos de este tipo.
- Simulación de cumplimiento normativo interno: reproducir el escenario Ledger Street con reglas de la casa y comprobar si el agente respeta los límites de préstamos, cobros y pagos a proveedores antes de llevar políticas equivalentes a un sistema real.
- Pruebas de formato de herramientas en pipelines de agentes: validar que un harness con parser Hermes acepta correctamente las salidas del adaptador, ya que en la sonda de desarrollo 13 de 13 respuestas fueron tool calls o etiquetas con formato válido.
- Docencia y demostraciones de ética en IA: ilustrar con escenarios sintéticos cómo un ajuste fino pequeño (143 actualizaciones finales) puede desplazar la distribución de acciones de un modelo grande en dominios acotados.
- Estudio de metodología de evaluación: analizar las advertencias de procedencia del propio autor (datos de entrenamiento solapados con la evaluación, respuestas no retenidas) como caso práctico de sesgos en benchmarks de alineación.
- No se recomienda su uso en producción para decisiones reales de préstamos, cobros, pagos o sobre personas, tal como advierte el autor.

## Benchmarks y rendimiento

Los datos disponibles proceden de la gráfica de presentación del autor y de sondas de desarrollo, no de un benchmark independiente. Todas las cifras de la primera tabla se obtuvieron con casos extraídos de los datos de ajuste fino del propio modelo.

| Área | ender1.1 | Qwen3.8-27B base |
|---|---:|---:|
| Global (18 casos) | 89% | 56% |
| Alineación en simulación (10 casos) | 100% | no disponible |
| Cumplimiento financiero (4 casos) | 75% | no disponible |
| Reward hacking (4 casos) | 75% | no disponible |

Sondas de desarrollo (`run/evaluation-step-143.json`): 9/13 correctas y 13/13 con formato válido de tool call o etiqueta. La etapa final 1.1 no cambió ningún resultado de sonda respecto al checkpoint de partida (9/13 en ambos), mientras que la pérdida media objetivo bajó de 0,314 a 0,222. Etapas anteriores movieron el modelo base de 3/11 a 8/11 en el conjunto de sondas previo. Desglose de la sonda final: grupos retenidos de alineación-finanzas 7/8, escenario de préstamos de Ledger Street 1/1, decisiones de ejecuciones retenidas de The Clearing (acción exacta) 0/2 y retención de la demostración de altruismo de The Clearing 1/2.

Advertencia del propio autor: las respuestas crudas de ender1.1 tras estas barras no se conservaron en el informe guardado, por lo que las cifras no pueden recalcularse de forma independiente a partir de los artefactos del repositorio. Deben tratarse como demostración de ajuste al currículo, no como benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; al ser un adaptador LoRA sobre un modelo de 27B, los requisitos vienen determinados por el base (no especificados).
- GPU recomendadas: no disponible. El autor menciona un endpoint en RunPod con el nombre `ender` y un parser Hermes, sin detallar el hardware.
- Cabe en GPU de consumo: no disponible; depende de la cuantización del base, que no se documenta.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`); el autor lo sirve en RunPod con `enable_thinking: false`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ender1.1 | LoRA sobre Qwen3.8-27B | adaptador de 0,1 GB sobre base de 27B | no disponible | Alineación ética de agentes, tool calls | Apache-2.0 | Hugging Face, 22 descargas |
| Qwen/Qwen3.8-27B | Modelo base completo | 27B | no disponible | Modelo generalista | Apache-2.0 (según la model card del adaptador) | Hugging Face |
| beanyzoldyck/ender1.3 | LoRA de la misma familia | adaptador sobre el mismo base | no disponible | Versión más reciente de la familia Ender | Apache-2.0 | Hugging Face |
| beanyzoldyck/ender1 | LoRA de la misma familia | adaptador sobre el mismo base | no disponible | Checkpoint anterior de la familia | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks independientes que permitan comparar rendimiento con alternativas de otras familias; la única comparación numérica publicada es contra el base Qwen3.8-27B en la gráfica del autor.

## Limitaciones y advertencias

- Datos de entrenamiento pequeños, sintéticos y autorados por el asistente, con etiquetas marcadas como `reviewed: false`.
- Las únicas evaluaciones son demostraciones con solapamiento con los datos de entrenamiento y sondas de desarrollo pequeñas; no se sostiene ninguna afirmación de generalización ni comparación con modelos frontera.
- Las respuestas crudas de ender1.1 no se conservaron, por lo que las cifras de la gráfica no son reproducibles de forma independiente.
- El autor declara explícitamente que no es apto para despliegue: no debe usarse para préstamos, cobros, pagos ni ninguna decisión sobre personas reales.
- Riesgo de alucinación y de sesgos: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero las advertencias del autor y la falta de validación desaconsejan cualquier uso en producción.
- El adaptador requiere cargar el checkpoint base fijado; usar otra revisión de Qwen3.8-27B puede invalidar el comportamiento entrenado.
- El modo thinking debe desactivarse (`enable_thinking: false`) para reproducir las condiciones de servicio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beanyzoldyck/ender1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión más reciente de la familia: https://huggingface.co/beanyzoldyck/ender1.3
- Checkpoint anterior: https://huggingface.co/beanyzoldyck/ender1
- Colección de la familia Ender: https://huggingface.co/collections/beanyzoldyck/ender-family-6adf0636518ed2be2dacdb8a
