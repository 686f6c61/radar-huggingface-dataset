# felsager/pi05_cube2cross_dr_bs128

## Resumen

π₀.₅ (Pi05) es un modelo vision-lenguaje-acción (VLA) desarrollado por Physical Intelligence y adaptado a la librería LeRobot de Hugging Face. Este checkpoint concreto, `felsager/pi05_cube2cross_dr_bs128`, es un ajuste fino del modelo base `lerobot/pi05_base` para una tarea robótica muy específica: recoger un cubo de color y colocarlo sobre una cruz roja. El modelo resuelve el problema de control robótico de manipulación mediante imitación, consumiendo imágenes de dos cámaras y el estado del robot para producir acciones de 10 dimensiones.

El modelo se distribuye a través de LeRobot 0.6.2 con pesos en safetensors y un total de 4.143.404.816 parámetros (aproximadamente 4,1 mil millones). El repositorio ocupa 24,5 GB, lo que refleja el tamaño del checkpoint en precisión completa junto con los artefactos de entrenamiento. La licencia es Gemma, heredada del modelo base, y el pipeline declarado es `robotics`.

Es relevante ahora porque demuestra el flujo completo de ajuste fino de un VLA de última generación sobre un robot concreto (UR5e con mano) usando datos de teleoperación, un patrón cada vez más común en investigación aplicada de robótica con modelos fundacionales. No obstante, se trata de un checkpoint de tarea única y sin resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA), derivada de π₀.₅ (Pi05) de Physical Intelligence |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | ur5e_hand_e |
| Camaras | top, wrist |
| Entrada de estado | observation.state, shape (10,) |
| Entrada visual | observation.images.top y observation.images.wrist, shape (3, 480, 640) |
| Salida de accion | action, shape (10,) |
| Tamano del repo | 24,5 GB |
| Fecha de creacion | 2026-11-03 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de π₀.₅, un VLA de Physical Intelligence que evoluciona π₀ para generalizar a entornos y situaciones no vistos durante el entrenamiento. La implementación disponible en LeRobot está adaptada del repositorio OpenPI de los autores originales. La arquitectura combina un backbone vision-lenguaje con un cabezal de acciones que mapea observaciones multimodales (dos vistas de cámara a 480x640 y un vector de estado de 10 dimensiones) a un vector de acción de 10 dimensiones. Los detalles internos de capas, atención y tokenización no se especifican en la información disponible.

El ajuste fino se realizó sobre el dataset `felsager/vla_cubes_cross_dr`, con 999 episodios y 510.363 fotogramas a 30 FPS. Las tareas cubiertas son cuatro variantes de "recoger el cubo [verde/azul/amarillo/rojo] y colocarlo sobre la cruz roja". La configuración de entrenamiento fue: 60.000 pasos, batch size 16, optimizador AdamW, learning rate 5e-05, semilla 0 y LeRobot 0.6.2. No se especifica si hubo RLHF, DPO ni la composición exacta del dataset más allá de los episodios de teleoperación.

## Capacidades

- Control robótico de manipulación: genera acciones de 10 dimensiones para un UR5e con mano a partir de observaciones visuales y de estado.
- Percepción visual binocular: procesa simultáneamente una cámara cenital (`top`) y una de muñeca (`wrist`) a resolución 480x640.
- Ejecución de tareas de picking-and-placing guiadas por instrucción en lenguaje natural, con cuatro instrucciones de tarea definidas.
- Condicionamiento por tarea: la instrucción textual selecciona qué cubo recoger (verde, azul, amarillo o rojo).
- Integración con LeRobot: ejecutable mediante `lerobot-rollout` y reentrenable con `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas ni multilingüismo; es un modelo especializado en robótica.

## Casos de uso

- Automatización de picking-and-placing en laboratorio: el modelo ejecuta la secuencia de recoger un cubo y depositarlo sobre una cruz roja, adecuado para bancos de pruebas de manipulación con UR5e.
- Investigación en imitación robótica: sirve como punto de partida para estudiar cómo un VLA fundacional se adapta a una tarea concreta con 999 episodios de teleoperación.
- Clasificación y manipulación por color: las cuatro instrucciones permiten evaluar la capacidad del modelo de discriminar objetos por color y actuar en consecuencia.
- Prototipado de pipelines LeRobot: útil para validar el flujo completo de `lerobot-rollout` y `lerobot-train` en un robot real antes de escalar a tareas más complejas.
- Benchmark interno de ajuste fino: permite comparar hiperparámetros (batch size, pasos, learning rate) sobre una tarea reproducible y acotada.
- Docencia y demostraciones: tarea sencilla y visual que ilustra el funcionamiento de un VLA en un entorno controlado con dos cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4,14 mil millones de parámetros, en FP16 se requerirían aproximadamente 8,3 GB solo para pesos, más el overhead del backbone visual y los buffers de inferencia; en cuantización de 8 bits rondaría los 4,2 GB, pero estos cálculos son estimaciones y no datos del autor.
- GPU recomendadas: no especificadas. Por tamaño, una GPU con 16-24 GB (RTX 4090, A10, L4) sería suficiente en FP16 para los pesos, aunque el pipeline completo de LeRobot puede requerir más memoria.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) y posiblemente en RTX 4080 (16 GB) en FP16, sujeto a verificación empírica.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| felsager/pi05_cube2cross_dr_bs128 | 4.143.404.816 | no disponible | Manipulación cubo-cruz (UR5e) | gemma | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista (base) | no disponible | Hugging Face |
| π₀ (Pi0) original | no disponible | no disponible | VLA generalista | no disponible | OpenPI |

La comparación cuantitativa de rendimiento no está disponible porque este checkpoint no publica métricas de éxito. El modelo base `lerobot/pi05_base` es la referencia directa, y π₀ es la generación anterior del mismo linaje.

## Limitaciones y advertencias

- Tarea única: el modelo está entrenado exclusivamente para recoger cubos de cuatro colores y colocarlos sobre una cruz roja; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real documentadas, por lo que se desconoce su fiabilidad.
- Dependencia de hardware específico: asume un robot `ur5e_hand_e` con cámaras `top` y `wrist` en posiciones concretas; cambiar la configuración invalida el modelo.
- Riesgo de sobreajuste al entorno de entrenamiento: al ser un ajuste fino sobre 999 episodios de un único dataset, es probable que falle ante cambios de iluminación, posiciones de objetos o distracciones no vistas.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de la licencia Gemma antes de cualquier despliegue productivo.
- Idiomas: no se documenta soporte multilingüe; las instrucciones de tarea están en inglés.
- Sin datos de cuantización ni de contexto: no se puede planificar el despliegue en hardware limitado sin pruebas empíricas.
- Riesgo de alucinación en el sentido de acciones incorrectas: como todo modelo de imitación, puede generar trayectorias erráticas ante entradas fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/pi05_cube2cross_dr_bs128
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/vla_cubes_cross_dr
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_cross_dr
- Blog de π₀.₅: https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: no disponible como URL directa en la información proporcionada
- LeRobot en GitHub: https://github.com/huggingface/lerobot
- Guía de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
