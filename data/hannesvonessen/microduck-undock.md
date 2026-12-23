# HannesVonEssen/microduck-undock

## Resumen

microduck-undock es una política de control robótico (no un modelo de lenguaje) publicada por HannesVonEssen para el robot cuadrúpedo de código abierto Microduck. Su función concreta es despegar al robot de su base de carga, la MicroDock v3, cuando el imán de la base mantiene la punta USB-C insertada en el puerto del robot. El problema que resuelve es físico: con el conector completamente asentado, el imán ejerce la fuerza máxima y el borde del conector impide que la punta bascule hacia fuera, por lo que el robot debe cabecear, balancearse hacia atrás y girar la punta para liberarse antes de avanzar.

La versión 2 se reentrenó en simulación (mjlab sobre MuJoCo) para tolerar imanes más fuertes y el límite de corriente de servo de 1000 mA que aplica el runtime robotd, corrigiendo los fallos de la versión 1 en estados de acoplamiento completo. El repositorio ocupa 0,1 GB y se distribuye en formato ONNX con licencia Apache 2.0. Es relevante para desarrolladores de robótica que integren el Microduck en flujos autónomos de carga y desacoplamiento, ya que documenta métricas de éxito en simulación y un caso validado en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (policy) entrenada en mjlab sobre MuJoCo; arquitectura de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control; 61 observaciones de entrada, 14 acciones de salida a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repositorio de 0,1 GB; checkpoints de entrenamiento en `training/` como `.pt`) |

## Arquitectura y entrenamiento

Se trata de una política de control entrenada mediante aprendizaje por refuerzo en mjlab, un entorno de entrenamiento sobre el simulador MuJoCo. La política recibe 61 observaciones y emite 14 acciones a 50 Hz, con el normalizador de observaciones integrado en el modelo y el orden de articulaciones y los offsets de acción definidos en `config.json`. El entrenamiento se realizó en una simulación de la propia campana de la MicroDock v3, incluyendo la campana sobre sus muelles, el imán tirando de la punta en cada paso de física y estados iniciales acoplados obtenidos de acoplamientos simulados.

El ajuste fino partió de la versión 1 (iteración 2300) y se dividió en dos fases: de la iteración 2300 a la 3000 se elevó la fuerza del imán de 2-8 N a 2-16 N; de la 3000 a la 3999 la mayoría de los inicios acoplados tuvieron la punta completamente asentada, con imán de 4-16 N y un coste duplicado sobre acciones abruptas. La mitad de los episodios se ejecutaron con el límite de corriente de 1000 mA por servo que aplica el runtime. El checkpoint final es `Mjlab-UndockHood-Flat-MicroDuck`, iteración 3999 (`checkpoint.pt`). La política fue entrenada con las reglas de objetivo del runtime: acciones escaladas por 7,4 V dividido por el voltaje de la batería y filtro paso bajo sobre los objetivos (cabeza 0,5; patas 0,7).

## Capacidades

- Control robótico de desacoplamiento: extrae la punta USB-C del imán de la MicroDock v3 mediante cabeceo, balanceo hacia atrás y giro de la punta, y después avanza.
- Avance controlado: se desplaza hacia delante a 5 cm/s durante 4 s y devuelve el robot a la posición de asiento; mantener pulsado el botón prolonga el avance.
- Robustez a variaciones de entorno: funciona con fricción del asiento de 0,25 y 0,7, batería entre 7,0 y 8,2 V, holgura de engranajes y un imán de caída rápida.
- Compatibilidad con el runtime robotd: se integra mediante `robotctl policy add` y se ejecuta con el comando `undock`.
- No dispone de generación de texto, visión, tool calling, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Desacoplamiento autónomo tras la carga: el robot arranca acoplado en la MicroDock v3 y la política lo libera del imán para que pueda continuar su operación sin intervención humana. Es adecuado porque cubre el caso más difícil, la punta completamente asentada con el imán a plena fuerza.
- Estaciones de recarga desatendidas: en despliegues con varias bases de carga, la política permite ciclos de carga y salida repetidos sin operador, siempre que el robot parta del asiento que define `alpha_sitstand`.
- Integración en pipelines de robótica con robotctl: se registra la política con `robotctl policy add undock HannesVonEssen/microduck-undock --command 0.05,0,0` y se invoca desde el botón o la orden `undock`, lo que facilita automatizar secuencias de carga y marcha.
- Validación en simulación antes de desplegar: los entornos de entrenamiento y las comprobaciones en simulación están publicados en el repositorio microduck-playground, por lo que se puede reproducir el entrenamiento y verificar el comportamiento antes de usarlo en hardware.
- Diagnóstico y depuración de fallos de acoplamiento: la grabación con `robotctl monitor --json --hz 50 > undock.jsonl` permite analizar intentos reales y reportar resultados en la pestaña Community.
- Investigación en aprendizaje por refuerzo para manipulación de contacto: el caso de estudio (liberar un conector retenido por un imán con límite de corriente en los servos) sirve como banco de pruebas para políticas de contacto y robustez a perturbaciones.

## Benchmarks y rendimiento

Resultados en simulación desde 200 estados acoplados de la MicroDock v3, midiendo cuántos se liberan del imán en 4 s. "As shipped" es el límite de corriente propio del XL330; "1000 mA" es el límite que aplica robotd en cada servo.

| Imán | v1, as shipped | v2, as shipped | v1, 1000 mA | v2, 1000 mA |
|---|---|---|---|---|
| 4,1 N (par de imanes de la v3) | 200/200 | 200/200 | 200/200 | 200/200 |
| 6 N, tirón que se desvanece lentamente | 200/200 | 200/200 | 200/200 | 200/200 |
| 8 N | 200/200 | 200/200 | 177/200 | 200/200 |
| 10 N | 200/200 | 200/200 | 141/200 | 200/200 |
| 12 N | 179/200 | 200/200 | 141/200 | 200/200 |
| 15 N | 141/200 | 200/200 | 141/200 | 200/200 |
| 18 N | 140/200 | 198/200 | 141/200 | 142/200 |

Con los servos tal como se entregan, la versión 2 también se levantó y se marchó en 1.394 de 1.400 ejecuciones. En la prueba de robustez (fricción del asiento 0,25 y 0,7, batería 7,0 y 8,2 V, holgura de engranajes y un imán de caída rápida) se liberó del imán en todas las ejecuciones y se levantó y marchó después en 1.184 de 1.200.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y el modelo se distribuye en ONNX, por lo que la inferencia es ligera y no requiere GPU dedicada.
- GPU recomendadas: no disponible; para una política de 61 entradas y 14 salidas a 50 Hz no se documenta requisito de GPU.
- Cabe en GPU de consumo: previsiblemente sí, al ser una política pequeña, aunque el autor no publica requisitos de hardware.
- Opciones de despliegue: runtime robotd con `robotctl` (comando `undock`, botón físico o `robotctl robot do undock`); el formato ONNX permite otros runtimes de inferencia, pero el autor advierte que otro runtime debe replicar las reglas de objetivo (escalado por 7,4 V / voltaje de batería y filtro paso bajo con cabeza 0,5 y patas 0,7).
- Latencia y throughput: no disponible; la política opera a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-undock v2 | Política RL para desacoplamiento de la MicroDock v3 | 61 observaciones / 14 acciones a 50 Hz | Apache 2.0 | Hugging Face (ONNX) |
| microduck-backwards-scoot | Política RL para retroceder hasta la base | no disponible | no disponible | Hugging Face |
| microduck v1 (`2c1e45d01b`) | Versión anterior de la misma política | 61 observaciones / 14 acciones a 50 Hz | Apache 2.0 | Commit del mismo repositorio |
| `scoot_undock` de MicroDock v2 (`scoot_undock_1100.pt`) | Política previa de desacoplamiento | no disponible | no disponible | Incluida en `training/` del repositorio |

No se dispone de comparación con políticas de terceros en la información proporcionada.

## Limitaciones y advertencias

- Dependencia del runtime: la política se entrenó con las reglas de objetivo de robotd por defecto; otro runtime debe aplicar el mismo escalado por 7,4 V / voltaje de batería y el mismo filtro paso bajo, o el comportamiento no está garantizado.
- Estado inicial restringido: debe arrancar acoplado en el asiento que define `alpha_sitstand`; no se documenta comportamiento desde otras posturas.
- Secuencia de uso: tras ejecutar `undock` hay que esperar unos 1,5 s en el asiento antes de levantarse con el interruptor de sentarse y marcharse.
- Fallos residuales: con imán de 18 N y límite de 1000 mA, la versión 2 solo liberó 142/200; con los servos tal como se entregan, se levantó y marchó en 1.394 de 1.400 ejecuciones, es decir, hay fallos residuales.
- Validación en hardware limitada: el autor solo documenta una prueba en un Microduck real realizada por JackWu; el resto de resultados son de simulación.
- Sin datos de sesgos, alucinación o idioma: no aplica al no ser un modelo de lenguaje; no disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HannesVonEssen/microduck-undock
- Política complementaria microduck-backwards-scoot: https://huggingface.co/HannesVonEssen/microduck-backwards-scoot
- Repositorio microduck-playground: https://github.com/Vottivott/microduck-playground
- Hardware MicroDock v3: https://github.com/Vottivott/microduck-playground/tree/main/hardware/microdock-v3
- Entrenamiento y comprobaciones en simulación: https://github.com/Vottivott/microduck-playground/tree/main/hardware/microdock-v3/training
- Vídeo de simulación: https://huggingface.co/HannesVonEssen/microduck-undock/resolve/main/media/preview.mp4
- Miniatura: https://huggingface.co/HannesVonEssen/microduck-undock/resolve/main/media/social-preview.png
