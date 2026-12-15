# daiyunwei1998/act_cup_stacking_r0

## Resumen

`daiyunwei1998/act_cup_stacking_r0` es una política de imitación basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705 que predice bloques cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de robótica de Hugging Face, y está asociado al dataset `daiyunwei1998/cup_stacking_r0`, orientado a la tarea de apilar vasos.

La relevancia de este modelo es acotada: se trata de un checkpoint de investigación con 51.673.736 parámetros (aproximadamente 51,7 millones) y un tamaño de repositorio de 0,2 GB, sin descargas ni likes en el momento de la consulta. No es un modelo de lenguaje generalista, sino un controlador robótico específico para una tarea concreta, lo que condiciona por completo sus capacidades y su evaluación.

Al estar etiquetado con `pipeline_tag: robotics` y la librería `lerobot`, su uso previsto es la inferencia sobre un robot físico (por ejemplo, el brazo SO-100 follower que aparece en los comandos de evaluación de la model card) o la reutilización como punto de partida para reentrenamiento con nuevos datos de teleoperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con transformer y decodificador de chunks de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un chunk de acciones futuras de longitud fija. La arquitectura combina un encoder de observaciones (típicamente visual, con un backbone tipo ResNet) con un transformer que modela la secuencia de acciones y un decodificador que emite el chunk completo. Esta formulación reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad en tareas de manipulación de precisión.

El entrenamiento se realiza a partir de datos de teleoperación, en este caso el dataset `daiyunwei1998/cup_stacking_r0`, que contiene episodios de la tarea de apilar vasos. La model card no proporciona el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO; en el caso de ACT, el paradigma es de imitación supervisada sobre demostraciones, no de ajuste por preferencias. Tampoco se documentan innovaciones adicionales más allá del propio mecanismo de action chunking descrito en el paper.

## Capacidades

- Predicción de chunks de acciones para control robótico en tareas de manipulación.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Control de robots compatibles con LeRobot, como el SO-100 follower citado en los comandos de evaluación.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas ni visión generalista.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües (no aplica a un modelo de robótica).

## Casos de uso

- Apilado de vasos en laboratorio: el modelo está entrenado específicamente para la tarea `cup_stacking_r0`, por lo que su uso directo es la ejecución de esa tarea sobre un robot SO-100 follower mediante `lerobot-record` con `--policy.path` apuntando al checkpoint.
- Punto de partida para reentrenamiento: al estar publicado con LeRobot, puede usarse como inicialización o referencia para entrenar políticas ACT con nuevos datasets de teleoperación mediante `lerobot-train --policy.type=act`.
- Evaluación de métodos de imitación: sirve como baseline reproducible para comparar variantes de ACT, longitudes de chunk o estrategias de aumento de datos en tareas de manipulación.
- Docencia e investigación en robótica: su tamaño reducido (51,7 M de parámetros, 0,2 GB) permite experimentar en entornos académicos con recursos limitados.
- Integración en pipelines de LeRobot: el checkpoint puede cargarse desde el Hub o localmente y combinarse con los scripts de grabación y evaluación de la librería.
- Validación de infraestructura de entrenamiento: útil para verificar que el flujo `lerobot-train` + `lerobot-record` funciona correctamente antes de escalar a tareas o datasets mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), la huella en memoria es del orden de cientos de MB, pero no se documenta el pico real durante la inferencia.
- GPU recomendadas: no disponible. Los comandos de la model card usan `--policy.device=cuda`, lo que indica que se espera una GPU NVIDIA, pero no se especifica modelo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del checkpoint, aunque no se confirma en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`), con soporte de carga desde el Hub o desde checkpoint local.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| daiyunwei1998/act_cup_stacking_r0 | 51.673.736 | no disponible | no disponible | apache-2.0 | Hub de Hugging Face, 0 descargas |
| Otras políticas ACT en LeRobot | no disponible | no disponible | no disponible | variable | Hub de Hugging Face |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | no disponible | no disponible | no disponible | variable | Hub de Hugging Face |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo específico de tarea: entrenado para `cup_stacking_r0`; no generaliza a otras tareas de manipulación sin reentrenamiento.
- Sin métricas publicadas: no hay tasas de éxito ni evaluaciones que permitan estimar su fiabilidad en producción.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validación externa.
- Dependencia de LeRobot: requiere el ecosistema LeRobot y robots compatibles (por ejemplo, SO-100 follower) para su despliegue.
- Riesgo de sobreajuste al dataset de teleoperación: al ser un checkpoint de imitación sobre un único dataset, su comportamiento fuera de la distribución de entrenamiento es incierto.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto, código o razonamiento lingüístico.
- Sesgos y alucinaciones: no aplican en el sentido habitual de modelos generativos de texto, pero sí existe riesgo de acciones erróneas o inseguras en el robot si la política se ejecuta fuera de las condiciones de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/daiyunwei1998/act_cup_stacking_r0
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset asociado: daiyunwei1998/cup_stacking_r0 (referenciado en la model card; no se proporciona URL directa en la información disponible)
