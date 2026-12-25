# JunkyByte/GOLeWM

## Resumen

GOLeWM (Learning Object-Centric World Models with Joint Global and Slot Prediction) es un modelo del mundo (world model) orientado a objetos desarrollado por Adriano Donninelli y Emanuele Panizon, publicado por el usuario JunkyByte en Hugging Face. Su proposito es aprender representaciones descompuestas en slots (objetos) y su dinamica condicionada por acciones directamente a partir de pixeles, sin reconstruccion ni preentrenamiento previo.

El modelo combina un codificador de slots compartido que alimenta dos ramas: una rama global (embedding de escena regularizado con SIGReg) y una rama por objeto que predice la evolucion de cada slot y se emplea para planificacion. Se evalua en cuatro entornos de control y planificacion (PushT, OGBench Cube, Two-Room y DeepMind Control Reacher) con 26 ejecuciones publicadas.

Su relevancia radica en que propone un enfoque object-centric para modelos del mundo con planning integrado, una alternativa a los modelos basados en reconstruccion, con pesos y configuraciones completas liberados bajo licencia MIT. El repositorio ocupa 3,5 GB e incluye checkpoints tras 10 epocas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model object-centric con slot-attention y rama global tipo JEPA (embedding de escena regularizado con SIGReg) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en precision completa PyTorch, `weights_epoch_10.pt`) |
| Idiomas soportados | no disponible (modelo no linguistico: opera sobre observaciones visuales y acciones) |
| Licencia | MIT |
| Formato de pesos | State dict de PyTorch (`.pt`), acompanado de `config.json` y `config.yaml` |

## Arquitectura y entrenamiento

GOLeWM es un modelo del mundo object-centric que procesa observaciones visuales y acciones. Un codificador de slots compartido extrae representaciones por objeto; a partir de ellas, una rama global produce un embedding de escena regularizado mediante SIGReg y una rama de objeto predice la dinamica de cada slot condicionada por la accion. El modelo no emplea reconstruccion de pixeles ni preentrenamiento: aprende conjuntamente representaciones y dinamica de forma auto-supervisada. La arquitectura toma como base LeWorldModel y adapta los modulos de slot-attention de SOLD.

El repositorio contiene 26 ejecuciones del articulo: resultados principales en cuatro entornos (PushT, OGBench Cube, Two-Room y Reacher) con 2 o 4 slots y tres semillas, ademas de ablaciones en PushT (sin perdida contrastiva, sin gradiente hacia los slots de historial, sin predictor global, sin SIGReg y variantes detached) y ablaciones parciales en los demas entornos. Los checkpoints publicados corresponden a la epoca 10 (`weights_epoch_10.pt`). No se detalla en la informacion disponible el volumen de datos de entrenamiento ni si se uso RLHF/DPO (no aplica a un modelo de este tipo).

## Capacidades

- Aprendizaje de representaciones object-centric (slots) a partir de pixeles sin reconstruccion.
- Prediccion de dinamica condicionada por acciones para cada objeto/slot.
- Planificacion basada en modelo (model-based planning) mediante la rama de objeto.
- Evaluacion en tareas de control y planificacion en cuatro entornos: PushT, OGBench Cube, Two-Room y Reacher.
- Regularizacion global de escena mediante SIGReg.
- No es un modelo de lenguaje: no genera texto, codigo ni matematicas, y no soporta tool calling ni agentes conversacionales.

## Casos de uso

- Planificacion en entornos de control de robots: usar los slots y la dinamica aprendida para simular trayectorias y seleccionar acciones en tareas como Reacher o PushT, aprovechando que el modelo predice la evolucion de cada objeto por separado.
- Investigacion en representaciones object-centric: emplear los checkpoints como linea base para comparar slot-attention frente a enfoques basados en reconstruccion en entornos estandar.
- Aprendizaje por refuerzo basado en modelo: integrar el world model en un bucle de RL para generar rollouts imaginados y reducir la interaccion con el entorno real.
- Manipulacion de objetos en simulacion: aplicar el modelo en tareas de empuje (PushT) o manipulacion tipo Cube de OGBench para evaluar generalizacion por semilla y numero de slots.
- Estudio de ablaciones: reproducir las variantes sin perdida contrastiva, sin SIGReg o sin predictor global para analizar la contribucion de cada componente.
- Navegacion en entornos de dos habitaciones: utilizar Two-Room para probar la prediccion de dinamica y la planificacion con dos slots en tareas de navegacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo (arXiv:2611.41536) y al script `final_eval.sh` para la evaluacion de planificacion, pero no incluye cifras numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 3,5 GB, pero el peso de una ejecucion individual no se detalla.
- GPU recomendadas: no disponible. El modelo se evalua con `--img-size 192` en entornos de control, lo que sugiere cargas moderadas, pero no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `stable_worldmodel` (`swm.wm.utils.load_pretrained`) desde el codigo del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| GOLeWM | World model object-centric | Slot-attention + rama global JEPA + SIGReg | MIT | Hugging Face y GitHub |
| LeWorldModel | World model | Base sobre la que se construye GOLeWM | no disponible | GitHub (lucas-maes/le-wm) |
| SOLD | Slot-attention | Modulos de slot-attention adaptados por GOLeWM | no disponible | GitHub (maltemosbach/sold) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: los checkpoints corresponden a la epoca 10 y estan orientados a reproducir el articulo, no a produccion.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo ni capacidades conversacionales.
- La evaluacion se limita a cuatro entornos de simulacion; la transferencia a entornos reales no esta documentada.
- No se detallan sesgos, tasas de alucinacion ni limitaciones de contexto porque no aplican al formato del modelo, pero tampoco se documentan riesgos de generalizacion fuera de los entornos de entrenamiento.
- La licencia MIT permite uso comercial, pero la ausencia de especificaciones de parametros y requisitos de hardware dificulta su despliegue en produccion sin revisar el codigo y el articulo.
- Depende de la libreria `stable_worldmodel` y de la estructura de directorios `checkpoints/<run>/` para cargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/JunkyByte/GOLeWM
- Paper: https://arxiv.org/abs/2611.41536
- Codigo: https://github.com/JunkyByte/GOLeWM
- LeWorldModel (base): https://github.com/lucas-maes/le-wm
- SOLD (slot-attention): https://github.com/maltemosbach/sold
