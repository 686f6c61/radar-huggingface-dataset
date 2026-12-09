# GinDuck/microduck-gin-remix-sock

## Resumen

microduck-gin-remix-sock es una política de control motriz (locomoción) entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una red neuronal exportada a ONNX que recibe observaciones de 61 dimensiones y emite 14 acciones de control a 50 Hz, pensada para ejecutarse en bucle continuo sobre el hardware real o en simulación. Lo publica el usuario GinDuck bajo el pipeline `robotics` y la librería `microduck`.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 34 descargas y 1 like, sin licencia declarada ni idiomas especificados, y con un tamaño de repositorio de 0,0 GB (lo que sugiere pesos muy ligeros, coherentes con una política de control de baja dimensión). No es un modelo generativo ni un sistema de propósito general; su interés radica en la comunidad de robótica de bajo coste que emplea la plataforma microduck y el pipeline de entrenamiento `microduck_rl`.

La model card indica que es una política "perpetua" (se ejecuta hasta que se le indique lo contrario) y que es un *remix*: la semilla 1 reproduce una política derivada WR1N de jrubiosainz y las semillas 2-5 la heist-lookup-v1 de nikghodki; la red subyacente es la sock-heist continue-2 de GinDuck. Esta información es relevante para trazabilidad, pero no aporta especificaciones técnicas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control entrenada por RL; red neuronal exportada a ONNX) |
| Parametros totales | No disponible (repositorio de 0,0 GB; pesos no cuantificados en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; ventana de observación de 61 dimensiones) |
| Tipos de cuantizacion | No disponible (formato ONNX; normalizador de observaciones integrado en `policy.onnx`) |
| Idiomas soportados | No disponible (no aplica; el modelo no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de políticas microduck |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Modo de ejecucion | Perpetuo (bucle continuo hasta interrupción) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, tipo de capa recurrente o feed-forward). Lo que sí se conoce es el contrato de entrada/salida: 61 observaciones crudas por paso, 14 acciones de control, a 50 Hz, con el normalizador de observaciones embebido dentro del propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones sin preprocesar. La política se ejecuta de forma perpetua, es decir, no tiene condición de terminación interna y corre hasta que el daemon la descarga o la sustituye.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`. La model card no especifica el número de pasos de entrenamiento, la composición del dataset (que en RL procede de la simulación), ni si se aplicaron técnicas de regularización, *domain randomization* o destilación. Tampoco se documenta la función de recompensa ni el algoritmo de RL empleado (PPO, SAC, etc.). El carácter "remix" indica que el autor combinó o reentrenó a partir de políticas previas de otros usuarios (WR1N de jrubiosainz y heist-lookup-v1 de nikghodki) sobre la base de su propia sock-heist continue-2, pero no se detalla el procedimiento de mezcla ni el peso de cada semilla.

## Capacidades

- Locomoción cuadrúpeda: genera una marcha (gait) continua para el robot microduck a partir de observaciones propioceptivas de 61 dimensiones.
- Control en bucle cerrado a 50 Hz: apto para ejecución en tiempo real sobre el hardware o en simulación.
- Ejecución perpetua: mantiene la política activa indefinidamente sin condición de parada interna.
- Carga en ranura de política: se integra mediante `robotctl policy load <slot> GinDuck/microduck-gin-remix-sock`.
- Compatibilidad con el manifiesto de políticas microduck (esquema 2).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje ni multimodal.
- Solo simulación según la model card ("Simulation only"), pese a documentar el comando de carga en robot real.

## Casos de uso

- Investigación en locomoción de bajo coste: usar la política como línea base para comparar marchas en el microduck, dado que el contrato de 61 observaciones y 14 acciones está estandarizado por el daemon.
- Docencia y talleres de RL: cargar la política en simulación para demostrar el ciclo observación-acción a 50 Hz sin necesidad de hardware físico.
- Pruebas de integración del daemon `robotctl`: validar el flujo de carga de políticas en ranuras y la lectura del `manifest.json` con esquema 2.
- Reproducción de experimentos: al documentarse repo, rama y commit (`debcfcae0`), sirve para reproducir el pipeline `microduck_rl` en la rama `talent-3`.
- Remix y *fine-tuning* comunitario: punto de partida para que otros autores generen variantes, como ya ocurrió con las políticas de jrubiosainz y nikghodki.
- Demostraciones en la Microduck Arena: la política puede visualizarse como repetición 3D en la aplicación QuackPack, útil para divulgación sin robot físico.
- Evaluación comparativa de marchas: al ser un remix de varias semillas, permite estudiar diferencias de comportamiento entre políticas derivadas en un mismo entorno simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, distancia recorrida, estabilidad, tasa de caídas ni comparaciones cuantitativas con otras políticas del ecosistema microduck.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y una política de 61→14 acciones es presumiblemente muy ligera, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponibles. Por el tamaño del artefacto, es plausible que la inferencia quepa en CPU, pero la información no lo confirma.
- ¿Cabe en GPU de consumo? No confirmado; probablemente sí por el tamaño del repositorio, pero sin datos de parámetros no puede afirmarse.
- Opciones de despliegue: runtime ONNX y el daemon `robotctl` de microduck (carga en ranura de política). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: el bucle de control opera a 50 Hz (20 ms por paso), pero no se publican latencias medidas ni throughput en hardware concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones | Acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-gin-remix-sock (GinDuck) | Política RL para microduck | 61 | 14 | 50 Hz | No disponible | Hugging Face, 34 descargas |
| WR1N derivada (jrubiosainz) | Política RL para microduck (referenciada) | No disponible | No disponible | No disponible | No disponible | Referenciada en la model card, sin enlace |
| heist-lookup-v1 (nikghodki) | Política RL para microduck (referenciada) | No disponible | No disponible | No disponible | No disponible | Referenciada en la model card, sin enlace |
| sock-heist continue-2 (GinDuck) | Política RL base del remix | No disponible | No disponible | No disponible | No disponible | Referenciada en la model card, sin enlace |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las políticas comparables, por lo que la comparación se limita a la trazabilidad de linaje.

## Limitaciones y advertencias

- La model card indica explícitamente "Simulation only": no hay evidencia publicada de que la política funcione de forma fiable en el robot físico, pese a documentarse el comando de carga.
- Licencia no disponible: no puede asumirse permiso para uso comercial, redistribución ni modificación; es un riesgo legal para producción.
- Sin idiomas ni contexto aplicables; cualquier expectativa de uso como modelo de lenguaje es un error de categoría.
- Sin métricas de rendimiento publicadas: no hay forma de evaluar estabilidad, robustez ante perturbaciones o tasa de éxito de la marcha.
- Trazabilidad incompleta del remix: no se documenta el procedimiento de mezcla entre semillas ni el peso de cada política de origen.
- Artefacto de muy baja adopción (34 descargas, 1 like): no ha pasado por validación comunitaria extensa.
- Dependencia del daemon microduck y del esquema 2 del manifiesto: cambios de versión en `robotctl` pueden romper la carga.
- El normalizador está embebido en `policy.onnx`; alimentar observaciones ya normalizadas produciría acciones incorrectas.
- No se documentan sesgos en el sentido de modelos de lenguaje; el riesgo análogo es el sobreajuste al entorno simulado de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-remix-sock
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`); no se proporciona URL directa en la información disponible.
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon; no se proporciona URL directa en la información disponible.
