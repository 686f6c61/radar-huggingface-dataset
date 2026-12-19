# HannesVonEssen/microduck-undock

## Resumen

microduck-undock es una política de control robótico (no un modelo de lenguaje) publicada por HannesVonEssen para el robot bípedo de bajo coste Microduck. Su función es ejecutar la maniobra de desanclaje de la base de carga MicroDock v3: el robot, sentado en el asiento del dock, se impulsa hacia delante hasta liberarse del imán que mantiene la punta USB-C dentro de su puerto. La política se entrenó mediante aprendizaje por refuerzo en el simulador mjlab (sobre MuJoCo) y se distribuye en formato ONNX como política de observaciones continuas.

La versión 2, la publicada en este repositorio, se reentrenó a partir de la versión 1 para dos escenarios problemáticos: imanes más fuertes (hasta 18 N) y el límite de corriente de 1000 mA que el runtime robotd impone a cada servo, aplicado por el firmware de protección de impacto de ROBOTIS. En simulación, la v2 libera el imán en 200 de 200 intentos con el imán de 4,1 N del MicroDock v3 y en 198 de 200 con un imán de 18 N, frente a los 179/200 y 140/200 de la v1.

Es relevante porque documenta un caso poco habitual de política de RL de contacto físico con hardware real de bajo coste, con métricas de robustez publicadas y un flujo de integración concreto mediante `robotctl`. Conviene señalar que, según el propio autor, la política todavía no se ha ejecutado en un Microduck físico: todas las cifras proceden de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por aprendizaje por refuerzo (RL) en mjlab; red neuronal con normalizador de observaciones integrado. Arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 entradas y 14 salidas a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, presumiblemente en punto flotante) |
| Idiomas soportados | no aplica (política de control robótico, no modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repositorio de 0,0 GB; también incluye `checkpoint.pt` de mjlab, iteración 3999) |

## Arquitectura y entrenamiento

La política es una red neuronal de control entrenada con aprendizaje por refuerzo en mjlab, el framework de entrenamiento de políticas para MuJoCo. Recibe 61 observaciones y emite 14 acciones a 50 Hz; las acciones se escalan por 7,4 V dividido por el voltaje de la batería y se aplican con un filtro paso bajo sobre los objetivos (cabeza 0,5; patas 0,7), siguiendo las reglas del runtime robotd. El normalizador de observaciones está integrado en el modelo y `config.json` contiene el orden de las articulaciones y los offsets que se suman a las acciones.

El entrenamiento parte de la versión 1 (iteración 2300) y se ejecuta en una simulación del capó del MicroDock v3 con sus muelles, el imán tirando de la punta en cada paso de física y estados iniciales acoplados tomados de acoplamientos simulados. La mitad de los episodios se ejecutaron con el límite de corriente de 1000 mA en todos los servos. El proceso consta de dos fases: de la iteración 2300 a la 3000 se eleva la fuerza del imán de 2-8 N a 2-16 N; de la 3000 a la 3999 la mayoría de los inicios tienen la punta completamente insertada, con imán de 4-16 N y un coste duplicado sobre acciones abruptas. El checkpoint resultante es `Mjlab-UndockHood-Flat-MicroDuck`, iteración 3999. El entorno de entrenamiento no está publicado.

## Capacidades

- Control de locomoción de contacto: ejecuta la secuencia de desanclaje (cabeceo, balanceo hacia atrás y giro de la punta para extraerla del conector) y avance a 5 cm/s durante 4 s.
- Generalización a fuerzas de imán variables: de 4,1 N a 18 N en simulación.
- Robustez a perturbaciones: fricción del asiento entre 0,25 y 0,7, voltaje de batería entre 7,0 y 8,2 V, holgura de engranajes y desvanecimiento rápido del campo magnético.
- Operación bajo restricción de corriente: entrenada con el límite de 1000 mA del runtime, lo que la hace compatible con el firmware de protección de impacto de ROBOTIS.
- Integración con el runtime robotd mediante el comando `robotctl policy add undock ... --command 0.05,0,0`.
- No soporta tool calling, razonamiento multi-paso, capacidades multilingües ni visión: es una política de control numérico, no un modelo generativo.

## Casos de uso

- Desanclaje autónomo de la base de carga: el robot, sentado en el MicroDock v3, ejecuta `undock` y se libera del imán USB-C sin intervención humana; es el caso para el que se entrenó y el que cubren las métricas de simulación.
- Automatización de ciclos de recarga en flotas de robots de bajo coste: tras cargar, la política devuelve el robot al asiento para que el toggle de sentarse y levantarse lo incorpore a la marcha, encadenando `microduck-backwards-scoot` con `undock`.
- Validación de hardware en banco: el autor solicita grabaciones de intentos reales (`robotctl monitor --json --hz 50 > undock.jsonl`) para comparar la política simulada con el comportamiento del robot físico, útil en pruebas de ingeniería de prototipos.
- Pruebas de robustez de sistemas de acoplamiento magnético: la tabla de resultados por fuerza de imán (4,1 N a 18 N) permite evaluar umbrales de diseño del dock antes de fabricar variantes con imanes más potentes.
- Investigación en RL de contacto físico con restricciones de actuador: sirve como referencia reproducible de entrenamiento con límites de corriente y filtrado de objetivos, aunque el entorno de entrenamiento no esté publicado.
- Integración en pipelines de robotd: la política se registra como comunidad (`policy.allow_community = true`) y se invoca como comando o botón, lo que permite incorporarla a rutinas de arranque o tareas programadas del robot.

## Benchmarks y rendimiento

Resultados en simulación publicados por el autor: número de intentos en los que el robot se libera del imán en menos de 4 s, sobre 200 estados acoplados del MicroDock v3. "De fábrica" corresponde al límite de corriente propio del XL330; "1000 mA" al límite que robotd fija en cada servo.

| Imán | v1, de fábrica | v2, de fábrica | v1, 1000 mA | v2, 1000 mA |
|---|---|---|---|---|
| 4,1 N (par del v3) | 200/200 | 200/200 | 200/200 | 200/200 |
| 6 N, tirón que se desvanece despacio | 200/200 | 200/200 | 200/200 | 200/200 |
| 8 N | 200/200 | 200/200 | 177/200 | 200/200 |
| 10 N | 200/200 | 200/200 | 141/200 | 200/200 |
| 12 N | 179/200 | 200/200 | 141/200 | 200/200 |
| 15 N | 141/200 | 200/200 | 141/200 | 200/200 |
| 18 N | 140/200 | 198/200 | 141/200 | 142/200 |

Con los servos de fábrica, la v2 también se levantó y marchó en 1394 de 1400 ejecuciones de los estados con la punta completamente insertada. En la prueba de robustez (fricción del asiento 0,25 y 0,7, batería 7,0 y 8,2 V, holgura de engranajes y campo magnético de desvanecimiento rápido) se liberó del imán en todas las ejecuciones y se levantó y marchó después en 1184 de 1200. No hay resultados en hardware real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política se ejecuta en ONNX, por lo que la huella es mínima y cabe en CPU.
- GPU recomendadas: no aplica para inferencia; el despliegue previsto es en el propio robot mediante robotd.
- Cabe en GPU de consumo: sí, por tamaño, aunque no es el destino de despliegue previsto.
- Opciones de despliegue: runtime robotd con `robotctl` (comando `robotctl policy add undock HannesVonEssen/microduck-undock --command 0.05,0,0`); formato ONNX para ejecución en el controlador del robot.
- Latencia y throughput: inferencia a 50 Hz (61 observaciones, 14 acciones); el avance se ejecuta a 5 cm/s durante 4 s. No se publican cifras de latencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-undock v2 | Política RL de desanclaje | no disponible | 61 obs / 14 acciones a 50 Hz | 198-200/200 en simulación según imán | Apache 2.0 | Hugging Face (41 descargas) |
| microduck-undock v1 | Política RL de desanclaje (versión anterior) | no disponible | 61 obs / 14 acciones a 50 Hz | 140-200/200 en simulación según imán | Apache 2.0 | Commit `2c1e45d01b` del mismo repositorio |
| microduck-backwards-scoot | Política RL de acoplamiento | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de políticas comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- No validada en hardware real: según el autor, todavía no se ha ejecutado en un Microduck físico; todas las métricas son de simulación.
- Dependencia estricta del runtime: requiere las reglas de objetivo de robotd (escalado por 7,4 V sobre el voltaje de batería y filtro paso bajo con cabeza 0,5 y patas 0,7); otro runtime debe replicarlas o el comportamiento no está garantizado.
- Supuestos de estado inicial: debe arrancar con el robot acoplado y sentado en la posición que produce la política oficial `alpha_sitstand`.
- Secuencia de uso obligatoria: tras el desanclaje hay que esperar unos 1,5 s en el asiento antes de levantarse con el toggle; mantener pulsado el botón hace que el robot siga avanzando.
- Entorno de entrenamiento no publicado, lo que dificulta reproducir el entrenamiento o adaptar la política a otros docks.
- Dependencia de la fuerza del imán: con 18 N y el límite de 1000 mA la tasa de éxito baja a 142/200, por lo que el margen de diseño del imán es limitado.
- Riesgo de alucinación: no aplica (no es un modelo generativo); el riesgo equivalente es la brecha simulación-real, no cuantificada.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni garantía de funcionamiento en hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HannesVonEssen/microduck-undock
- MicroDock v3 (hardware): https://github.com/Vottivott/microduck-playground/tree/main/hardware/microdock-v3
- Política de acoplamiento microduck-backwards-scoot: https://huggingface.co/HannesVonEssen/microduck-backwards-scoot
- Vídeo de previsualización: https://huggingface.co/HannesVonEssen/microduck-undock/resolve/main/media/preview.mp4
- Imagen de portada: https://huggingface.co/HannesVonEssen/microduck-undock/resolve/main/media/social-preview.png
- Versión 1 (commit `2c1e45d01b`): https://huggingface.co/HannesVonEssen/microduck-undock/tree/2c1e45d01b
