# HannesVonEssen/microduck-undock

## Resumen

microduck-undock es una política de control entrenada por HannesVonEssen para el robot cuadrúpedo de pequeno tamano Microduck. Su función concreta es sacar al robot de la base de carga MicroDock v3, una dock con un imán que mantiene la punta USB-C en el puerto del robot. La política sustituye a la versión anterior (`scoot_undock.onnx` de la dock v2), que empujaba con suavidad y podía quedarse atascada contra el imán.

El modelo es una política de refuerzo (reinforcement learning) exportada a ONNX, entrenada y afinada en el simulador mjlab sobre una simulación de la propia campana de la MicroDock v3, con el imán aplicando fuerza en cada paso de física. No es un modelo de lenguaje ni un modelo generativo: es un controlador de 61 observaciones de entrada y 14 acciones de salida que se ejecuta a 50 Hz.

Es relevante porque demuestra un flujo de trabajo de robótica de código abierto de extremo a extremo: entrenamiento en simulación, exportación a ONNX, distribución vía Hugging Face e integración en un runtime de robot (`robotctl`) con reglas de escalado de acciones y filtrado de objetivos. La política aún no se ha probado en hardware real, solo en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal de control), exportada a ONNX; entrenada en mjlab |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 valores por paso |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Se trata de una política de control para robótica, no de un transformer de lenguaje. La model card indica 61 observaciones de entrada y 14 acciones de salida a 50 Hz, con normalizador de observaciones incluido en el propio modelo. El fichero `config.json` define el orden de las articulaciones y los offsets a los que se suman las acciones. La política se afinó en mjlab a partir de la política de desacople de la v2 (`scoot_undock`), dentro de una simulación de la campana de la MicroDock v3: la campana sobre sus muelles, el imán tirando de la punta USB-C en cada paso de física y estados iniciales de acoplado tomados de acoplados simulados. El checkpoint corresponde a `Mjlab-UndockHood-Flat-MicroDuck`, iteración 2300 (`checkpoint.pt`). El entorno de entrenamiento no está publicado.

La política se entrenó con las reglas de objetivo del runtime tal como `robotd` las aplica por defecto: acciones escaladas por 7,4 V dividido por el voltaje de la batería y un filtro paso bajo sobre los objetivos (cabeza 0,5; patas 0,7). Cualquier otro runtime debe replicar estas reglas. El movimiento es un empujón decidido hacia delante a 5 cm/s durante 4 s que libera el imán en una fracción de segundo y deja al robot sentado para que se levante con el toggle de sentarse.

## Capacidades

- Desacople autónomo de la base de carga MicroDock v3: arranca desde el estado acoplado y se separa del imán con un empujón hacia delante.
- Control de locomoción a baja velocidad (5 cm/s) con entrega al estado de sentado (`seat`) al terminar.
- Robustez ante variaciones del imán: funciona con el par de imanes de la v3 (4,1 N), con un tirón de 6 N que decae lentamente y con 8 N.
- Robustez ante fricción del asiento (0,25 y 0,7), voltaje de batería (7,0 y 8,2 V), holgura de engranajes y decaimiento rápido del imán.
- Integración con el runtime `robotctl` mediante el comando `policy add` y el comando `--command 0.05,0,0`.
- Ejecución a 50 Hz con normalizador de observaciones embebido.
- No soporta tool calling, agentes, multilingüismo ni generación de texto: es exclusivamente un controlador motor.

## Casos de uso

- Desacople autónomo en producción: la política permite que el Microduck salga solo de la dock tras cargar, sin intervención humana, y quede sentado listo para levantarse y caminar. Es adecuada porque el entrenamiento incluyó el imán real de la v3 y variaciones de fuerza.
- Secuencias de carga autónoma: combinada con `microduck-backwards-scoot` (acoplado) y `alpha_sitstand` (levantarse), completa el ciclo dock-desacople-marcha en un robot de bajo coste.
- Pruebas de robustez de hardware: al tolerar voltajes de 7,0 a 8,2 V y fricciones de 0,25 a 0,7, sirve para validar prototipos de dock y de patas antes de fijar el diseño.
- Investigación en simulación a realidad: caso de estudio de transferencia sim-to-real en robótica de código abierto, con política ONNX y runtime documentado.
- Benchmarking de políticas de desacople: la model card ofrece una tabla reproducible (200 estados acoplados por condición) que permite comparar políticas nuevas contra `scoot_undock` v2 y esta versión.
- Educación y prototipado: al ser Apache 2.0 y ejecutarse en el runtime `robotctl`, se puede integrar en cursos o talleres de robótica con el playground de Microduck.

## Benchmarks y rendimiento

Resultados de simulación publicados en la model card: 200 estados acoplados de la MicroDock v3 por condición, contando cuántos consiguieron desacoplarse, levantarse y marcharse.

| Imán | v2 `scoot_undock` | microduck-undock |
|---|---|---|
| 4,1 N (par de imanes de la v3) | 163/200 | 200/200 |
| 6 N con tirón que decae lentamente | 138/200 | 200/200 |
| 8 N | 134/200 | 200/200 |

También mantuvo el rendimiento con fricción del asiento de 0,25 y 0,7, batería a 7,0 y 8,2 V, holgura de engranajes y decaimiento rápido del imán. No se han publicado resultados en hardware real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es un ONNX de política de control, por lo que se espera un consumo mínimo, aunque no se especifica.
- GPU recomendadas: no disponible. Al ejecutarse a 50 Hz con 61 observaciones y 14 acciones, es probable que quepa en CPU, pero no hay datos publicados.
- ¿Cabe en GPU de consumo? No hay datos; por el tamano del artefacto, es plausible, pero no está confirmado.
- Opciones de despliegue: runtime `robotctl`/`robotd` del ecosistema Microduck (comando `robotctl policy add undock HannesVonEssen/microduck-undock --command 0.05,0,0`), con ONNX Runtime como formato de pesos. Requiere `policy.allow_community = true` en la configuración.
- Latencia y throughput: 50 Hz de frecuencia de control; latencia concreta no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Disponibilidad | Rendimiento simulado |
|---|---|---|---|---|---|
| microduck-undock | Política RL ONNX, mjlab | 61 obs / 14 acciones a 50 Hz | Apache 2.0 | Hugging Face | 200/200 en las tres condiciones de imán |
| `scoot_undock.onnx` (v2) | Política RL ONNX | no disponible | no disponible | Repositorio microduck-playground | 163/200, 138/200 y 134/200 |
| `microduck-backwards-scoot` | Política RL ONNX (acoplado) | no disponible | no disponible | Hugging Face | no disponible |
| `alpha_sitstand` | Política oficial de sentarse/levantarse | no disponible | no disponible | Runtime oficial | no disponible |

Las alternativas son políticas del mismo ecosistema Microduck; no se dispone de comparación con políticas de otros robots.

## Limitaciones y advertencias

- No se ha probado en un Microduck real: todos los resultados son de simulación (render de MuJoCo).
- Depende de las reglas de objetivo del runtime: escalado por 7,4 V dividido por el voltaje de la batería y filtro paso bajo (cabeza 0,5; patas 0,7). Otro runtime debe replicarlas o el comportamiento cambia.
- Requiere empezar desde el estado acoplado en el asiento que deja `alpha_sitstand`; no está pensada para otros estados iniciales.
- Depende de la geometría y el imán concretos de la MicroDock v3; no hay datos sobre la v2 ni otras docks.
- El entorno de entrenamiento no está publicado, lo que dificulta reproducir el entrenamiento o hacer fine-tuning.
- No hay información sobre sesgos (no aplica en el sentido de lenguaje), alucinación (no aplica) ni restricciones comerciales más allá de la licencia Apache 2.0, que permite uso comercial.
- El autor pide compartir resultados en la pestaña Community si se prueba en una dock real.

## Enlaces

- Hugging Face: https://huggingface.co/HannesVonEssen/microduck-undock
- Repositorio microduck-playground: https://github.com/Vottivott/microduck-playground
- Hardware MicroDock v3: https://github.com/Vottivott/microduck-playground/tree/main/hardware/microdock-v3
- Política v2 `scoot_undock.onnx`: https://github.com/Vottivott/microduck-playground/blob/main/hardware/microdock-v2/policy/scoot_undock.onnx
- Política de acoplado `microduck-backwards-scoot`: https://huggingface.co/HannesVonEssen/microduck-backwards-scoot
- Vídeo de previsualización: https://huggingface.co/HannesVonEssen/microduck-undock/resolve/main/media/preview.mp4
