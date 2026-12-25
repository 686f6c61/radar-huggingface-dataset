# cagataydev/microduck-walk-versions

## Resumen

MicroDuck Walk: every version es un repositorio de politicas de locomocion para el robot cuadrupedo MicroDuck de Pollen Robotics, publicado por el usuario cagataydev. No es un modelo de lenguaje: es un conjunto de politicas entrenadas mediante aprendizaje por refuerzo en MuJoCo que controlan la marcha del robot y se exportan en formato ONNX para su despliegue en el hardware real.

El repositorio agrupa tres versiones de la politica de caminar (v1, v2 y v3) con caracteristicas de comportamiento distintas, pensadas para que el usuario las compare sobre su propio MicroDuck. La model card indica que la version v3 es la mas estable a velocidad (se detiene limpiamente, permanece quieta y cae menos), mientras que v2 responde mas rapido al joystick pero presenta sacudidas y caidas frecuentes en hardware real.

Su relevancia radica en el flujo sim-to-real: permite sustituir la politica original de Pollen Robotics por variantes finetuneadas directamente desde la aplicacion Quack, sin recompilar firmware. El modelo base es pollen-robotics/microduck-training y el repositorio no contiene pesos de un modelo generativo, sino artefactos ONNX de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control entrenada con reinforcement learning (no disponible el detalle de la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion en ONNX) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; no aplica a un modelo de control) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base | pollen-robotics/microduck-training (finetune) |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura de la red neuronal que implementa la politica. Los tags del repositorio indican que se trata de una politica de locomocion entrenada con reinforcement learning en el simulador MuJoCo y orientada a sim-to-real. El autor atribuye el robot, la politica inicial y el codigo de entrenamiento a Pollen Robotics, y este repositorio se declara como un finetune de pollen-robotics/microduck-training.

No se especifican el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO, que no aplican a este tipo de modelo. La innovacion practica del repositorio es la comparativa de tres variantes de politica (v1, v2, v3) con comportamientos diferenciados y su integracion en la aplicacion Quack para reemplazar la politica de caminar en el robot.

## Capacidades

- Control de locomocion cuadrupeda del robot MicroDuck mediante politica exportada en ONNX.
- Tres variantes de marcha: v1 (calmada, arranque tardio, cabeza inclinada), v2 (respuesta rapida al joystick, se levanta bien tras una caida, pero con sacudidas) y v3 (la mas estable a velocidad, se detiene limpiamente y permanece quieta).
- Seguimiento de comandos de joystick (el grado de fidelidad varia segun la version).
- Recuperacion tras caidas (destacada en v2).
- Despliegue sim-to-real sobre el hardware MicroDuck.
- Integracion con la aplicacion Quack mediante la ruta Care → How it moves → Walking → Replace.
- Restauracion de la politica original de Pollen Robotics desde la misma interfaz.
- No dispone de capacidades de generacion de texto, vision, audio ni tool calling.

## Casos de uso

- Comparativa de politicas en hardware propio: el usuario puede cargar v1, v2 y v3 en su MicroDuck desde Quack y medir estabilidad, velocidad de arranque y caidas en un entorno controlado, tal como propone la model card.
- Marcha estable en interiores: v3 es la opcion indicada para desplazamientos a velocidad con paradas limpias y permanencia en reposo, reduciendo el riesgo de caidas.
- Experimentacion academica de sim-to-real: el repositorio sirve como punto de partida para estudiar la brecha entre simulacion MuJoCo y robot real, comparando el comportamiento de cada version.
- Desarrollo de aplicaciones sobre Quack: los desarrolladores pueden integrar el reemplazo de politica desde la interfaz Care → How it moves sin modificar el firmware.
- Pruebas de robustez ante caidas: v2, que se levanta bien tras una caida, es adecuada para escenarios donde se evalua la recuperacion, siempre con una mano junto al robot segun advierte el autor.
- Docencia y divulgacion en robotica: las tres versiones permiten ilustrar el efecto de distintos entrenamientos sobre el comportamiento final de un mismo robot.
- Base para finetuning adicional: al declararse finetune de pollen-robotics/microduck-training, el repositorio puede servir de referencia para nuevas variantes de marcha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye observaciones cualitativas sobre hardware real:

| Version | Comportamiento en simulacion | Comportamiento en robot real |
|---|---|---|
| v3 | La mas calmada a velocidad: se detiene limpiamente, permanece quieta y cae menos. Apenas se inclina ante el comando. | No probada todavia. |
| v2 | Arranca de inmediato, sigue el joystick con fidelidad, se levanta bien tras una caida. | Presenta sacudidas y cayo 3 veces en medio minuto. Solo para comparar, con una mano junto al robot. |
| v1 | Calmada. Arranca tarde y deja la cabeza colgando hacia un lado. | Cayo una o dos veces en 4 minutos de marcha. |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El despliegue se realiza en el propio robot MicroDuck mediante ONNX, no en GPU de servidor.
- GPU recomendadas: no aplica; la inferencia ocurre en el hardware embebido del robot.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: exportacion ONNX cargada a traves de la aplicacion Quack (ruta Care → How it moves → Walking → Replace, introduciendo `cagataydev/microduck-walk-versions`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-walk-versions | Politica de locomocion RL (ONNX) | no disponible | no disponible | Cualitativo en model card | no disponible | Hugging Face |
| pollen-robotics/microduck-training | Politica base de locomocion RL | no disponible | no disponible | No disponible | no disponible | Hugging Face |
| cagataydev/microduck-walk | Version principal de la marcha | no disponible | no disponible | Incluye tests frente a la marcha de Pollen y video | no disponible | Hugging Face |

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, por lo que no se puede confirmar el uso comercial.
- v2 presenta sacudidas y caidas frecuentes en robot real (3 caidas en medio minuto); el autor recomienda usarla solo para comparar y con una mano junto al robot.
- v1 arranca tarde y deja la cabeza colgando hacia un lado; registro de una o dos caidas en 4 minutos de marcha.
- v3 no ha sido probada en un robot real segun la model card.
- El autor advierte de iniciar la marcha despacio, con espacio libre alrededor del robot y permaneciendo junto a el.
- Los modelos 3D del video son de Pollen Robotics bajo licencia CC BY-NC-SA 4.0, con restricciones para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o ser muy ligeros.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento ni capacidades multilingues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-walk-versions
- Version principal de la marcha: https://huggingface.co/cagataydev/microduck-walk
- Modelo base: https://huggingface.co/pollen-robotics/microduck-training
- Repositorio del robot MicroDuck: https://github.com/pollen-robotics/microduck
- Aplicacion Quack: https://github.com/cagataycali/quack-the-microduck
- Licencia CC BY-NC-SA 4.0 de los modelos 3D: https://creativecommons.org/licenses/by-nc-sa/4.0/
