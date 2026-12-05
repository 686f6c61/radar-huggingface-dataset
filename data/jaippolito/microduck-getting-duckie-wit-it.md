# jaippolito/microduck-getting-duckie-wit-it

## Resumen

microduck-getting-duckie-wit-it es una política de control motriz entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una política de robótica que transforma observaciones del robot (61 dimensiones) en acciones de control (14 dimensiones) a una frecuencia de 50 Hz, empaquetada en formato ONNX para su ejecución directa sobre el hardware.

La política se ha entrenado en el repositorio `pollen-robotics/microduck_rl`, rama `dirigo-speed`, y se distribuye a través de la librería `microduck` con el pipeline `robotics`. Su función es generar una marcha perpetua: una vez cargada en una ranura de política del demonio `robotctl`, el robot ejecuta el patrón de locomoción de forma continua hasta recibir una orden de parada.

Es relevante porque demuestra el flujo completo de entrenamiento, exportación y despliegue de políticas RL sobre un robot de bajo coste, con un vídeo de replay publicado en la propia model card. El repositorio ocupa 0.0 GB, lo que indica que los pesos son muy ligeros y aptos para ejecución en el propio robot o en hardware embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal exportada a ONNX); topología interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | No disponible (se distribuye como ONNX) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La política se ha entrenado con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl`, en la rama `dirigo-speed` y el commit `a66b846dc`. El autor indica que la exportación se realizó desde un checkout con cambios sin confirmar, lo que implica que el artefacto publicado no es reproducible de forma exacta a partir del commit declarado. No se especifica la topología de la red (número de capas, activaciones, tamaño de las capas ocultas) ni el algoritmo de RL empleado.

La interfaz del modelo está bien definida: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesar. El manifiesto `manifest.json` sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del demonio.

## Capacidades

- Generación de marcha perpetua para el robot microduck: la política se ejecuta de forma continua hasta que se le ordena lo contrario.
- Control de locomoción a 50 Hz con 14 actuaciones por paso de control.
- Consumo de observaciones crudas de 61 dimensiones gracias al normalizador embebido en el grafo ONNX.
- Carga y ejecución mediante el comando `robotctl policy load <slot> jaippolito/microduck-getting-duckie-wit-it`.
- Evaluación reproducible: la model card incluye un replay del recorrido de la política en el escenario Tug of War de Microduck Arena, renderizado por el grabador de la propia Arena.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Locomoción base del microduck: cargar la política en una ranura y dejar que el robot camine de forma continua en pruebas de laboratorio o demostraciones, aprovechando su naturaleza perpetua.
- Evaluación comparativa de políticas RL: usar el replay publicado y el escenario Tug of War de Microduck Arena como referencia para comparar marchas entrenadas con distintas ramas o hiperparámetros.
- Docencia e investigación en robótica de bajo coste: el flujo completo (entrenamiento en `microduck_rl`, exportación a ONNX, despliegue con `robotctl`) sirve como ejemplo reproducible de pipeline RL a hardware real.
- Pruebas de integración del demonio `robotctl`: validar la carga de políticas, el esquema 2 de manifiestos y la sustitución de ranuras en un robot físico.
- Base para ajuste fino: al ser una política ligera en ONNX, puede servir como punto de partida para reentrenar o adaptar la marcha a variaciones del robot o del terreno.
- Validación de infraestructura de simulación y grabación: comprobar que el grabador de Microduck Arena produce replays correctos con políticas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere un modelo muy pequeño apto para ejecución en CPU embebida.
- GPU recomendadas: no disponibles; por la naturaleza del artefacto (ONNX para robótica a 50 Hz), no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU moderna e incluso en CPU, aunque no se documenta latencia ni throughput.
- Opciones de despliegue: el demonio `robotctl` del ecosistema microduck, cargando la política en una ranura; también es posible ejecutar el ONNX con cualquier runtime compatible (ONNX Runtime, etc.), aunque no se documenta.
- Latencia y throughput: no disponibles; la política está diseñada para operar a 50 Hz (periodo de 20 ms por paso de control).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas publicadas para el microduck ni modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde a instrucciones en lenguaje natural y no tiene capacidades de razonamiento simbólico.
- La licencia no está declarada, por lo que el uso comercial queda sin garantías legales explícitas hasta que el autor la especifique.
- La exportación se realizó desde un checkout con cambios sin confirmar sobre el commit `a66b846dc`, lo que impide reproducir exactamente el artefacto publicado a partir del código del repositorio.
- El modelo está acoplado a la interfaz del microduck (61 observaciones, 14 acciones, 50 Hz); no es portable a otros robots sin reentrenamiento.
- No se documentan sesgos, tasas de alucinación ni métricas de robustez ante perturbaciones, terrenos variables o fallos de sensores.
- La política es perpetua por diseño: requiere una orden explícita de parada, lo que exige supervisión en entornos no controlados.
- No se especifican los datos de entrenamiento ni el algoritmo de RL, lo que limita la auditabilidad del comportamiento aprendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaippolito/microduck-getting-duckie-wit-it
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `dirigo-speed`, commit `a66b846dc`)
- Replay de la política: https://huggingface.co/jaippolito/microduck-getting-duckie-wit-it/resolve/main/replay.mp4
- Póster del replay: https://huggingface.co/jaippolito/microduck-getting-duckie-wit-it/resolve/main/replay-poster.png
