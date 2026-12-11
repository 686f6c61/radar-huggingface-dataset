# learner1119/pi05-posco-real-merge-10fps-simtext-pi16-50k

## Resumen

pi05-posco-real-merge-10fps-simtext-pi16-50k es un ajuste fino del modelo pi0.5 (implementación `pi05` de LeRobot 0.4.4, partiendo de `lerobot/pi05_base`) especializado en una tarea de manipulación robótica bimanual concreta: el montaje de bandejas POSCO (tarea FFW SH5), en la que la mano derecha coloca el saggar cuadrado en la bandeja derecha y la mano izquierda coloca el saggar redondo en la bandeja izquierda. Lo publica el usuario learner1119 en Hugging Face con fecha de diciembre de 2026.

El modelo se entrena sobre datos de teleoperación de robot real: 161 episodios a 10 fps, con textos de tarea idénticos a los usados en simulación, y con las dimensiones de estado y acción reducidas a 16 (14 articulaciones de ambos brazos más un valor de cierre por mano, obtenido proyectando las 20 articulaciones de los dedos sobre su primer eje principal). Se mantienen las proyecciones preentrenadas con max_state_dim y max_action_dim de 32.

Es relevante como ejemplo de transferencia de un modelo fundacional de robótica (visión-lenguaje-acción) a una tarea industrial concreta mediante ajuste fino supervisado, con un pipeline reproducible en LeRobot: chunk de 30 acciones (3 s a 10 fps), normalización por cuantiles y checkpoints cada 10 000 pasos. El repositorio ocupa 7,5 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-lenguaje-accion, implementacion `pi05` de LeRobot 0.4.4); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 camaras 224x224 + texto de tarea) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (instrucciones de tarea en texto; idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model` de LeRobot con pesos, config y pre/post-procesadores) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un modelo vision-lenguaje-accion de tipo transformer que consume imágenes de tres cámaras (cam_head, cam_wrist_left, cam_wrist_right) a 224x224 junto con el texto de la tarea y el estado del robot, y predice secuencias de acciones. En este ajuste fino se reducen las dimensiones de estado y acción a 16: 14 articulaciones de los dos brazos más un escalar de cierre por mano, calculado como la proyección de las 20 articulaciones de los dedos sobre su primer eje principal (fichero `hand_basis.json`, q = media + eje * c). Las proyecciones preentrenadas se mantienen con max_state_dim = max_action_dim = 32.

El entrenamiento usa 161 episodios de teleoperación sobre robot real a 10 fps, con textos de tarea iguales a los de simulación, chunk_size = n_action_steps = 30 (3 segundos de horizonte), normalización por cuantiles de estado y acción, semilla 42, 50 000 pasos con batch 32, AdamW con lr 2,5e-5, warm-up de 1000 pasos y decaimiento coseno hasta 2,5e-6, en precisión bf16 sobre una NVIDIA B200. Se guardan checkpoints cada 10 000 pasos. No se documentan detalles sobre RLHF, DPO ni composición adicional del dataset.

## Capacidades

- Control robótico bimanual: genera acciones de 16 dimensiones (dos brazos más cierre de cada mano) a partir de observaciones visuales y texto de tarea.
- Percepción visual multi-cámara: procesa simultáneamente cámara de cabeza y dos cámaras de muñeca a 224x224.
- Condicionamiento por lenguaje: acepta el texto de la tarea como instrucción (en este caso, la descripción de la tarea FFW SH5).
- Predicción de secuencias de acciones: emite chunks de 30 acciones (3 s a 10 fps), lo que permite ejecución con control a esa frecuencia.
- Especialización en una tarea concreta de manipulación de saggares y bandejas; no se documentan capacidades generales de razonamiento, código, matemáticas, tool calling ni agentes.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización del montaje de bandejas POSCO: el modelo ejecuta directamente la tarea FFW SH5 (saggar cuadrado a la bandeja derecha con la mano derecha, redondo a la izquierda con la izquierda) a partir de las tres cámaras y el texto de tarea, sustituyendo la teleoperación por política autónoma.
- Evaluación de políticas de imitación en robot real: sirve como referencia para comparar variantes de ajuste fino sobre pi0.5 con el mismo dataset de 161 episodios y la misma configuración de entrenamiento.
- Investigación en reducción de dimensionalidad de acciones: el esquema de proyección de las 20 articulaciones de los dedos a un escalar por mano (`hand_basis.json`) es reutilizable para simplificar el espacio de acción en garras antropomórficas.
- Prototipado en laboratorio con LeRobot: se carga con `PI05Policy.from_pretrained(path)` y `make_pre_post_processors`, lo que facilita integrarlo en pipelines de evaluación y despliegue existentes de LeRobot 0.4.4.
- Transferencia sim-to-real: al usar textos de tarea idénticos a los de simulación, el modelo es adecuado para estudiar la transferencia de políticas entrenadas en simulación a datos reales de teleoperación.
- Selección de checkpoints intermedios: los checkpoints cada 10 000 pasos permiten analizar la evolución del rendimiento y elegir el punto de control más adecuado para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 7,5 GB en safetensors, por lo que en bf16 la inferencia requiere al menos ese orden de magnitud de memoria, más overhead de activaciones y procesadores.
- GPU de entrenamiento documentada: una NVIDIA B200 (bf16, batch 32, 50 000 pasos).
- GPU recomendadas para inferencia: no disponibles; por tamaño de pesos, GPUs de datacenter (A100, H100, B200) son las más seguras, y GPUs consumer de gama alta con suficiente VRAM podrían ser viables, aunque no está confirmado.
- Despliegue: la vía documentada es LeRobot (`PI05Policy.from_pretrained` + `make_pre_post_processors`); no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no directamente aplicables a este modelo de política).
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es 10 fps (chunks de 30 acciones, 3 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-posco-real-merge-10fps-simtext-pi16-50k | no disponible | 3 camaras 224x224 + texto; acciones de 16 dims | Montaje de bandejas POSCO | no disponible | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible | vision-lenguaje-accion general | Politica generalista base | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado únicamente para la tarea FFW SH5 de montaje de bandejas POSCO; no se espera que generalice a otras tareas sin nuevo ajuste fino.
- Sin métricas publicadas: no hay benchmarks, tasas de éxito ni evaluaciones de robustez, lo que impide valorar su fiabilidad en producción.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene verificar la licencia de `lerobot/pi05_base` y del modelo derivado antes de cualquier despliegue.
- Dataset limitado: 161 episodios de teleoperación a 10 fps; la cobertura de condiciones (iluminación, posiciones, variaciones de objetos) es presumiblemente estrecha.
- Dependencia de pre/post-procesadores: la model card advierte de que siempre hay que pasar por los procesadores (`make_pre_post_processors`); usarlo sin ellos produce acciones mal normalizadas.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; en robótica, los fallos de política pueden causar daños físicos, por lo que se recomienda supervisión y paradas de seguridad.
- Idiomas y contexto no documentados; no se puede asumir soporte multilingüe en las instrucciones de tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/pi05-posco-real-merge-10fps-simtext-pi16-50k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- LeRobot (framework): https://github.com/huggingface/lerobot
