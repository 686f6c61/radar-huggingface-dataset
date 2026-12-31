# duckarmor-ai/microduck-duckarmor-talent-v1

## Resumen

DuckArmor Microduck Tactical Salute es una política de control para el robot bípedo Microduck de Pollen Robotics, publicada por duckarmor-ai. Se trata de una política de aprendizaje por refuerzo (reinforcement learning) entrenada en simulación que ejecuta una rutina de actuación de 20 segundos tipo sit-stand (sentarse y levantarse) sin caídas, según la descripción del autor. No es un modelo de lenguaje: opera como una política perpetua que controla el robot a 50 Hz a partir de 61 dimensiones de observación y 14 acciones.

El modelo se distribuye en formato ONNX con un `manifest.json` compatible con el esquema 2 del manifiesto de políticas de microduck, e incluye el normalizador de observaciones integrado en `policy.onnx`, de modo que se alimenta con observaciones en bruto. Se carga en un slot de política del daemon mediante `robotctl policy load`.

Su relevancia actual es limitada: el repositorio tiene 0 descargas y 0 likes, fue creado y actualizado el 30 de diciembre de 2026, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos podrían no estar subidos o el dato no está disponible. Es un ejemplo de política robótica entrenada con el framework mjlab sobre el repositorio de retos de microduck.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (detalles de red neuronal no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; control a 50 Hz con observación de 61 dimensiones) |
| Tipos de cuantización | no disponible (exportado en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado; incluye `manifest.json` con esquema 2 |

## Arquitectura y entrenamiento

La política se entrenó mediante aprendizaje por refuerzo en el entorno `Mjlab-GotATalent-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, en la rama `main` y el commit `7b94c73b6`. La ejecución de entrenamiento usó 2048 entornos paralelos (`--env.scene.num-envs 2048`), 500 iteraciones máximas (`--agent.max-iterations 500`), guardado cada 125 iteraciones (`--agent.save-interval 125`), semilla 42 (`--agent.seed 42`) y registro en TensorBoard con el nombre de ejecución `duckarmor_talent_v1`. El checkpoint seleccionado es el 499.

La base del entorno es `mjlab-microduck 0.1.0` en el commit `1efd853be`, con inicio del entrenamiento el 2026-12-30T22:45:10Z. El autor indica que reproducir el entrenamiento con el mismo código, `uv.lock`, comando y semilla produce una política comparable pero no los mismos pesos, ya que el RL en GPU no es reproducible bit a bit entre máquinas. La card no especifica la arquitectura interna de la red (capas, funciones de activación, algoritmo de RL), por lo que este dato figura como no disponible.

## Capacidades

- Control robótico del Microduck bípedo a 50 Hz con 61 dimensiones de observación y 14 acciones.
- Ejecución de una rutina de actuación de 20 segundos tipo sit-stand sin caídas, según la descripción del autor.
- Política perpetua: se ejecuta en bucle hasta que se le indique lo contrario, cargada en un slot de política.
- Normalización de observaciones integrada en el artefacto ONNX: acepta observaciones en bruto sin preprocesado externo.
- Integración con el daemon del robot mediante `robotctl policy load <slot> duckarmor-ai/microduck-duckarmor-talent-v1`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Demostración de actuación en escenario (sit-stand): la política ejecuta la rutina de 20 segundos en el robot físico o en simulación, como pieza de exhibición en una demo o conferencia.
- Banchmark de referencia para retos RL: sirve como política base entrenada en `Mjlab-GotATalent-MicroDuck` para comparar otras políticas con la misma semilla y el mismo entorno.
- Prueba de carga del daemon `robotctl`: valida el flujo de carga de políticas en slots y el consumo del `manifest.json` con esquema 2.
- Validación de exportación ONNX: el artefacto sirve para comprobar la inferencia ONNX con el normalizador integrado y observaciones en bruto en el microduck.
- Investigación en simulación: se puede reentrenar con el comando documentado (2048 entornos, 500 iteraciones) para estudiar la reproducibilidad del RL en GPU.
- Educación en robótica: ejemplo práctico de entrenamiento de RL con mjlab y despliegue de politiques en un robot bípedo de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card no incluye métricas de recompensa, tasa de éxito, estabilidad ni consumo, más allá de la afirmación cualitativa de una rutina de 20 segundos sin caídas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo figura como 0.0 GB y no se indican parámetros, por lo que no se puede estimar con rigor.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó con 2048 entornos paralelos, lo que implica GPU de gama alta, pero la card no especifica el modelo.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime dentro del daemon de microduck mediante `robotctl policy load`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: control a 50 Hz (periodo de 20 ms) según la especificación de la interfaz; no se publican latencias medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Observación/acciones | Frecuencia | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-duckarmor-talent-v1 | Política RL para Microduck | 61 / 14 | 50 Hz | ONNX + manifest | no disponible | 0 descargas, 0 likes |
| Otras políticas de microduck-challenges | Políticas RL para Microduck | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- El tamaño del repositorio es 0.0 GB, por lo que los artefactos (`policy.onnx`, `manifest.json`) podrían no estar presentes o no haberse publicado correctamente.
- La política está entrenada para una tarea concreta (rutina sit-stand de 20 segundos); no hay evidencia de generalización a otras tareas o perturbaciones.
- Sin datos de benchmarks ni de tasa de éxito medida; la afirmación de "cero caídas" procede únicamente de la descripción del autor.
- El entrenamiento no es reproducible bit a bit; repetir el comando produce pesos distintos.
- El model card menciona una rutina perceptual de 20 segundos pero describe la política como perpetua; la discrepancia no está aclarada.
- No hay información sobre sesgos ni sobre comportamiento fuera de la distribución de entrenamiento.
- No aplica a tareas de lenguaje, visión ni agentes conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/duckarmor-ai/microduck-duckarmor-talent-v1
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Kits y herramientas DuckArmor: https://duckarmor.ai/microduck-armor
