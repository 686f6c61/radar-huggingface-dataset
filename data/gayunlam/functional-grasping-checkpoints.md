# GayunLam/functional-grasping-checkpoints

## Resumen

`functional-grasping-checkpoints` es un repositorio de puntos de control (checkpoints) de políticas de aprendizaje por refuerzo para robótica, publicado por el usuario GayunLam. No se trata de un modelo de lenguaje, sino de un conjunto de artefactos de entrenamiento para una tarea de agarre funcional (functional grasping) sobre un robot FR3 equipado con una mano diestra Sharpa Wave. Los checkpoints se entrenaron con IsaacLab usando el algoritmo SAPG-PPO y un actor LSTM D2, y están pensados para su despliegue en un robot real mediante el paquete `inference/` del repositorio `functional_grasping`.

El repositorio contiene tres artefactos principales: el checkpoint final de la ejecución `aot_fr3_T5_nt` (actualización 7800), un codificador de forma de objeto congelado (`frozen_shape_encoder_v2_local.pt`) que transforma la malla de un objeto nuevo en la entrada `object_shape` de la política, y un archivo comprimido con el checkout de Dexonomy de Sharpa (código, configuraciones, plantillas y MJCF de la mano). El tamaño total del repositorio es de 1,8 GB.

La relevancia de este repositorio es acotada y muy específica: sirve como material de despliegue y reproducción para un laboratorio concreto que trabaja con el robot FR3 y la mano Sharpa Wave. No es un modelo de propósito general, no procesa lenguaje ni imágenes de forma genérica y no ofrece una API de inferencia estándar. La model card indica explícitamente que se trata de checkpoints privados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo con actor LSTM D2 (SAPG-PPO) sobre IsaacLab; incluye codificador de forma de objeto congelado |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | other |
| Formato de pesos | `.pt` (PyTorch) y `.tar.gz` (checkout de código y activos) |

## Arquitectura y entrenamiento

La política se entrenó con SAPG-PPO (una variante de PPO) en IsaacLab, con un actor basado en LSTM D2. El checkpoint final corresponde a la ejecución `aot_fr3_T5_nt`, actualización 7800, entrenada con el adaptador NoTie (S2). Según la model card, el éxito de evaluación T50 fue del 63,6 % en el bloque 1 con `gt_noise`. El código de entrenamiento se identifica con el hash `13fe085ba` (rama principal `c71c5c6c9`).

El repositorio incluye además un codificador de forma de objeto congelado (v2, de la ejecución `exp/hr-shape-20261109`) que codifica la malla de un objeto nuevo en la entrada `object_shape` de la política. Este codificador se usó para construir la tabla de formas de todas las políticas. El tercer artefacto es el checkout de Dexonomy de Sharpa en el commit `05b6fac`, que contiene código, configuraciones, las 33 plantillas de Sharpa, el MJCF de la mano y `menagerie sharpa_wave`, sin `.git`, `assets/object`, `output` ni `third_party/BODex`.

No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si hubo RLHF o DPO, ya que no aplica a este tipo de política robótica.

## Capacidades

- Control de agarre funcional sobre el robot FR3 con mano Sharpa Wave, orientado a despliegue en robot real.
- Codificación de la geometría de objetos nuevos mediante el codificador de forma congelado, que permite generalizar a objetos no vistos durante el entrenamiento.
- Generación de objetivos de agarre (grasp targets) mediante el paquete Dexonomy de Sharpa incluido en el repositorio.
- Inferencia en robot real a través del paquete `inference/` del repositorio `functional_grasping`, en la rama `feat/real-inference-t5nt-20261208`, bloque SAPG 1.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Despliegue en robot real de una política de agarre funcional: cargar `aot_fr3_T5_nt/model_7800.pt` en el paquete `inference/` y ejecutar la política sobre el FR3 con la mano Sharpa Wave para tareas de agarre previamente entrenadas.
- Generalización a objetos nuevos: usar `frozen_shape_encoder_v2_local.pt` para codificar la malla de un objeto no visto y alimentar la entrada `object_shape` de la política, evitando reentrenar el codificador.
- Generación de objetivos de agarre: emplear el checkout de Dexonomy (`dexonomy_sharpa_05b6fac.tar.gz`) para generar grasp targets sobre la mano Sharpa Wave en la estación de trabajo del robot.
- Reproducción de experimentos: los checkpoints y el código de entrenamiento identificado permiten reproducir la ejecución `aot_fr3_T5_nt` en IsaacLab con el adaptador NoTie (S2).
- Evaluación comparativa de políticas: el checkpoint final con éxito T50 del 63,6 % sirve como referencia para comparar nuevas variantes de entrenamiento en el mismo entorno.
- Investigación en manipulación diestra: el material permite estudiar el comportamiento de un actor LSTM D2 con SAPG-PPO en tareas de agarre funcional con una mano antropomórfica.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Éxito de evaluación T50 | 63,6 % | Bloque 1, `gt_noise`, adaptador NoTie (S2), checkpoint final (update 7800) |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros), ya que no aplican a este tipo de política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del checkpoint es de 1,8 GB en total para el repositorio, pero no se desglosa por archivo ni se indica el consumo en inferencia.
- GPU recomendadas: no disponible. El despliegue se realiza en el PC del robot mediante el paquete `inference/`, pero no se especifican modelos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete `inference/` del repositorio `functional_grasping`, rama `feat/real-inference-t5nt-20261208`; descarga del checkout de Dexonomy mediante `inference/grasp_target/setup_top_pc.sh`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de agarre funcional o políticas robóticas comparables con los que establecer una comparación de parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card califica los checkpoints como privados; su uso está restringido a los artefactos de entrenamiento originales sin modificar.
- La licencia es `other`, sin detalle de los términos; no se especifican restricciones concretas para uso comercial, por lo que debe consultarse al autor antes de cualquier uso en producción.
- El éxito de evaluación es del 63,6 % en T50 con `gt_noise`; no se reportan métricas en otras condiciones ni intervalos de confianza.
- El repositorio está diseñado para un hardware específico (FR3 + Sharpa Wave) y no es portable a otros robots sin reentrenamiento.
- El codificador de forma es congelado; los objetos nuevos dependen de su capacidad de generalización, no documentada cuantitativamente.
- El checkout de Dexonomy excluye `.git`, `assets/object`, `output` y `third_party/BODex`, lo que puede limitar la reproducibilidad completa del pipeline de generación de objetivos.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, ya que no es un modelo de lenguaje.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GayunLam/functional-grasping-checkpoints
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
