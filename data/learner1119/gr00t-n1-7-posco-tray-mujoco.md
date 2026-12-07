# learner1119/gr00t-n1.7-posco-tray-mujoco

## Resumen

gr00t-n1.7-posco-tray-mujoco es un fine-tuning del modelo fundacional de robotica GR00T N1.7 de NVIDIA (variante de 3B parametros, `nvidia/GR00T-N1.7-3B`) realizado por el usuario learner1119. El ajuste se ha llevado a cabo sobre dos tareas concretas de manipulacion con el robot bimanual ROBOTIS FFW SH5 en el entorno de simulacion MuJoCo: la mano derecha deposita un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda. Se trata, por tanto, de un modelo de politica visuo-motora especializado, no de un modelo de lenguaje general.

El modelo parte de la arquitectura GR00T N1.7, un sistema vision-language-action (VLA) que combina un backbone VLM (en este caso `nvidia/Cosmos-Reason2-2B`) con un modulo de accion tipo flow-matching que genera chunks de acciones. Durante el fine-tuning se han congelado tanto el VLM como el codificador visual, entrenando unicamente el cabezal de accion, lo que reduce el coste computacional y preserva las capacidades de representacion del modelo base.

Es relevante porque ejemplifica el flujo de trabajo tipico de adaptacion de modelos fundacionales de robotica a tareas industriales concretas (en este caso, un caso inspirado en tareas de POSCO) mediante un dataset sintetico generado con MuJoCo y planificacion de movimiento. El checkpoint publicado contiene solo los pesos del modelo (sin estado del optimizador), con un directorio por cada 10.000 pasos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en GR00T N1.7; backbone VLM Cosmos-Reason2-2B con cabezal de accion flow-matching |
| Parametros totales | 3B (modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan como frase en lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints por carpeta de paso, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de GR00T N1.7, un VLA que acopla un backbone vision-language (`nvidia/Cosmos-Reason2-2B`) con un modulo de generacion de acciones. La configuracion de modalidades (`gr00t_ffw_sh5_posco_h30_config.py`) define el espacio de observacion y accion: estado y accion compuestos por brazo izquierdo (7 dimensiones), brazo derecho (7), mano izquierda (20) y mano derecha (20), en posiciones articulares absolutas (indices 0-53 de los 57 del dataset). Las camaras de entrada son `cam_head`, `cam_wrist_left` y `cam_wrist_right`, y la instruccion de tarea se pasa como frase en lenguaje natural.

El entrenamiento se realizo con chunk de accion 30, batch 32, learning rate 1e-4 con warmup 0.05 y scheduler cosine, durante 50.000 pasos, con checkpoint cada 10.000 pasos y semilla 42. Se congelaron el VLM y el codificador visual, y se utilizo la etiqueta de embodiment `NEW_EMBODIMENT`. Los datos de entrenamiento son 100 episodios del dataset `learner1119/posco_square_cylinder_tray_mp_mujoco` (50 con saggar cuadrado y mano derecha, 50 con cilindro gris y mano izquierda), generados con fisica y renderizado de MuJoCo y planificacion de movimiento. No se dispone de informacion sobre volumen total de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de acciones motoras bimanuales en espacio articular absoluto para el robot ROBOTIS FFW SH5.
- Control coordinado de dos brazos (7+7 dimensiones) y dos manos (20+20 dimensiones).
- Percepcion visual multi-camara a partir de tres vistas (cabeza y munecas izquierda y derecha).
- Seguimiento de instrucciones de tarea en lenguaje natural (frase descriptiva de la tarea).
- Ejecucion de dos tareas especificas de manipulacion: colocacion de saggar cuadrado en bandeja derecha y de cilindro gris en bandeja izquierda.
- Generacion de chunks de accion de longitud 30.
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, capacidades multilingues ni modos especiales (thinking, vision general, audio).

## Casos de uso

- Automatizacion de tareas de pick-and-place en simulacion: el modelo genera trayectorias articulares para depositar objetos en bandejas designadas, adecuado para validar pipelines de robotica antes del despliegue fisico.
- Generacion de datos sinteticos de demostracion: sirve como politica de referencia para producir rollouts en MuJoCo que alimenten posteriores entrenamientos o evaluaciones.
- Benchmarking de modelos VLA: permite comparar el rendimiento de GR00T N1.7 frente a otras politicas en tareas bimanuales estandarizadas con el robot FFW SH5.
- Investigacion en fine-tuning de modelos fundacionales de robotica: el checkpoint y la configuracion de modalidades sirven como ejemplo reproducible de adaptacion con VLM congelado.
- Prototipado de control bimanual en laboratorio: util para estudiar la coordinacion entre manos en tareas de ensamblaje o clasificacion de piezas.
- Evaluacion de robustez ante variaciones de camara y objeto: al disponer de tres vistas, permite analizar el impacto de la oclusion o el cambio de punto de vista en el exito de la tarea.
- Formacion y docencia: como caso de estudio de un pipeline completo (dataset MuJoCo, configuracion de modalidades, entrenamiento con chunk de accion) para cursos de robotica e IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 3B parametros, por lo que en precision FP16 requeriria aproximadamente 6 GB solo para pesos, mas memoria para el backbone VLM y buffers de activacion. Cifra exacta no disponible.
- GPU recomendadas: no disponible. Por tamano, cabria esperar GPUs con al menos 16-24 GB de VRAM para inferencia en FP16, aunque no se confirma en la informacion.
- Compatibilidad con GPU de consumo: no confirmada. Un modelo de 3B podria caber en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) en cuantizacion, pero no se dispone de datos verificados.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo es una politica VLA, no un LLM de texto, por lo que el stack de despliegue seria especifico de GR00T/Isaac.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre dos tareas concretas con el robot ROBOTIS FFW SH5; no generaliza a otras tareas, objetos o morfologias sin reentrenamiento.
- Entrenado exclusivamente con datos sinteticos de MuJoCo: el rendimiento en el mundo real (sim-to-real gap) no esta validado ni documentado.
- VLM y codificador visual congelados durante el fine-tuning: limita la adaptacion de la representacion visual a dominios distintos del dataset de entrenamiento.
- Checkpoints sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde el punto guardado.
- Los ficheros `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para poder cargar el modelo.
- Licencia no especificada: no se puede confirmar el uso comercial; ademas, la licencia del modelo base de NVIDIA debe verificarse por separado.
- Riesgo de alucinacion motora: como politica generativa, puede producir acciones no validas o inseguras fuera de la distribucion de entrenamiento.
- Idiomas soportados no documentados; las instrucciones de tarea se limitan a la frase descriptiva de cada tarea.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-07) en los metadatos: conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-mujoco
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_mujoco
- Modelo base GR00T N1.7: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM Cosmos-Reason2-2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B
