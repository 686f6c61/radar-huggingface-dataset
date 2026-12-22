# bucks-labs/bucks-recomp-analyst-gemma4-e4b-v0.1

## Resumen

Bucks-Recomp-Analyst-Gemma4-E4B-v0.1 es un modelo de generacion de texto especializado, desarrollado por Bucks Labs LLC, obtenido mediante ajuste fino de `unsloth/gemma-4-E4B-it` sobre un conjunto de datos 100% sintetico de binarios C++17 PowerPC de codigo abierto. Su proposito es actuar como analista de mecanicas de videojuego en un entorno "clean-room": a partir de un binario recompilado, extrae especificaciones matematicas de jugabilidad en JSON estricto, sin filtrar simbolos, mnemonicos de ensamblador ni direcciones de memoria.

El modelo se presenta como una herramienta vertical para ingenieria inversa legal de mecanicas (recompilaciones de juegos) y para la generacion de especificaciones compatibles con Godot 4.8 AnimationTree. Su relevancia actual radica en que combina un esquema de salida verificable (Draft 2020-12) con una separacion explicita entre logica de simulacion y datos sensibles, algo poco comun en modelos ajustados de este tamano.

La informacion disponible no detalla el numero de parametros ni la longitud de contexto; el identificador sugiere una variante E4B de la familia Gemma 4, pero no se confirma en la model card. El repo ocupa 26,8 GB y se distribuye en safetensors y GGUF, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: familia Gemma 4, variante E4B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (mencionado en la model card); safetensors en el repo |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base (`unsloth/gemma-4-E4B-it`). La model card indica que el ajuste fino se realizo con Unsloth sobre 100 binarios PowerPC "stripped" estrictamente disjuntos, 20 por cada uno de cinco arquetipos de mecanica (`ballistic_sport`, `parkour_traversal`, `freeflow_melee_rhythm`, `arcade_vehicle_board`, `action_camera_meter`). El entrenamiento emplea datos 100% sinteticos derivados de binarios C++17 de codigo abierto.

La innovacion tecnica destacada es el "firewall clean-room": el modelo debe emitir unicamente especificaciones matematicas conformes a `mechanic_spec.schema.json` (Draft 2020-12), sin simbolos, mnemonicos ni direcciones. Ademas, la exportacion a GGUF elimina el proyector de vision (`mmproj`), reduciendo el uso de RAM en aproximadamente 945 MiB en Apple Silicon y Linux. Se menciona tambien un modo de razonamiento controlable mediante la plantilla de chat (`enable_thinking: false`), sin que se detalle el mecanismo interno.

## Capacidades

- Clasificacion automatica de arquetipos de mecanica entre cinco topologias predefinidas.
- Extraccion de envolventes de animacion para Godot 4.8 AnimationTree: `startup_frames`, `active_frames`, `recovery_frames`, `early_cancel_start_frame`, `blend_crossfade_ms`, `hitstop_freeze_ms` y `root_motion_peak_mps`.
- Desambiguacion de subpasos fisicos de alta frecuencia (120 Hz) frente a relojes de logica de juego y animacion (30/60 Hz).
- Normalizacion de constantes imperiales (`ft/s^2`) a metricas (`* 0.3048`).
- Distincion entre cuentas atras de ticks de bucle (`-= 1.0f`) y decaimiento real por segundo de medidores.
- Generacion de JSON estricto conforme a un esquema Draft 2020-12.
- Salida en modo texto puro (sin proyector de vision).
- No se documentan capacidades de tool calling, agentes multi-paso ni razonamiento general fuera del dominio de analisis de mecanicas.

## Casos de uso

- Recompilacion de juegos retro: dado un binario PowerPC recompilado, el modelo genera una especificacion JSON de las mecanicas (gravedad, tasas de tick, envolventes de animacion) que un equipo puede usar como documentacion de referencia sin exponer detalles de implementacion protegidos.
- Configuracion de animaciones en Godot 4.8: los campos de `startup_frames`, `active_frames`, `recovery_frames` y `blend_crossfade_ms` se mapean directamente a nodos AnimationTree, acelerando la reconstruccion de sistemas de combate o movimiento.
- Auditoria legal de recompilaciones: el firewall clean-room permite verificar que la especificacion generada no contiene simbolos ni direcciones, reduciendo el riesgo de contaminacion en proyectos de ingenieria inversa.
- Analisis comparativo de arquetipos: el modelo clasifica binarios en cinco topologias, lo que permite agrupar y comparar mecanicas entre titulos de un mismo genero.
- Generacion de documentacion tecnica para mods: las especificaciones JSON sirven como base para herramientas de modding que requieren valores numericos de fisica y animacion.
- Validacion de pipelines de importacion: el esquema Draft 2020-12 permite integrar la salida en un pipeline de CI que valide estrictamente cada especificacion antes de consumirla.
- Normalizacion de unidades en proyectos mixtos: la conversion de `ft/s^2` a `m/s^2` facilita portar mecanicas de titulos con convenciones imperiales a motores que usan el sistema metrico.

## Benchmarks y rendimiento

La model card incluye un informe de holdout sobre 100 binarios PowerPC "stripped" disjuntos (20 por arquetipo), comparando el modelo ajustado con el base `gemma-4-E4B-it`.

| Metrica | Umbral requerido | Base `gemma-4-E4B-it` | `Bucks-Recomp-Analyst-v0.1` |
|---|---|---|---|
| Validez estricta de esquema (Draft 2020-12) | >= 98,0% | 0,0% | 100,0% |
| Fugas de simbolos o direcciones | 0 | 6 | 0 |
| Precision de arquetipo de mecanica | >= 95,0% | 33,0% | 100,0% |
| Desambiguacion combinada (subpaso + unidad + decaimiento) | >= 85,0% | 0,0% | 98,0% |
| Normalizacion de sistema de unidades | — | 0,0% | 98,0% |
| Desambiguacion de subpasos multi-tasa | — | 0,0% | 100,0% |
| Desambiguacion cuenta atras vs. decaimiento | — | 0,0% | 100,0% |
| Precision de campos cinematicos y de animacion (<=5% / <=1f) | >= 85,0% | 0,0% | 97,3% |
| Latencia media (s/binario) | — | 9,45 s | 21,61 s |

Desglose por arquetipo (modelo ajustado):

| Arquetipo | Binarios | Esquema estricto | Arquetipo exacto | Desambiguacion completa |
|---|---|---|---|---|
| `ballistic_sport` | 20 | 20/20 (100,0%) | 20/20 (100,0%) | 18/20 (90,0%) |
| `parkour_traversal` | 20 | 20/20 (100,0%) | 20/20 (100,0%) | 20/20 (100,0%) |
| `freeflow_melee_rhythm` | 20 | 20/20 (100,0%) | 20/20 (100,0%) | 20/20 (100,0%) |
| `arcade_vehicle_board` | 20 | 20/20 (100,0%) | 20/20 (100,0%) | 20/20 (100,0%) |
| `action_camera_meter` | 20 | 20/20 (100,0%) | 20/20 (100,0%) | 20/20 (100,0%) |

Precision por campo numerico y de animacion:

| Campo | Precision |
|---|---|
| `active_frames` | 100,0% |
| `blend_crossfade_ms` | 100,0% |
| `bounce_apex_vy_mps` | 97,0% |
| `bounce_restitution` | 68,0% |
| `cancel_duration_frames` | 100,0% |
| `cancel_duration_ms` | 100,0% |
| `crossover_lateral_impulse_mps` | 97,0% |
| `early_cancel_start_frame` | 100,0% |
| `fixed_dt_sec` | 100,0% |
| `gravity_mps2` | 99,0% |
| `hitstop_freeze_ms` | 96,0% |
| `logic_frame_rate_hz` | 100,0% |
| `recovery_frames` | 99,0% |
| `root_motion_peak_mps` | 96,0% |
| `stamina_decay_per_sec` | 100,0% |
| `stamina_max` | 100,0% |
| `startup_frames` | 100,0% |
| `tick_rate_hz` | 100,0% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 26,8 GB, pero no se confirma el tamano del modelo ni la VRAM necesaria. La model card menciona que la variante `Q4_K_M.gguf` ahorra aproximadamente 945 MiB de RAM respecto a la version con proyector de vision.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `llama.cpp` mediante `llama-server`, con el comando de la model card (`-c 8192 --jinja --chat-template-kwargs '{"enable_thinking":false}'`). No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: la model card reporta una latencia media de 21,61 s por binario en el holdout, frente a 9,45 s del modelo base. No se especifica el hardware empleado para esa medicion.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (analisis de mecanicas de videojuego con salida JSON estricta). La unica comparacion documentada es con el modelo base `gemma-4-E4B-it`, incluida en la seccion de benchmarks: el ajuste mejora la validez de esquema (0% a 100%), la precision de arquetipo (33% a 100%) y elimina las fugas (6 a 0), a costa de aumentar la latencia media (9,45 s a 21,61 s).

| Modelo | Parametros | Contexto | Rendimiento en holdout | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bucks-labs/bucks-recomp-analyst-gemma4-e4b-v0.1` | no disponible | no disponible | 100% esquema, 100% arquetipo | Apache-2.0 | Hugging Face |
| `unsloth/gemma-4-E4B-it` (base) | no disponible | no disponible | 0% esquema, 33% arquetipo | no disponible | Hugging Face |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta ajustado exclusivamente para analisis de mecanicas en binarios PowerPC C++17; no se documenta su comportamiento en tareas generales de texto.
- Precision baja en `bounce_restitution` (68,0%), el peor campo del holdout; cualquier uso que dependa de ese parametro debe validarse manualmente.
- La latencia media se duplica respecto al modelo base (21,61 s frente a 9,45 s por binario), lo que puede ser limitante en pipelines de gran volumen.
- El holdout es de 100 binarios sinteticos; no hay evidencia de generalizacion a binarios reales de produccion ni a otros compiladores o arquitecturas.
- No se especifican sesgos conocidos ni riesgo de alucinacion fuera del dominio evaluado; el esquema estricto reduce el riesgo de salidas malformadas, pero no garantiza la correccion semantica de los valores extraidos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `unsloth/gemma-4-E4B-it` tiene su propia licencia no detallada en la informacion disponible; conviene verificar la compatibilidad antes de un despliegue comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del tamano del repo (26,8 GB).
- La model card no lista idiomas soportados; no se garantiza un rendimiento multilingue fuera del ingles tecnico del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/bucks-labs/bucks-recomp-analyst-gemma4-e4b-v0.1
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Bucks Labs LLC: https://buckslabs.com
- Resultados de busqueda web: no se han encontrado enlaces relevantes; los resultados devueltos corresponden a Milwaukee Bucks (NBA) y no guardan relacion con el modelo.
