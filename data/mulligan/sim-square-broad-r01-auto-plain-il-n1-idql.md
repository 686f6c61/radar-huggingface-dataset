# mulligan/sim-square-broad-r01-auto-plain-il-n1-idql

## Resumen

`mulligan/sim-square-broad-r01-auto-plain-il-n1-idql` es un agente de control robótico de tipo IDQL (Implicit Diffusion Q-Learning) desarrollado por el proyecto Mulligan, un banco de pruebas de evaluación de politicas para robotica. No es un modelo de lenguaje: es una politica entrenada para resolver la tarea de simulacion `sim-square-broad`, presumiblemente una variante de manipulacion tipo "square" del benchmark Robomimic. El checkpoint contiene un actor de difusion junto con un critico escalar IQL, mas ficheros de normalizacion de observaciones y acciones.

El modelo forma parte de la campaña R1 del brazo `auto-plain-il-n1`, dentro de la celda de comparacion `iterative-IL comparator`. Se publican cinco semillas independientes (seed-1 a seed-5), cada una con su propio `policy.pt` y `stats.json`, todas entrenadas hasta el paso 250001. El repositorio ocupa 1,4 GB, coherente con cinco checkpoints de una red pequena de difusion para control.

Su relevancia es metodologica mas que de producto: sirve como referencia reproducible para comparar aprendizaje por imitacion iterativo frente a otros brazos del mismo banco (teleoperacion, BC automatico, etc.) sobre una rejilla fija de estados iniciales de validacion. La licencia MIT facilita su reutilizacion en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion (diffusion policy) con critico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), mas `stats.json` con normalizadores |
| Tarea | `sim-square-broad` (simulacion robotica) |
| Ronda / brazo | R1 / `auto-plain-il-n1` |
| Semillas publicadas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 250001 |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

La politica sigue el esquema IDQL: un actor generativo de difusion que modela la distribucion de acciones condicionada al estado, combinado con un critico Q escalar entrenado con Implicit Q-Learning para seleccionar entre las muestras del actor. Es un enfoque offline/iterativo de aprendizaje por imitacion con refuerzo implicito, habitual en control continuo desde demostraciones.

El entrenamiento combina dos conjuntos de datos: `sim-square-broad-c00-teleop-baseline` (demostraciones de teleoperacion) y `sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una politica BC compartida). El brazo `auto-plain-il-n1` corresponde a un esquema de IL iterativo con un ciclo de recogida de datos automatico. No se detalla en la informacion disponible el numero de transiciones, la composicion exacta del dataset ni si hubo etapas de RLHF o preferencias, algo que no aplica en este dominio. Tampoco se especifican innovaciones como decodificacion especulativa; el unico detalle tecnico relevante es el uso de normalizadores en `stats.json` para observaciones y acciones.

## Capacidades

- Control robotico continuo en simulacion para la tarea `sim-square-broad`.
- Generacion de acciones mediante muestreo de difusion condicionado al estado.
- Seleccion de acciones guiada por critico IQL (evaluacion implicita de valor).
- Politica estacionaria entrenada hasta convergencia nominal (paso 250001).
- Reproducibilidad por semilla: cinco checkpoints independientes con sus configuraciones de ejecucion.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbolico.
- No tiene capacidades multilingues, vision ni audio.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Referencia de comparacion en investigacion de IL iterativo: usar los cinco checkpoints como linea base del brazo `auto-plain-il-n1` frente a otros brazos de la campaña R1, midiendo tasa de exito sobre la misma rejilla de estados iniciales.
- Reproduccion de experimentos: cargar `policy.pt` y `stats.json` de cada semilla para replicar los resultados publicados en el dataset de evaluacion y verificar la varianza entre semillas.
- Estudio de sensibilidad a semilla: con cinco semillas y 30.000 rollouts por semilla, analizar la dispersion de la tasa de exito (rango observado de 14.245 a 15.392 exitos sobre 30.000) y su impacto en conclusiones estadisticas.
- Punto de partida para fine-tuning offline: reutilizar el actor de difusion como inicializacion en nuevas tareas de manipulacion con estructura similar, aprovechando la licencia MIT y los normalizadores incluidos.
- Analisis de robustez del critico IQL: instrumentar el critico para estudiar como selecciona acciones entre las muestras de difusion en estados cercanos a los bordes de la rejilla de evaluacion.
- Docencia y divulgacion: ejemplo completo y reproducible de un pipeline IDQL con datos, checkpoints, configuraciones y evaluacion publica, util para cursos de aprendizaje por refuerzo offline.
- Auditoria de pipelines de robotica: integrar el modelo en un banco de pruebas interno para validar infraestructura de evaluacion antes de desplegar politicas mas costosas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la rejilla de estados iniciales de validacion (`sim-square-broad-r00-r03-eval`), 30.000 rollouts por semilla:

| Semilla | Exitos / total | Tasa de exito |
|---|---|---|
| seed-1 | 14623 / 30000 | 48,74 % |
| seed-2 | 14245 / 30000 | 47,48 % |
| seed-3 | 14604 / 30000 | 48,68 % |
| seed-4 | 15109 / 30000 | 50,36 % |
| seed-5 | 15392 / 30000 | 51,31 % |

Media aproximada: 48,9 %; desviacion entre semillas de aproximadamente 1,5 puntos porcentuales. No se han publicado en la informacion disponible resultados comparativos con otros modelos o brazos del mismo banco.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (1,4 GB para cinco checkpoints), cada `policy.pt` ronda unos cientos de MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; una RTX 3060 o superior es suficiente. Para entrenamiento o evaluacion masiva en paralelo se recomienda A100 o H100.
- Cabe en GPU consumer: si, practicamente en todas las del mercado actual.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt` en entorno de confianza); no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Dependen del simulador y del numero de pasos de difusion configurados en el run config.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Tasa de exito publicada | Licencia |
|---|---|---|---|---|---|
| sim-square-broad-r01-auto-plain-il-n1-idql (este) | IDQL (difusion + IQL) | sim-square-broad | 5 | ~48,9 % media | MIT |
| Otros brazos de la campana R1 de Mulligan | BC, teleop, IL iterativo | sim-square-broad | no disponible | no disponible en esta ficha | MIT (presumible) |
| Diffusion Policy estandar (referencia externa) | Actor de difusion puro | manipulacion | no disponible | no disponible | MIT (implementacion original) |

No se dispone de datos publicados de modelos comparables en la informacion proporcionada; la comparacion cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo resuelve `sim-square-broad` en simulacion; no se ha validado en robot real.
- Tasa de exito moderada: alrededor del 49 %, con casi la mitad de rollouts fallidos; no es adecuado como politica de produccion sin mejora adicional.
- Varianza entre semillas de aproximadamente 1,5 puntos porcentuales; las conclusiones comparativas deben considerar esta dispersion.
- Sesgos: posibles sesgos de distribucion derivados de las demostraciones de teleoperacion y de los rollouts de la politica BC, que pueden no cubrir toda la rejilla de estados iniciales.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de acciones fuera de distribucion en estados no vistos.
- Restricciones de licencia: MIT permite uso comercial, pero no se ofrece ninguna garantia de idoneidad ni soporte.
- Seguridad: los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, tal como advierte el autor.
- Las configuraciones de ejecucion residen en el repositorio de codigo de Mulligan, no en este repo; sin ellas la reproducibilidad exacta puede requerir trabajo adicional.
- No hay informacion sobre cuantizacion, latencia ni requisitos minimos de hardware documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-plain-il-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperacion base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts BC: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts de la politica: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-plain-il-n1-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
