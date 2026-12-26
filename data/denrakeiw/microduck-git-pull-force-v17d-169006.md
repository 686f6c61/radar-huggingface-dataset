# DenRakEiw/microduck-git-pull-force-v17d-169006

## Resumen

`DenRakEiw/microduck-git-pull-force-v17d-169006` es una política de control por refuerzo para el robot bípedo de bajo coste microduck de Pollen Robotics. El modelo se publica como un archivo ONNX (`policy.onnx`) junto a un manifiesto JSON que sigue el esquema 2 del daemon de microduck, y está diseñado para ejecutarse de forma perpetua a 50 Hz con observaciones de 61 dimensiones y 14 acciones.

Técnicamente es un finetune de `alinalabaz/microduck-tug-rating-v26` que agrupa dos componentes en un mismo archivo: una red de "Cup" (Tug of War) entrenada por self-play y promediada a partir de checkpoints propios, y cinco "rating bouts" que son cintas de acciones fijas (remix de episodios previos de otros autores de la comunidad). El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y se distribuye sin licencia declarada.

Su relevancia es limitada fuera del ecosistema microduck: es un artefacto comunitario de simulación explícitamente marcado como "simulation only, not for a real robot", útil como referencia para entender cómo se empaquetan políticas RL para el daemon de microduck y cómo se combinan episodios de puntuación fijos con una política aprendida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política de reinforcement learning exportada a ONNX; arquitectura de red no detallada en la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; política reactiva con observación de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantización | No disponible (exportación ONNX sin cuantización declarada) |
| Idiomas soportados | No aplica (modelo de control robótico, sin capacidades de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: solo indica que la observación tiene 61 dimensiones, la acción 14 dimensiones y la frecuencia de control es de 50 Hz. El normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que se alimentan observaciones crudas. El archivo contiene dos componentes: una red de Cup entrenada por el autor mediante self-play y promediada desde checkpoints propios, y cinco rating bouts implementados como cintas de acciones fijas.

Las cintas proceden de un remix de episodios de la comunidad: el seed 1 (169,05663 cm) es el bout de `alinalabaz/microduck-tug-rating-v26` sin cambios; los seeds 2 y 4 (169,12675 y 169,46791 cm) provienen de `DenRakEiw/microduck-git-pull-force-v17c-169006`, donde el seed 4 partía de `jrubiosainz/microduck-tug-r30-1c749083`; el seed 3 (168,82380 cm) es el mismo de `alinalabaz/microduck-tug-rating-v25`; y el seed 5 (168,55732 cm) parte del bout de `jrubiosainz/microduck-tug-r30-1c749083` (168,55704 cm) y se mejoró mediante búsqueda local del propio autor. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. No se indican número de tokens ni composición de dataset, al no tratarse de un modelo de lenguaje.

## Capacidades

- Control locomotor perpetuo del robot microduck: la política se ejecuta de forma continua hasta que se le indique lo contrario, cargada en una ranura de política del daemon.
- Política de competición Tug of War ("Cup"): red entrenada por self-play que disputa cada bout de la copa.
- Ejecución determinista de bouts de evaluación: cinco rating bouts fijos con distancias registradas entre 168,55732 cm y 169,46791 cm.
- Compatibilidad con el manifiesto de políticas microduck (esquema 2), con carga directa mediante `robotctl policy load`.
- Normalización de observaciones integrada en el modelo ONNX, lo que simplifica la integración en el bucle de control a 50 Hz.
- No soporta lenguaje natural, generación de texto, visión, tool calling ni razonamiento multi-paso: es exclusivamente un controlador robótico.

## Casos de uso

- Simulación de competiciones Tug of War entre políticas: el modelo sirve para enfrentar redes de la comunidad y comparar distancias alcanzadas en los cinco bouts fijos.
- Referencia de empaquetado de políticas para el daemon microduck: sirve como ejemplo funcional de `policy.onnx` con normalizador embebido y `manifest.json` en esquema 2.
- Control perpetuo de un microduck simulado: permite disponer de una marcha continua sin temporización externa, útil en pruebas de estabilidad del bucle de control a 50 Hz.
- Baseline para experimentos de self-play: la red de Cup promediada desde checkpoints puede usarse como punto de partida o rival fijo en torneos de entrenamiento.
- Evaluación de variantes de bouts: los episodios fijos de puntuación permiten comprobar regresiones al modificar políticas o parámetros del simulador.
- Automatización de benchmarks comunitarios: al estar todo en un único archivo ONNX, facilita scripts de evaluación repetibles en entornos de CI del repositorio `microduck_rl`.

## Benchmarks y rendimiento

Los únicos resultados publicados son las distancias de los cinco bouts fijos, no comparables con benchmarks estándar de modelos de lenguaje:

| Bout (seed) | Distancia (cm) | Origen |
|---|---|---|
| 1 | 169,05663 | `alinalabaz/microduck-tug-rating-v26` (sin cambios) |
| 2 | 169,12675 | `DenRakEiw/microduck-git-pull-force-v17c-169006` |
| 3 | 168,82380 | Igual que en `alinalabaz/microduck-tug-rating-v25` |
| 4 | 169,46791 | `DenRakEiw/microduck-git-pull-force-v17c-169006` (partía de `jrubiosainz/microduck-tug-r30-1c749083`) |
| 5 | 168,55732 | Partía de `jrubiosainz/microduck-tug-r30-1c749083` (168,55704 cm), mejorado por búsqueda local |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el tamaño del archivo ONNX no se detalla.
- GPU recomendadas: no disponible; por su naturaleza (política reactiva a 50 Hz) es previsible que funcione en CPU, aunque no se confirma en la model card.
- Cabe en GPU de consumo: no disponible explícitamente; el tamaño del modelo no se indica.
- Opciones de despliegue: carga directa en el daemon de microduck mediante `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17d-169006`; ejecución del ONNX con cualquier runtime compatible (no se especifica cuál).
- Latencia y throughput estimados: no disponibles; el único dato temporal es la frecuencia de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17d-169006` | No disponible | 61-D obs, 14 acciones, 50 Hz | Bouts entre 168,55732 y 169,46791 cm | No disponible | HF, 0 descargas |
| `alinalabaz/microduck-tug-rating-v26` | No disponible | 61-D obs, 14 acciones, 50 Hz | Bout seed 1: 169,05663 cm | No disponible | HF (base del modelo) |
| `alinalabaz/microduck-tug-rating-v25` | No disponible | 61-D obs, 14 acciones, 50 Hz | Bout seed 3: 168,82380 cm | No disponible | HF |
| `jrubiosainz/microduck-tug-r30-1c749083` | No disponible | 61-D obs, 14 acciones, 50 Hz | Bout de origen: 168,55704 cm | No disponible | HF |

El modelo actual obtiene las distancias más altas en los seeds 2 y 4 (169,12675 y 169,46791 cm) frente a los episodios de origen, mientras que los seeds 1 y 3 se mantienen idénticos a los de las versiones previas de alinalabaz.

## Limitaciones y advertencias

- El propio autor advierte: "Simulation only, not for a real robot". No debe desplegarse en hardware físico sin validación adicional.
- Sin licencia declarada: no se puede asumir permiso de uso comercial ni redistribución.
- El modelo combina pesos propios con cintas de acciones derivadas de trabajos de `alinalabaz`, `jrubiosainz` y GinDuck; el autor pide abrir una discusión si algún autor se opone, lo que introduce una incertidumbre de atribución.
- Exportado desde un checkout con cambios sin confirmar (commit `6c0b5d452`, rama `denrakeiw-070`), por lo que la reproducibilidad exacta del entrenamiento no está garantizada.
- Es un artefacto muy específico del simulador y del daemon microduck: no es transferible a otras tareas de robótica ni a modelos de lenguaje.
- Sin descargas ni likes en el momento de la consulta y con tamaño de repositorio reportado de 0,0 GB, no hay evidencia externa de validación por terceros.
- Riesgo de alucinación y sesgos de lenguaje: no aplica, al no ser un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17d-169006
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v26
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Referencias citadas en la model card: `alinalabaz/microduck-tug-rating-v20` a `v25`, `jrubiosainz/microduck-tug-r26-ef18844f`, `jrubiosainz/microduck-tug-r27-8ad6477d`, `jrubiosainz` tug-cup8-a66-g66-centre, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`
- Documentación del manifiesto: `docs/policy-manifest.md` en el repositorio del daemon
