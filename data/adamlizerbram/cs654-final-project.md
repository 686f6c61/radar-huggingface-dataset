# adamlizerbram/cs654-final-project

## Resumen

Este repositorio contiene los pesos finales del proyecto de fin de curso CS 654 (Reinforcement Learning) de adamlizerbram, que compara tres aproximaciones al control de un vehículo autónomo en el entorno `highway-fast-v0` de highway-env: un agente DQN entrenado con Stable-Baselines3, el modelo de lenguaje Laya afinado para juzgar acciones de conducción, y una combinación de ambos mediante un escudo de seguridad (safety shield) basado en Laya. No es un modelo de propósito general, sino un artefacto académico reproducible con checkpoints concretos y una metodología de evaluación documentada.

El componente más interesante es `laya-highway`, un afinado de `convaiinnovations/laya` que responde dos preguntas sobre una descripción textual del entorno: si una acción propuesta es segura (etiqueta `noul`) y cuál es la acción legal más segura con buen progreso (etiqueta `choice`). Las etiquetas se generan por simulación, no por anotación humana, aplicando cada acción sobre una copia del simulador con un horizonte de 3 segundos.

El resultado práctico es que el escudo de Laya reduce la tasa de colisión del DQN de 3M pasos del 14% al 9%, a costa de bajar la velocidad media de 28,89 a 24,80 m/s. El valor del repositorio está en demostrar un pipeline completo de verificación de políticas RL con un modelo de lenguaje calibrado, más que en ofrecer un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base `convaiinnovations/laya` no se detalla en la información proporcionada; el componente DQN es un MLP 256x256) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el DQN se distribuye como `.zip` de Stable-Baselines3) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Laya); `.zip` de Stable-Baselines3 (DQN) |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias de artefactos. Por un lado, agentes DQN de Stable-Baselines3 entrenados sobre `highway-fast-v0` con observación Kinematics y acciones meta discretas, usando la configuración del quickstart de highway-env: MLP de 256x256, learning rate 5e-4, buffer de 15.000 transiciones, batch de 32, gamma 0.8 y actualización de la red objetivo cada 50 pasos. Se incluyen un checkpoint de 3M pasos (semilla 0) y cinco checkpoints de 20k pasos (semillas 0 a 4).

Por otro lado, `laya-highway` es un afinado de Laya con `laya-train` (versión 0.4.30) sobre una A100: 4 épocas con el objetivo `rlcd` por defecto, `--shuffle-options`, batch efectivo de 64, 16.805 ítems de entrenamiento y 400 de calibración. Las etiquetas provienen de simulación: para cada estado y acción legal se ejecuta una copia del simulador que mantiene carril y velocidad durante dos pasos más; una acción es insegura si la copia colisiona o el hueco en el mismo carril baja de 5 m. La etiqueta de acción es la acción segura con mayor progreso. Se aplicó escalado de temperatura con T = 5,0 para ambos tipos de pregunta.

## Capacidades

- Clasificación binaria de seguridad de acciones de conducción (segura/insegura) a partir de una descripción textual del estado del entorno.
- Selección de la acción legal más segura con buen progreso entre las disponibles.
- Calibración de probabilidades mediante escalado de temperatura, con ECE de 0,025 (seguridad) y 0,048 (acción) en validación.
- Actuación como escudo de seguridad sobre una política RL externa: filtra acciones propuestas antes de ejecutarlas.
- Política de conducción autónoma independiente (Laya sola) en `highway-fast-v0`.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo thinking según la información disponible.

## Casos de uso

- Verificación de políticas RL en entornos de simulación: usar `laya-highway` como escudo que evalúa cada acción propuesta por un agente DQN antes de ejecutarla, reduciendo colisiones del 14% al 9% en la evaluación documentada.
- Investigación académica reproducible: el repositorio incluye seeds de entrenamiento (0-299), validación (10000-10049) y evaluación (100000+) separadas, lo que permite replicar el experimento completo con los scripts del repositorio de GitHub.
- Estudio de calibración en modelos de lenguaje: el pipeline de escalado de temperatura con T = 5,0 y las métricas ECE antes/después sirven como referencia para calibrar clasificadores binarios derivados de LLM.
- Benchmark de políticas de conducción: comparar DQN de 20k pasos frente a DQN de 3M pasos y frente a Laya sola bajo las mismas condiciones de evaluación (seeds 100000-100099).
- Docencia en reinforcement learning: el proyecto ilustra el ciclo completo de definir recompensas, generar etiquetas por simulación, afinar un modelo de lenguaje y medir el impacto de un escudo de seguridad.
- Prototipado de safety shields textuales: el formato de descripción de estado y las dos preguntas (`noul` y `choice`) pueden adaptarse a otros entornos con descripciones textuales estructuradas.

## Benchmarks y rendimiento

Evaluación del DQN en seeds 100000-100099 (no usados en entrenamiento):

| Checkpoint | Episodios | Tasa de colisión | Velocidad media (m/s) | Recompensa media |
|---|---:|---:|---:|---:|
| `dqn_20k/` (media de 5 semillas) | 500 | 31% ± 19% | 23,53 | 20,23 |
| `dqn_3m/` | 100 | 14% ± 7% | 28,89 | 26,46 |
| `dqn_3m/` + escudo Laya (umbral 0,50) | No disponible | 9% | 24,80 | No disponible |

Validación de `laya-highway` antes y después del afinado:

| Pregunta | Ítems | Precisión | ECE |
|---|---:|---:|---:|
| Seguridad | 2.754 | 0,503 → 0,947 | 0,303 → 0,025 |
| Acción | 697 | 0,144 → 0,891 | 0,586 → 0,048 |

El 99% de las predicciones de P(insegura) caen por debajo de 0,1 o en 0,9 o más, con ambos grupos bien calibrados. Un 6,2% de las acciones realmente inseguras se puntúan por debajo de 0,1.

## Requisitos de hardware

- El afinado de Laya se realizó en una A100; el repositorio ocupa 0,8 GB, lo que sugiere que la inferencia del checkpoint afinado cabe en GPUs de consumo, aunque no se especifica el tamaño del modelo base.
- El DQN es un MLP de 256x256 y se ejecuta en CPU sin problema.
- Despliegue del DQN mediante Stable-Baselines3 (`DQN.load`) y del componente Laya mediante la librería `laya` (`laya.load`).
- No se documentan latencias ni throughput para ninguno de los componentes.
- Para reproducir el entrenamiento completo se requiere una A100 según la model card; no hay datos sobre requisitos de VRAM en inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `adamlizerbram/cs654-final-project` (DQN 3M) | RL tabular/MLP sobre highway-env | MLP 256x256 | No aplica | 14% colisiones, 28,89 m/s | Apache 2.0 |
| `adamlizerbram/cs654-final-project` (Laya + escudo) | LLM afinado como shield | No disponible | No disponible | 9% colisiones, 24,80 m/s | Apache 2.0 |
| `convaiinnovations/laya` (modelo base) | LLM multimodal | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (LLM como safety shield en entornos de conducción) en la documentación proporcionada.

## Limitaciones y advertencias

- Las etiquetas de seguridad imitan una regla de lookahead de 3 segundos, no a un conductor óptimo; el modelo hereda los sesgos de esa regla.
- `highway-fast-v0` usa física gruesa a 5 Hz, lo que limita la fidelidad de las etiquetas y de las evaluaciones.
- El modelo lee un formato de texto fijo; descripciones de estado distintas quedan fuera de distribución y pueden degradar la precisión sin aviso.
- El escudo reduce colisiones pero también la velocidad media (de 28,89 a 24,80 m/s), un compromiso que puede no ser aceptable en todos los contextos.
- Un 6,2% de acciones realmente inseguras se clasifican con probabilidad inferior a 0,1, lo que implica falsos negativos del escudo.
- Es un artefacto académico sin validación fuera de highway-env; no debe usarse en sistemas de conducción reales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `convaiinnovations/laya` puede tener condiciones adicionales no reflejadas en esta ficha.
- No hay información sobre sesgos lingüísticos o culturales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adamlizerbram/cs654-final-project
- Código, pipeline de datos y resultados completos: https://github.com/adamlizerbram/CS654-Final-Project
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Documentación de highway-env: https://highway-env.farama.org/
- Quickstart de highway-env: https://highway-env.farama.org/quickstart
