# armteam/crab-smolvla-hapticsvla

## Resumen

HapticVLA es un modelo de vision-lenguaje-accion (VLA) para manipulacion robotica en entornos con contacto fisico intenso, desarrollado por el equipo armteam. Se construye sobre SmolVLA (450M parametros) mediante destilacion de conocimiento a nivel de accion desde un profesor multimodal con sensores tactiles (SA-RWFM). La innovacion clave es que el modelo resultante es un SmolVLA sin modificar: no requiere sensores tactiles en inferencia, no anade modulos ni introduce sobrecoste computacional, pero hereda parte de la sensibilidad al contacto del profesor.

El modelo aborda un problema clasico en robotica de manipulacion: la necesidad de tacto para tareas de contacto rico (agarrar objetos fragiles, aplicar fuerza controlada) encarece el hardware y complica el despliegue. HapticVLA demuestra que es posible transferir esa capacidad a un VLA puramente visual mediante destilacion offline de acciones, alcanzando un 86.7% de tasa de exito media frente al 61.7% del SmolVLA base y superando incluso al profesor con tacto (75.0%).

Es relevante ahora porque propone una receta de destilacion reutilizable para incorporar informacion sensorial ausente en inferencia sin modificar la arquitectura de despliegue, y porque sus resultados se publicaron en IROS 2026. La accion se representa como posiciones articulares absolutas de 6 grados de libertad (indices 6-11) y el checkpoint ocupa 0.9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion) sobre backbone copiado del profesor SA-RWFM |
| Parametros totales | 450M (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best/model.pt`, cargado con `torch.load`) |

## Arquitectura y entrenamiento

HapticVLA parte de `lerobot/smolvla_base` (450M parametros) y aplica destilacion de conocimiento offline a nivel de accion desde el profesor SA-RWFM, un SmolVLA aumentado con dos sensores tactiles. El procedimiento consta de cuatro fases: (1) precomputar las predicciones de accion del profesor sobre los datos de entrenamiento; (2) inicializar copiando los pesos del backbone del profesor y adaptar la proyeccion de estado de 134D a 6D; (3) entrenar con perdida de flow matching sobre objetivos mezclados `(1-α)·GT + α·teacher_prediction` con α=0.5; (4) desplegar con inferencia estandar de SmolVLA sin modificaciones.

El entrenamiento se realizo durante 50K pasos en una RTX 4090 en aproximadamente 3.5 horas, alcanzando una mejor perdida de validacion de 1.52. El espacio de accion son posiciones articulares absolutas de 6 grados de libertad (indices 6-11). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Manipulacion robotica de contacto rico: agarre y colocacion de objetos fragiles o deformables (huevos, latas, gofres) con control de fuerza implicito.
- Generacion de acciones motoras de 6 grados de libertad en espacio de posiciones articulares absolutas.
- Percepcion visual y comprension de instrucciones en lenguaje natural heredadas del backbone SmolVLA.
- Transferencia de sensibilidad al contacto sin sensores tactiles en inferencia, gracias a la destilacion desde el profesor.
- Inferencia sin sobrecoste: misma huella computacional que SmolVLA base.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito; el modelo esta especializado en control motor.

## Casos de uso

- Manipulacion de objetos fragiles en linea de produccion: el modelo aplica fuerza controlada al agarrar huevos o piezas delicadas, con 95% de exito en la tarea Eggs y solo 1 error de fuerza en 20 ensayos, sin necesidad de sensores tactiles en el efector.
- Ensamblaje con contacto fisico en brazos robotizados: al operar sobre posiciones articulares absolutas de 6 DoF, se integra directamente en controladores de brazo existentes para tareas de insercion y colocacion.
- Despliegue en robots de bajo coste: al eliminar la necesidad de hardware tactil, permite dotar de comportamiento sensible al contacto a plataformas que solo disponen de camara.
- Sustitucion de un VLA base en pipelines LeRobot: el checkpoint es un SmolVLA sin modificar, por lo que se puede intercambiar por `lerobot/smolvla_base` en una canalizacion existente sin cambios de codigo.
- Investigacion en destilacion sensorial: sirve como referencia reproducible (50K pasos, 3.5 h en RTX 4090) para transferir modalidades ausentes en inferencia a modelos VLA.
- Tareas de picking y placing con tolerancia a errores de fuerza: la tasa de error de fuerza del 5.0% lo hace adecuado para entornos donde un exceso de presion danaria el objeto o el utillaje.

## Benchmarks y rendimiento

Resultados en modo sincrono, 20 ensayos por tarea (segun model card):

| Tarea | Tasa de exito | Errores de fuerza |
|---|---|---|
| Eggs | 95% | 1/20 |
| Can | 75% | 5/20 |
| Waffles | 90% | 2/20 |
| Media | 86.7% | 8/60 (5.0%) |

Comparativa con modelos relacionados:

| Modelo | Exito medio | Tasa de error de fuerza | Requiere tacto |
|---|---|---|---|
| SmolVLA (base) | 61.7% | 26.7% | No |
| SA-RWFM (profesor) | 75.0% | 11.7% | Si |
| HapticVLA | 86.7% | 5.0% | No |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M parametros en precision completa el peso ronda 1.8 GB en FP32 y ~0.9 GB en FP16, mas activaciones y buffer visual.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090; para inferencia cabe en GPU de consumo con suficiente memoria para el backbone visual.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 y tarjetas con 8 GB o mas, aunque no se documentan requisitos minimos.
- Opciones de despliegue: carga directa con PyTorch (`torch.load("best/model.pt")`) e integracion en la canalizacion de inferencia del repositorio `Advanced-Robotic-Manipulation/crab`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (orientados a LLM, no a VLA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HapticVLA | 450M | no disponible | 86.7% | Apache 2.0 | Hugging Face (armteam) |
| SmolVLA base | 450M | no disponible | 61.7% | no disponible en la informacion | Hugging Face (lerobot) |
| SA-RWFM (profesor) | 450M (base SmolVLA) | no disponible | 75.0% | no disponible en la informacion | Hugging Face (armteam) |

## Limitaciones y advertencias

- El rendimiento se mide en un conjunto reducido de tareas (Eggs, Can, Waffles) y solo 20 ensayos por tarea; la generalizacion a otros objetos y entornos no esta validada en la informacion disponible.
- La tarea Can muestra el peor resultado (75% de exito, 5 errores de fuerza en 20), lo que sugiere menor robustez en objetos cilindricos o con geometria de agarre distinta.
- El modelo esta especializado en manipulacion con 6 DoF y posiciones articulares absolutas; no es un modelo de proposito general ni un LLM conversacional.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion; al ser un VLA, el fallo se manifiesta como acciones motoras incorrectas, con riesgo fisico en el entorno.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre el modelo base.
- No se especifican requisitos minimos de hardware, latencias ni cuantizaciones soportadas, lo que dificulta planificar un despliegue en produccion.
- El modelo depende del profesor SA-RWFM y de la canalizacion `crab`; su reproducibilidad fuera de ese ecosistema no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armteam/crab-smolvla-hapticsvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Profesor SA-RWFM: https://huggingface.co/armteam/crab-smolvla-rwfm
- Brazo izquierdo relacionado: https://huggingface.co/armteam/crab-smolvla-left-arm
- Brazo derecho relacionado: https://huggingface.co/armteam/crab-smolvla-right-arm
- Repositorio de inferencia: https://github.com/Advanced-Robotic-Manipulation/crab
- Paper (IROS 2026): doi 10.1109/IROS61738.2026.11777360
