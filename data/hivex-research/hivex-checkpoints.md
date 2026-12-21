# hivex-research/hivex-checkpoints

## Resumen

HIVEX checkpoints es un repositorio de pesos entrenados que contiene las políticas de los dos baselines del artículo HIVEX, un trabajo de investigación sobre aprendizaje por refuerzo multiagente en entornos de simulación Unity. El repositorio lo publica la organización hivex-research y no es un modelo de lenguaje: es un conjunto de checkpoints de políticas RL para cinco entornos (WindFarmControl, WildfireResourceManagement, OceanPlasticCollection, DroneBasedReforestation y AerialWildfireSuppression) destinados a reproducir los resultados del paper y servir de línea base para comparaciones.

El repositorio agrupa dos familias de entrenamiento: políticas PPO implementadas con ML-Agents (exportadas a ONNX y con estado del entrenador en PyTorch) y políticas TorchRL con varios algoritmos (IPPO, MAPPO, HAPPO y QMIX en entornos de acciones discretas). El tamaño total del repositorio es de 13,2 GB, lo que refleja la acumulación de múltiples ejecuciones, semillas y configuraciones por entorno.

Su relevancia es metodológica: proporciona checkpoints reproducibles y trazables (con `manifest.json` que lista ejecuciones y ficheros) para investigaciones de coordinación multiagente, escalabilidad por número de agentes y ablaciones de coordinación, con código de entrenamiento, entornos y resultados publicados en repositorios separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de aprendizaje por refuerzo (redes neuronales de política); PPO en ML-Agents y PPO/IPPO, MAPPO, HAPPO y QMIX en TorchRL |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`Agent.onnx`), PyTorch (`checkpoint.pt`, `policy.pt`, `policy_best.pt`), YAML de configuración y JSON de metadatos |

## Arquitectura y entrenamiento

Los checkpoints corresponden a políticas entrenadas mediante aprendizaje por refuerzo multiagente en entornos Unity. La familia ML-Agents usa PPO con el entrenador de ML-Agents; cada ejecución incluye `Agent.onnx` (política exportada, cargable por el motor de inferencia de ML-Agents o cualquier runtime ONNX), `Agent/checkpoint.pt` (estado del entrenador para reanudar) y `configuration.yaml` (configuración del entrenamiento). Los experimentos cubren cada entorno con todos los niveles de tarea y patrones de terreno o disposición (tres semillas), ejecuciones de escalabilidad por número de agentes (`_agent_count`) y ablaciones de coordinación (`_ablation`).

La familia TorchRL entrena con los algoritmos `ppo` (IPPO), `mappo`, `happo` y, en los entornos de acciones discretas, `qmix`. Cada ejecución guarda `policy.pt` (política final), `policy_best.pt` (la de mejor retorno de evaluación durante el entrenamiento, usada en los tests) y `done.json` con parámetros, semilla y presupuesto de la ejecución. Los experimentos incluyen observaciones vectoriales y, para DroneBasedReforestation y AerialWildfireSuppression, variantes con cámaras (`_camera`). Las políticas son módulos guardados con `torch.save` del pipeline TorchRL de hivex, que también los carga para evaluación. No se dispone de datos sobre número de tokens, composición de datasets ni uso de RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Control de políticas en cinco entornos de simulación: WindFarmControl, WildfireResourceManagement, OceanPlasticCollection, DroneBasedReforestation y AerialWildfireSuppression.
- Coordinación multiagente en entornos con múltiples agentes y tareas de escalabilidad por número de agentes.
- Políticas con observaciones vectoriales y, en dos entornos, políticas con entrada de cámara (observaciones visuales).
- Algoritmos de entrenamiento: PPO (ML-Agents), IPPO, MAPPO, HAPPO y QMIX (acciones discretas).
- Exportación a ONNX para inferencia con el motor de ML-Agents o cualquier runtime ONNX.
- Reanudación de entrenamiento desde el estado del entrenador (`checkpoint.pt`).
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling ni capacidades multilingües.

## Casos de uso

- Reproducción de resultados del artículo HIVEX: cargar `policy_best.pt` o `Agent.onnx` con el pipeline de hivex o ML-Agents y evaluar los retornos de test en cada entorno para verificar las cifras publicadas en hivex-results.
- Línea base para nuevos métodos de RL multiagente: usar los checkpoints de IPPO, MAPPO, HAPPO y QMIX como referencia cuantitativa al comparar un algoritmo propio en los mismos entornos y semillas.
- Estudio de escalabilidad por número de agentes: emplear las ejecuciones `_agent_count` para analizar cómo degrada o mejora el rendimiento de la política al aumentar el número de agentes en WindFarmControl, WildfireResourceManagement y el resto de entornos.
- Ablaciones de coordinación: utilizar los checkpoints `_ablation` para aislar el efecto de mecanismos de coordinación en el rendimiento final, comparando configuraciones con y sin dichos mecanismos.
- Investigación con observaciones visuales: cargar las políticas `_camera` de DroneBasedReforestation y AerialWildfireSuppression para estudiar el rendimiento de políticas con entrada de cámara frente a las de observaciones vectoriales.
- Despliegue de inferencia en Unity o en un runtime ONNX: integrar `Agent.onnx` en el motor de inferencia de ML-Agents para ejecutar la política entrenada dentro de una escena Unity o en un servicio ONNX externo.
- Reanudación y ajuste fino de entrenamientos: partir de `checkpoint.pt` y `configuration.yaml` para continuar un entrenamiento con más presupuesto o modificar hiperparámetros sin empezar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los logs, retornos de test y figuras del repositorio hivex-results, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de cada política y del entorno, no especificado en la información.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motor de inferencia de ML-Agents o cualquier runtime ONNX para `Agent.onnx`; pipeline TorchRL de hivex (`src/hivex/training/baseline/torchrl`) para cargar `policy.pt` y `policy_best.pt`.
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repositorio completo ocupa 13,2 GB, por lo que conviene descargar solo los archivos del entorno y experimento necesarios.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información; los checkpoints son específicos de los entornos HIVEX y de los algoritmos IPPO, MAPPO, HAPPO, QMIX y PPO de ML-Agents, sin datos de rendimiento para comparar.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, generación, tool calling ni capacidades multilingües.
- Los checkpoints están ligados a los entornos de hivex-environments y al pipeline de carga de hivex; no son directamente transferibles a otros entornos sin reentrenamiento.
- Los datos de rendimiento (retornos de test, logs y figuras) están en un repositorio externo (hivex-results) y no se incluyen en la model card.
- No se especifican tamaños de política ni requisitos de cómputo; la evaluación en producción requeriría medirlos.
- Licencia MIT: permite uso comercial y modificación con atribución, pero no se detallan restricciones adicionales sobre los entornos o datos de simulación.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria en la información disponible.
- Riesgo de sobreajuste a las semillas y configuraciones concretas de los experimentos; las políticas `policy.pt` no son necesariamente las de mejor rendimiento (para tests se indica `policy_best.pt`).

## Enlaces

- Hugging Face: https://huggingface.co/hivex-research/hivex-checkpoints
- Resultados y figuras: https://github.com/hivex-research/hivex-results
- Código de entrenamiento y configuraciones: https://github.com/hivex-research/hivex
- Entornos: https://github.com/hivex-research/hivex-environments
