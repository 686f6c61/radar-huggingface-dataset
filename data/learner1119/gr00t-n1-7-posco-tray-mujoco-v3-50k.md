# learner1119/gr00t-n1.7-posco-tray-mujoco-v3-50k

## Resumen

gr00t-n1.7-posco-tray-mujoco-v3-50k es un ajuste fino del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119. El modelo esta especializado en una tarea concreta de manipulacion bimanual: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un cilindro gris en la bandeja izquierda con la mano izquierda, dentro de un entorno simulado en MuJoCo. Se trata, por tanto, de un checkpoint de politica (policy) para control de robot, no de un modelo de lenguaje de proposito general.

El ajuste se realizo sobre el dataset `learner1119/posco_square_cylinder_tray_mp_mujoco`, compuesto por 100 episodios de imagenes MuJoCo a 10 fps generados con planificacion de movimiento (MP) simple. El entrenamiento duro 50.000 pasos con checkpoints cada 10.000, sobre una unica GPU NVIDIA B200, con el codigo de la rama n1.7-doyoung-h100 del repositorio Isaac-GR00T. La relevancia es acotada: sirve como ejemplo reproducible de fine-tuning de un modelo fundacional robotico sobre una tarea industrial especifica (POSCO) y como artefacto de investigacion, no como modelo listo para produccion.

El repositorio ocupa 12,6 GB y contiene unicamente pesos en formato safetensors (checkpoints solo de modelo, sin estado del optimizador). No se declara licencia, idiomas ni pipeline, y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone VLM Cosmos-Reason2-2B con encoder de vision y cabeza de accion; GR00T N1.7) |
| Parametros totales | 3B (modelo base GR00T-N1.7-3B); parametros del ajuste no disponibles de forma independiente |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar declarada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | 3 camaras: cam_head, cam_wrist_left, cam_wrist_right; estado de 54 articulaciones (ambos brazos y ambas manos, absoluto) |
| Salidas | Acciones de 54 articulaciones, horizonte de accion 30 |
| Tag de embodiment | NEW_EMBODIMENT |
| Tamano del repo | 12,6 GB |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B de NVIDIA, un modelo fundacional de robotica que combina un backbone de vision-lenguaje (en este ajuste, Cosmos-Reason2-2B, referenciado por ruta de servidor en `config.json` y `processor_config.json`) con una cabeza de politica que emite acciones de control. En este fine-tuning se congelaron tanto el VLM como el encoder de vision, de modo que solo se entreno la parte de politica/accion sobre el embodiment nuevo (tag NEW_EMBODIMENT). El estado y la accion cubren ambos brazos y ambas manos (54 articulaciones en valores absolutos) con un horizonte de accion de 30 pasos.

Los datos de entrenamiento son 100 episodios del dataset `posco_square_cylinder_tray_mp_mujoco`, con imagenes renderizadas en MuJoCo a 10 fps y generados mediante planificacion de movimiento simple (MP). La version v2.1 (desde 2026-12-08 22:00) introduce dos cambios: los episodios terminan tras el Retroceso con la palma hacia arriba, sin volver a la pose inicial, y la mano izquierda cierra con mas fuerza sobre el cilindro (el comando que lo sujeta en el robot real). Hiperparametros: semilla 42, 50.000 pasos, learning rate 1e-4, warmup 0.05, weight decay 1e-5, batch global 32, un unico B200, checkpoints cada 10.000 pasos y solo pesos del modelo (sin estado del optimizador). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Control bimanual de robot: genera acciones absolutas para 54 articulaciones (ambos brazos y ambas manos) a partir de observaciones visuales y de estado.
- Manipulacion especifica de tarea: colocar un saggar cuadrado en la bandeja derecha (mano derecha) y un cilindro gris en la bandeja izquierda (mano izquierda).
- Percepcion multimodal: procesa tres flujos de camara (cabeza y munecas izquierda y derecha) junto con el estado articular.
- Planificacion de horizonte corto: predice secuencias de accion con horizonte 30.
- Ejecucion en simulacion: entrenado y validado sobre imagenes MuJoCo del dataset POSCO.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes multi-paso ni multilingues; al ser un modelo de politica robotica, estas capacidades no aplican en el sentido habitual.

## Casos de uso

- Investigacion en modelos fundacionales de robotica: servir como punto de partida reproducible para estudiar como un fine-tuning ligero sobre un backbone congelado (Cosmos-Reason2-2B) adapta GR00T N1.7 a una tarea industrial concreta.
- Benchmark de tareas de pick-and-place bimanual: usar el checkpoint para evaluar politicas de colocacion de objetos en bandejas en entornos MuJoCo con condiciones controladas (100 episodios a 10 fps).
- Transferencia sim-a-real en contexto industrial: el ajuste incorpora comandos de cierre de mano pensados para el robot real (la mano izquierda cierra mas fuerte sobre el cilindro), lo que permite estudiar la brecha simulacion-real en tareas de agarre.
- Generacion de datos sinteticos de manipulacion: emplear las trayectorias y acciones generadas como fuente de episodios adicionales para aumentar datasets de robotica.
- Prototipado de pipelines de entrenamiento: el repositorio documenta configuracion de modalidad (`gr00t_ffw_sh5_posco_h30_config.py`) y `modality.json`, utiles como plantilla para adaptar GR00T a nuevos embodiments.
- Evaluacion de robustez ante variaciones de camara y estado: al disponer de tres vistas (cabeza y munecas), permite analizar el impacto de la oclusion o del ruido en la politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: el autor reporta un unico NVIDIA B200 para los 50.000 pasos; las ejecuciones previas se hicieron en H100 con los mismos ajustes.
- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 12,6 GB en safetensors, por lo que la inferencia en precision completa requiere al menos esa cantidad de memoria mas overhead; con cuantizacion no se documentan opciones.
- GPU recomendadas: B200 o H100 para entrenamiento; para inferencia se requiere una GPU con memoria suficiente para el modelo de 3B mas las tres camaras y el estado, sin datos concretos publicados.
- Cabe en GPU de consumo: no confirmado; un modelo de 3B en FP16 (aprox. 6 GB de pesos) podria caber en GPUs de 16-24 GB, pero no se aportan mediciones ni configuraciones probadas.
- Opciones de despliegue: el codigo de referencia es la rama n1.7-doyoung-h100 de KimDoYoung1997/Isaac-GR00T; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de politica robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-mujoco-v3-50k | 3B (base) | no disponible | Manipulacion bimanual POSCO en MuJoCo | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional de robotica generalista | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de politica robotica (p. ej. RT-2, OpenVLA) | no disponible | no disponible | Manipulacion visual-lenguaje-accion | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado unicamente para la tarea POSCO de colocacion de saggar cuadrado y cilindro gris en bandejas; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de rutas: `config.json` y `processor_config.json` referencian el backbone por una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local para poder cargar el modelo.
- Dataset pequeno y simulado: solo 100 episodios de imagenes MuJoCo a 10 fps generados con planificacion de movimiento, lo que limita la diversidad y aumenta el riesgo de sobreajuste al simulador.
- Sin licencia declarada: no se especifican terminos de uso comercial; debe consultarse al autor antes de cualquier uso en produccion.
- Sin datos de benchmarks ni de rendimiento: no hay evidencia publicada de exito de la politica ni de tasas de exito en simulacion o en el robot real.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma: al no ser un modelo de lenguaje, estas categorias no aplican directamente, pero tampoco se documenta el comportamiento ante condiciones fuera de distribucion.
- Checkpoints solo de modelo: no incluyen estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde el punto guardado.
- Repositorio sin descargas ni likes: no hay validacion de la comunidad ni retroalimentacion sobre su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-mujoco-v3-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_mujoco
- Repositorio de codigo (rama n1.7-doyoung-h100): https://github.com/KimDoYoung1997/Isaac-GR00T
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
