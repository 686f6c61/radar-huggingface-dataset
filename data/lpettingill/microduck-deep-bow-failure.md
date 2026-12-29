# lpettingill/microduck-deep-bow-failure

## Resumen

`lpettingill/microduck-deep-bow-failure` es un repositorio de Hugging Face, no un checkpoint de inferencia de texto, que documenta el fallo de una política de aprendizaje por refuerzo destinada a controlar una postura de "reverencia profunda" (deep bow) en un robot con forma de pato llamado microduck. Lo publica el usuario `lpettingill` el 29 de diciembre de 2026 con licencia Apache 2.0 y la etiqueta de librería `microduck`, además de las de robótica, reinforcement learning y mjlab.

El interés del artefacto es de carácter metodológico: la política obtuvo un 99,6 % de éxito en 256 intentos simulados (unos 100 de 100 en la métrica reportada, expresada como 99,6 % sobre 256 ensayos), pero al ejecutarse en el robot físico la articulación del cuello se atascó a mitad del gesto, cedió con un chasquido audible y el motor de la cabeza se sobrecalentó hasta 51 °C, con una caída adicional de la orientación de la cabeza de 15° a 75°. El autor deja fuera del repositorio a propósito el fichero de política para evitar que alguien lo cargue por error.

Su relevancia ahora es la lección sobre la brecha sim-to-real: el entorno de simulación (mjlab) no modelaba colisiones ni atascos mecánicos en el cuello, por lo que la puntuación perfecta no anticipaba nada del comportamiento real. El repositorio funciona como post-mortem técnico con vídeos y mediciones térmicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (familia "microduck", librería microduck); detalles de red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible: el fichero de política se excluye expresamente del repositorio |
| Tamano del repo | 0.0 GB |
| Pipeline | reinforcement-learning |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

No se publican detalles de la arquitectura de la política (tipo de red, número de parámetros, observaciones ni acciones). La información disponible indica que se entrenó mediante aprendizaje por refuerzo en un entorno de simulación del ecosistema mjlab, con 256 intentos de evaluación en simulación y una tasa de éxito del 99,6 %. La tarea era una reverencia profunda que, en simulación, llevaba la articulación de la cabeza a unos 75°, frente a los 32° de una política anterior ("first bow").

El fallo en el robot real se atribuye a cuatro causas documentadas por el autor: se pidió a la articulación de la cabeza que asumiera la mayor parte del trabajo; la simulación no contenía nada con lo que la cabeza pudiera engancharse, de modo que una puntuación perfecta no informaba sobre ese riesgo; ya en el primer intento real la reverencia se detuvo muy por debajo de la profundidad simulada, señal que se pasó por alto; y se ejecutó dos veces antes de revisar el primer vídeo. No hay datos sobre número de pasos de entrenamiento, composición de datos ni técnicas de optimización.

## Capacidades

- Control motor de una postura concreta ("deep bow") sobre el robot microduck, en simulación con un 99,6 % de acierto en 256 intentos.
- Ejecución en hardware físico documentada en vídeo: dos reverencias separadas por unos 30 segundos, con chasquido audible en la articulación del cuello.
- No es un modelo de lenguaje: no tiene generación de texto, razonamiento, código, matemáticas, visión ni capacidades multilingües.
- No hay información sobre tool calling, function calling ni comportamiento de agente.
- El artefacto no incluye la política, por lo que no es directamente ejecutable.

## Casos de uso

- Estudio de caso de brecha sim-to-real: usar el repositorio para ilustrar cómo una política con 99,6 % de éxito en 256 intentos simulados puede fallar mecánicamente en hardware; es adecuado porque incluye vídeos, temperaturas de motor y una tabla de degradación de la postura (15° a 75° de caída de la cabeza).
- Diseño de protocolos de validación en robótica: sirve de referencia para justificar reglas como "un intento, revisar el vídeo y leer temperaturas de motor antes de un segundo", adoptada explícitamente por el autor tras el incidente.
- Modelado de fricción y colisiones en simulación: el caso motiva añadir elementos de contacto en el cuello que el entorno mjlab no representaba, para que la puntuación simulada sea informativa.
- Monitorización térmica de actuadores: los datos reportados (42 °C antes, 51 °C después, luz roja en el cuello) son un ejemplo concreto de umbrales de seguridad para motores en robótica de bajo coste.
- Analítica de fallos con telemetría y vídeo: la tabla de ángulos por instante y la comparación entre clips muestran cómo estructurar un post-mortem reproducible.
- Formación de ingenieros en robótica: material didáctico sobre por qué el éxito en simulación no es condición suficiente de seguridad en hardware real.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Tasa de exito en simulacion | 99,6 % | 256 intentos simulados |
| Profundidad de la articulacion de la cabeza (simulacion) | ~75° | Politica anterior ("first bow"): 32° |
| Caida de la cabeza en posicion estatica (real, a ojo) | 15° antes; 30° tras la primera; 50° tras la segunda; 75° uno o dos minutos despues | Medida visual sobre el robot |
| Temperatura del motor de la cabeza | 42 °C antes; 51 °C despues | Luz roja encendida en el cuello |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No hay modelo utilizable que desplegar: el fichero de política se excluye deliberadamente del repositorio, por lo que no procede estimar VRAM.
- El caso es de robótica embebida: el actuador implicado es el motor de la articulación de la cabeza del robot microduck, que alcanzó 51 °C durante las pruebas.
- No se indica GPU utilizada para el entrenamiento ni para la simulación en mjlab.
- No se proporcionan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI u otras: no aplican a este artefacto).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| lpettingill/microduck-deep-bow-failure | Repositorio de fallo de política RL robótica | no disponible | no aplica | 99,6 % simulado (256 intentos); fallo mecánico real | apache-2.0 | Repo de 0.0 GB, sin fichero de política |
| "First bow" de microduck (referenciada por el autor) | Política RL previa | no disponible | no aplica | 32° de profundidad; se detuvo muy por debajo en el robot real | no disponible | no disponible |
| Alternativas de RL robótica en Hugging Face | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables identificados en la información proporcionada.

## Limitaciones y advertencias

- Advertencia explícita del autor: no ejecutar esta reverencia en un pato real; el motor de la cabeza se sobrecalentó y la articulación falló con un chasquido audible.
- El fallo se manifestó como atasco a mitad del gesto, salto violento y sobrecalentamiento; la causa exacta no se conoce (enganche mecánico, deslizamiento de la cabeza sobre su motor o motor incapaz de sostener la carga).
- La simulación no modelaba contacto ni colisiones en el cuello, de modo que la métrica de éxito de 99,6 % no tiene validez predictiva sobre el hardware físico para esta tarea.
- La política no se distribuye: el repositorio no puede reproducirse tal cual ni verificarse el comportamiento del controlador.
- Se ejecutó el gesto dos veces antes de revisar el primer vídeo, lo que agravó el daño; el protocolo adoptado después reduce a un solo intento con revisión de vídeo y lectura de temperaturas antes de repetir.
- Aunque la licencia es Apache 2.0, no hay usabilidad práctica directa para producción al faltar el fichero de pesos; la licencia cubre la documentación y material publicado.
- No hay información sobre sesgos, idiomas ni riesgos de alucinación por no tratarse de un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/lpettingill/microduck-deep-bow-failure
- Vídeo 1 del fallo: https://huggingface.co/lpettingill/microduck-deep-bow-failure/resolve/main/media/deep-bow-click-1.mp4
- Vídeo 2 del fallo: https://huggingface.co/lpettingill/microduck-deep-bow-failure/resolve/main/media/deep-bow-click-2.mp4
- Vídeo de la caída posterior de la cabeza: https://huggingface.co/lpettingill/microduck-deep-bow-failure/resolve/main/media/deep-bow-droop.mp4
- Resultado de búsqueda web sin relación con el modelo (infraestructura ZK-Rollup de zkLink): https://www.gate.com/learn/articles/zklink-deep-decryption-how-to-find-unity-in-a-multi-chain-world/3060
