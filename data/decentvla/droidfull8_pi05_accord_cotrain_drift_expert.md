# DecentVLA/droidfull8_pi05_accord_cotrain_drift_expert

## Resumen

droidfull8_pi05_accord_cotrain_drift_expert es un checkpoint de robótica basado en π0.5 (pi05), el modelo vision-language-action (VLA) de Physical Intelligence implementado en el framework openpi de JAX. Lo publica el colectivo DecentVLA como un brazo experimental de un entrenamiento federado sobre el dataset DROID, dividido en 8 clientes ("building clients"). El modelo parte de `pi05_base` y aplica un fine-tune completo con acciones de posición articular en fragmentos de 16 pasos y EMA 0.99.

La peculiaridad de este checkpoint es el mecanismo ACCORD-C con programación de peso por deriva (drift-gated). Además del entrenamiento federado tipo FedAvg, cada cliente entrena en cada paso local sobre 16 ventanas de las acciones liberadas por los otros 7 sitios (instrucción y propiocepción, sin imágenes), y ese término de gradiente se restringe únicamente al action expert de π0.5. El peso del término no es fijo: cada ronda se calcula como `w = clip(δ/floor − 1, 0, 1)` a partir de la deriva medida de las acciones muestreadas respecto al ruido de muestreo de la propia política.

El resultado es un artefacto de investigación para estudiar aprendizaje federado en robótica: el repositorio (160,4 GB) incluye el checkpoint oficial openpi listo para servir, checkpoints intermedios en las rondas 200 y 320, el estado de entrenamiento completo y registros JSONL por cliente y ronda con la deriva medida y el peso usado. Está pensado para evaluarse en RoboLab o en un robot DROID real, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5 sobre openpi (JAX), transformer con action expert; fine-tune completo desde `pi05_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en formato nativo openpi/JAX) |
| Idiomas soportados | no disponible (las instrucciones provienen del dataset DROID, predominantemente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint openpi (`params/` con pesos EMA y `assets/droid/norm_stats.json`); estado de entrenamiento en `.pt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 de openpi: un VLA que combina un backbone vision-language con un action expert que genera secuencias de acciones. En este caso las acciones son posiciones articulares en fragmentos de 16 pasos, con normalización DROID incluida en `assets/droid/norm_stats.json`. El entrenamiento es un fine-tune completo desde `pi05_base` en JAX, con 400 rondas, 250 pasos locales por ronda y batch de 32 por cliente, usando EMA 0.99.

El componente federado es ACCORD-C sobre 8 clientes que reparten el split completo de DROID. Cada paso local añade un término de co-entrenamiento con 16 ventanas de acciones de los otros 7 sitios (solo instrucción y propiocepción, sin observaciones visuales), cuyo gradiente se limita al action expert mediante `grad_scope`. La innovación es la programación de peso por deriva: en cada ronda el cliente mide cuánto ha movido una ronda de su propio entrenamiento sus acciones muestreadas por encima del ruido de muestreo de la política, y fija el peso del banco de la ronda siguiente como `w = clip(δ/floor − 1, 0, 1)` con tope 1. Una ronda con `w = 0` desactiva por completo el banco. Los ficheros `accord_cotrain_c*.jsonl` registran, por cliente y ronda, la deriva medida y el peso aplicado.

## Capacidades

- Control robótico por instrucción en lenguaje natural: genera trayectorias de posiciones articulares en fragmentos de 16 pasos para un robot DROID.
- Percepción visual integrada: consume imágenes de cámara junto con la instrucción y la propiocepción del robot.
- Ejecución de tareas de manipulación del dataset DROID (agarre, apilado, apertura de cajones y similares).
- Servido mediante el servidor de políticas de openpi (`scripts/serve_policy.py`) con configuración `pi05_droid_jointpos`.
- Evaluación en simulación con RoboLab (fork `xuningy/openpi`) o en hardware DROID real.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito; es un modelo específico de acción.

## Casos de uso

- Investigación en aprendizaje federado: comparar este brazo ACCORD-C con deriva frente a FedAvg (`droidfull8_pi05_fedavg`) y al brazo con peso fijo 0.1 (`droidfull8_pi05_accord_cotrain_w010_expert`) usando los mismos 8 clientes y el mismo presupuesto de entrenamiento.
- Estudio de la dinámica de co-entrenamiento entre sitios: los JSONL por cliente y ronda permiten analizar cómo la deriva medida modula el peso del banco y qué efecto tiene en la política final.
- Evaluación reproducible en RoboLab: servir el checkpoint con el servidor openpi y ejecutar las tareas del benchmark de manipulación para obtener métricas comparables entre brazos.
- Despliegue en un robot DROID real: el checkpoint `openpi/` con `norm_stats.json` de DROID está listo para ejecutarse en hardware con la configuración `pi05_droid_jointpos`.
- Análisis de checkpoints intermedios: `openpi_r200/` y `openpi_r320/` permiten estudiar la evolución del rendimiento a lo largo de las 400 rondas sin reentrenar.
- Base para nuevos experimentos federados: el estado `server_round_0400.pt` y el YAML de configuración permiten reanudar o modificar el esquema de pesos por deriva.
- Docencia y divulgación: ilustrar cómo se mide la deriva de una política y cómo se traduce en un peso de agregación acotado entre 0 y 1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito en tareas DROID ni comparaciones numéricas con los brazos FedAvg, ACCORD-C w0.1 o centralizado; solo describe la configuración de entrenamiento y los artefactos para evaluar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 160,4 GB e incluye varios checkpoints; el subdirectorio `openpi/` es el que se sirve, pero no se indica su tamaño individual ni el número de parámetros.
- GPU recomendadas: no disponible en la información proporcionada. El servidor openpi usa JAX/XLA; el ejemplo de la model card fija `XLA_PYTHON_CLIENT_MEM_FRACTION=0.5`, lo que sugiere que el checkpoint cabe en la mitad de la memoria de la GPU empleada, sin especificar el modelo.
- ¿Cabe en GPU de consumo? No disponible; sin el recuento de parámetros no puede confirmarse.
- Opciones de despliegue: servidor oficial de openpi (`scripts/serve_policy.py --policy.config=pi05_droid_jointpos`), con el fork `xuningy/openpi` para RoboLab. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de checkpoint JAX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Esquema federado | Peso del banco | Checkpoints | Licencia |
|---|---|---|---|---|---|
| droidfull8_pi05_accord_cotrain_drift_expert | π0.5 openpi, fine-tune desde `pi05_base` | ACCORD-C, 8 clientes | Dinámico por deriva, `w = clip(δ/floor − 1, 0, 1)` | 400, 320, 200 | Apache 2.0 |
| droidfull8_pi05_fedavg | π0.5 openpi | FedAvg, 8 clientes | Sin banco | 400, 320, 200 | Apache 2.0 |
| droidfull8_pi05_accord_cotrain_w010_expert | π0.5 openpi | ACCORD-C, 8 clientes | Fijo 0.1 | 400, 320, 200 | Apache 2.0 |
| droidfull8_pi05_cent | π0.5 openpi | Entrenamiento centralizado | No aplica | No indicado | Apache 2.0 |

Los cuatro brazos comparten base, split y presupuesto de entrenamiento, por lo que la comparación es directa en términos de esquema de agregación. No hay datos de rendimiento publicados para ninguno de ellos en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no hay métricas de éxito publicadas, por lo que no puede recomendarse para producción sin una evaluación propia en RoboLab o en hardware DROID.
- Dominio restringido: entrenado sobre DROID (manipulación de laboratorio con posiciones articulares en 16 pasos); no generaliza a otras morfologías ni a acciones en espacio cartesiano sin reentrenar.
- Idiomas: las instrucciones provienen del dataset DROID y la model card no declara soporte multilingüe; no se garantiza funcionamiento en castellano.
- Dependencia de la configuración: requiere `pi05_droid_jointpos` y el `norm_stats.json` incluido; servir con otra normalización invalida las acciones generadas.
- Riesgo de alucinación de acciones: como política generativa, puede producir trayectorias plausibles pero físicamente inválidas; se recomienda supervisión y límites de seguridad en el robot.
- Sesgos: no documentados, pero hereda los del dataset DROID (escenas, objetos y entornos de recogida concretos).
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de π0.5 y openpi; conviene revisar las condiciones de los artefactos base antes de redistribuir.
- Estado del repositorio: la model card advierte que los ficheros llegan como pull request de la ejecución de entrenamiento y pueden no estar fusionados; verificar la disponibilidad real de `openpi/` antes de depender de ella.
- Sin cuantizaciones publicadas: el despliegue exige el stack JAX/openpi y memoria suficiente para el checkpoint completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DecentVLA/droidfull8_pi05_accord_cotrain_drift_expert
- Brazo FedAvg: https://huggingface.co/DecentVLA/droidfull8_pi05_fedavg
- Brazo ACCORD-C con peso fijo 0.1: https://huggingface.co/DecentVLA/droidfull8_pi05_accord_cotrain_w010_expert
- Brazo centralizado: https://huggingface.co/DecentVLA/droidfull8_pi05_cent
- Fork de openpi para RoboLab: https://github.com/xuningy/openpi
- RoboLab (instrucciones de políticas pi0): https://github.com/NVLabs/RoboLab
- Runbook y código decent-vla (`examples/droid/README_droidfull8.md`, tag `droidfull8-v5`): no disponible como URL directa en la información proporcionada
