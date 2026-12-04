# IgnatiosBekis/smolvla-isaac-so100-sft

## Resumen

SmolVLA Isaac SO100 SFT es un modelo de vision-lenguaje-accion (VLA) para control robótico, desarrollado por IgnatiosBekis. Se trata de un ajuste fino supervisado (SFT) de `lerobot/smolvla_base` sobre 50 demostraciones guionizadas grabadas en un gemelo digital en Isaac Sim de un escritorio real, usando el brazo robótico SO-100 y una única cámara frontal. El modelo resuelve la tarea concreta de introducir un cubo dentro de una taza.

El modelo es relevante como ejemplo de pipeline sim-to-real: entrena en simulación con aleatorización de dominio (poses, masas, fricción, ganancias de accionamiento e imagen) y se evalúa en el gemelo nominal, con la intención de transferir la política a un robot físico. Con 450 millones de parámetros y licencia Apache 2.0, es un caso práctico de ajuste de un VLA pequeño sobre datos sintéticos.

La información pública es escasa: no hay datos de benchmarks estándar de razonamiento o lenguaje, ni especificaciones detalladas de contexto o idiomas. La evaluación disponible se limita a la tasa de éxito en la tarea de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en SmolVLA; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un VLA de la familia SmolVLA integrado en la librería LeRobot. La arquitectura interna concreta (composición de vision encoder, modelo de lenguaje y cabeza de acción) no se detalla en la información proporcionada. El ajuste fino se realizó con aprendizaje supervisado sobre 50 demostraciones guionizadas, con batch de 8 y 20.000 pasos de entrenamiento.

Los datos provienen del gemelo digital en Isaac Sim del escritorio real, con el modelo de brazo SO-100 y una sola cámara frontal. Se aplicó aleatorización de dominio sobre poses, masas, fricción, ganancias de accionamiento e imagen, lo que busca mejorar la robustez y la transferencia sim-to-real. El dataset asociado es `IgnatiosBekis/isaac-so100-cube-into-mug`. No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineación.

## Capacidades

- Control robótico de manipulación: genera acciones para el brazo SO-100 orientadas a la tarea de introducir un cubo en una taza.
- Política visomotora: utiliza únicamente una cámara frontal como entrada visual, junto con el estado del robot.
- Ejecución por chunks: la evaluación se realizó con chunks sincronizados de 50 pasos.
- Entrenamiento en simulación con aleatorización de dominio, orientado a transferencia sim-to-real.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo en la información disponible.

## Casos de uso

- Investigación en sim-to-real: servir como punto de partida para estudiar la brecha entre política entrenada en Isaac Sim y ejecución en el brazo físico SO-100, comparando la tasa de éxito en el gemelo nominal con la del robot real.
- Prototipado de tareas pick-and-place: usar el modelo como referencia para tareas de agarre y colocación de objetos en un espacio de trabajo de escritorio, con una sola cámara.
- Base para ajuste fino con RL: el modelo es el punto de partida del ajuste posterior con GRPO (`smolvla-isaac-so100-grpo`), por lo que sirve como inicialización en pipelines de refinamiento por refuerzo.
- Docencia y reproducción de pipelines LeRobot: el proyecto publica código y protocolo de evaluación, lo que permite reproducir el entrenamiento SFT con 50 demostraciones y 20.000 pasos.
- Evaluación de aleatorización de dominio: permite medir el efecto de variar poses, masas, fricción e imagen sobre la robustez de la política en simulación.
- Benchmark interno de políticas VLA pequeñas: con 450 millones de parámetros, es un candidato para comparar coste computacional frente a VLAs mayores en tareas de manipulación acotadas.

## Benchmarks y rendimiento

| Evaluacion en el gemelo nominal (30 estados iniciales emparejados, chunks sincronizados de 50) | Exito |
|---|---|
| Este modelo (SFT) | 14/30 |
| Tras RL, mejor checkpoint (`IgnatiosBekis/smolvla-isaac-so100-grpo`) | 18/30 (no significativo) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors, la inferencia en precisión completa requiere del orden de 1-2 GB de pesos, más memoria para el encoder visual y el estado del entorno.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma en la documentación.
- Opciones de despliegue: librería LeRobot; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA Isaac SO100 SFT (este modelo) | 450 M | no disponible | Manipulación SO-100 (cubo en taza) | Apache 2.0 | Hugging Face |
| `lerobot/smolvla_base` | no disponible | no disponible | VLA base para control robótico | no disponible | Hugging Face |
| `IgnatiosBekis/smolvla-isaac-so100-grpo` | no disponible | no disponible | Misma tarea, refinado con RL | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas fuera de esta familia.

## Limitaciones y advertencias

- Tarea muy acotada: entrenado para una única tarea (cubo dentro de taza) y un único robot (SO-100) con una sola cámara frontal.
- Dataset pequeño: solo 50 demostraciones guionizadas, lo que limita la generalización.
- Rendimiento moderado: 14/30 de éxito en el gemelo nominal; la mejora tras RL (18/30) no se considera significativa según la model card.
- Dependencia de simulación: el comportamiento en el robot físico no está cuantificado en la información disponible; la transferencia sim-to-real es un riesgo abierto.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución: no disponibles.
- Idiomas y contexto: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IgnatiosBekis/smolvla-isaac-so100-sft
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo tras RL: https://huggingface.co/IgnatiosBekis/smolvla-isaac-so100-grpo
- Dataset: https://huggingface.co/datasets/IgnatiosBekis/isaac-so100-cube-into-mug
- Repositorio del proyecto: https://github.com/IgnatiosDalampekis/smolvla-soarm
