# liorbenhorin-nv/so101_real10_sim75_hgdagger29_vision_h16_b64_20k_20261013

## Resumen

SO-101 fresh-base mixed teleoperation and correction policy es un modelo de politica visomotora para robotica desarrollado por liorbenhorin-nv, obtenido mediante ajuste fino de los pesos base de NVIDIA GR00T-N1.7-3B. Su proposito es controlar un brazo robotico SO-101 en una tarea concreta de manipulacion: recoger un vial y colocarlo en una gradilla. Se entrena con una mezcla de datos de teleoperacion simulada, teleoperacion real y segmentos de correccion guiados por humanos (HG-DAGGER).

El modelo combina 3.144 millones de parametros con un backbone vision-lenguaje basado en nvidia/Cosmos-Reason2-2B y componentes de accion entrenables. La mezcla de entrenamiento incluye 114 secuencias y 29.642 fotogramas a 30 Hz procedentes de tres fuentes: 75 episodios simulados, 10 episodios reales y 29 segmentos de correccion. Es relevante porque ilustra una estrategia de co-entrenamiento sim-real con correcciones humanas para mitigar el desajuste entre simulacion y mundo real en politicas de robotica.

La ficha describe un experimento de investigacion concreto: no se declara tasa de exito en la publicacion y se recomienda evaluacion fisica supervisada antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica visomotora basada en NVIDIA GR00T N1.7 (backbone vision-lenguaje nvidia/Cosmos-Reason2-2B) con componentes de accion |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de robotica; no es un modelo de lenguaje conversacional) |
| Licencia | NVIDIA Open Model License Agreement (nvidia-open-model-license) |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de los pesos base de NVIDIA GR00T N1.7-3B y se ajusta como politica de imitacion visomotora. La vision esta entrenable, mientras que el componente de lenguaje permanece congelado; el proyector y los componentes de accion tambien se entrenan. La salida de accion usa un horizonte supervisado de 16 acciones, con acciones relativas para las cinco articulaciones del brazo y porcentaje absoluto calibrado para la pinza. Se emplean dos camaras: una de muneca y una externa.

El entrenamiento se realiza en una sola etapa desde pesos base frescos, con 20.000 actualizaciones del optimizador, batch efectivo de 64 (microbatch 16 y cuatro pasos de acumulacion), tasa de aprendizaje 1e-4 con schedule coseno, 1.000 actualizaciones de calentamiento y semilla 42. Se usa AdamW, computo en BF16 y parametros del modelo en FP32, con aumento de imagenes activado. La normalizacion se recalcula sobre el dataset fusionado. El conjunto de datos mezcla 75 episodios de teleoperacion simulada, 10 de teleoperacion real y 29 segmentos de correccion guiados por humanos (29.642 fotogramas a 30 Hz), muestreados a frecuencia natural de fotogramas. Los segmentos de correccion no son ensayos autonomos completos: comienzan cerca de los eventos de intervencion.

## Capacidades

- Control visomotor de un brazo robotico SO-101 para la tarea "Pick up the vial and place it in the rack".
- Generacion de acciones continuas: acciones relativas en cinco articulaciones del brazo y porcentaje absoluto de pinza.
- Horizonte de accion supervisado de 16 pasos, ejecutado a 30 Hz.
- Percepcion con dos camaras (muneca y externa).
- Aprendizaje por imitacion con mezcla sim-real y correcciones humanas tipo HG-DAGGER.
- No dispone de capacidades de generacion de texto, razonamiento conversacional, tool calling ni agentes.

## Casos de uso

- Investigacion en aprendizaje por imitacion sim-real: sirve como referencia para estudiar co-entrenamiento de datos simulados y reales con correcciones humanas, comparando su comportamiento frente a continuaciones de ajuste fino.
- Manipulacion de laboratorio automatizada: el modelo ejecuta la secuencia de recoger un vial y colocarlo en una gradilla, aplicable a tareas repetitivas de trasvase en entornos controlados.
- Evaluacion de politicas de robotica en banco de pruebas: util como baseline para medir el efecto de anadir segmentos HG-DAGGER sobre una politica entrenada solo con teleoperacion.
- Desarrollo de pipelines de despliegue con LeRobot: integrable en flujos de inferencia a 30 Hz con horizontes de 16 acciones.
- Estudio de calibracion y poses iniciales: permite analizar el impacto de desajustes entre el inicio de teleoperacion real y simulado, tratandolos como pruebas separadas.
- Prototipado de politicas para brazos de bajo coste SO-101 en entornos academicos o de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se declara tasa de exito en la publicacion y que se requiere evaluacion fisica supervisada.

## Requisitos de hardware

- Parametros: 3.144 millones; tamano del repositorio 12,6 GB (pesos safetensors, sin estado del optimizador).
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano de pesos, la inferencia en BF16 requiere del orden de 6-7 GB solo para pesos, mas memoria para imagenes y activaciones (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos es plausible en GPUs con 12-16 GB o mas, pero no hay datos oficiales.
- Opciones de despliegue: libreria lerobot (pipeline robotics); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ejecucion de 16 acciones a 30 Hz segun la model card; no se publican cifras de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 fresh-base mixed teleoperation and correction policy (este) | 3.144 M | no disponible | sin tasa de exito publicada | NVIDIA Open Model License | Hugging Face (liorbenhorin-nv) |
| so101_real10_sim75_hgdagger29_h16_b64_5k_20261013 | no disponible | no disponible | no disponible | no disponible | Hugging Face (sreetz-nv) |
| NVIDIA GR00T-N1.7-3B (modelo base) | ~3B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (nvidia) |

La model card senala que este experimento difiere de la continuacion de 5.000 actualizaciones solo con correcciones (que congela la vision y conserva la normalizacion del padre), por lo que la comparacion no aisla unicamente la fusion de datos.

## Limitaciones y advertencias

- No se declara tasa de exito; el rendimiento real no esta verificado en la publicacion.
- Los segmentos de correccion no son ensayos autonomos completos y comienzan cerca de eventos de intervencion.
- Los inicios de teleoperacion real y simulado difieren; deben tratarse como pruebas separadas y verificarse la calibracion y una pose inicial soportada por las demostraciones.
- Requiere evaluacion fisica supervisada antes de cualquier despliegue.
- Modelo especifico para una unica tarea y un unico robot (SO-101); no es generalista.
- Licencia NVIDIA Open Model License: revisar terminos para uso comercial y redistribucion.
- Construido sobre NVIDIA Cosmos; el backbone vision-lenguaje es nvidia/Cosmos-Reason2-2B, con aviso de atribucion asociado.
- No se incluye estado del optimizador; solo pesos y procesadores desplegables.
- Sesgos conocidos y riesgos de alucinacion: no aplican en el sentido de modelos de lenguaje, pero no hay informacion sobre sesgos de politica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liorbenhorin-nv/so101_real10_sim75_hgdagger29_vision_h16_b64_20k_20261013
- Dataset fusionado de entrenamiento: https://huggingface.co/datasets/liorbenhorin-nv/so101_real10_sim75_hgdagger29_20261013
- Dataset so101_real_manual: https://huggingface.co/datasets/liorbenhorin-nv/so101_real_manual
- Dataset so101_sim_manual_perception_newton_20261008: https://huggingface.co/datasets/liorbenhorin-nv/so101_sim_manual_perception_newton_20261008
- Dataset hg_dagger_vial_placement_correction: https://huggingface.co/datasets/liorbenhorin-nv/hg_dagger_vial_placement_correction
- Modelo base NVIDIA GR00T N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone vision-lenguaje nvidia/Cosmos-Reason2-2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Continuacion de 5k solo con correcciones: https://huggingface.co/sreetz-nv/so101_real10_sim75_hgdagger29_h16_b64_5k_20261013
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
