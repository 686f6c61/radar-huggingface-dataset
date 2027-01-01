# alexhegit/microduck-roulade

## Resumen

`alexhegit/microduck-roulade` es una política de control para el robot caminante Microduck, publicada por el usuario alexhegit como mirror de un modelo mantenido en el repositorio `alexhegit/microduck-policies` (variante `roulade-xl330-unilab-v1`). El modelo implementa una habilidad motriz concreta: ejecutar una voltereta hacia delante (roulade) desde la posición de pie y volver a levantarse. Fue entrenado mediante aprendizaje por refuerzo (PPO) sobre el simulador MuJoCo y exportado en formato ONNX para su uso en la Microduck Arena.

La política recibe 61 observaciones y emite 14 objetivos de posición articular a 50 Hz, lo que la sitúa como un controlador reactivo de baja latencia, no como un modelo de lenguaje. Su relevancia radica en que forma parte de un ecosistema abierto de políticas robóticas para el robot Microduck de Pollen Robotics, y en que el autor indica que fue entrenada empleando una GPU AMD con ROCm, un caso poco habitual en el entrenamiento de políticas de RL.

El repositorio es pequeño (0,0 GB) y se mantiene únicamente por compatibilidad con entradas existentes de la Arena; las versiones nuevas se publican en `alexhegit/microduck-policies`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para RL (salida de 14 objetivos de posición articular a partir de 61 observaciones, 50 Hz); arquitectura interna de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica (control reactivo por paso, 50 Hz); no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se indican variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`; mismo SHA-256 que `roulade-xl330-unilab-v1.onnx`) |

## Arquitectura y entrenamiento

El modelo es una política de acción para robótica entrenada con PPO (Proximal Policy Optimization) sobre el simulador MuJoCo, concretamente con el framework `microduck_rl_unilab` del repositorio `rocPAI-Forge/microduck_rl_unilab`. La política fine-tunea una habilidad previa denominada `roulade` del proyecto `microduck_rl` upstream, y ejecuta una voltereta completa desde la posición de pie. La arquitectura interna de la red (número de capas, dimensiones ocultas, etc.) no se detalla en la model card.

El entrenamiento se realizó en una GPU AMD con ROCm. La política se exportó a ONNX y se integró en la Microduck Arena (`pollen-robotics/microduck-arena`) bajo el evento `got-a-talent`. No se documentan datos sobre volumen de simulación, número de pasos, composición del dataset ni uso de técnicas como RLHF o DPO (no aplicables a este dominio). Tampoco se indican innovaciones técnicas específicas más allá del propio flujo de entrenamiento PPO y la exportación a ONNX.

## Capacidades

- Ejecución de una voltereta hacia delante desde la posición de pie y vuelta a levantarse.
- Control reactivo a 50 Hz con 61 observaciones de entrada y 14 objetivos de posición articular de salida.
- Exportación a ONNX para inferencia portable en distintos runtimes.
- Integración directa en la Microduck Arena de Pollen Robotics.
- No soporta generación de texto, visión, tool calling, agentes ni capacidades multilingües (modelo de robótica, no lingüístico).
- Capacidades adicionales distintas de la habilidad de roulade: no disponibles.

## Casos de uso

- Ejecución de acrobacias en el robot Microduck: la política permite que el robot realice una voltereta desde la posición de pie y se levante, gracias a su salida de 14 objetivos articulares a 50 Hz.
- Participación en la Microduck Arena: está pensada para el evento `got-a-talent` de la Arena de Pollen Robotics, por lo que su uso directo es la competición y demostración en ese entorno.
- Investigación en RL para robótica: sirve como punto de partida para fine-tuning de habilidades motrices con `microduck_rl_unilab`, ya que el autor indica que se obtiene por fine-tuning de `roulade`.
- Integración en pipelines de simulación MuJoCo: al exportarse en ONNX, puede evaluarse en simulación con MuJoCo para validar políticas antes de transferirlas al hardware.
- Comparación de metodologías de entrenamiento: resulta útil como referencia para estudiar entrenamiento PPO con ROCm frente a CUDA, ya que el autor destaca el uso de una GPU AMD.
- Despliegue en entornos con hardware heterogéneo: el formato ONNX permite ejecutar la política en runtimes compatibles sin depender de un stack concreto.
- Uso educativo en robótica: el repositorio pequeño y la licencia Apache-2.0 facilitan su uso como ejemplo práctico de políticas RL exportadas a ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la política tiene 61 entradas y 14 salidas y un repositorio de 0,0 GB, por lo que el consumo es mínimo, aunque el tamaño exacto del modelo no se publica.
- GPU recomendadas: no disponible; el autor menciona haber entrenado en una GPU AMD con ROCm, sin especificar modelo.
- Compatibilidad con GPU de consumo: probablemente sí, dado el tamaño despreciable del repositorio y el formato ONNX, pero no se dispone de confirmación explícita.
- Opciones de despliegue: inferencia ONNX (ONNX Runtime); integración en la Microduck Arena; no se documentan soportes concretos como vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: la política opera a 50 Hz de forma nominal; no se publican medidas de latencia o throughput adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones/acciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alexhegit/microduck-roulade` | Política PPO para Microduck | 61 obs / 14 acciones a 50 Hz | Apache-2.0 | Mirror en ONNX; versión mantenida en `alexhegit/microduck-policies` |
| `roulade-xl330-unilab-v1` | Política PPO para Microduck | Mismo SHA-256 que `policy.onnx` | Apache-2.0 | Versión principal en `alexhegit/microduck-policies` |
| Upstream `microduck_rl` (roulade) | Política PPO base | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; es un modelo de control robótico y no se documentan sesgos específicos.
- Riesgo de alucinación: no aplicable en el sentido lingüístico; sí existe riesgo de fallo de la política ante estados fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no es lingüístico y su entrada es el vector de 61 observaciones del robot.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; no obstante, el modelo es un mirror y el mantenimiento activo está en `alexhegit/microduck-policies`.
- Caveat importante: el autor indica que este repositorio solo se mantiene para entradas existentes de la Arena y que las versiones nuevas se publican en `alexhegit/microduck-policies`; conviene usar la versión mantenida en producción.
- El SHA-256 de `policy.onnx` coincide con el de `roulade-xl330-unilab-v1.onnx`, por lo que cualquier cambio futuro en la versión mantenida no se reflejará aquí.
- Solo se documenta la habilidad de roulade; no hay información sobre robustez ante perturbaciones, simulación a real ni condiciones de hardware específicas.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-roulade
- Repositorio mantenido: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/roulade-xl330-unilab-v1
- ONNX de la versión mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/roulade-xl330-unilab-v1/roulade-xl330-unilab-v1.onnx
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
