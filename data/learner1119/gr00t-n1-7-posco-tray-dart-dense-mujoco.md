# learner1119/gr00t-n1.7-posco-tray-dart-dense-mujoco

## Resumen

gr00t-n1.7-posco-tray-dart-dense-mujoco es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7 de NVIDIA, desarrollado por el usuario learner1119. Se trata de una politica visuomotora (vision-language-action, VLA) especializada en una tarea industrial concreta: el manejo de bandejas en el contexto de POSCO, donde un brazo robotico bimanual coloca un saggar cuadrado en la bandeja derecha y un cilindro gris en la bandeja izquierda (tarea FFW SH5). El modelo parte del backbone nvidia/GR00T-N1.7-3B, de aproximadamente 3.000 millones de parametros.

El ajuste se ha realizado sobre un dataset propio de imagenes MuJoCo (100 episodios a 10 fps) con datos DART B, que incluyen entre 4 y 6 empujones con ruido ligero antes del agarre. El modelo opera con las dos manos y los dos brazos (54 articulaciones en espacio absoluto), con un horizonte de accion de 30 pasos y tres camaras (cabeza, muneca izquierda y muneca derecha). Se entreno durante 20.000 pasos en una unica GPU NVIDIA B200.

Es relevante como ejemplo de adaptacion de un modelo VLA generalista a una tarea de manipulacion bimanual especifica mediante fine-tuning con congelacion del VLM y del codificador visual. El repositorio ocupa 12,6 GB y contiene checkpoints solo de modelo (sin estado del optimizador) cada 5.000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7 (backbone nvidia/Cosmos-Reason2-2B) |
| Parametros totales | aproximadamente 3.000 millones (modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | 3 camaras: cam_head, cam_wrist_left, cam_wrist_right |
| Estado y accion | 54 articulaciones (dos brazos y dos manos, absolutas) |
| Horizonte de accion | 30 pasos |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GR00T N1.7, la familia de modelos fundacionales de robotica de NVIDIA que combina un modelo de vision-lenguaje (VLM) con un cabezal de accion para generar trayectorias motrices a partir de observaciones visuales e instrucciones. En este ajuste, el VLM y el codificador visual se mantuvieron congelados durante el entrenamiento, de modo que solo se adaptaron las capas de accion y la integracion con el nuevo embodiment (etiqueta NEW_EMBODIMENT). El backbone se referencia como nvidia/Cosmos-Reason2-2B en los ficheros de configuracion.

El entrenamiento se realizo sobre el dataset learner1119/posco_square_cylinder_tray_mp_dart_dense_mujoco, compuesto por 100 episodios de imagenes MuJoCo a 10 fps con datos DART B (4-6 empujones con ruido ligero antes del agarre). Se usaron 20.000 pasos con checkpoints cada 5.000, learning rate 1e-4, warmup 0.05, weight decay 1e-5 y batch global de 32, con semilla 42. El entrenamiento se ejecuto en una unica NVIDIA B200 (tres ejecuciones compartieron la GPU) usando el codigo de la rama n1.7-doyoung-h100 del repositorio KimDoYoung1997/Isaac-GR00T. Los checkpoints son solo de modelo, sin estado del optimizador.

## Capacidades

- Manipulacion bimanual: controla simultaneamente los dos brazos y las dos manos (54 articulaciones en espacio absoluto).
- Ejecucion de tareas de pick-and-place: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un cilindro gris en la bandeja izquierda con la mano izquierda.
- Percepcion multimodal: procesa imagenes de tres camaras (cabeza y dos munecas) para guiar la accion.
- Generacion de trayectorias de accion con horizonte de 30 pasos.
- Robustez ante perturbaciones: entrenado con datos DART B que incluyen empujones y ruido antes del agarre.
- Generalizacion limitada al embodiment y tarea de entrenamiento (etiqueta NEW_EMBODIMENT).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Automatizacion de lineas de clasificacion en entornos simulados MuJoCo: el modelo coloca piezas (saggar cuadrado, cilindro) en bandejas designadas, sirviendo como politica de referencia para validar pipelines de robotica antes del despliegue fisico.
- Prototipado de tareas bimanuales: permite evaluar estrategias de coordinacion de dos brazos y dos manos en una tarea concreta sin entrenar desde cero.
- Generacion de datos sinteticos de demostracion: al ejecutarse en MuJoCo, puede producir trayectorias adicionales para aumentar datasets de manipulacion.
- Investigacion en fine-tuning de modelos VLA: sirve como caso de estudio de adaptacion de GR00T N1.7 con VLM congelado a un nuevo embodiment y tarea.
- Benchmark de robustez ante perturbaciones: los datos DART B (empujones y ruido) permiten evaluar la resistencia del modelo a variaciones en la fase de agarre.
- Pruebas de integracion con Isaac-GR00T: util para validar la rama de codigo n1.7-doyoung-h100 y la configuracion de modalidad en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,6 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos sin cuantizar.
- GPU de entrenamiento documentada: NVIDIA B200 (una unica GPU, con tres ejecuciones compartiendola).
- GPU recomendadas: no disponible en la informacion; por tamano del modelo (aproximadamente 3.000 millones de parametros) cabria esperar GPUs de gama alta, pero no se documenta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; el modelo esta pensado para ejecutarse en el entorno Isaac-GR00T con MuJoCo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-dart-dense-mujoco | aproximadamente 3.000 millones | no disponible | Manipulacion bimanual POSCO (fine-tuning) | no disponible | Hugging Face (repo publico) |
| nvidia/GR00T-N1.7-3B (modelo base) | aproximadamente 3.000 millones | no disponible | Politica VLA generalista | no disponible | Hugging Face (NVIDIA) |
| Otros fine-tunings de GR00T N1.7 | no disponible | no disponible | Tareas especificas | no disponible | Hugging Face |

La comparativa se limita al modelo base y a variantes de fine-tuning del mismo, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo esta entrenado para la tarea POSCO tray (FFW SH5) con el embodiment NEW_EMBODIMENT; no se espera que generalice a otras tareas o robots.
- Entrenado exclusivamente con imagenes de MuJoCo: el salto a un entorno fisico real (sim-to-real) no esta validado en la informacion disponible.
- Licencia no especificada: no se puede confirmar el uso comercial; es necesario contactar con el autor o revisar la licencia del modelo base GR00T N1.7 de NVIDIA.
- Dependencia de rutas de servidor: los ficheros config.json y processor_config.json referencian el backbone mediante una ruta de servidor, que debe cambiarse a nvidia/Cosmos-Reason2-2B o a una copia local para poder cargar el modelo.
- Riesgo de alucinacion y sesgos: no documentado; al ser una politica motriz, el riesgo principal es la ejecucion de acciones incorrectas o inseguras fuera de la distribucion de entrenamiento.
- Sin estado del optimizador en los checkpoints: no es posible reanudar el entrenamiento exactamente desde los checkpoints publicados.
- Sin datos de benchmarks ni de latencia: dificil evaluar su idoneidad en produccion sin pruebas adicionales.
- Dataset pequeno (100 episodios): puede limitar la robustez y la generalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-dart-dense-mujoco
- Modelo base GR00T N1.7 de NVIDIA: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_dart_dense_mujoco
- Repositorio de codigo Isaac-GR00T (rama n1.7-doyoung-h100): https://github.com/KimDoYoung1997/Isaac-GR00T
