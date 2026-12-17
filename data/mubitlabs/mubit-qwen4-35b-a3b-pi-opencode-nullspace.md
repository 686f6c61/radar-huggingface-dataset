# MubitLabs/Mubit-Qwen4-35B-A3B-pi-OpenCode-Nullspace

## Resumen

Mubit-Qwen4-35B-A3B-pi-OpenCode-Nullspace es un adaptador LoRA de proyeccion nullspace desarrollado por MubitLabs sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un adaptador de bajo rango (`r=32`, 160 sitios de adaptacion) que pesa 33,5 MB y esta disenado para ser usado con los harnesses de agentes pi (earendil-works) y OpenCode, sin modificar dichos harnesses. El objetivo es mejorar el rendimiento en tareas de agentes de codigo (SWE-bench Pro, Terminal-Bench 2.1) reduciendo drasticamente el consumo de tokens.

El adaptador se entreno con proyeccion nullspace de rango bajo calibrada (`k=8`, `gamma=0.05`), Online Self-OPD, GSPO a nivel de secuencia y un "soup" Pareto en FP64, siempre con `trust_remote_code=False`. Segun la model card, consigue 86,4% en SWE-bench Pro con `pi low` (frente a 77,3% del base y 67,4% del adaptador pi de harness-hub), con una reduccion del 96,1% en tokens medianos generados en tareas resueltas.

Su relevancia radica en demostrar que un adaptador muy pequeno (33,5 MB) puede mejorar simultaneamente capacidad de resolucion de tareas y eficiencia de tokens en entornos de agentes reales, manteniendo las capacidades generales del modelo base (MMLU +4,0 puntos, GSM8K-MC +5,0 puntos frente al base congelado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 33,5 MB de adaptador (no aplica al base; parametros del base no disponibles) |
| Parametros activos | No disponible (el modelo base es A3B, pero el numero exacto no se indica) |
| Longitud de contexto | 131.072 tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado en 160 sitios del modelo base Qwen4-35B-A3B (un transformer MoE). La innovacion tecnica principal es la proyeccion nullspace de rango bajo calibrada (`k=8`, `gamma=0.05`), que restringe las actualizaciones del adaptador a un subespacio de bajo rango con el objetivo de minimizar el desplazamiento ("drift") respecto al modelo base congelado. El entrenamiento combina Online Self-OPD, GSPO a nivel de secuencia y un "soup" Pareto en FP64 con `gamma=0.85`.

Los datos de entrenamiento provienen de tres datasets de harness-hub: `scale800-harbor`, `termgrade-train-harbor` y `UltraTerminal`. El adaptador cubre simultaneamente los harnesses pi y OpenCode, entrenandose dentro de los harnesses sin modificarlos y con `trust_remote_code=False`. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento dentro de flujos de agentes.
- Resolucion de tareas de ingenieria de software en entornos reales (SWE-bench Pro).
- Ejecucion de tareas de terminal y linea de comandos (Terminal-Bench 2.1).
- Soporte de tool calling y function calling a traves de los harnesses pi y OpenCode (configuracion `--enable-auto-tool-choice`, parser `qwen3_xml`).
- Razonamiento multi-paso y agentes con presupuesto de 100 pasos en las evaluaciones.
- Modos de esfuerzo de razonamiento configurables (`low`, `xhigh`).
- Eficiencia de tokens: reduccion de hasta 96,1% en tokens medianos generados en tareas resueltas.
- Capacidades generales preservadas y mejoradas: MMLU 72,0% (+4,0 pts) y GSM8K-MC 46,0% (+5,0 pts) frente al base.

## Casos de uso

- Atencion de incidencias de software en produccion: el adaptador puede integrarse en un pipeline de agentes que recibe issues de un repositorio y genera parches, con una ventana de 131.072 tokens que permite cargar archivos y contexto del proyecto, y con una reduccion del 96,1% en tokens generados que abarata el coste por tarea.
- Automatizacion de tareas de terminal y DevOps: con Terminal-Bench 2.1 como referencia (63,4% en `pi xhigh`), el modelo es adecuado para agentes que ejecutan comandos, diagnostican fallos y aplican correcciones en entornos de shell.
- Asistente de codigo en IDE via OpenCode: el adaptador esta entrenado especificamente para el harness OpenCode en modo `xhigh`, por lo que puede desplegarse como backend de un asistente de codigo con tool calling nativo.
- Evaluacion y benchmarking interno de agentes: al estar disenado para ejecutarse dentro de harnesses sin modificar, sirve como componente de referencia para comparar politicas de agentes con presupuesto de pasos fijo.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y el parser `qwen3_xml` permiten integrarlo en flujos automatizados que invocan herramientas externas (tests, linters, compiladores).
- Razonamiento general con coste controlado: las mejoras en MMLU y GSM8K-MC lo hacen util para tareas de razonamiento y matematicas donde el ahorro de tokens es critico.
- Despliegue multi-cliente con vLLM: al ser un adaptador LoRA servido junto al base (`--enable-lora --max-lora-rank 32`), permite atender varias configuraciones (pi y OpenCode) desde un unico servidor.

## Benchmarks y rendimiento

| Harness y esfuerzo | Benchmark | Comparacion | Evaluados | Baseline | Mubit | Diferencia (pts) | Nuevos resueltos / perdidos | p (sign test) |
|---|---|---|---:|---:|---:|---|---|---:|
| `pi` (`low`) | SWE-bench Pro (hard 51) | vs. Base W0 | 44 | 77,3% | 86,4% | +9,1 +/- 12,3 | 6 / 2 | 0,2891 |
| `pi` (`low`) | SWE-bench Pro (hard 51) | vs. HF pi-adapted | 43 | 67,4% | 86,0% | +18,6 +/- 13,3 | 9 / 1 | 0,0215 |
| `pi` (`xhigh`) | Terminal-Bench 2.1 | vs. HF pi-adapted | 82 | 58,5% | 63,4% | +4,9 +/- 11,7 | 14 / 10 | 0,5413 |
| `pi` (`low`) | Terminal-Bench 2.1 | vs. Base W0 | 87 | 51,7% | 50,6% | -1,2 +/- 10,8 | 11 / 12 | 1,0000 |
| `pi` (`low`) | Terminal-Bench 2.1 | vs. HF pi-adapted | 85 | 56,5% | 50,6% | -5,9 +/- 11,0 | 9 / 14 | 0,4049 |
| `pi` (`xhigh`) | SWE-bench Pro (hard 51) | vs. HF pi-adapted | 44 | 88,6% | 84,1% | -4,6 +/- 8,8 | 1 / 3 | 0,6250 |
| `OpenCode` (`xhigh`) | Terminal-Bench 2.1 | vs. HF opencode-xhigh | 85 | 69,4% | 65,9% | -3,5 +/- 9,5 | 7 / 10 | 0,6291 |
| `OpenCode` (`xhigh`) | SWE-bench Pro (hard 51) | vs. HF opencode-xhigh | 47 | 83,0% | 78,7% | -4,3 +/- 11,7 | 3 / 5 | 0,7266 |

Eficiencia de trabajo por tarea resuelta (medianas sobre tareas compartidas resueltas, Mubit / baseline):

| Par | Resueltas compartidas | Turnos medianos | Llamadas a herramienta | Tokens generados | Cambio en tokens |
|---|---:|---|---|---|---|
| `pi low` SWE-bench Pro (vs. Base) | 32 | 41,0 / 47,0 | 53,0 / 55,0 | 695 / 17.968 | -96,1% |
| `pi low` Terminal-Bench 2.1 (vs. Base) | 33 | 19,0 / 14,0 | 19,0 / 14,0 | 451 / 6.890 | -93,5% |
| `pi low` SWE-bench Pro (vs. HF pi) | 28 | 38,0 / 31,5 | 46,0 / 36,0 | 695 / 659 | -6,4% media |
| `OpenCode xhigh` SWE-bench Pro (vs. HF oc) | 34 | 53,5 / 44,5 | 76,0 / 60,0 | 754 / 8.666 | -91,3% |
| `OpenCode xhigh` Terminal-Bench 2.1 (vs. HF oc) | 49 | 19,0 / 18,0 | 22,0 / 19,0 | 464 / 409 | +13,5% |

Auditoria de drift cero frente al Qwen4-35B-A3B congelado (MMLU n=200, GSM8K-MC n=100, 64 anclas fuera de tema):

| Brazo | Rango / sitios | MMLU (delta) | GSM8K-MC (delta) | KL fwd media (nats) | KL fwd P95 (nats) | KL rev media (nats) |
|---|---|---:|---:|---:|---:|---:|
| Base congelado W0 | - | 68,0% | 41,0% | 0,000000 | 0,000000 | 0,000000 |
| harness-hub/Qwen4-35B-A3B-pi-adapted | r=32, 40 sitios | 70,5% (+2,5) | 43,0% (+2,0) | 0,008370 | 0,032796 | 0,008791 |
| harness-hub/Qwen4-35B-A3B-opencode-xhigh | r=32, 40 sitios | 70,0% (+2,0) | 39,0% (-2,0) | 0,008020 | 0,023181 | 0,007908 |
| Mubit joint (gamma=0,85 soup) | r=32, 160 sitios | 72,0% (+4,0) | 46,0% (+5,0) | 0,009701 | 0,032151 | 0,009662 |

Todas las evaluaciones se ejecutaron en harnesses sin modificar a traves de Harbor, sobre hardware Runpod 2x B200, con un intento por tarea, presupuesto de 100 pasos, ventana de 131.072 tokens, temperatura 0,8 y `trust_remote_code=False`.

## Requisitos de hardware

- El adaptador por si solo ocupa 33,5 MB; la VRAM real viene determinada por el modelo base Qwen4-35B-A3B, cuyo requisito no esta detallado en la informacion disponible.
- Hardware de referencia usado en las evaluaciones: Runpod 2x B200 (dos GPU B200), lo que sugiere que el base en precision de servicio requiere hardware de datacenter.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Opciones de despliegue documentadas: vLLM con `--enable-lora --max-lora-rank 32` y `--lora-modules`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, parser `qwen3_xml` y `--reasoning-parser qwen3`.
- Tambien es posible fusionar el adaptador en un checkpoint independiente mediante PEFT (el ejemplo de la model card esta truncado).
- Latencia y throughput: no disponibles de forma explicita; si se reporta la reduccion de tokens generados (-96,1% en SWE-bench Pro `pi low` vs. base), que impacta directamente en el coste y el tiempo de generacion.

## Comparativa con modelos similares

| Modelo | Parametros / formato | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-pi-OpenCode-Nullspace | LoRA r=32, 160 sitios, 33,5 MB sobre Qwen4-35B-A3B | 131.072 tokens | SWE-bench Pro 86,4% (`pi low`), Terminal-Bench 2.1 63,4% (`pi xhigh`) | apache-2.0 | Hugging Face (MubitLabs) |
| harness-hub/Qwen4-35B-A3B-pi-adapted | LoRA r=32, 40 sitios sobre Qwen4-35B-A3B | No disponible | SWE-bench Pro 67,4% (`pi low`), Terminal-Bench 2.1 58,5% (`pi xhigh`) | No disponible | Hugging Face (harness-hub) |
| harness-hub/Qwen4-35B-A3B-opencode-xhigh | LoRA r=32, 40 sitios sobre Qwen4-35B-A3B | No disponible | SWE-bench Pro 83,0% (`OpenCode xhigh`), Terminal-Bench 2.1 69,4% (`OpenCode xhigh`) | No disponible | Hugging Face (harness-hub) |
| Qwen/Qwen4-35B-A3B (base) | Modelo base MoE | 131.072 tokens (config. de evaluacion) | SWE-bench Pro 77,3% (`pi low`), Terminal-Bench 2.1 51,7% (`pi low`) | No disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar el base Qwen/Qwen4-35B-A3B y aplicar el LoRA; no se puede usar de forma aislada.
- En `OpenCode xhigh` el adaptador queda por debajo del adaptador de harness-hub en ambos benchmarks (-3,5 pts en Terminal-Bench 2.1 y -4,3 pts en SWE-bench Pro), aunque con menos tokens generados en SWE-bench Pro (-91,3%).
- En `pi xhigh` SWE-bench Pro tambien queda por debajo del adaptador pi de harness-hub (-4,6 pts).
- En `pi low` Terminal-Bench 2.1 el rendimiento es ligeramente inferior al base (-1,2 pts) y al adaptador pi (-5,9 pts); el beneficio principal en esa configuracion es la eficiencia de tokens (-93,5%).
- La mejora frente al base en SWE-bench Pro `pi low` (+9,1 pts) no es estadisticamente significativa con el test de signos (p=0,2891); solo la comparacion frente a `harness-hub/Qwen4-35B-A3B-pi-adapted` alcanza significacion (p=0,0215).
- El adaptador esta entrenado y evaluado especificamente para los harnesses pi y OpenCode; su comportamiento fuera de esos entornos no esta documentado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del adaptador.
- El repositorio muestra 0 descargas y 0 likes, y fue creado el 16 de diciembre de 2026; no hay evidencia de uso en produccion por terceros.
- La licencia apache-2.0 se declara para el adaptador, pero la licencia del modelo base Qwen4-35B-A3B no se detalla en la informacion disponible.
- La model card contiene un enlace de blog sin resolver (`<BLOG_URL>`), por lo que la documentacion tecnica completa no es accesible desde el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-pi-OpenCode-Nullspace
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Harness pi: https://github.com/earendil-works/pi
- OpenCode: https://opencode.ai
- Datasets: harness-hub/scale800-harbor, harness-hub/termgrade-train-harbor, harness-hub/UltraTerminal (referenciados en la model card; sin URL directa en la informacion disponible)
