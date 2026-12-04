# armteam/crab-smolvla-right-arm

## Resumen

Crab SmolVLA Right Arm es un modelo de vision-lenguaje-accion (VLA) especializado en manipulacion robotica de un solo brazo, desarrollado por el equipo armteam. Se trata de un fine-tuning de SmolVLA (lerobot/smolvla_base, 450M parametros) orientado al control del brazo derecho de un manipulador movil bimanual denominado Crab. El modelo toma observaciones visuales y produce posiciones articulares absolutas de 6 grados de libertad (índices 6 a 11 del espacio de acciones), lo que lo convierte en una pieza concreta dentro de una pila de control robotico.

Su relevancia radica en que sirve como linea base (baseline) sin sensado tactil para un trabajo de investigacion publicado en IROS 2026 sobre manipulacion rica en contacto. El modelo se entreno con solo 27 demostraciones repartidas en tres tareas (eggs, can, waffles), lo que lo convierte en un ejemplo de adaptacion de bajo coste computacional: 50.000 pasos de entrenamiento en una unica RTX 4090 durante aproximadamente 3,5 horas. El checkpoint ocupa 0,9 GB.

La propuesta encaja en la tendencia de modelos VLA ligeros que pueden desplegarse en hardware de consumo, aunque sus tasas de exito (61,7% de media en modo sincrono) reflejan las limitaciones de un dataset de demostracion muy reducido y de un modelo base de 450M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA, fine-tuned) |
| Parametros totales | 450M (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint `best/model.pt`) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA, una arquitectura VLA compacta de 450M de parametros que combina un codificador visual y un modelo de lenguaje con un cabezal de acciones. El fine-tuning se realizo sobre el checkpoint lerobot/smolvla_base y produce acciones en forma de posiciones articulares absolutas de 6-DOF correspondientes a los indices 6 a 11 del espacio de acciones del robot Crab, es decir, el brazo derecho.

El entrenamiento utilizo 27 demostraciones en tres tareas (eggs, can, waffles) durante 50.000 pasos en una RTX 4090, con una duracion aproximada de 3,5 horas y una mejor perdida de validacion de 1,31. No se detalla en la informacion disponible la composicion del dataset, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de accion). Tampoco se especifican innovaciones tecnicas adicionales mas alla del propio paradigma VLA. El modelo se presenta explicitamente como la version baseline sin sensado tactil del trabajo HapticVLA.

## Capacidades

- Control de manipulacion robotica de un brazo de 6-DOF mediante prediccion de posiciones articulares absolutas.
- Percepcion visual integrada: procesa observaciones de camara para generar acciones.
- Ejecucion de tareas de pick-and-place y manipulacion de objetos concretos (huevos, latas, gofres).
- Operacion en modo sincrono (sync mode) segun la evaluacion reportada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue (no aplica a un modelo de accion).
- No se documentan modos especiales como thinking, vision general o audio.

## Casos de uso

- Manipulacion de objetos fragiles en laboratorio: el modelo puede recoger y colocar huevos en un entorno controlado, con una tasa de exito del 50%, util como punto de partida para experimentos de agarre delicado.
- Recogida de objetos cilindricos: la tarea "can" alcanza un 65% de exito, adecuada para prototipos de lineas de picking en entornos de investigacion.
- Manipulacion de alimentos o piezas planas: la tarea "waffles" logra un 70% de exito, aplicable a escenarios de clasificacion y traslado de objetos.
- Linea base para investigacion en manipulacion con contacto: al carecer de sensado tactil, sirve como referencia contra la que comparar variantes con tacto en el marco del trabajo HapticVLA.
- Prototipado rapido de politicas VLA: con solo 27 demostraciones y 3,5 horas de entrenamiento en una RTX 4090, es viable reentrenar el modelo para nuevas tareas de un solo brazo en un dia de trabajo.
- Integracion en el manipulador movil bimanual Crab: el checkpoint se usa como modulo del brazo derecho dentro de la pila de control descrita en el repositorio del proyecto.
- Docencia y experimentacion en robotica de bajo presupuesto: al caber en una GPU de consumo, permite reproducir experimentos de VLA sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Resultados de exito reportados por el autor en modo sincrono, con 20 ensayos por tarea:

| Tarea | Tasa de exito |
|---|---|
| Eggs | 50% |
| Can | 65% |
| Waffles | 70% |
| Media | 61,7% |

Mejor perdida de validacion: 1,31. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de accion robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M de parametros en precision completa (fp32) el peso ronda 1,8 GB, y en fp16 aproximadamente 0,9 GB, mas el coste de las observaciones visuales.
- GPU de entrenamiento reportada: una unica RTX 4090 durante unas 3,5 horas para 50.000 pasos.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM, aunque el dato no se confirma en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` del checkpoint `best/model.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de accion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crab SmolVLA Right Arm | 450M | no disponible | 61,7% exito medio (3 tareas) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | 450M | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Variantes HapticVLA (con tacto) | no disponible | no disponible | no disponible | no disponible | citadas en el paper IROS 2026 |

La comparacion con alternativas fuera del ecosistema SmolVLA no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (27 demostraciones), lo que limita la generalizacion a nuevas tareas, objetos o posiciones.
- Tasas de exito moderadas (61,7% de media), insuficientes para produccion sin supervision o mecanismos de recuperacion.
- Modelo especifico del brazo derecho del robot Crab; no es transferible directamente a otras morfologias o espacios de accion sin reentrenamiento.
- Ausencia de sensado tactil por diseno (es la version baseline), lo que penaliza tareas ricas en contacto.
- Riesgo de sobreajuste a las condiciones de iluminacion, camara y disposicion de objetos de las demostraciones.
- No se documentan sesgos, pero al ser un modelo de accion no aplican sesgos linguisticos; si aplican sesgos de distribucion visual y fisica del entorno de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de seguridad en un robot real recae en el integrador.
- No se documentan limitaciones de contexto ni de idioma por tratarse de un modelo de accion.
- El checkpoint se distribuye en formato PyTorch (.pt), no en safetensors ni GGUF, lo que requiere confiar en el origen del fichero al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armteam/crab-smolvla-right-arm
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Repositorio del proyecto Crab: https://github.com/Advanced-Robotic-Manipulation/crab
- Paper HapticVLA (IROS 2026), DOI: 10.1109/IROS61738.2026.11777360
