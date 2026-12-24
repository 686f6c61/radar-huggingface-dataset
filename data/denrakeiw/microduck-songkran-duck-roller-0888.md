# DenRakEiw/microduck-songkran-duck-roller-0888

## Resumen
`DenRakEiw/microduck-songkran-duck-roller-0888` es una política de control por refuerzo (reinforcement learning) para el robot microduck de Pollen Robotics, distribuida en formato ONNX y pensada para ejecutarse sobre ruedas (rollers) en simulación. No es un modelo de lenguaje: es un policy de robótica que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con comportamiento perpetuo hasta que se le indica lo contrario.

El modelo es un fine-tune de `jrubiosainz/microduck-roller-d18` (a su vez construido sobre `rumezhak/microduck-roller-composite-v1`) y se presenta explícitamente como una entrada de arena ("arena entry"), solo para simulación y no apta para un robot real. Su enfoque es una mezcla de reproducción de "cintas de acción" fijas por semilla oficial (semillas 1, 2, 3 y 5 replican el modelo base sin cambios) y una nueva ejecución propia para la semilla 4 basada en un tracker de horizonte decreciente que sigue el movimiento de la ejecución de la semilla 2.

Es relevante como ejemplo de política robótica ligera y reproducible en el ecosistema microduck, con métricas de tiempo por semilla publicadas (0,885 / 0,875 / 0,880 / 0,920 / 0,880 s; media 0,888 s) y un pipeline de carga directa mediante `robotctl`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (arquitectura de red no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifest de políticas microduck) |

## Arquitectura y entrenamiento
El modelo es una política de control continuo para el robot microduck: 61 dimensiones de observación de entrada y 14 acciones de salida a 50 Hz, con normalizador de observaciones integrado dentro de `policy.onnx` (se alimentan observaciones en bruto). El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. No se detallan en la información disponible el número de tokens, la composición del dataset ni el algoritmo exacto de RL empleado.

La innovación principal es la combinación de cinco cintas de acción fijas, una por semilla oficial, reconocidas a partir de la pose inicial. Las semillas 1, 2, 3 y 5 reproducen sin cambios `jrubiosainz/microduck-roller-d18`. La semilla 4 es una ejecución nueva: un tracker de horizonte decreciente hizo que el pato siguiera el movimiento de la ejecución de la semilla 2, y después una búsqueda propia la mejoró. La idea de tracking proviene de la card `hill-remix-leader5` de rumezhak. Para cualquier otra pose inicial, toma el control una red de caminata más antigua del autor, no entrenada sobre rollers.

## Capacidades
- Control locomotor perpetuo del microduck sobre rollers en simulación, con 61-D de observación y 14 acciones a 50 Hz.
- Reconocimiento de la pose inicial para seleccionar una de cinco cintas de acción fijas (una por semilla oficial).
- Seguimiento de trayectoria mediante tracker de horizonte decreciente en la semilla 4.
- Ejecución continua hasta recibir orden de parada ("perpetual policy").
- Carga directa como slot de política mediante `robotctl policy load`.
- Fallback a una red de caminata antigua cuando la pose inicial no corresponde a ninguna semilla conocida.
- Sin capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso: no es un modelo de propósito general.

## Casos de uso
- Evaluación comparativa en arena de simulación: el modelo está pensado como entrada de arena, con tiempos por semilla publicados (0,885 / 0,875 / 0,880 / 0,920 / 0,880 s) que permiten clasificarlo frente a otras políticas microduck.
- Reproducción de políticas de referencia: las semillas 1, 2, 3 y 5 replican `jrubiosainz/microduck-roller-d18`, útil para validar que el pipeline de carga y el manifest schema 2 funcionan correctamente.
- Investigación en tracking de trayectorias: la semilla 4 demuestra un enfoque de receding-horizon tracker que sigue el movimiento de otra ejecución, replicable en otros experimentos de locomoción.
- Pruebas de integración del daemon microduck: el manifest y el ONNX con normalizador integrado permiten probar la carga de políticas en slots y el bucle de control a 50 Hz.
- Benchmarking de políticas de RL para robots ligeros: sirve como baseline reproducible para comparar tiempos de recorrido sobre rollers con otras entradas del ecosistema.
- Docencia y prototipado en robótica: ejemplo compacto de cómo empaquetar una política RL en ONNX con metadatos de manifest para un robot de bajo coste.
- No debe usarse en un robot real: la propia card indica "simulation only, not for a real robot".

## Benchmarks y rendimiento
Los únicos datos de rendimiento publicados son los tiempos de recorrido por semilla:

| Semilla | Tiempo (s) | Origen |
|---|---|---|
| 1 | 0,885 | Réplica de `jrubiosainz/microduck-roller-d18` |
| 2 | 0,875 | Réplica de `jrubiosainz/microduck-roller-d18` |
| 3 | 0,880 | Réplica de `jrubiosainz/microduck-roller-d18` |
| 4 | 0,920 | Ejecución nueva (tracker + búsqueda propia) |
| 5 | 0,880 | Réplica de `jrubiosainz/microduck-roller-d18` |
| Media | 0,888 | — |

Referencia indicada en la card: el mejor resultado público para la semilla 4 es 0,890 s, por lo que la semilla 4 propia (0,920 s) es más lenta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la inferencia es un ONNX ligero de política de control, pero no se publican requisitos concretos.
- GPU recomendadas: no disponible; al ser un modelo ONNX de bajo coste computacional, probablemente ejecutable en CPU, aunque no se confirma en la información disponible.
- Cabe en consumer GPU: no disponible (no se especifica).
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-roller-0888`; runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: frecuencia de control de 50 Hz según la card; no se publican latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Semillas / tiempos | Licencia | Disponibilidad |
|---|---|---|---|---|
| `DenRakEiw/microduck-songkran-duck-roller-0888` | Política RL microduck (ONNX) | 0,885 / 0,875 / 0,880 / 0,920 / 0,880 s (media 0,888 s) | no disponible | Hugging Face, 0 descargas |
| `jrubiosainz/microduck-roller-d18` | Política RL microduck (base) | Replicada en semillas 1, 2, 3 y 5 | no disponible | Hugging Face |
| `rumezhak/microduck-roller-composite-v1` | Política RL microduck (base de la base) | no disponible | no disponible | Hugging Face |
| Mejor público semilla 4 (no identificado en la card) | Política RL microduck | 0,890 s en semilla 4 | no disponible | no disponible |

## Limitaciones y advertencias
- Solo para simulación: la card indica explícitamente "simulation only, not for a real robot".
- Trabajo en progreso y "mostly a remix": cuatro de las cinco semillas son réplicas sin cambios del modelo base.
- La semilla 4 propia (0,920 s) es más lenta que el mejor resultado público para esa semilla (0,890 s).
- El fallback para poses iniciales no reconocidas es una red de caminata antigua no entrenada sobre rollers, por lo que el comportamiento fuera de las semillas oficiales puede degradarse.
- No se especifica licencia, lo que impide confirmar condiciones de uso comercial.
- Exportado desde un checkout con cambios sin confirmar (commit `6c0b5d452`), lo que reduce la trazabilidad exacta del entrenamiento.
- El autor pide que cualquier autor que se oponga abra una discusión, lo que sugiere posibles conflictos de atribución pendientes.
- Sin datos de sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-roller-0888
- Modelo base: https://huggingface.co/jrubiosainz/microduck-roller-d18
- Base del modelo base: https://huggingface.co/rumezhak/microduck-roller-composite-v1
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifest de políticas: `docs/policy-manifest.md` en el repositorio del daemon (schema 2)
