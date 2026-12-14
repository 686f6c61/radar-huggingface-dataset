# hivex-research/hivex-checkpoints

## Resumen

HIVEX baseline checkpoints es un repositorio de pesos de politicas entrenadas con aprendizaje por refuerzo, publicado por hivex-research como material suplementario del articulo HIVEX. No es un modelo de lenguaje: contiene los checkpoints de los dos baselines del paper, uno basado en ML-Agents (PPO) y otro en TorchRL (IPPO, MAPPO, HAPPO y QMIX), orientados a entornos multiagente de simulacion en Unity. El repositorio se organiza en un archivo por experimento, con las politicas exportadas en ONNX o como modulos serializados con `torch.save`.

El interes practico es acotado y muy especifico: sirve para reproducir los resultados del paper, reanudar entrenamientos, comparar algoritmos de RL multiagente sobre los mismos entornos y reutilizar politicas ya entrenadas para tareas de reforestacion con drones y supresion aerea de incendios. El repositorio ocupa 2,6 GB y se distribuye con licencia MIT.

No se trata de un transformer ni de un modelo generativo: no hay parametros en el sentido habitual, no hay ventana de contexto ni soporte de idiomas. Las secciones de esta ficha se adaptan a esa naturaleza y los campos que no aplican se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de aprendizaje por refuerzo multiagente (ML-Agents PPO y TorchRL: IPPO, MAPPO, HAPPO, QMIX) sobre entornos Unity |
| Parametros totales | no disponible (depende de cada politica y configuracion) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones tipo GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`Agent.onnx`), PyTorch (`checkpoint.pt`, `policy.pt`, `policy_best.pt`), YAML de configuracion, JSON de metadatos |
| Tamano del repositorio | 2,6 GB |
| Libreria declarada | ml-agents |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias de entrenamiento. La primera, ML-Agents PPO, incluye por cada ejecucion un `Agent.onnx` (politica exportada, cargable por el motor de inferencia de ML-Agents o cualquier runtime ONNX), un `Agent/checkpoint.pt` con el estado del entrenador para reanudar y un `configuration.yaml` con la configuracion del run. Los experimentos cubiertos son `<Environment>` (todas las tareas y niveles de terreno o patrones de disposicion, con tres semillas), `<Environment>_agent_count` (pruebas de escalabilidad) y `<Environment>_ablation` (ablaciones de coordinacion).

La segunda familia, TorchRL, contiene por ejecucion `policy.pt` (politica final), `policy_best.pt` (la de mejor retorno de evaluacion durante el entrenamiento, usada en los tests) y `done.json` con parametros, semilla y presupuesto del run. Los algoritmos son `ppo` (IPPO), `mappo`, `happo` y, en entornos de acciones discretas, `qmix`. Los experimentos son `<Environment>` con observaciones vectoriales y `<Environment>_camera` para reforestacion con drones y supresion aerea de incendios con camaras. Las politicas son modulos serializados del pipeline TorchRL de hivex (`src/hivex/training/baseline/torchrl`), que tambien las carga para evaluacion.

Los ficheros `manifest.json` y `manifest_ml_agents.json` listan el numero de runs y archivos de cada archivo comprimido. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, ya que no aplican a este tipo de artefacto.

## Capacidades

- Control de politicas multiagente en entornos de simulacion Unity, con observaciones vectoriales y, en los experimentos `_camera`, observaciones visuales.
- Ejecucion de inferencia via ONNX Runtime o el motor de inferencia de ML-Agents para las politicas PPO exportadas.
- Reanudacion de entrenamientos a partir del estado del entrenador (`checkpoint.pt`).
- Evaluacion comparativa de algoritmos: IPPO, MAPPO, HAPPO y QMIX sobre los mismos entornos y presupuestos.
- Analisis de escalabilidad con distinto numero de agentes (`_agent_count`).
- Estudios de ablacion de mecanismos de coordinacion (`_ablation`).
- No incluye generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, capacidades multilingues ni modos de pensamiento.

## Casos de uso

- Reproduccion de resultados del paper HIVEX: cargar `policy_best.pt` o `Agent.onnx` de cada experimento y ejecutar la evaluacion con el pipeline TorchRL o el motor de ML-Agents para verificar los retornos publicados.
- Comparativa de algoritmos de RL multiagente: usar los checkpoints de IPPO, MAPPO, HAPPO y QMIX sobre el mismo entorno para medir diferencias de retorno, estabilidad y coste de entrenamiento bajo identicas condiciones de semilla y presupuesto.
- Reanudacion y ajuste fino de entrenamientos: partir de `Agent/checkpoint.pt` y `configuration.yaml` para continuar un run de ML-Agents con cambios controlados en hiperparametros.
- Investigacion en reforestacion con drones: emplear las politicas de `<Environment>_camera` para estudiar el efecto de observaciones visuales frente a vectoriales en tareas de siembra coordinada.
- Supresion aerea de incendios en simulacion: reutilizar las politicas entrenadas como referencia o linea base en experimentos de coordinacion de flotas con observaciones de camara.
- Docencia y prototipado en RL multiagente: los entornos y las politicas permiten montar practicas reproducibles sin entrenar desde cero, dado el coste computacional que ello implica.
- Validacion de pipelines de despliegue ONNX: `Agent.onnx` sirve para probar integraciones de inferencia en C#, Python u otros runtimes compatibles con ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los logs, retornos de test y figuras en el repositorio `hivex-results`, pero no incluye cifras en el propio repositorio de checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de politicas pequenas de RL (redes densas o convolucionales segun el experimento), la inferencia es ligera y cabe con holgura en GPUs de consumo, pero no se documentan cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada. Para reentrenamiento o ajuste fino conviene una GPU con suficiente memoria para el simulador Unity y el entrenador; para inferencia basta una GPU modesta o incluso CPU con ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente si, dado el tipo de politica, aunque no se confirma con datos del autor.
- Opciones de despliegue: ONNX Runtime o el motor de inferencia de ML-Agents para `Agent.onnx`; el pipeline TorchRL de `src/hivex/training/baseline/torchrl` para los `.pt`; el simulador Unity es necesario para ejecutar los entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Algoritmos | Entornos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIVEX baseline checkpoints | Checkpoints RL multiagente | PPO (ML-Agents), IPPO, MAPPO, HAPPO, QMIX | Unity (reforestacion con drones, supresion de incendios, variantes de escalabilidad y ablacion) | MIT | Hugging Face + repos GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros repositorios de checkpoints directamente comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no puede usarse para texto, codigo, vision general ni tareas fuera de los entornos para los que fue entrenado.
- Las politicas estan acopladas a la version concreta de los entornos de `hivex-environments` y al pipeline de entrenamiento; cambios en observaciones, acciones o recompensas pueden invalidarlas.
- Los checkpoints de ML-Agents y TorchRL no son intercambiables entre si; cada familia requiere su runtime correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad sobre su funcionamiento.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma porque no aplican a este tipo de artefacto.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el comportamiento de las politicas en entornos reales (por ejemplo, despliegue fisico de drones) recae en el usuario; los resultados en simulacion no garantizan transferencia al mundo real.
- El repositorio no incluye los entornos ni el codigo de entrenamiento; es necesario clonar los repositorios complementarios para reproducir los experimentos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hivex-research/hivex-checkpoints
- Resultados, logs y figuras: https://github.com/hivex-research/hivex-results
- Codigo de entrenamiento y configuraciones: https://github.com/hivex-research/hivex
- Entornos: https://github.com/hivex-research/hivex-environments
