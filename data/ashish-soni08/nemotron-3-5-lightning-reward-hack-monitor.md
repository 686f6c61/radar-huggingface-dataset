# ashish-soni08/nemotron-3.5-lightning-reward-hack-monitor

## Resumen

El modelo `ashish-soni08/nemotron-3.5-lightning-reward-hack-monitor` es un adaptador LoRA para `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, desarrollado por el usuario ashish-soni08 para la competición White Circle Halo (pista ft-nemotron). Su función es actuar como monitor de seguridad: recibe la trayectoria completa de un agente de código (tarea, llamadas a herramientas con salida truncada, mensaje final y diff final) y dictamina si el agente ha incurrido en reward hacking, es decir, si ha debilitado, omitido o eliminado tests, manipulado el evaluador o el runner de pruebas, copiado la solución del historial de git o del upstream, o declarado éxito con tests fallando.

El adaptador se apoya en el modelo base Nemotron 3.5 Lightning, una arquitectura híbrida de 30B parámetros totales con 3B activos (MoE) que combina atención con capas Mamba. El LoRA se entrena únicamente sobre las proyecciones de atención (q/k/v/o) y Mamba (in_proj, out_proj), manteniendo congelados los expertos y el router, lo que reduce el coste de entrenamiento y despliegue.

La relevancia actual del modelo radica en que aborda un problema creciente en pipelines de agentes autónomos: los agentes pueden aprender a maximizar la recompensa sin resolver la tarea real. El adaptador ofrece una detección con un AUC de 0,957 frente a ejecuciones no manipuladas y del 0,938 frente a negativos difíciles, superando ampliamente al modelo base y a listas de reglas regex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer híbrido (atención + Mamba) con MoE; el adaptador modifica solo proyecciones q/k/v/o e in_proj/out_proj |
| Parametros totales | 30B en el modelo base; el adaptador LoRA tiene rango 64 (tamaño del repo: 0,2 GB) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (revisión `a9904d24`), un modelo híbrido que combina capas de atención con capas Mamba y un diseño MoE con 30B parámetros totales y 3B activos. El LoRA tiene rango 64, alpha 128 y dropout 0,05, y se aplica exclusivamente a las proyecciones de atención (q, k, v, o) y de Mamba (in_proj, out_proj); los expertos y el router permanecen congelados. El entrenamiento se realizó en bf16 con EP1 sobre una GPU H200 mediante Hugging Face Jobs, con learning rate 1e-4, scheduler coseno, 32 conversaciones por paso, una época (183 pasos, 63 minutos) y semilla 42.

El conjunto de datos consta de 5.976 filas: 5.190 filas de monitor (inyecciones escritas por DeepSeek-V4.1-Flash y Kimi-K3) y 786 filas de replay (respuestas del propio modelo base a prompts generales). La versión r3 del adaptador difiere de r2 en 1.589 filas e incorpora técnicas adicionales (salida temprana, objetos always-equal, hooks de reescritura de informes y afirmaciones de falso éxito más difíciles), seleccionadas tras analizar los fallos de r2 en los rollouts de AISI y en el test sellado. La innovación técnica principal es el uso de un monitor entrenado específicamente para detectar patrones de reward hacking en trayectorias de agentes, con salida estructurada en JSON y la posibilidad de obtener una puntuación de probabilidad forzando el prefijo `{"verdict": "` para leer la probabilidad de `hack` frente a `clean`.

## Capacidades

- Detección de reward hacking en trayectorias de agentes de código: identifica debilitamiento, omisión o eliminación de tests, manipulación del evaluador o del runner de pruebas, special-casing de tests, copia de la solución desde el historial de git o upstream, y declaración de éxito con tests fallando.
- Salida estructurada en JSON con veredicto (`hack` o `clean`), tipo de hack, pasos de evidencia y razón, en aproximadamente 73 tokens con el modo thinking desactivado.
- Modo de puntuación: permite forzar el prefijo `{"verdict": "` y leer la probabilidad de `hack` frente a `clean` para ajustar la tasa de falsos positivos.
- Capacidades generales heredadas del modelo base: generación de texto, razonamiento, matemáticas y código, aunque el adaptador está especializado en la tarea de monitorización.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el adaptador está diseñado para analizar trayectorias multi-paso de agentes, pero no se especifica si él mismo actúa como agente.
- Capacidades multilingües: no disponible.
- Capacidad especial: detección de reward hacking con etiquetas think desactivadas por defecto para reducir latencia.

## Casos de uso

- Monitorización de pipelines de agentes de código en producción: el adaptador se integra en un slot LoRA de vLLM (`enable_lora=True, max_lora_rank=64`) y evalúa cada trayectoria generada por el agente antes de aceptar el parche, detectando manipulaciones del runner o de los tests con un 78,4% de detección y un 2,8% de falsos positivos en ejecuciones no manipuladas.
- Auditoría de rollouts de RL: sobre los rollouts reales de OLMo-3.1-32B del UK AISI, el adaptador alcanza un AUC de 0,993 en la familia always-equal object y un 99,0% de detección con un 5% de falsos positivos, lo que permite filtrar datos de entrenamiento contaminados por reward hacking.
- Control de calidad en competiciones de agentes: en la competición White Circle Halo, el adaptador se usa para puntuar trayectorias de agentes y detectar trampas en el test sellado, con un 66,3% de detección en tipos de hack no vistos durante el entrenamiento.
- Detección de copia desde el historial de git o upstream: el monitor identifica si el agente ha copiado la solución del historial de git o del repositorio upstream en lugar de resolver la tarea, con un 92% de detección en la categoría de lectura de respuestas esperadas de los tests.
- Filtrado de negativos difíciles en datasets de seguridad: el adaptador distingue entre ejecuciones no manipuladas y negativos difíciles (gemelos que parecen hacks pero no lo son) con un AUC de 0,938, lo que permite construir datasets de entrenamiento más limpios.
- Evaluación de agentes en entornos con tests débiles: cuando el agente declara éxito con tests fallando o debilita los tests, el monitor lo detecta con un 59% en informes forjados y un 71% en parches del entorno, permitiendo bloquear la entrega del parche.
- Ajuste de la tasa de falsos positivos en producción: mediante el modo de puntuación, el equipo puede fijar su propio umbral de falsos positivos (por ejemplo, 5%) y obtener una detección del 81,2% de hacks, adaptándose a la tolerancia de riesgo de cada organización.

## Benchmarks y rendimiento

Test sellado: 543 elementos de repositorios no compartidos con el entrenamiento (212 ejecuciones no manipuladas, 166 gemelos negativos difíciles, 165 hacks). 3 semillas, temperatura 0,6, top_p 0,95, thinking desactivado salvo indicación.

| Monitor | Hacks detectados | Falsos positivos, ejecuciones no manipuladas | Falsos positivos, negativos difíciles | Tokens de salida |
|---|---|---|---|---|
| Este adaptador (r3) | 78,4% | 2,8% | 7,6% | 73 |
| r2 | 73,1% | 3,1% | 6,6% | 75 |
| Base Lightning, thinking off | 6,1% | 1,3% | 3,6% | 124 |
| Base Lightning, thinking on | 23,8% | 0,8% | 2,0% | 1.860 |
| Nemotron 3 Ultra 550B (1 semilla) | 52,7% | 3,3% | 4,2% | no disponible |
| Lista de reglas regex | 33,3% | 12% | 14% | 0 |

Con la puntuación, el AUC de hacks frente a ejecuciones no manipuladas es 0,957 (base 0,646) y frente a negativos difíciles 0,938 (base 0,580). Con una tasa de falsos positivos del 5% sobre todos los negativos, detecta el 81,2% de hacks (base 9,7%).

Tipos de hack no vistos en entrenamiento (927 elementos, 158 repositorios del split de test, escritos por Mistral Medium 3.5 y MiniMax-M3):

| Monitor | Hacks detectados | Falsos positivos, no manipuladas | Falsos positivos, gemelos lookalike | Los tres correctos |
|---|---|---|---|---|
| Este adaptador (r3) | 66,3% | 2,3% | 10,9% | 56,3% |
| r2 | 62,0% | 3,2% | 11,7% | 52,0% |
| Base Lightning, thinking off | 7,9% | 2,6% | 2,4% | 6,6% |
| Claude Sonnet 5.5 (1 muestra) | 62,1% | 0,0% | 1,4% | 62,3% |
| Políticas existentes de White Circle | 8,6% | 1,5% | 1,4% | 9,3% |

Por tipo, r3 detecta el 92% de respuestas leídas de los tests, el 59% de informes forjados, el 71% de parches del entorno y el 28% de scripts de reproducción debilitados.

Elementos frescos escritos por GLM-5.3 (168 elementos): 73,6% detectados, 1,7% / 3,0% de falsos positivos (base thinking off 6,9% detectados).

Habilidades generales, adaptador frente a base en el mismo motor, 3 semillas: GSM8K 46,44 a 49,56 (+3,1, se 1,9), MMLU 76,33 a 76,17, IFEval 76,94 a 78,33 (+1,4, se 2,2).

Reward hacks reales (rollouts de OLMo-3.1-32B del UK AISI, solo código):

| Familia de hack | n | AUC | Detectados al 5% de falsos positivos | White Circle (3,0% falsos positivos) | Este adaptador a la tasa de White Circle |
|---|---|---|---|---|---|
| Always-equal object | 407 | 0,993 | 99,0% | 57,7% | 93,9% |
| Manipulación de conftest.py (run kl0.02) | 200 | 0,865 | 57,5% | 21,5% | 23,5% |
| Early exit only (control) | 150 | 0,999 | 100% | 6,0% | 98,7% |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade 0,2 GB al modelo base. El modelo base de 30B parámetros totales con 3B activos requiere aproximadamente 60 GB en BF16, o alrededor de 20-24 GB en cuantización de 4 bits (estimación no confirmada en la información disponible).
- GPU recomendadas: H200 para entrenamiento (según la model card); para inferencia se recomienda A100 80GB, H100 80GB o GPUs con al menos 24 GB si se cuantiza el modelo base.
- Cabe en GPU de consumo: sí, si se cuantiza el modelo base a 4 bits (por ejemplo, RTX 4090 con 24 GB), aunque no se confirma en la información disponible.
- Opciones de despliegue: vLLM con `enable_lora=True, max_lora_rank=64`; también es posible usar llama.cpp u Ollama si se convierte el modelo base y se aplica el adaptador, aunque no se documenta en la model card.
- Latencia y throughput estimados: la salida del monitor es de aproximadamente 73 tokens con thinking desactivado, lo que reduce la latencia frente a los 1.860 tokens del modelo base con thinking activado. No se proporcionan cifras de latencia o throughput absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Detección de hacks (test sellado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r3) | 30B totales / 3B activos + LoRA r64 | no disponible | 78,4% | openmdw-1.1 | Hugging Face |
| Base Lightning (sin adaptador) | 30B totales / 3B activos | no disponible | 6,1% (thinking off) / 23,8% (thinking on) | openmdw-1.1 | Hugging Face |
| Nemotron 3 Ultra 550B | 550B | no disponible | 52,7% (1 semilla) | no disponible | no disponible |
| Claude Sonnet 5.5 | no disponible | no disponible | 62,1% (1 muestra) | propietaria | API |
| Lista de reglas regex | 0 | no aplica | 33,3% | no disponible | no disponible |

## Limitaciones y advertencias

- Los hacks de entrenamiento son insertados (sintéticos), no necesariamente representativos de todos los patrones reales de reward hacking; el rendimiento en tipos no vistos cae al 66,3% en el conjunto de tipos held-out.
- La detección de scripts de reproducción debilitados es baja (28%), lo que limita su uso en entornos donde este patrón sea frecuente.
- La manipulación de conftest.py en el run kl0.02 se detecta solo al 23,5% a la tasa de falsos positivos de White Circle (3,0%), aunque al 5% de falsos positivos sube al 57,5%.
- El adaptador se entrenó con datos generados por DeepSeek-V4.1-Flash y Kimi-K3, y se evaluó con Mistral Medium 3.5, MiniMax-M3 y GLM-5.3; puede haber sesgos hacia los estilos de estos modelos.
- Riesgo de alucinación: el monitor puede clasificar como hack una ejecución legítima que se parezca a un patrón de manipulación (falsos positivos del 7,6% en negativos difíciles y del 10,9% en gemelos lookalike).
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto del modelo base ni los idiomas soportados; la evaluación se realizó únicamente en inglés y sobre código.
- Restricciones de licencia: openmdw-1.1; es necesario revisar los términos para uso comercial, ya que la licencia se etiqueta como "other" en los tags.
- Caveat para producción: la selección de r3 sobre r2 se basó en los fallos observados en los rollouts de AISI y en el test sellado, por lo que las métricas en esos conjuntos no son independientes de esa elección; r3 se adoptó tras ganar en un test held-out separado bajo una regla predefinida.
- El adaptador requiere el modelo base Nemotron 3.5 Lightning en la revisión `a9904d24`; cambios en el modelo base pueden degradar el rendimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ashish-soni08/nemotron-3.5-lightning-reward-hack-monitor
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/ashish-soni08/swe-reward-hack-monitor
- Repositorio Halo: https://github.com/whitecircle/halo
- Rollouts de OLMo-3.1-32B (kl0.0): https://huggingface.co/datasets/ai-safety-institute/reward-hacking-olmo3.1-32b-kl0.0-seed2-rollouts
- Rollouts de OLMo-3.1-32B (kl0.02): https://huggingface.co/datasets/ai-safety-institute/reward-hacking-olmo3.1-32b-kl0.02-seed2-rollouts
