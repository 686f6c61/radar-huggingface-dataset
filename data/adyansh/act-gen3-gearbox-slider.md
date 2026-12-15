# Adyansh/act-gen3-gearbox-slider

## Resumen

ACT (Action Chunking Transformer) es una política de imitación entrenada con la librería LeRobot para una tarea de manipulación robótica concreta: deslizar la tapa de una caja de cambios por el carril de la base ("Slide the cover into the rail of the base"). El modelo lo desarrolla el usuario Adyansh y forma parte del stack de manipulación [Adyansh04/deft](https://github.com/Adyansh04/deft), orientado a un brazo Kinova Gen3 con pinza Robotiq 2F-85.

El entrenamiento se realizó durante 40.000 pasos sobre el dataset sintético `Adyansh/gen3-gearbox-slider-isaaclab`, generado en Isaac Sim. La política recibe como estado las siete posiciones articulares del brazo más el estado de la pinza (los esfuerzos articulares se excluyeron del entrenamiento) y produce comandos de acción para completar la inserción de la pieza.

Es relevante como ejemplo reproducible de un pipeline de extremo a extremo para robótica: dataset sintético en simulador, entrenamiento con ACT/LeRobot y publicación de pesos en formato safetensors con licencia permisiva BSD-3-Clause. No obstante, el modelo solo se ha entrenado y ejecutado en simulación, nunca en un brazo físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación de LeRobot |
| Parametros totales | 51.601.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), una política de imitación basada en transformer que predice bloques de acciones (chunks) a partir de observaciones del estado del robot. En este caso, la entrada de estado comprende las siete posiciones articulares del Kinova Gen3 junto con el estado de la pinza Robotiq 2F-85; los esfuerzos articulares se dejaron fuera del entrenamiento. La salida es la secuencia de acciones que llevan la tapa desde una posición inicial ligeramente desalineada respecto a su encaje hasta su liberación tras deslizarla por el carril.

El entrenamiento se realizó durante 40.000 pasos sobre el dataset `Adyansh/gen3-gearbox-slider-isaaclab`, generado en Isaac Sim. No se dispone de información sobre el número de episodios, la composición exacta del dataset ni sobre técnicas de regularización o aumento de datos. El modelo está integrado en el stack [Adyansh04/deft](https://github.com/Adyansh04/deft) y se carga mediante `ACTPolicy.from_pretrained("Adyansh/act-gen3-gearbox-slider")`.

## Capacidades

- Control robótico de manipulación: genera comandos de acción para un brazo Kinova Gen3 con pinza Robotiq 2F-85.
- Ejecución de una tarea concreta de ensamblaje: deslizar la tapa de una caja de cambios por el carril de la base.
- Política de imitación basada en estado: consume las siete posiciones articulares y el estado de la pinza (sin esfuerzos articulares).
- Predicción de chunks de acción (Action Chunking), característica de ACT.
- Integración con el ecosistema LeRobot para carga, inferencia y evaluación.
- Entrenamiento y ejecución en simulación (Isaac Sim); no validado en hardware real.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en imitación robótica: servir como referencia reproducible de un pipeline ACT completo (dataset sintético, entrenamiento de 40.000 pasos y publicación de pesos) para comparar metodologías de aprendizaje por imitación.
- Evaluación de políticas en simulación: ejecutar la política en Isaac Sim sobre el entorno `gen3-gearbox-slider-isaaclab` para medir tasas de éxito en la tarea de inserción antes de plantear transferencia a hardware.
- Benchmark de manipulación de precisión: la tarea de deslizar una tapa por un carril exige alineación fina; el modelo puede usarse como línea base en experimentos que comparen arquitecturas de políticas (ACT frente a difusión, por ejemplo).
- Generación de datos sintéticos y aumento de datasets: integrar la política en bucles de simulación para producir trayectorias adicionales o evaluar la calidad de demostraciones generadas.
- Prototipado de stacks de manipulación: al formar parte del stack `deft`, puede servir como componente de ejemplo en arquitecturas de control por capas (percepción, planificación, ejecución) en entornos simulados.
- Docencia y formación en robótica: ejemplo práctico y ligero (51,6 M de parámetros, repo de 0,2 GB) para enseñar el ciclo completo de entrenamiento y despliegue de una política con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros y pesos safetensors, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, aunque no se especifica el consumo exacto.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM sería suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: sí, por el tamaño del modelo (51,6 M de parámetros), aunque no se indica una GPU concreta validada.
- Opciones de despliegue: carga mediante `ACTPolicy.from_pretrained` de LeRobot; ejecución en Isaac Sim para el entorno de simulación. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, otras políticas de imitación del ecosistema LeRobot (por ejemplo, políticas basadas en difusión o en transformers de acción) podrían ser alternativas, pero no se aportan datos de parámetros, contexto ni rendimiento para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adyansh/act-gen3-gearbox-slider | 51,6 M | no aplica | no disponible | BSD-3-Clause | Hugging Face |
| Alternativas LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y ejecutado únicamente en simulación (Isaac Sim); no hay validación en un brazo Kinova Gen3 físico, por lo que la transferencia sim-a-real no está demostrada.
- Especializado en una única tarea ("Slide the cover into the rail of the base") y un único montaje hardware (Kinova Gen3 + Robotiq 2F-85); no generaliza a otras tareas ni robots.
- El estado de entrada excluye los esfuerzos articulares, lo que puede limitar la robustez ante contactos o perturbaciones no modeladas en simulación.
- Riesgo de sobreajuste al dataset sintético `gen3-gearbox-slider-isaaclab`; el comportamiento fuera de la distribución de entrenamiento es desconocido.
- Sin datos publicados de benchmarks, tasas de éxito ni métricas de evaluación.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero requiere mantener el aviso de copyright y la cláusula de exención de responsabilidad.
- El modelo no es un modelo de lenguaje: no soporta idiomas, tool calling ni razonamiento textual.

## Enlaces

- Hugging Face: https://huggingface.co/Adyansh/act-gen3-gearbox-slider
- Dataset: https://huggingface.co/datasets/Adyansh/gen3-gearbox-slider-isaaclab
- Repositorio del stack: https://github.com/Adyansh04/deft
