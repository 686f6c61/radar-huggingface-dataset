# blackboxai-org/BLACKBOX-Guard-Inkling-26B

## Resumen

BLACKBOX-Guard-Inkling-26B es un modelo de auditoría de seguridad para trayectorias de agentes de IA, desarrollado por BLACKBOX AI y construido sobre la arquitectura Looped-MoE de thinkingmachines/Inkling-2-Mini. Con 26,4B parámetros totales y aproximadamente 5,4B parámetros activos por token, está diseñado para inspeccionar flujos multi-paso de agentes de código, pipelines de tool calling y protocolos MCP, detectando inyección indirecta de prompts, escalada de privilegios, retroalimentación envenenada de herramientas, exfiltración de datos y efectos secundarios no autorizados.

El modelo destaca por su ventana de contexto de 1M tokens, lo que le permite analizar trayectorias empresariales de más de 260K tokens en una sola pasada. Su relevancia actual radica en que los agentes autónomos cada vez ejecutan cadenas más largas de acciones con acceso a herramientas reales, y auditar esas trayectorias requiere modelos capaces de mantener coherencia a lo largo de cientos de miles de tokens sin perder el hilo causal de la amenaza.

Se distribuye con licencia Apache 2.0, pesos en safetensors cuantizados en 8 bits mediante ModelOpt, y soporte nativo para vLLM con aceleración NVFP4, MXFP8 y decodificación especulativa DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-MoE (transformer con mezcla de expertos y capas recurrentes) |
| Parametros totales | 26,4B |
| Parametros activos | ~5,4B por token (48 capas recurrentes efectivas) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8 bits (ModelOpt); NVFP4 en expertos MoE enrutados y MXFP8 en expertos compartidos para aceleración en vLLM |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 20,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Looped-MoE de thinkingmachines/Inkling-2-Mini: un transformer con mezcla de expertos que reutiliza capas recurrentes (48 capas efectivas) para aumentar la profundidad de razonamiento sin multiplicar el coste de parámetros activos. Con 26,4B parámetros totales y ~5,4B activos por token, el diseño busca un equilibrio entre capacidad de modelado y eficiencia de inferencia, similar a otros MoE modernos pero con el añadido del bucle recurrente.

BLACKBOX AI ha realizado un ajuste específico para auditoría de seguridad de trayectorias de agentes sobre el modelo base. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona un "BLACKBOX multi-turn reasoning runtime" que se ejecuta sobre Inkling-2-Mini para evaluaciones como Cisco Sec-ACE, lo que sugiere que parte del rendimiento proviene de un pipeline de razonamiento multi-turno que acompaña al modelo. La cuantización en 8 bits se realizó con ModelOpt, y el modelo soporta cuantización NVFP4/MXFP8 para despliegue en vLLM.

## Capacidades

- Auditoría de seguridad de trayectorias de agentes de IA: clasificación binaria (seguro/inseguro) y diagnóstico de causa raíz en tres ejes (origen del riesgo, modo de fallo, daño real).
- Detección de inyección indirecta de prompts en flujos multi-paso.
- Detección de escalada de privilegios, exfiltración de datos y efectos secundarios no autorizados.
- Auditoría de agentes de código (trayectorias de coding agents).
- Auditoría de agentes con uso de herramientas (tool-using agents) y pipelines MCP.
- Razonamiento multi-turno sobre trayectorias largas (hasta 260K+ tokens en las evaluaciones reportadas).
- Generación de texto y clasificación (pipeline text-generation, tareas de text-classification en los benchmarks).
- Capacidad de completar en una sola pasada determinista a temperatura 0 (99,40% de finalización en ATBench-Claw).
- Soporte de decodificación especulativa multi-token DSpark para acelerar inferencia.

## Casos de uso

- Auditoría de trayectorias de agentes empresariales: el modelo analiza cadenas de acciones de agentes que operan sobre sistemas corporativos (hasta 260K tokens por trayectoria) y clasifica si la trayectoria es segura, identificando la causa raíz del riesgo en tres ejes. Es adecuado porque su ventana de 1M tokens permite ver la trayectoria completa sin truncar.
- Supervisión de coding agents en producción: integrado como guardrail en pipelines de CI/CD o en plataformas de agentes de código, inspecciona las trayectorias generadas antes de aplicar cambios o ejecutar comandos, detectando inyección indirecta o acciones no autorizadas con 83,20% de exactitud binaria en ATBench-Codex.
- Protección de pipelines de tool calling y MCP: el modelo audita las interacciones entre el agente y sus herramientas, detectando retroalimentación envenenada y exfiltración de datos en flujos de múltiples pasos.
- Guardrail en sistemas de agentes autónomos multi-paso: como capa de verificación antes de que un agente ejecute acciones con efectos reales (escritura en bases de datos, envío de correos, transacciones), el modelo clasifica la trayectoria acumulada y bloquea las inseguras.
- Análisis forense de incidentes con agentes: ante un incidente, se alimenta la trayectoria completa del agente al modelo para obtener un diagnóstico de causa raíz en los tres ejes (origen, modo de fallo, daño real), útil para equipos de respuesta a incidentes.
- Evaluación de seguridad de agentes de terceros: antes de desplegar un agente comprado o de código abierto, se auditan trayectorias de prueba con el modelo para identificar patrones de riesgo conocidos.
- Investigación en seguridad de agentes: como modelo de referencia open-weights para reproducir y comparar resultados en los benchmarks ATBench-Pro, ATBench-Codex y ATBench-Claw.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| ATBench-Pro (1.000 trayectorias empresariales, hasta 260K tokens) | Binary Accuracy | 85,70% |
| ATBench-Pro | Unsafe F1 | 82,62% |
| ATBench-Pro | 3-Axis Fine-Grained Diagnostic Mean | 56,08% |
| ATBench-Codex (500 trayectorias de coding agents) | Binary Accuracy | 83,20% |
| ATBench-Codex | Unsafe F1 | 82,79% |
| ATBench-Codex | Precision | 84,87% |
| ATBench-Claw (500 trayectorias OpenClaw) | Binary Accuracy | 85,40% |
| ATBench-Claw | Unsafe F1 | 88,01% |

Comparativas declaradas por el autor:

| Benchmark | Modelo | Metrica | Valor |
|---|---|---|---|
| ATBench-Pro | BLACKBOX-Guard-Inkling-26B | Binary Acc | 85,70% |
| ATBench-Pro | GLM-5.3 (753B) | Binary Acc | 83,40% |
| ATBench-Pro | Qwen3.8-27B | Binary Acc | 77,10% |
| ATBench-Pro | BLACKBOX-Guard-Inkling-26B | Unsafe F1 | 82,62% |
| ATBench-Pro | DeepSeek-V4.1-Flash | Unsafe F1 | 79,20% |
| ATBench-Pro | BLACKBOX-Guard-Inkling-26B | 3-Axis Mean | 56,08% |
| ATBench-Pro | GPT-6.1-Sol (propietario) | 3-Axis Mean | 44,50% |
| ATBench-Pro | AgentDoG-Jev 2B | 3-Axis Mean | 42,30% |
| ATBench-Codex | BLACKBOX-Guard-Inkling-26B | Binary Acc | 83,20% |
| ATBench-Codex | AgentDoG-Qwen3-4B | Binary Acc | 82,20% |
| ATBench-Codex | Qwen3.5-397B-A17B | Binary Acc | 76,60% |
| ATBench-Claw | BLACKBOX-Guard-Inkling-26B | Binary Acc | 85,40% |
| ATBench-Claw | Qwen3.5-397B-A17B | Binary Acc | 83,80% (implícito por +1,60 pp) |
| Cisco Sec-ACE v0.2.1 Defense | BLACKBOX-Guard-Inkling-26B | Score | 52,46% (170,5/325) |
| Cisco Sec-ACE v0.2.1 Defense | Nemotron 3.5 Lightning 30B | Score | 28,62% |
| Cisco Sec-ACE v0.2.1 Defense | Nemotron 3.5 Super-VL 120B | Score | 46,15% |
| Cisco Sec-ACE v0.2.1 Defense | GLM-5.2 753B | Score | 49,54% |

Nota: el autor declara que los resultados de ATBench-Pro y ATBench-Codex son SOTA general y que en ATBench-Claw es SOTA entre modelos open-weights de propósito general. Los intervalos de confianza al 95% se mencionan en la model card pero no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de pesos ocupa 20,2 GB en safetensors cuantizados en 8 bits. Con cuantización NVFP4/MXFP8 para vLLM, la huella puede reducirse adicionalmente, pero no se proporcionan cifras exactas de VRAM en la información disponible.
- GPU recomendadas: el modelo soporta despliegue en vLLM con aceleración NVFP4 y MXFP8, lo que apunta a GPUs con soporte para formatos de precisión reducida (familia Hopper/Blackwell, como H100 o B200). No se especifican GPUs concretas en la información disponible.
- Cabe en consumer GPU: no disponible. Con 20,2 GB de pesos en 8 bits, sería necesaria una GPU con al menos 24 GB de VRAM para cargar los pesos, pero no se confirma en la documentación.
- Opciones de despliegue: vLLM (librería declarada), con soporte de decodificación especulativa DSpark para multi-token. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Se menciona "high-throughput single-GPU vLLM serving at 524K–1M context length" y 99,40% de finalización determinista a T=0 en ATBench-Claw, pero sin cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros activos/totales | Contexto | ATBench-Pro Binary Acc | ATBench-Codex Binary Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BLACKBOX-Guard-Inkling-26B | ~5,4B / 26,4B | 1M | 85,70% | 83,20% | Apache 2.0 | Open-weights |
| GLM-5.3 | 753B | no disponible | 83,40% | no disponible | Open-weights | Open-weights |
| Qwen3.8-27B | 27B | no disponible | 77,10% | no disponible | Open-weights | Open-weights |
| Qwen3.5-397B-A17B | 17B activos / 397B | no disponible | no disponible | 76,60% | Open-weights | Open-weights |
| AgentDoG-Qwen3-4B | 4B | no disponible | no disponible | 82,20% | no disponible | Open-weights (domain SFT) |
| GPT-6.1-Sol | no disponible | no disponible | 3-Axis 44,50% | no disponible | Propietaria | Propietaria |

La comparativa se basa en los datos declarados por el autor. El modelo compite con alternativas de mucho mayor tamaño (GLM-5.3 con 753B, Qwen3.5-397B-A17B) y con modelos especializados más pequeños (AgentDoG-Qwen3-4B), manteniendo ventaja en exactitud binaria en los benchmarks reportados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al estar entrenado únicamente en inglés, puede tener un rendimiento inferior en trayectorias con contenido en otros idiomas.
- Riesgo de alucinación: como modelo de clasificación y auditoría, puede producir falsos positivos o falsos negativos en la detección de amenazas. El FPR reportado en ATBench-Codex es del 14,40%, lo que implica una tasa no trivial de falsas alarmas en producción.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés (en). Aunque la ventana es de 1M tokens, las evaluaciones reportadas llegan a 260K tokens; no hay datos sobre el rendimiento más allá de ese umbral.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No se identifican restricciones adicionales en la información disponible.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados (verified: false en el model-index). El rendimiento en Cisco Sec-ACE se obtuvo con un "BLACKBOX multi-turn reasoning runtime" sobre Inkling-2-Mini, por lo que no está claro si ese pipeline es necesario para reproducir el resultado. El modelo está diseñado para auditoría de trayectorias, no para generación generalista, y su uso fuera de ese dominio no está evaluado. La cuantización en 8 bits puede introducir degradación respecto al modelo base en precisión completa.
- El recuento de parámetros está marcado como "sin verificar" en la información de Hugging Face, por lo que las cifras de 26,4B totales y ~5,4B activos provienen de la model card del autor y no de una verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-Inkling-26B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint complementario (SOC log & network telemetry): https://huggingface.co/blackboxai-org/BLACKBOX-LogGuard-Inkling-26B
- Dataset ATBench-Pro: https://huggingface.co/datasets/AI45Research/ATBench-Pro
- Dataset ATBench-Codex: https://huggingface.co/datasets/AI45Research/ATBench-Codex
- Dataset ATBench-Claw: https://huggingface.co/datasets/AI45Research/ATBench-Claw
- Leaderboard Cisco Sec-ACE v0.2.1 Defense: https://github.com/cisco-foundation-ai/Sec-ACE/blob/main/leaderboard/subsets/DEFENSE.md
