# DenRakEiw/microduck-git-pull-force-v17w-169007

## Resumen

`DenRakEiw/microduck-git-pull-force-v17w-169007` es una política de control por refuerzo (reinforcement learning) para el robot bípedo de bajo coste microduck de Pollen Robotics. El modelo ha sido publicado por el usuario DenRakEiw como un fine-tune/remix de `jrubiosainz/microduck-tug-r87-83de67fd`, y se enmarca en una cadena colaborativa de iteraciones sobre el juego de "tug of war" (tira y afloja) entre dos robots simulados. La política opera a 50 Hz, recibe observaciones de 61 dimensiones y produce 14 acciones, y está pensada para ejecutarse de forma indefinida como una marcha o "gait" cargada en un slot de política del daemon del robot.

Es relevante porque ilustra un flujo de trabajo de RL aplicado a robótica de bajo coste: entrenamiento por self-play en simulación, exportación a ONNX y despliegue directo sobre hardware real mediante la herramienta `robotctl`. El propio autor advierte explícitamente de que es solo para simulación y no debe usarse en un robot real. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0.0 GB (sin artefactos pesados visibles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (arquitectura de red no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de control continuo a 50 Hz; observación de 61 dimensiones, 14 acciones) |
| Tipos de cuantizacion | no disponible; exportado a ONNX |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, número de parámetros ni tipo de red neuronal concreta). Se sabe que es una política de control que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, con el normalizador de observaciones integrado en el fichero `policy.onnx`, de modo que se alimenta con observaciones en bruto. El modelo se compone de dos partes empaquetadas en un mismo fichero: una red "Cup" de Tug of War entrenada por el autor mediante self-play y promediado de checkpoints propios, y cinco "bouts" de rating que son cintas de acciones fijas (action tapes) remezcladas de trabajos previos de la cadena de autores (jrubiosainz, alinalabaz, GinDuck y el propio DenRakEiw).

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y fue exportado desde un checkout con cambios sin confirmar. No se reportan número de tokens, composición de dataset, ni uso de RLHF/DPO, ya que no es un modelo de lenguaje. Las "cintas de rating" provienen de búsquedas locales sucesivas sobre políticas anteriores, encadenadas a lo largo de múltiples versiones (v17t, v17m, v17g, v17i, v17r, v17q, v17o, v17j, v17v, etc.).

## Capacidades

- Control de locomoción bípeda para el robot microduck en simulador (marcha perpetua hasta recibir orden de parada).
- Ejecución de políticas de Tug of War entre dos robots en simulación.
- Mapeo de observaciones de 61 dimensiones a 14 acciones a 50 Hz con normalizador integrado.
- Carga directa en un slot de política mediante `robotctl policy load <slot> <repo>`.
- Compatibilidad con el manifiesto de política schema 2 del daemon de microduck.
- Reproducción de cintas de acciones fijas ("bouts") con resultados de distancia métrica en centímetros (p. ej. 169.00708 cm, 169.05842 cm, 169.46837 cm, 168.55797 cm, 169.12681 cm, 168.82380 cm).
- No es un modelo de lenguaje: no tiene capacidad de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Investigación en RL para robótica de bajo coste: usar el modelo como política base en simulador para estudiar estrategias de locomoción y tira y afloja sin necesidad de entrenar desde cero.
- Benchmark colaborativo de "tug of war": comparar el rendimiento métrico (distancia en cm) de esta política frente a las de jrubiosainz y alinalabaz en el entorno de simulación de microduck.
- Base para fine-tuning posterior: al estar exportado a ONNX con manifiesto, sirve como punto de partida para búsquedas locales o nuevas iteraciones de self-play.
- Pruebas de integración del daemon con `robotctl`: validar el flujo de carga de políticas (`robotctl policy load <slot>`) y la compatibilidad con el schema 2 del manifiesto en un entorno de CI o de laboratorio.
- Reproducción de experimentos en el repositorio `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`) para verificar resultados de entrenamiento y exportación.
- Estudio de cadenas de mejora incremental: analizar cómo las cintas de acciones heredadas de modelos anteriores (r83, r79, r49, rating v41-v43, etc.) contribuyen a la métrica final del bout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos son las distancias métricas de los bouts (en centímetros): seed 1 = 169.05842 cm, seed 2 = 169.12681 cm, seed 3 = 168.82380 cm, seed 4 = 169.46837 cm, seed 5 = 168.55797 cm, y el valor 169.00708 cm indicado en el título. No hay comparativa oficial publicada en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se exporta a ONNX y el tamaño del repo es 0.0 GB en el momento de la consulta.
- GPU recomendadas: no disponible; el entrenamiento se refiere al repositorio `pollen-robotics/microduck_rl`, sin especificación de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17w-169007`; ejecución con el runtime ONNX del daemon de microduck (se infiere de `policy.onnx` y del manifiesto schema 2).
- Latencia y throughput: no disponibles; se indica una frecuencia de control de 50 Hz y observaciones de 61 dimensiones con 14 acciones.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17w-169007 | Política RL ONNX (microduck) | 61-D / 14 | no disponible | HF (0 descargas, 0 likes) |
| jrubiosainz/microduck-tug-r87-83de67fd | Política RL (modelo base del fine-tune) | no disponible en la información | no disponible | HF |
| jrubiosainz/microduck-tug-r79-c0ff0158 | Política RL (fuente de bouts) | no disponible | no disponible | HF |
| alinalabaz/microduck-tug-rating-v41 / v43 | Políticas RL de rating | no disponible | no disponible | HF |

No se dispone de datos de rendimiento comparativos oficiales más allá de las distancias métricas de los bouts citadas en la model card.

## Limitaciones y advertencias

- Aviso explícito del autor: "Simulation only, not for a real robot". No debe desplegarse en un robot físico.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- El modelo depende de una cadena extensa de remezclas de terceros (jrubiosainz, alinalabaz, GinDuck); el autor pide que cualquier autor que se oponga abra una discusión en la página del modelo.
- Entrenado desde un checkout con cambios sin confirmar (commit `6c0b5d452` en la rama `denrakeiw-070`), lo que dificulta la reproducibilidad exacta.
- No es un modelo de lenguaje; no tiene capacidades de texto, visión, tool calling ni agentes, por lo que las aplicaciones de esos tipos no son válidas.
- El repositorio muestra 0 descargas y 0 likes, y tamaño 0.0 GB: la disponibilidad y los artefactos reales no están verificados más allá de la información de la consulta.
- La granularidad de las métricas (distancias en cm de bouts concretos) no sustituye a una evaluación sistemática de robustez ni de seguridad en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17w-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r87-83de67fd
- Repositorio del proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
- Referencias cruzadas citadas en la model card: `jrubiosainz/microduck-tug-r79-c0ff0158`, `jrubiosainz/microduck-tug-r49-0963c7b2`, `alinalabaz/microduck-tug-rating-v41`, `alinalabaz/microduck-tug-rating-v43`, `alinalabaz/microduck-tug-rating-v25` (todas en Hugging Face con el prefijo `https://huggingface.co/`).
