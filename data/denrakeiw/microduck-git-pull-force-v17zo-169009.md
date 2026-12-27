# DenRakEiw/microduck-git-pull-force-v17zo-169009

## Resumen

`microduck-git-pull-force-v17zo-169009` es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw. Se trata de un ajuste fino (*finetune*) sobre `jrubiosainz/microduck-tug-r199-c6e9cb89`, orientado a la tarea de *Tug of War* (tirar de una cuerda), y no a un modelo de lenguaje: el artefacto es una red neuronal exportada a ONNX que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz.

El fichero combina dos componentes: una red de "copa" (cup network) entrenada por el autor mediante *self-play* y promediada a partir de sus propios checkpoints, que juega todos los combates de copa, y cinco *rating bouts* codificados como cintas de acciones fijas, obtenidas encadenando búsquedas locales sobre políticas de otros autores (`alinalabaz`, `jrubiosainz`) y propias. La model card explicita que es una simulación y no debe usarse en un robot real.

Su relevancia es acotada: se trata de un experimento de investigación en políticas de locomoción reforzada y coordinación multi-agente, con un número de descargas igual a cero y sin licencia declarada. Los "líderes" numéricos que aparecen en la card (169,071048 cm, 169,469416 cm, etc.) son distancias de simulación de los combates, no parámetros del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control neuronal (red no especificada en la card); entrada de 61-D, salida de 14 acciones a 50 Hz |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la política es perpetua (se ejecuta hasta que se detiene) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador de observaciones integrado); `manifest.json` con esquema 2 |
| Modelo base | `jrubiosainz/microduck-tug-r199-c6e9cb89` |
| Libreria / framework | `microduck` |
| Pipeline | `robotics` |
| Observacion | 61 dimensiones |
| Acciones | 14 dimensiones |
| Frecuencia | 50 Hz |
| Tamano del repo | 0,0 GB |
| Modo de ejecucion | Política perpetua (gait cargado en una ranura de política) |

## Arquitectura y entrenamiento

La card no detalla la arquitectura interna de la red neuronal, por lo que se desconoce si se trata de un MLP, una red recurrente o un transformer pequeño. Lo que sí se especifica es el interfaz: 61 dimensiones de observación a la entrada, 14 acciones a la salida, ejecutándose a 50 Hz de forma continua (política perpetua) hasta que se detiene explícitamente. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que se le pasan observaciones en bruto.

La información de entrenamiento disponible se limita al proceso: la red de copa se entrenó por *self-play* y se promedió a partir de checkpoints propios. Los cinco *rating bouts* son cintas de acción fijas que provienen de búsquedas encadenadas entre autores (DenRakEiw, `jrubiosainz`, `alinalabaz`), realizadas en turnos y refinadas mediante búsqueda local; los bouts atribuidos a `jrubiosainz` y `alinalabaz` se reutilizan sin cambios. La card indica que no se utiliza ninguna red de las entradas que dan origen a esas cintas, solo los itinerarios de acciones. No consta número de tokens, tamaño de dataset, CL de recompensa, ni técnicas de RLHF/DPO/RL con recompensa modelo (no aplica).

## Capacidades

- Control de locomoción y de fuerza para el cuadrúpedo microduck (interfaz de 61-D observación a 14 acciones, 50 Hz).
- Política perpetua: ejecuta el patrón de marcha indefinidamente hasta recibir la orden de detención.
- Componente de juego de copa (cup network): red de *self-play* que cubre todos los combates de copa.
- Componente de rating: cinco cintas de acción fijas (semillas 1, 2, 3, 4 y 5) que reconstruyen bouts de referencia.
- Normalización de observaciones integrada en el modelo ONNX (se aceptan observaciones en bruto).
- Carga en robot mediante `robotctl policy load <slot>`.
- No dispone de generación de texto, visión, audio, tool calling, capacidad multilingüe ni razonamiento multi-paso.

## Casos de uso

- Simulación de evaluación de políticas de tracción: cargar la política en el entorno de simulación *Tug of War* para reproducir los cinco *rating bouts* y medir distancias resultantes (p. ej., 169,071048 cm en la semilla 1 o 169,469416 cm en la semilla 4).
- Banco de pruebas para *self-play*: usar la red de copa como referencia o sparring en experimentos de entrenamiento por auto-juego con microduck.
- Investigación en cadenas de mejora local: reproducir el procedimiento de búsqueda local sobre cintas de acción que el autor describe, comparando el efecto de cada refinamiento sobre la distancia final.
- Carga en bucle cerrado de 50 Hz en *sim* de microduck: validar la latencia y estabilidad de una política perpetua con interfaz 61-D a 14-D antes de trasladar otros desarrollos al robot.
- Composición de itinerarios híbridos: combinar la red de copa con las cintas de rating en un mismo `policy.onnx` como estrategia de evaluación rápida de variantes.
- Estudio de atribución de autoría en cadenas de deriva (model genealogy): la card documenta la dependencia completa entre variantes de `jrubiosainz`, `alinalabaz` y propias, lo que sirve para auditar trazabilidad de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos valores numéricos reportados en la model card corresponden a las distancias obtenidas en simulación por cada cinta de *rating* del propio modelo, no a benchmarks estandarizados:

| Semilla / bout | Distancia en simulacion (cm) |
|---|---|
| Seed 1 | 169,071048 |
| Seed 2 | 169,12693 |
| Seed 3 | 168,82381 |
| Seed 4 | 169,469416 |
| Seed 5 | 168,55801 |

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del modelo no se declara; el repositorio ocupa 0,0 GB, compatible con inferencia en CPU).
- GPU recomendadas: no disponible. Por el formato (ONNX) y el tamaño del repositorio, la ejecución es viable en CPU.
- Ejecución en GPU de consumo: no disponible; no hay restricciones GPU documentadas.
- Opciones de despliegue: el propio CLI del robot, `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zo-169009`, con carga del `policy.onnx`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; la card especifica 50 Hz de frecuencia de control, pero sin mediciones de tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Ctx / interfaz | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17zo-169009` (este) | Política RL finetune, ONNX | 61-D obs, 14-D acciones, 50 Hz | Distancias de simulación 168,56-169,47 cm en 5 seeds | No disponible | HF, 0 descargas |
| `jrubiosainz/microduck-tug-r199-c6e9cb89` | Política base | Interfaz microduck | Referencia de la semilla 4 (169,46942 cm) | No disponible | HF |
| `alinalabaz/microduck-tug-rating-v58` | Política de rating | Interfaz microduck | Referencia de la semilla 1 (169,07101 cm) | No disponible | HF |
| `alinalabaz/microduck-tug-rating-v54` | Política de rating | Interfaz microduck | Referencia de semillas 1 y 4 | No disponible | HF |

La comparativa se restringe al ecosistema microduck; no hay datos de licencia ni de arquitectura para ninguno de los modelos comparables.

## Limitaciones y advertencias

- La propia model card advierte: "Simulation only, not for a real robot". No debe desplegarse en un robot físico.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido.
- No se especifican arquitectura, tamaño en parámetros, ni cuantizaciones; imposible estimar requisitos de cómputo y memoria con precisión.
- Es un finetune de cadena larga de bouts heredados de otros autores; la card menciona que si algún autor tiene objeción abra una discusión, lo que introduce incertidumbre sobre las condiciones de redistribución.
- Los valores de distancia reportados son solo de simulación y no están ponderados por número de episodios ni incertidumbre estadística.
- El modelo no es lingüístico ni multimodal; no aplica al caso de uso general de LLM.
- Cero descargas y cero likes en el momento de consulta: no hay evidencia de uso ni de validación independiente.
- Las cinco cintas de rating son cadenas de dependencias entre autores; cambios o retirada de los modelos de origen no invalidan el ONNX, pero dificultan la replicabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zo-169009
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Modelo base: `jrubiosainz/microduck-tug-r199-c6e9cb89`
- Referencias citadas en la card: `alinalabaz/microduck-tug-rating-v58`, `alinalabaz/microduck-tug-rating-v54`, `jrubiosainz/microduck-tug-r195-5e76a3d2`, `jrubiosainz/microduck-tug-r179-645fe756`
