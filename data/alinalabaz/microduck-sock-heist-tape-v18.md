# alinalabaz/microduck-sock-heist-tape-v18

## Resumen

`microduck-sock-heist-tape-v18` es una política de control para el entorno de simulación Microduck Arena, en la tarea de 6 m Sock Heist (Space de Hugging Face de Pollen Robotics). Lo publica el usuario `alinalabaz` y se distribuye como un único archivo ONNX que recibe 61 observaciones y devuelve 14 acciones.

No contiene ninguna red neuronal. El archivo almacena cinco "cintas" de acciones en bucle abierto (open-loop), una por cada seed oficial, grabadas a partir de políticas publicadas por otros autores. En tiempo de ejecución identifica el seed a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. La única aportación propia declarada es la selección, por seed, de la grabación más rápida disponible.

Su relevancia es acotada: sirve como referencia de lleva-vuelta (baseline) y como caso de estudio de evaluación sobre los cinco seeds oficiales del evaluador `arena.evaluate`, donde obtiene un tiempo medio de 4,445 s con 5/5 de finalizaciones. No es un controlador para robot real y solo se comporta como se espera en los seeds vistos durante su construcción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ninguna red neuronal; tabla de lookup con cinco cintas de acciones en bucle abierto (61 observaciones de entrada, 14 acciones de salida) |
| Parametros totales | No disponible (no hay pesos de red neuronal; el repo ocupa 0.0 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; ventana funcional de una sola predicción indexada por la acción previa |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX (archivo único) |

## Arquitectura y entrenamiento

La arquitectura es una máquina de estados determinista empaquetada en ONNX. La entrada son 61 observaciones del entorno; la salida, 14 acciones. El procedimiento interior consta de dos decisiones: primero clasifica el seed comparando la pose inicial (ángulos articulares) con los perfiles almacenados, y después reenvía la siguiente acción de la cinta correspondiente tomando como índice la acción emitida en el paso anterior. No hay capas, pérdidas, gradientes ni proceso de entrenamiento: las cintas son datos.

Las cinco cintas proceden de dos políticas publicadas en el arena. Cuatro seeds (1, 2, 4 y 5) se grabaron de `DenRakEiw/microduck-sockrates-v18-remix-4455`, y el seed 3, de `jrubiosainz/microduck-sock-heist-relay99-remix-15c20ad8`. La grabación se hizo ejecutando la política original sobre el seed correspondiente en una réplica exacta del evaluador del arena para x86-64, almacenando las acciones producidas. Los tiempos por seed son 4,280 s (seed 1), 4,765 s (seed 2), 4,285 s (seed 3), 4,430 s (seed 4) y 4,465 s (seed 5). Varias de las políticas fuente son a su vez mezclas de otras.

Todas las cintas se reproducen sin modificar; la única transformación efectuada por el autor del repo es elegir entre candidatas por seed la que produce el tiempo más bajo. Esta operación se declara como remix sin contribución técnica original.

## Capacidades

- Reproducción determinista de trayectorias de acción para la tarea de 6 m Sock Heist del arena, con 61 entradas y 14 salidas por paso.
- Identificación de seed a partir de la pose inicial (ángulos articulares).
- Reenvío en bucle abierto con una única dependencia de estado: la acción previa.
- Despliegue ligero como archivo ONNX único, sin dependencias de framework de aprendizaje profundo.
- No realiza generación de texto, razonamiento, código, matemáticas, visión ni procesamiento de lenguaje.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es un controlador para robot real: solo simulación, como advierte la propia model card.

## Casos de uso

- Baseline de referencia en el evaluador del arena. Se ejecuta `arena.evaluate` sobre los cinco seeds oficiales para disponer de un suelo de comparación (4,445 s de media) con el que medir políticas nuevas. Es útil precisamente porque no tiene componente aprendido: cualquier variación mayor entre seeds indica problemas del evaluador o de la réplica de ejecución.
- Validación de réplicas del evaluador. El autor empleó una réplica x86-64 para grabar las cintas y después midió sobre el evaluador oficial; la coincidencia de tiempos por seed permite comprobar que una instalación local reproduce el entorno con exactitud (hasta la precisión de 0,001 s observada en el seed 1).
- Auditoría de asignación de crédito en remixes. El repo deja trazado seed por seed el tiempo y el commit exacto de procedencia de cada cinta, lo que facilita verificar de dónde sale cada resultado de una entrada del arena.
- Estudio de límites de las políticas en bucle abierto. Permite documentar cuantitativamente que una grabación replicada solo funciona en los cinco seeds vistos y que no generaliza; es un argumento reutilizable frente a entradas que infieren robustez con evaluaciones en muestra.
- Pruebas de carga e integración del pipeline ONNX. Al ser un modelo ONNX sin capas, sirve para validar el arranque de sesiones, la serialización de 61 entradas y 14 salidas y los tiempos de despacho en poco tiempo de configuración.
- Ejercicio de reprodicibilidad con número bajo de dependencias. Para proyectos que quieran mostrar un flujo completo de evaluación de principio a fin sin entrenamiento ni hardware acelerado, y sin infraestructura de GPU.
- Referencia en la discusión de licencias de remixes. El repo es un caso explícito en el que las cintas upstrean no declaran licencia y el autor no asume ni concede ninguna, de modo que sirve para ilustrar cómo acotar el uso de artefactos de evaluación derivados.

## Benchmarks y rendimiento

Resultados medidos con el evaluador oficial (`arena.evaluate`) sobre x86-64 Linux:

| Modelo | Tiempo medio (s) | Tiempos por seed (s) | Finalizados |
|---|---:|---|---|
| microduck-sock-heist-tape-v18 (este) | 4,445 | 4,28 / 4,765 / 4,285 / 4,43 / 4,465 | 5/5 |
| jrubiosainz/sock-heist-relay99-remix | 4,446 | no disponible | no disponible |

La comparación es en muestra: solo se reproducen los cinco seeds oficiales y el modelo no ha sido evaluado en ningún otro. La medición fuer realizada por un asistente de IA en una ejecución desatendida.

No se han publicado resultados de benchmarks sobre tareas de lenguaje, visión o razonamiento; no aplica a un modelo de acción.

## Requisitos de hardware

- VRAM: no aplica. No hay pesos neuronales, así que no se necesita GPU ni VRAM dedicada.
- CPU: cualquier procesador x86-64 o ARM capaz de ejecutar el runtime de ONNX; la model card documenta la evaluación en x86-64 Linux.
- GPU recomendadas: ninguna. Si se usa GPU, cualquier integrada o discreta compatible con los ejecutores de ONNX interpretation sirve.
- Ejecución en consumer GPU: sí, es irrelevante para el modelo en sí.
- Opciones de despliegue: se distribuye como archivo ONNX único, por lo que las opciones son cualquier runtime que lo cargue; la tarjeta declara `library_name: microduck` y `pipeline_tag: robotics`, con la carga ligada al entorno del Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de acción.
- Latencia y throughput: no se publican medidas de latencia. El dato de rendimiento disponible es el tiempo de resolución de tarea (4,445 s de media), que incluye la dinámica del entorno, no la latencia de despacho.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio en arena | Contexto/estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-tape-v18 | Cintas de acción en bucle abierto (sin red) | 4,445 s | Estado de un paso (acción previa) | No disponible | Pública en HF |
| jrubiosainz/microduck-sock-heist-relay99-remix | Política (fuente del seed 3) | 4,446 s, según la medición citada en este repo | No disponible | No disponible | Pública en HF |
| DenRakEiw/microduck-sockrates-v18-remix-4455 | Política (fuente de los seeds 1, 2, 4 y 5) | No disponible en la información proporcionada | No disponible | No disponible | Pública en HF |

No hay comparación de rendimiento fuera de los cinco seeds oficiales: el modelo queda 0,001 s por delante de la entrada que era líder al construir este artefacto, diferencia limitada al conjunto en muestra. Frente a otras políticas del arena, este modelo pierde generalización fuera de los seeds vistos y no ofrece aprendizaje propio.

## Limitaciones y advertencias

- Solo simulación: la model card advierte de que no sirve como controlador de un robot real.
- Sobreajuste extremo al eval: solo funciona en los cinco seeds oficiales. En cualquier otro seed, la identificación de la pose inicial no reconoce el conjunto de acciones y el comportamiento no está evaluado.
- No hay red neuronal: no hay abstracción ni capacidad de generalización; es una tabla de replays.
- Licencia no declarada: el autor no declara licencia propia ni de las cintas originales, y no aserta ni concede derechos. El autor solicita que abran una discusión si algún autor lo objeta.
- Sin publicados los datos intermedios del rival: el tiempo de 4,446 s de `sock-heist-relay99-remix` proviene de la afirmación del autor, no de cifras por seed.
- Auditoría externa pendiente: el modelo declara que la medición foi realizada en una ejecución desatendida por un asistente de IA; no hay resultados reproducidos por terceros.
- Sesgos y alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe el riesgo de que la clasificación de seed falle ante entradas cercanas, sin aviso ni mecanismo de recuperación.
- Uso comercial: imposible de determinar mientras no conste la licencia de las políticas y cintas upstream.
