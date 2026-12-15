# Adyansh/act-gen3-gearbox-shaft

## Resumen

`Adyansh/act-gen3-gearbox-shaft` es una política de robótica basada en ACT (Action Chunking with Transformers) publicada en el Hub de Hugging Face bajo la librería LeRobot. La desarrolla el usuario Adyansh como parte de su stack de manipulación "deft" y está entrenada específicamente para una tarea de ensamblaje: insertar un eje (shaft) en el alojamiento hexagonal de una base, usando un brazo Kinova Gen3 con pinza Robotiq 2F-85.

El modelo se ha entrenado durante 40.000 pasos sobre el dataset `Adyansh/gen3-gearbox-shaft-isaaclab`, generado íntegramente en simulación con Isaac Sim. No es un modelo de lenguaje ni un VLA generalista: es un policy de control de acciones que mapea observaciones (posiciones articulares y estado de la pinza) a comandos de acción, y no incluye esfuerzos articulares en el entrenamiento.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline ACT completo (dataset en Isaac Lab, entrenamiento con LeRobot, checkpoint en safetensors) para tareas de inserción de precisión, un caso clásico de ensamblaje robótico con tolerancias estrechas. El repositorio ocupa 0,2 GB y los metadatos del Hub reportan 51.601.032 parámetros en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación de LeRobot |
| Parametros totales | 51.601.032 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no LLM) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación por comportamiento (behavior cloning) que predice "chunks" de acciones futuras en lugar de una sola acción por paso, lo que reduce el error de acumulación y suaviza la ejecución. En este caso la política consume como estado las siete posiciones articulares del Kinova Gen3 más el estado de la pinza Robotiq 2F-85; los esfuerzos articulares se excluyeron explícitamente del entrenamiento.

El entrenamiento se realizó durante 40.000 pasos sobre el dataset `Adyansh/gen3-gearbox-shaft-isaaclab`, generado en Isaac Sim. La tarea empieza con la pieza ya sujeta entre los dedos, ligeramente desalineada respecto a su encaje, y termina cuando la pinza suelta la pieza. No se documentan detalles sobre número de episodios, composición del dataset, aumentos de datos ni si hubo fases de refinamiento posteriores al behavior cloning. El modelo se ha entrenado y ejecutado únicamente en simulación, nunca sobre un brazo real.

## Capacidades

- Control de acciones para inserción de precisión: predice secuencias de acción (action chunks) para alinear e insertar el eje en el alojamiento hexagonal.
- Entrada de estado propioceptivo: siete posiciones articulares del Kinova Gen3 más el estado de la pinza Robotiq 2F-85.
- Ejecución autónoma de una tarea de un solo episodio: desde la entrega de la pieza por la mano de picking hasta la liberación.
- Integración con LeRobot: carga mediante `ACTPolicy.from_pretrained("Adyansh/act-gen3-gearbox-shaft")`.
- Entrenamiento y evaluación en simulación (Isaac Sim / Isaac Lab).
- No soporta tool calling, agentes, razonamiento multi-paso, visión generalista ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Banco de pruebas de ensamblaje en simulación: usar la política como baseline para medir tasas de éxito en inserción de eje con tolerancia estrecha antes de transferir a hardware real.
- Generación de datos sintéticos de manipulación: ejecutar la política en Isaac Sim para producir trayectorias adicionales y ampliar el dataset `gen3-gearbox-shaft-isaaclab`.
- Evaluación de stacks de manipulación: comparar el rendimiento de la pila "deft" frente a otras políticas ACT o Diffusion Policy sobre la misma tarea y el mismo robot.
- Investigación en sim-to-real: servir como punto de partida para estudiar la brecha entre simulación y brazo físico en tareas de inserción con Kinova Gen3 y Robotiq 2F-85.
- Docencia y formación en robótica: ejemplo completo y reproducible de pipeline LeRobot (dataset, entrenamiento, checkpoint, inferencia) con licencia permisiva BSD-3-Clause.
- Prototipado de células de ensamblaje: validar en simulación la secuencia pick-and-insert antes de invertir en integración física, reduciendo coste de iteración.
- Benchmark interno de políticas de imitación: referencia cuantitativa para comparar arquitecturas (ACT frente a alternativas) en una tarea acotada y bien definida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta tasas de éxito, número de episodios de evaluación ni métricas de precisión de inserción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 51,6 M de parámetros el checkpoint en safetensors ocupa una fracción de los 0,2 GB del repositorio, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican. Para entrenamiento con Isaac Sim se requiere una GPU con soporte RTX (por ejemplo, RTX 4090 o superiores) y VRAM suficiente para el simulador; para inferencia basta una GPU modesta.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se publican requisitos mínimos.
- Opciones de despliegue: LeRobot (`ACTPolicy.from_pretrained`), con ejecución en Isaac Sim para el entorno simulado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como alternativas de la misma categoría (políticas de imitación para manipulación con LeRobot) cabría considerar otras políticas ACT o Diffusion Policy del ecosistema LeRobot, pero no se han encontrado métricas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adyansh/act-gen3-gearbox-shaft | 51,6 M | no aplica | no disponible | BSD-3-Clause | Hugging Face (0 descargas, 0 likes) |
| Otras políticas ACT / Diffusion Policy de LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |

## Limitaciones y advertencias

- Entrenado y validado solo en simulación (Isaac Sim): no hay evidencia de transferencia a un brazo Kinova Gen3 físico.
- Tarea única y muy acotada: solo cubre la inserción del eje en el alojamiento hexagonal de la base, con la pieza ya sujeta por la pinza.
- Estado de entrada limitado: siete posiciones articulares y estado de la pinza; los esfuerzos articulares se excluyeron del entrenamiento, lo que puede degradar la detección de contactos o atascos.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento (piezas mal colocadas, perturbaciones no vistas).
- Sin métricas publicadas: no hay tasas de éxito ni curvas de aprendizaje que permitan estimar fiabilidad en producción.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni reportes de terceros.
- Licencia BSD-3-Clause: permisiva para uso comercial, con obligación de conservar el aviso de copyright y la cláusula de no aval; conviene revisar los términos del dataset asociado antes de reutilizarlo.
- No es un modelo de lenguaje: no soporta idiomas, tool calling ni razonamiento textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adyansh/act-gen3-gearbox-shaft
- Dataset de entrenamiento: https://huggingface.co/datasets/Adyansh/gen3-gearbox-shaft-isaaclab
- Repositorio del stack "deft": https://github.com/Adyansh04/deft
- Librería LeRobot: https://github.com/huggingface/lerobot
