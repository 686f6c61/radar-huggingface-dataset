# JunkyByte/GOLeWM

## Resumen

GOLeWM (Learning Object-Centric World Models with Joint Global and Slot Prediction) es un modelo de mundo (world model) de representacion de escenas orientado a objetos, desarrollado por Adriano Donninelli y Emanuele Panizon y publicado bajo el identificador JunkyByte/GOLeWM. A diferencia de un modelo de lenguaje, no genera texto: aprende representaciones de escenas a partir de pixeles y modela su dinamica condicionada por acciones, lo que lo hace util para planificacion en entornos de control.

La propuesta tecnica combina un codificador de slots compartido que alimenta dos ramas: una rama global con un embedding de escena regularizado mediante SIGReg y una rama a nivel de objeto que predice la evolucion de cada slot. El entrenamiento es conjunto y no requiere reconstruccion ni preentrenamiento, lo que reduce la dependencia de objetivos auxiliares de decodificacion tipicos en modelos de mundo previos.

El repositorio contiene los 30 checkpoints del paper, correspondientes a cuatro entornos (PushT, OGBench Cube, Two-Room y DeepMind Control Reacher), tres semillas, la linea base de reconstruccion RGB (OC-RGB) y seis ablaciones sobre PushT. Es relevante para investigadores en aprendizaje por refuerzo basado en modelo, representaciones orientadas a objetos y planificacion en espacio latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model orientado a objetos con slot attention y rama global (JEPA-style), sin decodificador de reconstruccion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre secuencias de observaciones y acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision y control, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`), acompanado de `config.json` y `config.yaml` |

## Arquitectura y entrenamiento

GOLeWM parte de un codificador de slots compartido (slot attention adaptada de SOLD) que descompone cada observacion en un conjunto fijo de slots: 4 slots en PushT y OGBench Cube, 2 slots en Two-Room y Reacher. Ese codificador alimenta dos ramas: una rama global que produce un embedding de escena completo regularizado con SIGReg, y una rama de objetos que predice la dinamica de cada slot condicionada por la accion. El modelo se entrena de extremo a extremo de forma conjunta, sin objetivo de reconstruccion de pixeles ni fase de preentrenamiento, apoyandose en una perdida contrastiva y en la regularizacion SIGReg sobre la representacion global.

El repositorio incluye las ablaciones que aíslan cada componente: sin perdida contrastiva (`noct`), sin predictor global (`noglobal`), sin SIGReg (`nosigreg`), sin gradiente hacia los slots de historial (`alpha0`), y variantes con slots de historial desacoplados (`detached-noglobal`, `detached-nosigreg`). Los pesos publicados corresponden a la epoca 10 de entrenamiento. El modelo se construye sobre LeWorldModel y reutiliza modulos de slot attention de SOLD. La evaluacion se realiza mediante planificacion en el espacio latente predicho, con scripts de evaluacion propios (`final_eval.sh`) a resolucion de imagen de 192.

## Capacidades

- Aprendizaje de representaciones de escena orientadas a objetos a partir de pixeles, sin reconstruccion.
- Prediccion de dinamica condicionada por acciones sobre cada slot y sobre el embedding global.
- Planificacion en espacio latente: seleccion de secuencias de acciones que optimizan un objetivo en el modelo aprendido.
- Evaluacion en cuatro entornos de control: PushT, OGBench Cube, Two-Room y DeepMind Control Reacher.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes conversacionales y razonamiento multietapa linguistico: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales: modo de razonamiento explicito, vision general o audio no disponibles; la unica modalidad de entrada es imagen (observaciones RGB) mas acciones.

## Casos de uso

- Investigacion en aprendizaje por refuerzo basado en modelo: usar los checkpoints como linea base reproducible para comparar metodos de representacion orientada a objetos en tareas de control continuo.
- Planificacion en robotica de manipulacion: el checkpoint de PushT permite planificar secuencias de acciones para empujar objetos a un objetivo usando el modelo de dinamica latente, sin entrenamiento adicional de politica.
- Navegacion en entornos de dos habitaciones: el checkpoint de Two-Room sirve para evaluar planificacion a horizonte largo con representaciones de escena compactas.
- Control de bajo nivel en DeepMind Control Reacher: el checkpoint de Reacher permite probar planificacion en una tarea de control continuo con dos slots de objeto.
- Estudio de ablaciones arquitectonicas: los seis checkpoints de ablacion de PushT permiten medir el impacto de la perdida contrastiva, el predictor global, SIGReg y el gradiente hacia el historial en el rendimiento de planificacion.
- Comparacion de objetivos de entrenamiento: la linea base OC-RGB (reconstruccion RGB) incluida en el repositorio permite contrastar directamente el enfoque sin reconstruccion frente al enfoque reconstructivo en los mismos entornos y semillas.
- Reproduccion de resultados academicos: los 30 runs con semillas 3072, 3073 y 3074 permiten replicar las cifras del paper con control de varianza entre semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2611.41536) para las cifras de rendimiento, pero no incluye tablas numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 1,9 GB, por lo que un unico checkpoint (pesos de un run) es sustancialmente menor y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por el tamano del repositorio, una GPU consumer con al menos 8 GB de VRAM deberia ser suficiente para cargar un checkpoint individual, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: probablemente si, dado el tamano del artefacto, aunque el requisito exacto no esta documentado.
- Opciones de despliegue: carga via `stable_worldmodel` (`swm.wm.utils.load_pretrained`) y evaluacion con el script `final_eval.sh` del repositorio de codigo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GOLeWM | World model orientado a objetos (slot attention + rama global) | no disponible | no aplica | MIT | Checkpoints en Hugging Face, codigo en GitHub |
| LeWorldModel | World model base sobre el que se construye GOLeWM | no disponible | no aplica | no disponible | GitHub (lucas-maes/le-wm) |
| SOLD | Slot attention para descubrimiento de objetos | no disponible | no aplica | no disponible | GitHub (maltemosbach/sold) |
| OC-RGB (linea base del paper) | World model con reconstruccion RGB | no disponible | no aplica | MIT (incluida en este repo) | Checkpoints en este repositorio |

No se dispone de datos numericos de rendimiento para establecer una comparativa cuantitativa con alternativas; la comparacion anterior es exclusivamente estructural y de disponibilidad.

## Limitaciones y advertencias

- Modelo de investigacion: no es un modelo de lenguaje ni un asistente; no procesa texto ni responde instrucciones en lenguaje natural.
- Entrenado exclusivamente en cuatro entornos de control (PushT, OGBench Cube, Two-Room, Reacher); la generalizacion a otros dominios visuales o roboticos no esta documentada.
- Los pesos publicados corresponden solo a la epoca 10; no se ofrecen checkpoints finales ni curvas de entrenamiento en el repositorio.
- Sin datos publicados de sesgos, tasas de alucinacion o robustez fuera de distribucion en la informacion disponible.
- La planificacion depende del modelo de dinamica aprendido; errores de prediccion se acumulan en horizontes largos, aunque no se cuantifica en la documentacion.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el codigo dependiente (LeWorldModel, SOLD) puede tener condiciones propias que deben verificarse.
- Requiere instalar el paquete `stable_worldmodel` y ejecutar desde la raiz del repositorio de codigo; no hay pipeline de Hugging Face ni API estandar.
- El identificador arXiv (2611.41536) y las fechas del repositorio son posteriores a la fecha actual de referencia, lo que conviene verificar antes de citar el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JunkyByte/GOLeWM
- Paper: https://arxiv.org/abs/2611.41536
- Codigo: https://github.com/JunkyByte/GOLeWM
- LeWorldModel (base): https://github.com/lucas-maes/le-wm
- SOLD (slot attention): https://github.com/maltemosbach/sold
