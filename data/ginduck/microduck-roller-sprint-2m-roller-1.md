# GinDuck/microduck-roller-sprint-2m-roller-1

## Resumen

microduck-roller-sprint-2m-roller-1 es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea concreta de locomoción: desplazarse en línea recta sobre ruedas (rollers) de forma continua e indefinida. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino un controlador neuronal que mapea observaciones de 61 dimensiones a 14 acciones de actuación a 50 Hz.

El autor, GinDuck, lo publica como su primera incursión en políticas con ruedas y lo describe como una política "perpetua": una marcha que se ejecuta hasta que se le indique lo contrario, cargada en una ranura de política del daemon del robot. El artefacto se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio fichero, de modo que el robot alimenta observaciones en bruto.

Su relevancia es acotada pero clara: forma parte del ecosistema microduck-challenges y de la Microduck Arena, un entorno de competición donde distintas políticas compiten por tareas de locomoción. Es un ejemplo de pipeline completo de RL (entrenamiento con mjlab, exportación a ONNX, despliegue en hardware real) más que un modelo reutilizable fuera de ese contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | política neuronal para control robótico (red de política entrenada con RL; topología interna no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de control, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

El modelo es una política de aprendizaje por refuerzo entrenada con la librería mjlab (entorno de simulación basado en MuJoCo) sobre la tarea `Mjlab-RollerSprint2m-MicroDuck`, definida en el repositorio microduck-challenges. La observación tiene 61 dimensiones, la acción 14 dimensiones y la frecuencia de control es de 50 Hz, sobre un robot equipado con ruedas (rollers). El checkpoint publicado corresponde a la iteración 2250 de un entrenamiento con semilla 1, partiendo de `mjlab-microduck 0.1.0` en el commit `1efd853be`.

El entrenamiento se realizó con 4096 entornos en paralelo y hasta 3000 iteraciones del agente, con registro en TensorBoard y nombre de ejecución `roller-1`, sobre el commit `dc73b9237` del repositorio de retos. El autor advierte explícitamente que el proceso no es reproducible bit a bit: repetir el mismo comando con la misma semilla produce una política comparable, pero no idéntica. El normalizador de observaciones está integrado en el fichero ONNX, lo que simplifica el despliegue al eliminar pasos de preprocesado externos.

## Capacidades

- Locomoción continua sobre ruedas: la política ejecuta una marcha perpetua que "rueda en línea recta y termina cada ejecución", según el autor.
- Control a 50 Hz con 14 acciones sobre el robot microduck.
- Consumo de observaciones en bruto (61 dimensiones) gracias al normalizador embebido en el ONNX.
- Carga directa en una ranura de política del daemon mediante `robotctl policy load`.
- Compatibilidad con el manifiesto de políticas microduck (esquema 2).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni visión: es un controlador específico de tarea.

## Casos de uso

- Desplazamiento recto sobre ruedas en el robot microduck: cargar la política en una ranura y dejar que el robot avance de forma continua hasta recibir una orden de parada. Es su función principal y la única documentada.
- Competición en la Microduck Arena: la política puede inscribirse en los retos de la arena y compararse con otras políticas mediante las repeticiones 3D de QuackPack.
- Base para experimentos de locomoción híbrida: sirve como punto de partida para entrenar variantes con giro, frenado o trayectorias curvas sobre el mismo entorno `Mjlab-RollerSprint2m`.
- Validación de pipelines de RL a hardware: útil para equipos que quieran reproducir el flujo completo (entrenar en mjlab, exportar a ONNX, desplegar con robotctl) antes de abordar tareas más complejas.
- Docencia y prototipado en robótica de bajo coste: al ser una política pequeña y con instrucciones de reproducción completas, permite demostrar RL aplicado a un cuadrúpedo económico.
- Pruebas de integración del daemon microduck: sirve como política de referencia para verificar que la carga de manifiestos, el normalizador embebido y el bucle de control a 50 Hz funcionan correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas de recompensa, velocidad alcanzada, distancia recorrida ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y el formato ONNX, la huella es muy reducida, pero no se documenta una cifra.
- GPU recomendadas: no disponible. Para el entrenamiento, el autor usa 4096 entornos en paralelo, lo que sugiere aceleración por GPU, pero no se especifica el modelo.
- Ejecución en consumer GPU: previsiblemente sí, dado el tamaño del artefacto, aunque no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime en el propio robot a través del daemon microduck (`robotctl policy load`); el entrenamiento se realiza con mjlab y `uv`.
- Latencia y throughput: no disponibles; el bucle de control opera a 50 Hz según la model card.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas microduck comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo específico de tarea: solo ejecuta una marcha recta sobre ruedas; no generaliza a otras tareas de locomoción ni a otros robots.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; conviene contactar con el autor antes de usarlo en producción.
- Reproducibilidad limitada: el propio autor indica que el entrenamiento no es reproducible bit a bit entre máquinas.
- Sin datos de rendimiento: no hay métricas publicadas de velocidad, estabilidad o robustez ante perturbaciones.
- Sin información sobre sesgos ni alucinación: no aplica en el sentido habitual, pero tampoco se documenta el comportamiento ante condiciones fuera de distribución (terrenos irregulares, obstáculos).
- Popularidad muy baja (18 descargas, 0 likes) y fecha de creación futura en los metadatos: tratar con cautela la madurez y el soporte del artefacto.
- Dependencia del ecosistema microduck: fuera del daemon y del robot microduck, la política no es directamente utilizable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-1
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
