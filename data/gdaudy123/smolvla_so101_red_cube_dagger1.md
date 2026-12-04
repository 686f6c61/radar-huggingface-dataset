# gdaudy123/smolvla_so101_red_cube_dagger1

## Resumen

SmolVLA para SO-101 red cube pick-and-place (variante C: trim + DAgger 1) es un modelo de politica visuomotora (vision-language-action) afinado a partir de `lerobot/smolvla_base` por el autor gdaudy123. Resuelve una tarea robotica concreta y acotada: recoger un cubo rojo y depositarlo en una caja usando un brazo seguidor SO-101 con una unica camara de muneca. El modelo se publica como checkpoint de LeRobot en formato safetensors, con licencia Apache 2.0 y un repositorio de 3,6 GB.

La relevancia de esta ficha es metodologica mas que de rendimiento bruto: documenta un ciclo completo de entrenamiento por imitacion con correcciones humanas en el bucle (DAgger), incluyendo detalles de aumento de datos, particion de episodios de validacion y checkpoints intermedios cada 2.500 pasos. El autor reporta aproximadamente un 68 % de exito en pruebas en vivo tempranas, con refinamiento del agarre por parte de la aplicacion de control.

No se dispone de informacion sobre arquitectura interna detallada, numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada; estos campos se marcan como no disponibles. El modelo base es SmolVLA, del ecosistema LeRobot de Hugging Face, orientado a control robotico de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), afinada desde `lerobot/smolvla_base`; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de politica robotica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base` y se afina para una politica de accion visuomotora sobre el brazo SO-101. La entrada visual es unicamente la camara de muneca, alimentada como `camera1`; la tarea es "pick up the red cube and place it in the box". El entrenamiento usa un tamano de lote de 64, entrena el codificador de vision y aplica aumento de ruido articular de 2 grados. Se reservan los episodios 5, 15, 25, 35, 45 y 55 como conjunto de validacion (held-out), y se guardan checkpoints cada 2.500 pasos en carpetas numeradas, siendo el ultimo el modelo final.

La variante C combina un ajuste fino de 10.000 pasos sobre 60 demostraciones recortadas (trim) mas 18 correcciones DAgger (episodios 60-77). El uso de DAgger implica recoger datos de las desviaciones del propio modelo y corregirlas con intervencion humana, lo que mejora la robustez frente a estados fuera de distribucion. No se detalla en la informacion disponible el numero de tokens, la composicion completa del dataset ni si hubo etapas de RLHF o DPO, algo poco habitual en politicas roboticas de imitacion.

## Capacidades

- Control visuomotor de pick-and-place: recoger un cubo rojo y colocarlo en una caja con el brazo SO-101.
- Percepcion desde una unica camara de muneca (`camera1`), sin camara externa.
- Generacion de acciones articulares continuas para el brazo seguidor.
- Robustez parcial a perturbaciones articulares gracias al aumento con ruido de 2 grados durante el entrenamiento.
- Mejora frente a estados fuera de distribucion mediante las correcciones DAgger incluidas.
- Integracion con el ecosistema LeRobot para carga y evaluacion del checkpoint.
- No dispone de tool calling, razonamiento multi-paso textual, capacidades multilingues ni modos de vision generales; es una politica robotica especializada.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger el cubo rojo y depositarlo en la caja sobre un SO-101, adecuado para montajes de bajo coste y prototipado rapido.
- Banco de pruebas de imitacion con DAgger: sirve como referencia reproducible de un ciclo trim + correcciones humanas, util para comparar estrategias de recogida de datos.
- Investigacion en aprendizaje por imitacion: los checkpoints intermedios cada 2.500 pasos permiten estudiar la evolucion del rendimiento y el sobreajuste con un conjunto de validacion fijo.
- Evaluacion de robustez a ruido articular: el aumento de 2 grados facilita probar la tolerancia del controlador a perturbaciones en las juntas.
- Integracion en aplicaciones de control propias: el autor publica la app de control y los scripts de entrenamiento y evaluacion, lo que permite reutilizar el pipeline en tareas similares.
- Docencia y demostraciones de robotica de bajo coste: un unico brazo SO-101 con camara de muneca y un checkpoint Apache 2.0 es un montaje asequible para practicas.
- Base para transferencia a nuevas tareas: al derivar de `smolvla_base`, puede servir de punto de partida para otros objetos o contenedores con datos propios.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Exito de tarea (pruebas en vivo tempranas) | ~68 % | Con refinamiento del agarre por parte de la aplicacion |
| Pasos de entrenamiento (variante C) | 10.000 | Sobre 60 demostraciones recortadas + 18 correcciones DAgger |
| Checkpoints | Cada 2.500 pasos | Carpetas numeradas; el ultimo es el modelo final |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a una politica robotica de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 3,6 GB, lo que da una cota superior orientativa del peso de los checkpoints.
- GPU recomendadas: no disponible en la informacion proporcionada; al tratarse de un modelo SmolVLA de bajo coste, es plausible su ejecucion en GPU de consumo, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; verificar con la libreria LeRobot y el modelo base.
- Opciones de despliegue: LeRobot (libreria declarada) para carga y evaluacion; el autor publica una aplicacion de control y scripts en su repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_so101_red_cube_dagger1 | no disponible | no disponible | Pick-and-place cubo rojo, SO-101 | Apache 2.0 | Hugging Face (0 descargas) |
| lerobot/smolvla_base | no disponible | no disponible | Politica VLA base | no disponible en esta ficha | Hugging Face |
| Otras variantes del autor (p. ej. Model A) | no disponible | no disponible | Misma tarea, sin DAgger | no disponible | Referenciadas en la model card |

La comparacion cuantitativa con alternativas no esta disponible; la unica referencia directa es el modelo base y las variantes previas del mismo autor.

## Limitaciones y advertencias

- Rendimiento moderado: ~68 % de exito en pruebas en vivo tempranas, con dependencia de refinamiento del agarre en la aplicacion; no es un sistema listo para produccion sin supervision.
- Especializacion extrema: entrenado para un unico objeto (cubo rojo), un unico contenedor y un unico montaje (SO-101, camara de muneca); no generaliza a otras tareas sin reentrenamiento.
- Dependencia de la camara de muneca: la politica asume la entrada `camera1`; cambios de camara o calibracion pueden degradar el comportamiento.
- Riesgo de fallo en estados fuera de distribucion: aunque DAgger mitiga este problema, solo se anadieron 18 correcciones, lo que limita la cobertura.
- Sesgos y alucinaciones: no aplican en el sentido de modelos de lenguaje, pero si existe riesgo de acciones erroneas o inseguras en el robot; se recomienda supervision y limites de par.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; verificar los terminos del modelo base y de los datos.
- Idiomas y contexto textual: no disponibles; el modelo no esta pensado para tareas de lenguaje.
- Repositorio con 0 descargas y 0 likes: poca validacion externa; tratar los resultados como preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gdaudy123/smolvla_so101_red_cube_dagger1
- Dataset: https://huggingface.co/datasets/gdaudy123/so101_red_cube
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Codigo (app de control, entrenamiento y evaluacion): https://github.com/gdaud123/so101-smolvla
- Pagina del proyecto: https://gabrieldaudy.netlify.app/projects
