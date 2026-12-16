# Fichtl00/GR00T-N1.7-CubeStack-megamix

## Resumen

GR00T-N1.7-CubeStack-megamix es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T N1.7 (3B parametros), orientado a tareas de manipulacion y apilamiento de cubos sobre el robot humanoide Unitree G1 con manos diestras Dex3. Lo desarrolla el usuario Fichtl00 como parte de su proyecto fin de master (Masterprojekt) y combina 13 conjuntos de datos publicos de demostracion de Unitree con 16 episodios sinteticos propios generados en Isaac Lab, totalizando 3.168 episodios y 2.592.840 fotogramas.

El modelo es un VLA (Vision-Language-Action) que recibe imagenes de una unica camara frontal (`cam_left_high`) y produce comandos de posicion articular absoluta para los cuatro grupos de accion (brazo izquierdo, brazo derecho, mano izquierda y mano derecha). Su relevancia es acotada: se publica como referencia de investigacion y reproduccion, y el propio autor advierte de que no es apto todavia para despliegue en robot real, ya que en evaluacion en bucle cerrado no consigue ejecutar con exito ninguna de las 5 tentativas de apilamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) basada en GR00T N1.7; detalles internos no disponibles |
| Parametros totales | 3.144.016.000 (~3,14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica; no se documentan idiomas) |
| Licencia | nvidia-open-model-license (etiquetada como `other`) |
| Formato de pesos | safetensors (repo de 12,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del VLA fundacional NVIDIA GR00T N1.7-3B, pero la model card no detalla la estructura interna (tipo de transformer, mecanismo de fusion vision-lenguaje-accion, etc.). La configuracion de modalidad usada en el ajuste incluye `left_arm`, `right_arm`, `left_hand` y `right_hand`, todas con `ActionRepresentation.ABSOLUTE`, y una unica clave de video (`cam_left_high`).

El entrenamiento se realizo sobre una mezcla multitarea de 13 datasets publicos `unitreerobotics/G1_Dex3_*` (BlockStacking, CameraPackaging, GraspSquare, ObjectPlacement, Pouring, ToastedBread, PickApple, PickBottle, PickCharger, PickGum, PickSnack, PickTissue, PickDoll) mas 16 episodios sinteticos propios de apilamiento de cubos en Isaac Lab. Los datos reales se remapearon de la convencion de articulaciones de mano DEX3_ARM_HAND a la convencion del registro GR00T-LEAPP `unitree_g1`. El ajuste se ejecuto durante 324.000 pasos (aproximadamente 1 epoca), con batch global de 8, tasa de aprendizaje 1e-4, en una unica GPU L40S y unas 38,2 horas de tiempo real, alcanzando una perdida final de entrenamiento de 0,0532. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de acciones de manipulacion robotica (posiciones articulares absolutas para brazos y manos) a partir de imagenes de camara.
- Percepcion visual con una unica camara frontal (`cam_left_high`).
- Aprendizaje multitarea: cubre tareas de apilamiento, agarre, colocacion, vertido y recogida de objetos.
- Control de manos diestras Dex3 con articulaciones indice/pulgar por lado.
- Razonamiento de accion a corto plazo en bucle abierto (reconstruccion de trayectorias).
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision general ni audio.

## Casos de uso

- Investigacion en aprendizaje por imitacion: sirve como punto de partida reproducible para experimentar con ajuste fino de GR00T N1.7 sobre datos propios de manipulacion.
- Reproduccion de experimentos de VLA: el modelo y su registro de entrenamiento permiten replicar el pipeline (remap de articulaciones, configuracion de modalidad, hiperparametros) en otros entornos de laboratorio.
- Generacion de datos sinteticos en Isaac Lab: los 16 episodios propios y la metodologia documentada sirven de plantilla para crear mezclas multitarea con datos simulados.
- Depuracion de ejecucion de agarre: el autor lo propone explicitamente como referencia para depurar el fallo de cierre de mano en bucle cerrado (apertura excesiva, cierre en puno o empuje del objeto).
- Evaluacion comparativa de politicas de control: util para medir el efecto de parametros como amortiguacion de actuadores, horizonte de action-chunking, limites de velocidad articular o suavizado de acciones.
- Estudio de transferencia sim-a-real: permite analizar por que un modelo con buena reconstruccion en bucle abierto (MSE 0,0126) falla en bucle cerrado, informando futuros disenos de entrenamiento.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Bucle abierto (reconstruccion de trayectorias, 14 configuraciones) | MSE medio 0,0126; MAE medio 0,0548 |
| Bucle abierto, tarea propia de apilamiento de cubos | MSE 0,0045 (mejor) |
| Bucle abierto, `PickDoll` | MSE 0,0425 (peor) |
| Bucle cerrado (Isaac Lab, JointSpaceV2, solo camara frontal) | 0/5 episodios de apilamiento exitosos en 23 configuraciones probadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo pesa 12,6 GB en safetensors, lo que sugiere que en precision completa o bf16 se necesita una GPU con al menos ~12-16 GB de memoria, aunque el dato no esta confirmado.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L40S; para inferencia se desconoce la GPU minima documentada.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos (3,14B) podria caber en GPUs de 16 GB o mas en bf16, pero no hay datos oficiales.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI); el pipeline es `robotics`, no de generacion de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-CubeStack-megamix (este) | 3,14B | no disponible | 0/5 en bucle cerrado; MSE 0,0126 en bucle abierto | nvidia-open-model-license | Hugging Face (3 descargas) |
| nvidia/GR00T-N1.7-3B (base) | ~3B | no disponible | no disponible en esta ficha | nvidia-open-model-license | Hugging Face (modelo base oficial) |
| Otros VLA de robotica (p. ej. familias OpenVLA, pi0) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El propio autor indica que el modelo no es apto todavia para despliegue en robot real.
- En evaluacion en bucle cerrado no logra ningun apilamiento exitoso (0/5) en 23 configuraciones distintas; el comportamiento de alcance es plausible pero el agarre falla de forma sistematica.
- Solo utiliza una camara (`cam_left_high`); no se ha entrenado con otras vistas.
- Los datos de entrenamiento son mayoritariamente de tareas distintas al apilamiento de cubos (solo 16 episodios propios sinteticos frente a 3.152 reales de otras tareas), lo que puede explicar el bajo rendimiento en la tarea objetivo.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones linguisticas porque el modelo no es de lenguaje natural.
- La licencia `nvidia-open-model-license` impone condiciones especificas para uso comercial; debe revisarse antes de cualquier despliegue productivo.
- El modelo tiene 3 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion externa.
- No hay informacion sobre cuantizacion, contexto, latencia ni formatos de despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-megamix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio del proyecto: https://github.com/Fichtl00/Masterprojekt_G1_CubeStack
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
