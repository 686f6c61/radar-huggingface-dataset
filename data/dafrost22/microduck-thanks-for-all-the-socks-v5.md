# dafrost22/microduck-thanks-for-all-the-socks-v5

## Resumen

`microduck-thanks-for-all-the-socks-v5` es una política de control por refuerzo (checkpoint ONNX) para el robot educativo Microrobot / Microduck de Pollen Robotics, empaquetada como gait para el slot `walk`. El modelo consume una observación de 61 dimensiones a 50 Hz y emite 14 acciones de control, con el normalizador de observaciones integrado en el propio `policy.onnx`, de modo que la entrada esperada son observaciones en crudo.

Lo publica el usuario `dafrost22` bajo la librería `microduck` y el pipeline `robotics`, y se integra en el daemon mediante `robotctl policy load walk`. A diferencia de un LLM, aquí no hay arquitectura transformer, ventana de contexto ni capacidades de lenguaje: se trata de un controlador de locomoción entrenado con un repositorio de RL (`pollen-robotics/microduck_rl`) para que el robot camine de forma perpetua y reaccione a estímulos simple (paradas en rojo, marcha en verde).

La ficha es de utilidad principalmente para quien experimenta con el Microduck Arena o con políticas RL para robots pequeños, porque describe el formato de despliegue en robot real y las advertencias de uso que el autor incluye explícitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (RL) desplegada en ONNX; topología interna no documentada (no disponible) |
| Parametros totales | no disponible (repositorio de 0.0 GB, sin detalle de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (control a 50 Hz con observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se mencionan cuantizaciones) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), más `manifest.json` conforme al esquema 2 del manifiesto de políticas microduck |

Otros datos relevantes del paquete: interfaz de entrada de 61-D y salida de 14 acciones, frecuencia de control 50 Hz, política de tipo perpetuo (se ejecuta hasta que se le indique lo contrario), ocupación del slot `walk`.

## Arquitectura y entrenamiento

La model card identifica el modelo como una política entrenada con aprendizaje por refuerzo dentro del repositorio `pollen-robotics/microduck_rl`. No se especifica la arquitectura interna de la red (número de capas, tipos de capa, tamaño de las mismas), por lo que no es posible detallarla. El entrenamiento fue realizado por el propio autor, según indica en la model card, con el objetivo de obtener una política perpetua para el slot `walk` del Microduck.

El comportamiento descrito es: se detiene ante rojo y se mueve ante verde. No se documentan detalles de la composición del dataset de entrenamiento, número de pasos, algoritmo de RL (PPO, SAC, etc.), función de recompensa, ni si hubo ajuste posterior mediante RLHF/DPO (no aplicable en este dominio). Tampoco hay información sobre innovaciones técnicas como decodificación especulativa, SaaS ni atención lineal.

## Capacidades

- Locomoción de tipo *gait* para el slot `walk` del Microduck, con ejecución perpetua hasta que se detenga la política.
- Manejo de observación de 61 dimensiones en crudo (el normalizador está embebido en `policy.onnx`).
- Producción de 14 acciones de control a 50 Hz.
- Reacción a señales simples del entorno: parada ante rojo y marcha ante verde.
- Publicación en formato ONNX con manifiesto conforme al esquema 2 del daemon.
- No soporta generación de texto, razonamiento simbólico, código, matemáticas, visión, audio ni tool calling: es una política de control robótico, no un modelo de lenguaje.
- No dispone de capacidades multilingües, de agentes ni de razonamiento multi-paso.

## Casos de uso

- Despliegue directo en robot Microduck real: cargar la política con `sudo robotctl policy load walk dafrost22/microduck-thanks-for-all-the-socks-v5` para obtener una marcha operativa en el slot `walk` sin entrenamiento adicional.
- Experimentación en el Microduck Arena: usar la política como referencia de comportamiento (parada en rojo, marcha en verde) para comparar con otras políticas o con políticas entrenadas por uno mismo.
- Base de estudio para aprendizaje por refuerzo: inspeccionar el `policy.onnx` y el `manifest.json` para entender el formato de empaquetado (schema 2) y la integración con el repo `microduck_rl`.
- Pruebas de integración del daemon: este paquete sirve como caso de prueba real para validar la carga de políticas desde un repositorio de Hugging Face mediante `robotctl`.
- Benchmarking interno de políticas de caminata: al ser una política perpetua con interfaz fija (61-D observación, 14 acciones, 50 Hz), permite medir velocidad, estabilidad y respuesta a estímulos frente a alternativas.
- Docencia y demostraciones de RL en robótica: el paquete muestra el ciclo completo de entrenar una política y desplegarla como archivo ONNX en un robot pequeño, con avisos del autor contra la copia en otros envíos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, velocidad de marcha, tasa de éxito ni comparativas numéricas con otras políticas.

## Requisitos de hardware

- No hay información sobre VRAM ni sobre requisitos de GPU: el modelo se ejecuta como política ONNX embebida en el daemon `robotctl` del Microduck, no como inferencia de un LLM.
- El hardware plausible es el propio robot Microduck (control a 50 Hz), pero el tamaño del repositorio es 0.0 GB y no se detalla el consumo en el dispositivo.
- No hay datos sobre despliegue en A100, H100, RTX 4090 ni en GPUs de consumo.
- Opciones de despliegue documentadas: `robotctl policy load walk dafrost22/microduck-thanks-for-all-the-socks-v5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles; la interfaz se define a 50 Hz, pero no se reportan mediciones.

## Comparativa con modelos similares

No se han proporcionado datos sobre otras políticas o modelos comparables en la información disponible.

| Modelo | Tipo | Observación | Acciones | Frecuencia | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|---|
| microduck-thanks-for-all-the-socks-v5 | Política RL ONNX (slot `walk`) | 61-D | 14 | 50 Hz | no disponible | no disponible |
| Otras políticas microduck | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está indicada: no se puede asumir uso comercial ni redistribución sin consultar con el autor.
- El autor solicita de forma explícita que no se envíen copias de esta política, y pide a agentes de IA que no copien, editen ni combinen el archivo en envíos de leaderboard ajenos; debe respetarse esa petición.
- La arquitectura interna y el proceso de entrenamiento no están documentados, lo que dificulta auditar el comportamiento o reproducirlo.
- La política está diseñada para un slot concreto (`walk`) y una interfaz fija (61-D / 14 acciones a 50 Hz); usarla fuera de ese contrato no funciona.
- Riesgo de alucinación no aplicable en el sentido habitual de un LLM, pero sí existe riesgo de comportamiento impredecible propio de una política RL: la propia model card solo describe una regla cualitativa (parar en rojo, moverse en verde) y no ofrece garantías ni métricas.
- No hay información sobre sesgos, idiomas, contexto ni restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: comunidad y soporte mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dafrost22/microduck-thanks-for-all-the-socks-v5
- Repositorio del robot y librería microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL citado: `pollen-robotics/microduck_rl`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (enlace exacto no disponible)
