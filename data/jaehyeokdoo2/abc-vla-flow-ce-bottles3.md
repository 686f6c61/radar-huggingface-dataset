# jaehyeokdoo2/ABC-VLA-Flow-CE-Bottles3

## Resumen

ABC-VLA-Flow-CE-Bottles3 es un checkpoint parcial de inferencia para ABC-VLA, una politica de control robótico basada en vision-language-action (VLA) con flujo categórico de velocidad. Lo publica el usuario jaehyeokdoo2 en Hugging Face el 29 de diciembre de 2026, con un tamaño de repositorio de 0,2 GB y sin descargas ni likes registrados en el momento de la consulta.

El modelo está especializado en una tarea del simulador ABC: la instrucción `sim put the plastic bottles in the bin`. Según la model card, se entrenó durante 10.000 actualizaciones de BC (behavior cloning) y 200 iteraciones de PPO con recompensas por botella. El checkpoint incluye el pool de observaciones y la cabeza de difusión, y requiere el checkpoint base congelado `vla_abc130k_200000_v2.pt` para poder ejecutarse.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación que solo sirve para reproducir una política concreta en un simulador específico. No se ha validado su comportamiento en hardware real, y el propio autor advierte de que no puede reanudar el entrenamiento PPO porque se excluyeron el estado del optimizador y del crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con politica de flujo categórico de velocidad (cabeza de difusión y pool de observaciones) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no disponible si es MoE) |
| Longitud de contexto | No disponible (prompt fijo de tarea: `sim put the plastic bottles in the bin`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el prompt de tarea está en inglés) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint `.pt` (base `vla_abc130k_200000_v2.pt` + checkpoint parcial de inferencia; instrucciones en `inference_config.json`) |

## Arquitectura y entrenamiento

El modelo es una política de visión-lenguaje-acción diseñada para control robótico en el simulador ABC. La arquitectura combina un pool de observaciones con una cabeza de difusión que genera acciones mediante flujo categórico de velocidad. En inferencia, el actor muestrea bins a temperatura 1 con cinco pasos de flujo, predice 30 controles y ejecuta 15 por cada replanificación. La normalización se hereda del checkpoint base `vla_abc130k_200000_v2.pt`, que debe fusionarse con este checkpoint parcial siguiendo `inference_config.json`.

El entrenamiento descrito en la model card comprende 10.000 actualizaciones de behavior cloning seguidas de 200 iteraciones de PPO con recompensas por botella. No se detallan el número de tokens, la composición del dataset ni técnicas de alineación adicionales. El export excluye el estado del optimizador y del crítico, por lo que el artefacto es solo de inferencia y no permite reanudar el entrenamiento PPO.

## Capacidades

- Control robótico en simulación para la tarea `sim put the plastic bottles in the bin`.
- Generación de trayectorias de control mediante política de flujo categórico de velocidad.
- Replanificación periódica: predice 30 controles y ejecuta 15 por ciclo.
- Muestreo estocástico de acciones con bins a temperatura 1 y cinco pasos de flujo.
- Integración con un checkpoint base congelado para recuperar la normalización y el resto de componentes.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión general, tool calling, agentes, multilingüismo, modo thinking, audio ni otras tareas fuera del simulador ABC.

## Casos de uso

- Reproducción de experimentos en el simulador ABC: cargar el checkpoint base `vla_abc130k_200000_v2.pt`, fusionarlo con este checkpoint parcial según `inference_config.json` y ejecutar la tarea de recogida de botellas para validar los resultados del autor.
- Evaluación de políticas VLA con flujo categórico: usar la política como referencia para comparar muestreo a temperatura 1 con cinco pasos de flujo frente a otras parametrizaciones de acción.
- Estudio de la brecha sim-a-real: servir de punto de partida para analizar qué ocurre al trasladar una política entrenada en ABC a hardware físico, teniendo en cuenta que el propio autor indica que el comportamiento en hardware no se ha validado.
- Análisis de replanificación: probar configuraciones de predicción de 30 controles con ejecución de 15 para medir estabilidad y frecuencia de replanificación en tareas de manipulación.
- Docencia e investigación en RL aplicado a robótica: ejemplo compacto de 0,2 GB de un pipeline BC + PPO con recompensas por objeto para ilustrar el flujo completo en un simulador.
- Punto de partida para fine-tuning posterior: siempre que se disponga del estado del optimizador y del crítico por separado, ya que este export no permite reanudar PPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB, pero no se especifica el tamaño del checkpoint base necesario ni la memoria total en ejecución.
- GPU recomendadas: no disponible; el autor no ha validado el comportamiento en hardware.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la ejecución se realiza mediante el flujo de fusión descrito en `inference_config.json` con el checkpoint base `.pt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables en la información consultada.

## Limitaciones y advertencias

- Checkpoint parcial: requiere el base congelado `vla_abc130k_200000_v2.pt`; no funciona de forma autónoma.
- Solo inferencia: excluye optimizador y crítico, por lo que no se puede reanudar el entrenamiento PPO.
- Tarea única: está especializado en `sim put the plastic bottles in the bin` en el simulador ABC; no se documenta generalización a otras instrucciones o entornos.
- Sin validación en hardware: el autor indica explícitamente que el comportamiento en hardware no se ha validado.
- Licencia no disponible: no se especifican términos de uso comercial ni restricciones; conviene contactar con el autor antes de cualquier uso en producción.
- Idiomas no disponibles: el prompt de tarea está en inglés y no se documenta soporte multilingüe.
- Sin benchmarks publicados: no hay métricas de éxito de tarea ni comparativas que permitan evaluar su rendimiento de forma objetiva.
- Sesgos y alucinación: no hay información específica; al tratarse de una política de control en simulación, el riesgo relevante es el fallo de la tarea o comportamientos fuera de distribución en el simulador.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa sobre su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/jaehyeokdoo2/ABC-VLA-Flow-CE-Bottles3
- Configuración de inferencia: https://huggingface.co/jaehyeokdoo2/ABC-VLA-Flow-CE-Bottles3/blob/main/inference_config.json
- Checkpoint base requerido (referenciado en la model card): `vla_abc130k_200000_v2.pt` (sin URL disponible)
