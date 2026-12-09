# learner1119/gr00t-n1.7-posco-real-merge-30fps-50k

## Resumen

gr00t-n1.7-posco-real-merge-30fps-50k es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo parte de la base nvidia/GR00T-N1.7-3B y se ha entrenado sobre datos reales de teleoperacion del sistema FFW SH5 para dos tareas concretas de manipulacion bimanual en un entorno POSCO: coger un objeto redondo con la mano izquierda y depositarlo a la izquierda, o coger un objeto cuadrado con la mano derecha y depositarlo a la derecha, manteniendo el brazo contrario quieto.

El entrenamiento se realizo sobre el dataset learner1119/261209-POSCO-merge-30fps, compuesto por 161 episodios (80 con el objeto redondo y 81 con el cuadrado) grabados a 30 fps. Se trata de un modelo de politica visuomotora (vision-language-action, VLA) orientado a control robotico, no de un modelo de lenguaje general: recibe imagenes de tres camaras (cam_head, cam_wrist_left, cam_wrist_right) junto con el estado de 54 articulaciones (ambos brazos y ambas manos) y produce acciones absolutas con un horizonte de 30 fotogramas.

La relevancia de esta ficha es acotada: es un artefacto de investigacion muy especifico, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin model card detallada mas alla de los hiperparametros de entrenamiento. Resulta util como ejemplo de adaptacion de un VLA fundacional a una tarea industrial concreta, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de GR00T N1.7-3B; backbone VLM Cosmos-Reason2-2B segun la configuracion referenciada |
| Parametros totales | no disponible (el nombre del modelo base sugiere ~3B, no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints solo de modelo, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del VLA GR00T N1.7-3B de NVIDIA, que combina un backbone de vision-lenguaje (la configuracion apunta a nvidia/Cosmos-Reason2-2B) con una cabeza de accion que genera trayectorias motoras. La modalidad de entrada incluye tres camaras (cam_head, cam_wrist_left, cam_wrist_right) y el estado de 54 articulaciones absolutas (ambos brazos y ambas manos); la salida es una accion absoluta con horizonte de 30 fotogramas. La configuracion de modalidad se define en gr00t_ffw_sh5_posco_h30_config.py y el fichero modality.json debe colocarse en meta/ del dataset.

El entrenamiento uso 50.000 pasos con semilla 42, checkpoint cada 10.000 pasos, learning rate 1e-4, warmup 0.05, weight decay 1e-5 y batch global de 32. El codigo VLM y el codificador visual se mantuvieron congelados (frozen), y se empleo la etiqueta de embodiment NEW_EMBODIMENT. Se ejecuto en una unica GPU NVIDIA B200 usando el codigo de la rama n1.7-doyoung-h100 del repositorio KimDoYoung1997/Isaac-GR00T. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO; al tratarse de aprendizaje por imitacion sobre teleoperacion, lo esperable es entrenamiento supervisado de acciones, aunque no se confirma en la informacion.

## Capacidades

- Generacion de acciones roboticas bimanuales: produce comandos de 54 articulaciones (ambos brazos y ambas manos) a partir de observaciones visuales y de estado.
- Control visuomotor condicionado por instruccion en lenguaje natural: las dos instrucciones soportadas son "pick up the round object and place it on the left" y "pick up the square object and place it on the right".
- Percepcion multi-camara: consume simultaneamente cam_head, cam_wrist_left y cam_wrist_right.
- Prediccion con horizonte temporal: genera acciones para 30 fotogramas por inferencia.
- Especializacion en dos tareas concretas de pick-and-place con un brazo activo y el otro estatico.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Automatizacion de pick-and-place industrial: el modelo puede ejecutar las dos tareas POSCO entrenadas (objeto redondo a la izquierda, objeto cuadrado a la derecha) en una celda robotica con la misma configuracion de camaras y el mismo embodiment, sustituyendo la teleoperacion por politica autonoma.
- Investigacion en aprendizaje por imitacion: sirve como referencia reproducible de ajuste fino de GR00T N1.7 sobre un dataset pequeno (161 episodios) y con hiperparametros documentados, util para estudiar el efecto del numero de pasos y del congelado del backbone.
- Evaluacion de VLA fundacionales en entornos reales: permite medir como se comporta un modelo de 3B ajustado con 50.000 pasos en tareas de contacto fisico, comparando checkpoints intermedios (cada 10.000 pasos).
- Prototipado de pipelines bimanuales asimetricos: el escenario de un brazo activo y otro quieto es un caso de control asimetrico que puede reutilizarse como plantilla para otras tareas donde solo un brazo opera.
- Benchmark interno de hardware: al haberse entrenado en una B200, el modelo sirve para medir latencia y throughput de inferencia de un VLA de este tamano en GPUs de centro de datos.
- Base para nuevos ajustes finos: los checkpoints publicados pueden reentrenarse sobre datasets adicionales del mismo embodiment (NEW_EMBODIMENT) para ampliar el repertorio de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 12,6 GB, lo que sugiere pesos en precision alta (posiblemente bf16/fp32) para un modelo del orden de 3B parametros; la VRAM necesaria sera del mismo orden mas el coste de las tres camaras y del estado.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia se puede esperar que GPUs de centro de datos (A100, H100, B200) sean las adecuadas, aunque no se confirma.
- Cabe en GPU de consumo: no confirmado; un modelo de ~3B en bf16 podria caber en GPUs de 24 GB o mas, pero no hay datos que lo verifiquen.
- Opciones de despliegue: el codigo de referencia es Isaac-GR00T (rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un VLA con cabeza de accion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-real-merge-30fps-50k | no disponible (~3B por el base) | no disponible | VLA bimanual, 2 tareas POSCO | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | ~3B (segun nombre) | no disponible | VLA fundacional general | no disponible en esta informacion | Hugging Face (modelo base) |
| Otros VLA open source (p. ej. OpenVLA, pi0) | no disponible | no disponible | VLA general | no disponible en esta informacion | no disponible |

La comparacion cuantitativa no es posible con los datos proporcionados; solo se confirma que este modelo es un derivado especializado del base de NVIDIA.

## Limitaciones y advertencias

- Especializacion extrema: solo cubre dos instrucciones y dos tareas concretas; fuera de ese dominio no cabe esperar comportamiento util.
- Dependencia del embodiment: requiere la misma configuracion de camaras, el mismo esquema de 54 articulaciones y la etiqueta NEW_EMBODIMENT; no es portable a otros robots sin reentrenamiento.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido; hay que consultar la licencia del modelo base nvidia/GR00T-N1.7-3B.
- Configuracion fragil: config.json y processor_config.json referencian el backbone por una ruta de servidor que debe sustituirse manualmente por nvidia/Cosmos-Reason2-2B o una copia local.
- Dataset pequeno: 161 episodios pueden no cubrir variabilidad suficiente de iluminacion, posiciones u objetos, con riesgo de sobreajuste y baja generalizacion.
- Sin evaluacion publicada: no hay benchmarks ni metricas de exito en tareas, por lo que el rendimiento real es desconocido.
- Riesgo de alucinacion motora: como todo modelo generativo de acciones, puede producir trayectorias no validas fisicamente; requiere supervision y limites de seguridad en produccion.
- Sin datos de sesgos, idiomas ni contexto: no se puede evaluar su comportamiento linguistico mas alla de las dos instrucciones de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-real-merge-30fps-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-30fps
- Codigo de entrenamiento (fork): https://github.com/KimDoYoung1997/Isaac-GR00T
- Repositorio oficial Isaac-GR00T de NVIDIA: no disponible en la informacion proporcionada.
