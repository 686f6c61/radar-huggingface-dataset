# Faless/act-piper-apples-sim

## Resumen

`Faless/act-piper-apples-sim` es un checkpoint de política robótica basada en ACT (Action Chunking Transformer) entrenada para la tarea de recolección de manzanas con un brazo AgileX PiPER de 6 articulaciones y pinza paralela. Lo publica el usuario Faless dentro del ecosistema LeRobot de Hugging Face, y deriva del estudio de recolección de manzanas del grupo AIRLab-POLIMI, cuyo código y conjunto de datos asociados están publicados en abierto.

El modelo consume dos cámaras (muñeca y frontal) a resolución 360x640 junto con un vector de estado de 8 dimensiones (6 articulaciones, posición de pinza y esfuerzo de pinza) y produce acciones de 7 dimensiones en bloques de 43 pasos. Se entrenó sobre 600 episodios de teleoperación en simulación (165 000 pasos, batch 32, learning rate 1e-5) con un backbone ResNet-18 inicializado en ImageNet.

Su relevancia radica en que sirve como línea base reproducible y ligera (repo de 0,6 GB) para políticas de manipulación en espacio de articulaciones, con resultados cuantitativos publicados en simulación (556/609 manzanas en el conjunto principal y 546/609 en el conjunto reservado) y licencia Apache 2.0, lo que facilita su reutilización en investigación y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación por chunks de 43 acciones; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada o salida de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT, un transformer de imitación que predice secuencias de acciones (chunks) en lugar de una única acción por paso. La entrada visual procede de dos cámaras (`observation.images.ego` y `observation.images.front`) a 360x640, procesadas por un backbone ResNet-18 preentrenado en ImageNet. La entrada de estado tiene 8 dimensiones (6 articulaciones del brazo, posición de la pinza y esfuerzo de la pinza) y la salida es un vector de acción de 7 dimensiones (6 articulaciones más pinza), emitido en chunks de 43 pasos.

El entrenamiento se realizó sobre el conjunto `AIRLab-POLIMI/piper-apples-sim-teleop`, compuesto por 600 episodios de teleoperación en simulación. Se ejecutaron 165 000 pasos de entrenamiento con tamaño de batch 32 y learning rate 1e-5. El checkpoint principal usado en el estudio es `checkpoints/165000`; los checkpoints `099000` y `132000` corresponden a etapas anteriores de la misma ejecución. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Generación de acciones de control robótico en espacio de articulaciones para un brazo de 6 ejes con pinza paralela.
- Política de imitación entrenada específicamente para la tarea de recolección de manzanas en simulación.
- Procesamiento de entrada multimodal visual: dos cámaras simultáneas (muñeca y frontal) a 360x640.
- Fusión de observaciones visuales con estado propioceptivo de 8 dimensiones (articulaciones, posición y esfuerzo de pinza).
- Predicción de acciones en chunks de 43 pasos, lo que reduce la frecuencia de replanificación y suaviza la ejecución.
- Integración nativa con la librería LeRobot (`ACTPolicy.from_pretrained`).
- No soporta tool calling, function calling, agentes conversacionales ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Línea base de investigación en imitación robótica: el checkpoint permite reproducir los resultados del estudio AIRLab-POLIMI (556/609 manzanas en test principal) y comparar nuevas políticas contra una referencia pública con licencia permisiva.
- Prototipado de pipelines de recolección agrícola en simulación: se puede cargar el checkpoint en LeRobot y evaluar la política sobre el conjunto `piper-apples-sim-teleop` antes de transferir a hardware real.
- Evaluación de técnicas de chunking de acciones: al estar entrenado con chunks de 43 pasos, sirve para estudiar el efecto del tamaño de chunk en estabilidad y tasa de éxito.
- Desarrollo de sistemas de percepción dual-cámara: el modelo ejemplifica cómo combinar una cámara de muñeca y una frontal con estado propioceptivo, útil como plantilla para otras tareas de manipulación.
- Benchmarking de backbones visuales: al usar ResNet-18 preentrenado en ImageNet, permite comparar su rendimiento frente a alternativas (ViT, ConvNeXt) en tareas de imitación con presupuesto de cómputo limitado.
- Docencia y formación en robótica de imitación: el repositorio de 0,6 GB y la integración con LeRobot lo hacen adecuado para cursos prácticos donde se entrena y despliega una política ACT completa.
- Validación de transferencia sim-a-real: el estudio asociado incluye código de simulación y de robot, por lo que el checkpoint puede usarse como punto de partida para experimentos de transferencia al brazo AgileX PiPER físico.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden a la evaluación en el laboratorio simulado del estudio (tres pasadas sobre 60 escenas, 609 manzanas):

| Conjunto | Manzanas recolectadas | Tasa de éxito |
|---|---|---|
| Test principal | 556 / 609 | 91,3 % |
| Conjunto reservado (held-out) | 546 / 609 | 89,7 % |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,6 GB, por lo que el checkpoint `165000` cabe holgadamente en GPUs consumer de 4-8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento se recomienda una GPU con 8-16 GB (RTX 3060/4070 o superior).
- Cabe en GPU consumer: sí, en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: LeRobot (`ACTPolicy.from_pretrained`), con descarga mediante `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/act-piper-apples-sim | ACT + ResNet-18 | 2 cámaras 360x640 + estado 8D | 7D en chunks de 43 | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | ACT | variable | variable | según checkpoint | Hugging Face |
| Políticas Diffusion Policy | Diffusion | variable | variable | según checkpoint | Hugging Face |

No se dispone en la información proporcionada de métricas comparativas con otros modelos concretos de la misma tarea (recolección de manzanas con PiPER), por lo que la comparación cuantitativa se limita a los resultados del propio estudio.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en simulación; no se documenta validación en hardware físico, por lo que el rendimiento en el brazo real puede degradarse por la brecha sim-a-real.
- La tarea es específica (recolección de manzanas con AgileX PiPER); no es un modelo generalista y no debe esperarse que funcione en otras tareas u otros brazos sin reentrenamiento.
- No es un modelo de lenguaje: no soporta entrada ni salida textual, tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación en el sentido habitual no aplica, pero sí existe riesgo de acciones erróneas o inestables fuera de la distribución de escenas vistas en entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo depende del conjunto de datos `AIRLab-POLIMI/piper-apples-sim-teleop` y del código del estudio; conviene revisar las condiciones de esos recursos antes de un uso comercial.
- No se documentan sesgos conocidos ni limitaciones de idioma (no aplica), pero sí la limitación de que el espacio de acciones está fijado a 7 dimensiones y el estado a 8, lo que restringe su uso a configuraciones de robot equivalentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/act-piper-apples-sim
- Conjunto de datos: https://huggingface.co/datasets/AIRLab-POLIMI/piper-apples-sim-teleop
- Código de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
