# IgnatiosBekis/smolvla-isaac-so100-grpo

## Resumen

SmolVLA Isaac SO100 GRPO es un modelo de política visuomotora para robótica de manipulación, desarrollado por IgnatiosBekis como parte del proyecto smolvla-so-arm. Se trata de un ajuste fino del checkpoint SFT IgnatiosBekis/smolvla-isaac-so100-sft, que a su vez deriva de la familia SmolVLA (Small Vision-Language-Action) integrada en la librería LeRobot de Hugging Face. El modelo resuelve una tarea concreta de pick-and-place: coger un cubo sobre una mesa simulada y colocarlo en una posición objetivo, usando el brazo robótico de bajo coste SO-100 dentro de un gemelo digital en Isaac Sim.

La relevancia del modelo es metodológica más que de producto: demuestra un pipeline completo de ajuste supervisado (SFT) seguido de aprendizaje por refuerzo online con GRPO y exploración Flow-SDE sobre un modelo VLA. El autor reporta una mejora de éxito de 14/30 a 18/30 en estados iniciales emparejados, aunque sin significación estadística (McNemar p = 0,42). Es, por tanto, un artefacto de investigación reproducible, no un modelo listo para producción general.

Con 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, el modelo es lo bastante pequeño para ejecutarse en GPU de consumo, lo que lo hace útil como banco de pruebas para técnicas de RL aplicadas a políticas robóticas. La licencia Apache 2.0 facilita su reutilización y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA, familia LeRobot); detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA, una arquitectura de política visuomotora que combina un codificador visual, un componente lingüístico para las instrucciones de tarea y un cabezal de acción, empaquetada en el formato de LeRobot. El checkpoint publicado es el resultado de aplicar GRPO (Group Relative Policy Optimization) online sobre el modelo SFT previo, con exploración Flow-SDE y una recompensa por etapas (staged reward) definida en el gemelo digital aleatorizado de Isaac Sim.

El entrenamiento de RL consistió en 10 iteraciones de 80 episodios cada una, con grupos de 5 y ventaja calculada como retorno menos la media del grupo. No se especifican en la información disponible el número de tokens, la composición del dataset de SFT ni si hubo RLHF o DPO adicionales. La innovación destacable es la combinación de Flow-SDE para exploración en políticas de flujo con GRPO, aplicada a una tarea de manipulación realista en simulación.

## Capacidades

- Generación de acciones de manipulación robótica (política visuomotora) para el brazo SO-100 en entornos Isaac Sim.
- Ejecución de tareas de pick-and-place guiadas por instrucción y observación visual.
- Aprendizaje por refuerzo online con recompensa por etapas (capacidad del pipeline, no del modelo en inferencia).
- Exploración estocástica mediante Flow-SDE durante el entrenamiento.
- Integración con la librería LeRobot para carga, evaluación y despliegue.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo general ni visión fuera del contexto robótico.

## Casos de uso

- Investigación en RL para robótica: servir como checkpoint de partida para reproducir el pipeline SFT + GRPO y comparar variantes de recompensa o exploración en el gemelo digital.
- Evaluación de políticas VLA en simulación: usar el modelo para medir tasas de éxito en tareas de pick-and-place con estados iniciales emparejados, siguiendo el protocolo del proyecto.
- Benchmark de técnicas de RL: comparar GRPO con Flow-SDE frente a otras variantes (PPO, DPO) sobre el mismo modelo base SFT en Isaac Sim.
- Desarrollo de gemelos digitales: integrar el modelo en escenarios Isaac Sim aleatorizados para validar robustez ante cambios de posición y apariencia del cubo.
- Prototipado de bajo coste: al tener 450 M de parámetros y 0,9 GB, permite iterar en GPU de consumo antes de escalar a hardware mayor.
- Educación y divulgación: ejemplo didáctico de un pipeline completo de VLA con SFT y RL, con código y protocolo de evaluación abiertos en el repositorio del proyecto.
- Transferencia sim-to-real exploratoria: punto de partida para probar el modelo en el brazo SO-100 físico, aunque sin garantías documentadas de éxito.

## Benchmarks y rendimiento

| Gemelo nominal, 30 estados iniciales emparejados | SFT | Este modelo |
|---|---|---|
| Éxito | 14/30 | 18/30 (McNemar p = 0,42, no significativo) |
| Fallos que nunca sujetaron el cubo | 13 | 8 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es de robótica y no de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32 para 450 M de parámetros; menos en fp16 o cuantización, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas (RTX 20xx en adelante).
- Opciones de despliegue: LeRobot como librería principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del entorno Isaac Sim y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA Isaac SO100 GRPO (este) | 450 M | no disponible | 18/30 éxito en gemelo nominal | Apache 2.0 | Hugging Face |
| SmolVLA Isaac SO100 SFT (base) | 450 M (estimado) | no disponible | 14/30 éxito en gemelo nominal | Apache 2.0 (según repo base) | Hugging Face |
| SmolVLA original (LeRobot) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

No se dispone de datos de otros modelos comparables de la misma categoría (VLA para SO-100) en la información proporcionada.

## Limitaciones y advertencias

- El resultado principal no es estadísticamente significativo (McNemar p = 0,42); la mejora sobre el SFT puede deberse al azar.
- Entrenado y evaluado únicamente en simulación (Isaac Sim); no hay evidencia de transferencia al robot físico SO-100.
- Tarea muy acotada: pick-and-place de un cubo en un gemelo digital concreto; no generaliza a otras tareas ni objetos.
- Sin datos sobre sesgos, alucinación o comportamiento fuera de distribución; al ser una política robótica, los riesgos son de ejecución física, no de contenido.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias (LeRobot, SmolVLA) deben verificarse por separado.
- Solo 17 descargas y 0 likes en el momento de la ficha; ecosistema y soporte muy limitados.
- No se documentan cuantizaciones, contextos ni idiomas; no debe tratarse como un modelo de lenguaje general.

## Enlaces

- Hugging Face: https://huggingface.co/IgnatiosBekis/smolvla-isaac-so100-grpo
- Modelo base SFT: https://huggingface.co/IgnatiosBekis/smolvla-isaac-so100-sft
- Repositorio del proyecto: https://github.com/IgnatiosDalampekis/smolvla-soarm
- LeRobot (librería): no disponible enlace directo en la información proporcionada
