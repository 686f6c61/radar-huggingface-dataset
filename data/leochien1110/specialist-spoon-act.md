# leochien1110/specialist-spoon-act

## Resumen

`leochien1110/specialist-spoon-act` es un conjunto de checkpoints de investigación para políticas robóticas de manipulación, entrenadas mediante aprendizaje por imitación con la arquitectura ACT (Action Chunking Transformer). El modelo recibe imágenes de una cámara de muñeca y produce acciones para una tarea muy concreta: coger una cuchara y transferirla entre dos cuencos. Lo publica el usuario `leochien1110` en Hugging Face dentro del pipeline `robotics`, con un tamaño de repositorio de 0,6 GB.

La relevancia es limitada y de carácter estrictamente investigador: el propio autor advierte en la model card que no son controladores de robot autónomos ni bundles listos para `from_pretrained`, sino estados de inferencia de entrenamiento tardío. En una evaluación diagnóstica simulada de 30 segundos por checkpoint, ninguno completó la transferencia, por lo que el modelo debe considerarse un artefacto experimental para reproducir o inspeccionar experimentos, no un componente desplegable.

El backbone visual se inicializa desde TorchVision ResNet-18 (IMAGENET1K_V1), referencia distribuida también como `timm/resnet18.tv_in1k` bajo licencia BSD-3-Clause. No se indica una licencia global para el fine-tune completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone visual ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: entrada visual, salida de acciones) |
| Licencia | no disponible para el fine-tune; el backbone ResNet-18 se distribuye bajo BSD-3-Clause (referencia `timm/resnet18.tv_in1k`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a ACT (Action Chunking Transformer), un método de aprendizaje por imitación que combina un encoder visual (en este caso ResNet-18 preentrenado en ImageNet) con un transformer que predice "chunks" de acciones futuras en lugar de una sola acción por paso. Este enfoque reduce el horizonte efectivo de planificación y suaviza el control, algo habitual en tareas de manipulación robótica con datos de demostración limitados.

El entrenamiento se realizó mediante aprendizaje por imitación sobre demostraciones de la tarea concreta de coger una cuchara y transferirla entre cuencos. Los checkpoints publicados corresponden a estados de inferencia de entrenamiento tardío, identificados por el paso del optimizador y el tipo de pesos; cada directorio bajo `checkpoints/` incluye su propio README con el cargador, el preprocesado y las convenciones de acción correspondientes. No se incluyen grabaciones de entrenamiento, estados del optimizador, logs privados ni código ejecutable. No hay información sobre número de tokens, composición del dataset ni uso de RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Generación de acciones robóticas a partir de imágenes de una cámara de muñeca (política visuomotora).
- Predicción de chunks de acciones (action chunking) mediante transformer.
- Ejecución de una única tarea especializada: coger una cuchara y transferirla entre dos cuencos.
- Extracción de características visuales mediante ResNet-18 preentrenado en ImageNet.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de aprendizaje por imitación: el checkpoint permite inspeccionar el estado de una política ACT entrenada para una tarea de manipulación concreta y comparar configuraciones de renderizado entre checkpoints.
- Estudio de action chunking en robótica: sirve como referencia para analizar cómo un transformer de acciones predice secuencias de movimientos a partir de observaciones visuales de muñeca.
- Base para fine-tuning en tareas de transferencia de objetos: al partir de un backbone ResNet-18 y una política ACT ya entrenada, un investigador puede reentrenar sobre demostraciones propias de tareas similares (coger y depositar objetos).
- Evaluación de pipelines de simulación: el autor reporta diagnósticos en simulación de 30 segundos; el checkpoint puede usarse para validar entornos simulados y configuraciones de renderizado antes de pasar a hardware.
- Análisis de fallos en políticas visuomotoras: al no completar la transferencia en la evaluación reportada, el checkpoint es útil para estudiar modos de fallo (deriva, agarre fallido, colisiones) en tareas de manipulación.
- Docencia e investigación en robótica de manipulación: como ejemplo práctico de ACT con backbone ResNet-18 y formato safetensors, adecuado para cursos o laboratorios de imitation learning.
- Integración en bancos de pruebas de políticas robóticas: puede incorporarse como línea base especializada en un benchmark interno de manipulación, siempre con validación independiente antes de cualquier uso físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una evaluación diagnóstica interna: en un diagnóstico simulado de brazo completo de 30 segundos por checkpoint, ninguno de los checkpoints listados completó la transferencia, y las ejecuciones usaron configuraciones de renderizado distintas. El autor indica explícitamente que estos resultados no establecen rendimiento en hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB en safetensors, por lo que la inferencia en precisión nativa debería caber holgadamente en GPU consumer de gama media (orientativo, no confirmado por el autor).
- GPU recomendadas: no disponible; al tratarse de una política ACT con backbone ResNet-18, una GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente en principio, pero el autor no publica requisitos.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible; el autor advierte que no son bundles `from_pretrained` garantizados y que cada checkpoint requiere su propio cargador y preprocesado descritos en el README del directorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas. Como referencia de categoría, ACT es una arquitectura de imitation learning para manipulación robótica, pero no se han proporcionado datos de parámetros, contexto ni rendimiento de este checkpoint ni de posibles alternativas, por lo que la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| specialist-spoon-act | no disponible | no disponible | no completó la transferencia en diagnóstico simulado de 30 s | no disponible (backbone BSD-3-Clause) | Hugging Face, 0 descargas, 0 likes |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente que estos checkpoints no son controladores de robot autónomos ni bundles listos para `from_pretrained`, y que no deben desplegarse en equipamiento físico sin validación independiente.
- En la evaluación diagnóstica simulada de 30 segundos por checkpoint, ninguno completó la tarea de transferencia de la cuchara entre cuencos.
- Las ejecuciones de evaluación usaron configuraciones de renderizado distintas, lo que impide comparar directamente los checkpoints entre sí.
- No se incluyen grabaciones de entrenamiento, estados del optimizador, logs privados ni código ejecutable, lo que limita la reproducibilidad completa del entrenamiento.
- La disponibilidad de checkpoints viene definida por los directorios realmente presentes, no por un calendario de entrenamiento.
- No hay licencia global declarada para el fine-tune; solo se aclara que el backbone ResNet-18 procede de `timm/resnet18.tv_in1k` bajo BSD-3-Clause, sin que ello implique una licencia general para el modelo completo.
- El modelo está especializado en una única tarea y no dispone de capacidades de lenguaje, tool calling ni agentes.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de fallo de política (agarre fallido, trayectorias erróneas) en entornos distintos a los de entrenamiento.
- Restricciones de uso comercial: no disponibles; la ausencia de licencia explícita para el fine-tune debe tratarse como una incertidumbre legal antes de cualquier uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/leochien1110/specialist-spoon-act
- Backbone visual de referencia: https://huggingface.co/timm/resnet18.tv_in1k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
