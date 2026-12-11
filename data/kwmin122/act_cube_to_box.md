# kwmin122/act_cube_to_box

## Resumen

`act_cube_to_box` es una política de control robótico entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre el robot SO-101, publicada por el usuario kwmin122 en Hugging Face. No es un modelo de lenguaje: es un modelo de imitación (imitation learning) que traduce observaciones visuales de una cámara de muñeca a secuencias de acciones de los actuadores del brazo robótico. La tarea concreta es "cube-to-box", es decir, coger un cubo y colocarlo en una caja.

El modelo se ha entrenado con el framework LeRobot sobre un dataset propio de 30 episodios (22.440 fotogramas a 25 fps, cámara de muñeca de 640x480). El checkpoint publicado corresponde al paso 30.000 de entrenamiento, con una pérdida final de 0,107, y el repositorio incluye también los checkpoints intermedios de 20.000 y 25.000 pasos.

Su relevancia es acotada y muy específica: sirve como referencia reproducible de un pipeline completo de entrenamiento de políticas robóticas con LeRobot sobre hardware de bajo coste (SO-101) y una GPU de consumo (Colab T4). No tiene capacidades de generación de texto ni de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación visomotora |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; procesa observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura de tipo transformer diseñada para imitación visomotora: un codificador visual procesa las imágenes de la cámara de muñeca y un transformer predice "chunks" de acciones (secuencias cortas de comandos de articulaciones) en lugar de una única acción por paso, lo que reduce el error de acumulación y suaviza el control. El modelo consume observaciones de imagen y estado de las articulaciones y produce acciones para el robot SO-101.

El entrenamiento se realizó con LeRobot (commit `7317d6a0d3891c3d338e7287a504b279045e3846`) sobre el dataset `yeonkk/so101_cube_to_box`: 30 episodios (índices 0-29), 22.440 fotogramas, cámara de muñeca a 640x480 y 25 fps. Se usó batch size 8, 30.000 pasos y semilla por defecto, ejecutado en una Colab T4. La pérdida final de entrenamiento fue 0,107. No se documenta composición adicional del dataset, aumentos de datos ni técnicas de regularización más allá de lo indicado.

## Capacidades

- Control visomotor para una tarea de manipulación concreta: recoger un cubo y depositarlo en una caja.
- Predicción de secuencias de acciones (action chunking) a partir de imágenes de cámara de muñeca y estado de articulaciones.
- Ejecución sobre el robot SO-101 dentro del ecosistema LeRobot.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje ni planificación simbólica.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales fuera de la política robótica entrenada.

## Casos de uso

- Reproducción de un pipeline de imitación con LeRobot: sirve como ejemplo completo y verificable de entrenamiento ACT sobre un dataset pequeño, útil para validar la instalación y el flujo de trabajo de LeRobot antes de escalar a otras tareas.
- Benchmark de referencia para la tarea cube-to-box en SO-101: permite comparar nuevas políticas o hiperparámetros contra una línea base con pérdida de entrenamiento conocida (0,107) y checkpoints intermedios disponibles.
- Evaluación de checkpoints intermedios: los checkpoints de 20.000 y 25.000 pasos permiten estudiar la evolución del aprendizaje y el sobreajuste en políticas ACT con datasets reducidos.
- Docencia y formación en robótica de imitación: el modelo y el dataset asociado constituyen un caso de estudio de bajo coste para explicar action chunking, entrenamiento en T4 y evaluación en robot real.
- Base para fine-tuning en tareas similares de pick-and-place: al compartir arquitectura y robot, puede servir de inicialización para variantes de la misma familia de tareas.
- Validación de infraestructura de despliegue robótico: integrable en el stack de LeRobot para probar la cadena observación-acción en el SO-101 antes de desplegar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es la pérdida final de entrenamiento (0,107) y la configuración de entrenamiento (30.000 pasos, batch 8, T4). No hay tasas de éxito en robot real ni métricas de evaluación publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y pesos en safetensors (precisión completa), el modelo ocupa del orden de 0,2 GB en memoria, por lo que es desplegable en GPU de consumo muy modestas.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una Colab T4, lo que indica que una T4 es suficiente para el ciclo completo.
- Cabe en GPU de consumo: sí, incluidas GTX/RTX de gama baja y T4 en cloud.
- Opciones de despliegue: stack de LeRobot para inferencia sobre el robot SO-101; no aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del hardware del robot, de la frecuencia de la cámara (25 fps en el dataset) y de la implementación de LeRobot.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras políticas ACT o alternativas comparables (parámetros, contexto, rendimiento, licencia) en la información disponible para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo de tarea única: entrenado exclusivamente para cube-to-box en SO-101; no generaliza a otras tareas, objetos ni entornos sin reentrenamiento.
- Dataset muy reducido (30 episodios, 22.440 fotogramas): riesgo alto de sobreajuste y de baja robustez ante variaciones de iluminación, posición de la cámara o del objeto.
- Sin evaluación publicada en robot real: la pérdida de entrenamiento no garantiza tasa de éxito; se desconoce el rendimiento en condiciones reales.
- Licencia no disponible: no puede asumirse uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Dependencia de la versión de LeRobot: el modelo se entrenó con un commit concreto; cambios de versión pueden afectar a la compatibilidad de carga e inferencia.
- Sesgos conocidos: no documentados; en robótica de imitación, los sesgos provienen de la distribución del dataset (posiciones, velocidades y condiciones de demostración), lo que puede limitar la generalización.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones erráticas fuera de la distribución de entrenamiento.
- Sin soporte multilingüe ni de texto: no debe emplearse como modelo de lenguaje ni de razonamiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kwmin122/act_cube_to_box
- Dataset asociado: https://huggingface.co/datasets/yeonkk/so101_cube_to_box
- LeRobot (framework de entrenamiento): https://github.com/huggingface/lerobot
- Commit de LeRobot usado: `7317d6a0d3891c3d338e7287a504b279045e3846`
