# GinDuck/microduck-gin-sock-e24

## Resumen

`GinDuck/microduck-gin-sock-e24`, publicado como QuackPack Sock e24, es una política de control por refuerzo para el robot bípedo de código abierto microduck de Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, y se presenta como una política «perpetua»: una marcha que se carga en una ranura del daemon del robot y se ejecuta de forma continua hasta que se le indique lo contrario.

El autor lo identifica como un modelo de simulación únicamente («Simulation only»), entrenado en el repositorio `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`), y lo distribuye en formato ONNX con la normalización de observaciones ya integrada en `policy.onnx`, de modo que se alimenta directamente con observaciones en bruto. El pipeline declarado en Hugging Face es `robotics` y la librería es `microduck`.

Su relevancia es acotada pero concreta: se publica el 24 de diciembre de 2026 con 0 descargas y 0 «likes», el repositorio pesa 0.0 GB y no se declaran licencia ni idiomas, por lo que debe tratarse como un artefacto experimental de una política de locomoción más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (red neuronal exportada a ONNX); topología interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; espacio de observación de 61 dimensiones y 14 acciones a 50 Hz |
| Tipos de cuantizacion | No disponible (distribución en ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con aprendizaje por refuerzo para el robot microduck. La interfaz es fija: 61 dimensiones de observación como entrada y 14 acciones como salida, con una frecuencia de control de 50 Hz. La normalizador de observaciones está incrustado en el propio `policy.onnx`, por lo que el consumidor debe pasar observaciones sin procesar. El archivo de manifiesto sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

El entrenamiento se realizó sobre el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportado desde una copia de trabajo con cambios sin confirmar. Según la model card, el modelo se genera reproduciendo la escena `songkran-duck-sock-heist-4665` de DenRakEiw, con la semilla 4 derivada del `d24` de GinDuck y los últimos pasos de la semilla 2 procedentes de la búsqueda propia de GinDuck. No se especifican número de pasos de entrenamiento, algoritmo de RL, función de recompensa, dominio de aleatorización ni detalles de la red (capas, tamaño de las mismas o número de parámetros).

## Capacidades

- Locomoción bípeda continua: marcha «perpetua» cargada en una ranura de política que se ejecuta de forma indefinida hasta recibir una orden de parada.
- Control en bucle cerrado a 50 Hz con observaciones de 61 dimensiones y 14 acciones de salida.
- Integración directa con el daemon del robot mediante `robotctl policy load <slot> GinDuck/microduck-gin-sock-e24`.
- Inferencia en formato ONNX, consumible por runtimes ONNX estándar y por el propio daemon de microduck.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, audio, tool calling ni agentes.
- No se declaran capacidades multilingües ni modos especiales (thinking mode, decodificación especulativa, etc.).

## Casos de uso

- Evaluación de políticas de locomoción en simulación: cargar el modelo en el simulador o en el daemon con `robotctl policy load` y medir estabilidad, velocidad de avance y consumo de acción durante episodios prolongados, aprovechando que está pensado para ejecución continua.
- Reproducción de experimentos de RL: la model card documenta la escena de origen (`songkran-duck-sock-heist-4665`) y las semillas empleadas, lo que permite reproducir y comparar configuraciones de entrenamiento dentro de `pollen-robotics/microduck_rl`.
- Punto de partida para fine-tuning o destilación: al ser un ONNX con manifiesto y normalización integrada, sirve como política base sobre la que entrenar variantes o calibraciones adicionales en la rama `talent-3`.
- Pruebas de integración del stack de control: validar la carga de ranuras, el cumplimiento del esquema 2 del manifiesto y el flujo de observaciones sin normalizar en el daemon del robot.
- Benchmark interno de políticas de marcha: comparar la marcha de este modelo frente a otras políticas cargadas en la misma ranura usando las mismas condiciones de simulación.
- Demostración educativa de RL aplicado a robótica: ilustrar el ciclo completo de entrenamiento, exportación a ONNX y despliegue en un robot bípedo de código abierto con Pollen Robotics microduck.
- Seguimiento de competiciones del ecosistema QuackPack (Arena y copas), donde la model card enlaza la aplicación para iPhone del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de recompensa, velocidad de marcha, tasa de caídas, consumo de energía ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada: extremadamente baja o nula; el espacio de entrada es de 61 flotantes y la salida de 14 acciones, por lo que la política cabe holgadamente en CPU. No se publica el tamaño del archivo `policy.onnx` más allá del total del repositorio (0.0 GB).
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna de la Raspberry Pi o del ordenador anfitrión debería sostener los 50 Hz de control.
- Compatibilidad con GPU de consumo: sí, aunque innecesaria; también funciona sin GPU.
- Opciones de despliegue: runtime ONNX y, en el caso previsto por el autor, el daemon de microduck vía `robotctl policy load`. No hay despliegue documentado en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El único requisito temporal explícito es el ciclo de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| GinDuck/microduck-gin-sock-e24 | Política RL para microduck (ONNX) | 61 dims / 14 acciones a 50 Hz | No aplica | No disponible | Hugging Face, 0 descargas | No disponible |
| Otras políticas del ecosistema microduck (`pollen-robotics/microduck_rl`, rama `talent-3`) | Políticas RL para microduck | Misma interfaz | No aplica | No disponible | Repositorio de entrenamiento | No disponible |
| Políticas mencionadas en la propia card (semilla 2 de GinDuck `d24`, DenRakEiw `songkran-duck-sock-heist-4665`) | Políticas RL para microduck | Misma interfaz | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos públicos sobre parámetros, licencia ni métricas del resto de políticas del ecosistema, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor indica explícitamente «Simulation only», por lo que no hay garantía de transferencia a un robot físico.
- Licencia no declarada: la ausencia de licencia impide asumir derechos de uso comercial, modificación o redistribución; en la práctica hay que tratar el artefacto como «todos los derechos reservados» hasta que el autor lo aclare.
- Idiomas no aplicables, al no ser un modelo de lenguaje ni de audio.
- Procedencia de entrenamiento parcialmente trazable: exportado desde una copia con cambios sin confirmar del commit `debcfcae0`, lo que dificulta la reproducibilidad exacta.
- Sin documentación de la arquitectura interna (capas, tamaño, número de parámetros), lo que limita la auditoría del modelo.
- Sin métricas de rendimiento ni de estabilidad: no hay datos sobre caídas, robustez ante perturbaciones o comportamiento ante terrenos distintos a los de simulación.
- Adopción nula: 0 descargas y 0 «likes» en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Repositorio de tamaño 0.0 GB reportado, lo que puede indicar un artefacto muy ligero o una carga incompleta; conviene verificar la integridad de `policy.onnx` antes de desplegarlo.
- Riesgo de alucinación no aplicable: es una política de control, no un generador de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-e24
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: https://github.com/pollen-robotics/microduck_rl (rama `talent-3`, commit `debcfcae0`)
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (esquema 2)
