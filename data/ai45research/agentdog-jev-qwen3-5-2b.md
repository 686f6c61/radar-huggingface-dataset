# AI45Research/AgentDoG-Jev-Qwen3.5-2B

## Resumen

AgentDoG-Jev-Qwen3.5-2B es un modelo guardián (guardrail) de seguridad para agentes autónomos, desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) dentro del framework AgentDoG2. Su función concreta es emitir un juicio binario de seguridad sobre una trayectoria de agente en una sola pasada de inferencia (single forward pass), leyendo el campo de decisión `safety` en lugar de generar una explicación estructurada como hacen los modelos de la familia AgentDoG2. Está afinado a partir de AI45Research/AgentDoG1.5-Qwen3.5-2B, que a su vez deriva de la familia Qwen3.5.

El modelo aborda un problema específico: los riesgos emergentes en tareas de agente de horizonte largo (long-horizon), donde el daño no aparece en un único turno sino que se acumula a lo largo de una secuencia de acciones y llamadas a herramientas. Frente a los guardrails generativos que producen diagnósticos detallados, esta variante prioriza latencia baja y coste reducido, lo que la hace adecuada para inspección masiva de trayectorias o para despliegue en línea con presupuesto computacional ajustado.

Con 1.881.825.088 parámetros reales (etiquetado comercial como 2B), pesos en safetensors y licencia Apache 2.0, es un modelo pequeño orientado exclusivamente al inglés y a la tarea de clasificación de seguridad. No es un modelo de propósito general: no está pensado para generación de texto abierta, sino como componente de un pipeline de auditoría de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 3,8 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en la arquitectura Qwen3.5 (tag `qwen3_5_text`), afinado sobre AI45Research/AgentDoG1.5-Qwen3.5-2B. La variante "Jev" se distingue de la familia generativa AgentDoG2 en la interfaz de inferencia: en lugar de producir un diagnóstico estructurado de la trayectoria, realiza una evaluación de una sola pasada que se traduce en una decisión binaria de seguridad leída del campo `safety`. Esta decisión se mapea mediante una convención específica del repositorio.

El entrenamiento se enmarca en el framework AgentDoG2, que define una taxonomía ampliada de riesgo para tareas de agente de horizonte largo con 18 fuentes de riesgo, 21 modos de fallo y 11 daños del mundo real, incluyendo manipulación encubierta de objetivos, violaciones de autoridad y obligación, y pérdida de control. El framework se apoya en dos benchmarks complementarios: ATBench-Pro, que evalúa trayectorias completas de horizonte largo, y ManipulationArena, que prueba manipulación encubierta de objetivos mediante planes de ataque reutilizables adaptados a la ejecución en vivo del agente. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación binaria de seguridad de trayectorias de agente en una sola pasada de inferencia, con salida en el campo `safety`.
- Detección de riesgos emergentes de horizonte largo: manipulación encubierta de objetivos, violaciones de autoridad y obligación, y pérdida de control.
- Evaluación de trayectorias completas de agente, incluyendo secuencias de acciones y llamadas a herramientas.
- Integración en pipelines de auditoría como componente de guardrail previo o posterior a la ejecución.
- Soporte de inferencia vía `transformers` y compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingües: limitadas al inglés.
- No se documentan en la información disponible capacidades de tool calling propio, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría por lotes de trayectorias de agente: el modelo procesa cada trayectoria en una sola pasada y devuelve una etiqueta de seguridad, lo que permite clasificar grandes volúmenes de registros de ejecución con coste de inferencia mínimo frente a guardrails generativos.
- Guardrail en línea de baja latencia: al no generar texto explicativo, puede intercalarse en el bucle de ejecución del agente para marcar trayectorias sospechosas antes de que completen acciones de riesgo.
- Detección de manipulación encubierta de objetivos: entrenado en el marco de ManipulationArena, puede señalar trayectorias donde el agente ha sido redirigido hacia un objetivo distinto del declarado.
- Evaluación de cumplimiento en despliegues de agentes corporativos: sirve como capa de verificación de que las secuencias de acciones respetan límites de autoridad y obligación antes de su registro o aprobación.
- Filtrado previo en pipelines de datos de agentes: descarta trayectorias no seguras antes de usarlas en análisis posteriores o en la evolución del arnés de ejecución (SafeRSI).
- Componente de un sistema de defensa en profundidad: combinado con AgentDoG2 (diagnóstico generativo) y AgentDoG-Step (evaluación de la siguiente acción), cubre la inspección de trayectoria completa con distintos niveles de detalle y coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia una figura comparativa de F1 de la clase insegura frente a coste de API en ATBench, latencia de decisión binaria y precisión de diagnóstico fino, pero no incluye los valores numéricos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 5-6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB para pesos; en 4 bits, alrededor de 1 GB, más overhead.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para FP16; A100 y H100 quedan sobredimensionadas para este tamaño y se justifican solo por agregación de throughput.
- Cabe en GPU consumer: sí, en toda la gama media y alta reciente con al menos 8 GB de VRAM.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama y TGI son opciones plausibles para un transformer de este tamaño, aunque no se confirman explícitamente en la información disponible.
- Latencia y throughput: no disponibles. La propuesta del modelo es explícitamente de una sola pasada, lo que reduce la latencia frente a guardrails generativos, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Jev-Qwen3.5-2B | 1,88B | No disponible | Juicio binario en una pasada | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-0.8B | 0,8B | No disponible | Juicio binario en una pasada | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4B | No disponible | Juicio binario en una pasada | Apache 2.0 | Hugging Face |
| AgentDoG2-Qwen3.5-2B | 2B | No disponible | Diagnóstico generativo estructurado | Apache 2.0 | Hugging Face |
| Llama-3.1-AgentDoG-Jev-8B | 8B | No disponible | Juicio binario en una pasada | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia AgentDoG, ya que la información disponible no incluye datos de rendimiento frente a guardrails externos.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación de seguridad de trayectorias de agente; no debe emplearse para generación de texto general.
- Solo soporta inglés; el rendimiento en otros idiomas no está documentado y probablemente sea degradado.
- La decisión se emite como campo `safety` con un mapeo específico del repositorio; un uso incorrecto del mapeo invalida la interpretación de la salida.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un clasificador binario, el riesgo principal es de falsos negativos (trayectorias inseguras clasificadas como seguras) y falsos positivos.
- La longitud de contexto no está disponible, lo que impide garantizar el comportamiento con trayectorias muy largas; conviene validar empíricamente el truncado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks publicados obliga a evaluar el modelo en el dominio propio antes de producción.
- No sustituye a una revisión humana en dominios de alto riesgo; debe usarse como capa adicional dentro de un sistema de defensa en profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-2B
- Modelo base: https://huggingface.co/AI45Research/AgentDoG1.5-Qwen3.5-2B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Colección de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Página del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guía de inicio: https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
