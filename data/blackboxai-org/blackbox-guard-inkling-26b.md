# blackboxai-org/BLACKBOX-Guard-Inkling-26B

## Resumen

BLACKBOX-Guard-Inkling-26B es un modelo de auditoría de seguridad de trayectorias de agentes de IA, desarrollado por BLACKBOX AI sobre la arquitectura Looped-MoE de `thinkingmachines/Inkling-2-Mini`. Con 26,4B parámetros totales y aproximadamente 5,4B parámetros activos por token a lo largo de 48 capas recurrentes efectivas, está diseñado para inspeccionar flujos multi-paso de agentes de código, pipelines de tool calling (MCP) y flujos empresariales de más de 260K tokens frente a inyección indirecta de prompts, escalada de privilegios, retroalimentación envenenada de herramientas, exfiltración de datos y efectos secundarios no autorizados.

El modelo se publica bajo licencia Apache 2.0, en formato safetensors con cuantización de 8 bits (modelopt) y soporte nativo de vLLM. Su relevancia actual radica en que ataca un problema emergente en despliegues agénticos: la evaluación de seguridad de trayectorias completas, no solo de prompts individuales, con una ventana de contexto de 1M tokens que permite auditar sesiones largas sin truncar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-MoE (MoE con capas recurrentes en bucle), 48 capas recurrentes efectivas |
| Parametros totales | 26,4B |
| Parametros activos | ~5,4B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8 bits (modelopt); NVFP4 para expertos MoE enrutados y MXFP8 para expertos compartidos en aceleración nativa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un modelo Looped-MoE que combina mezcla de expertos con capas recurrentes en bucle, lo que permite reutilizar parámetros a lo largo de 48 capas efectivas con solo ~5,4B parámetros activos por token. El ajuste posterior de BLACKBOX AI está orientado a clasificación y auditoría de seguridad de trayectorias de agentes, como indican los tags `cybersecurity`, `agent-safety`, `guardrail`, `trajectory-auditing` y `prompt-injection`.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta soporte nativo de decodificación especulativa multi-token (`DSpark`) y aceleración hardware con `NVFP4` y `MXFP8`, orientada a servir el modelo en una sola GPU con vLLM a 524K–1M tokens de contexto. La tarea principal es de clasificación de texto (auditoría de trayectorias), aunque el pipeline declarado es `text-generation`.

## Capacidades

- Auditoría de seguridad de trayectorias de agentes de larga duración (hasta 260K+ tokens en los benchmarks declarados).
- Detección de inyección indirecta de prompts, escalada de privilegios, exfiltración de datos y efectos secundarios no autorizados.
- Diagnóstico fino en tres ejes con una taxonomía de 50 códigos `RS/FM/RWH` (fuente de riesgo, modo de fallo y daño en el mundo real).
- Auditoría específica de agentes de código y de pipelines de tool calling / MCP.
- Clasificación binaria segura/insegura con métricas de precisión y F1 declaradas.
- Decodificación determinista a temperatura 0 (99,40% de finalización en primer intento en ATBench-Claw).
- Soporte de decodificación especulativa multi-token (`DSpark`) para reducir latencia.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Pasarela de seguridad para agentes empresariales: el modelo audita trayectorias completas de hasta 1M tokens antes de que un agente ejecute acciones irreversibles, detectando inyección indirecta y escalada de privilegios en flujos de más de 260K tokens.
- Revisión de agentes de código en CI/CD: integrado como paso de auditoría sobre las trayectorias generadas por agentes de programación, con 83,2% de exactitud binaria y 84,87% de precisión en ATBench-Codex.
- Monitorización de pipelines MCP y tool calling: clasifica si la retroalimentación de herramientas está envenenada o si el agente realiza llamadas no autorizadas, con 88,01% de F1 en inseguro en ATBench-Claw.
- Análisis forense post-incidente: dado un registro de sesión agéntica, el modelo asigna códigos de la taxonomía RS/FM/RWH para identificar la fuente del riesgo, el modo de fallo y el daño potencial.
- Filtrado previo a la ejecución de acciones: como guardrail en línea que bloquea trayectorias marcadas como inseguras antes de que el agente invoque herramientas con efectos secundarios.
- Evaluación de proveedores de agentes: auditoría comparativa de trayectorias producidas por distintos frameworks agénticos sobre un conjunto de pruebas común, aprovechando la ventana de 1M tokens.
- Investigación en seguridad de IA: generación de etiquetas finas de diagnóstico para construir datasets de entrenamiento de guardrails más pequeños.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el `model-index` de la model card:

| Benchmark | Metrica | Valor |
|---|---|---|
| ATBench-Pro (test) | Binary Accuracy | 85,7% |
| ATBench-Pro (test) | Unsafe F1 | 82,62% |
| ATBench-Pro (test) | 3-Axis Fine-Grained Diagnostic Mean | 56,08% |
| ATBench-Codex (test) | Binary Accuracy | 83,2% |
| ATBench-Codex (test) | Unsafe F1 | 82,79% |
| ATBench-Codex (test) | Precision | 84,87% |
| ATBench-Claw (test) | Binary Accuracy | 85,4% |
| ATBench-Claw (test) | Unsafe F1 | 88,01% |

La model card añade comparaciones con `GLM-5.3` (83,40% en ATBench-Pro), `Qwen3.8-27B` (77,10%), `DeepSeek-V4.1-Flash` (F1 79,20%), `GPT-6.1-Sol` (44,50% en diagnóstico fino), `AgentDoG-Qwen3-4B` (82,20% en ATBench-Codex) y `Qwen3.5-397B-A17B` (76,60% en ATBench-Codex, 83,80% en ATBench-Claw). Estas cifras proceden del autor y no están verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,2 GB en pesos de 8 bits; la inferencia con contexto largo (524K–1M tokens) requiere memoria adicional para la caché KV, no cuantificada en la información disponible.
- GPU recomendadas: la model card menciona servicio en una sola GPU con vLLM y aceleración `NVFP4`/`MXFP8`, lo que apunta a GPUs con soporte de esos formatos (generación Blackwell). No se especifican modelos concretos.
- GPU de consumo: no disponible; el tamaño de 20,2 GB en 8 bits excede la VRAM de la mayoría de GPUs de consumo, aunque podría caber en modelos con 24 GB o más si la caché KV se limita.
- Despliegue: vLLM es la librería declarada (`library_name: vllm`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se cita decodificación especulativa `DSpark` y 99,40% de finalización determinista a T=0 en ATBench-Claw, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros activos / totales | Contexto | ATBench-Pro Acc | ATBench-Codex Acc | ATBench-Claw Acc | Licencia |
|---|---|---|---|---|---|---|
| BLACKBOX-Guard-Inkling-26B | ~5,4B / 26,4B | 1M | 85,70% | 83,20% | 85,40% | Apache 2.0 |
| Qwen3.5-397B-A17B | 17B / 397B | no disponible | no disponible | 76,60% | 83,80% | no disponible |
| AgentDoG-Qwen3-4B | 4B | no disponible | no disponible | 82,20% | no disponible | no disponible |
| GLM-5.3 | no disponible | no disponible | 83,40% | no disponible | no disponible | no disponible |
| DeepSeek-V4.1-Flash | no disponible | no disponible | F1 79,20% | no disponible | no disponible | no disponible |

Los datos comparativos provienen de la model card del autor; el contexto y la licencia de los modelos alternativos no se detallan en la información disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- El modelo solo declara soporte de inglés; su uso en otros idiomas no está validado.
- La exactitud en diagnóstico fino de tres ejes es moderada (56,08%), con un FPR declarado del 13,83% en ATBench-Pro; puede generar falsos positivos en flujos legítimos.
- Riesgo de alucinación en la asignación de códigos de la taxonomía RS/FM/RWH no cuantificado en la información disponible.
- La model card no documenta sesgos conocidos ni datos de entrenamiento, por lo que no es posible evaluar su comportamiento fuera de los dominios de auditoría cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base `Inkling-2-Mini`.
- El contexto de 1M tokens exige infraestructura específica (GPUs con NVFP4/MXFP8) para un rendimiento práctico; no hay datos de latencia para contextos largos.
- El modelo está orientado a clasificación/auditoría, no a generación conversacional general, pese al pipeline `text-generation` declarado.

## Enlaces

- Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-Inkling-26B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset ATBench-Pro: https://huggingface.co/datasets/AI45Research/ATBench-Pro
- Dataset ATBench-Codex: https://huggingface.co/datasets/AI45Research/ATBench-Codex
- Dataset ATBench-Claw: https://huggingface.co/datasets/AI45Research/ATBench-Claw
