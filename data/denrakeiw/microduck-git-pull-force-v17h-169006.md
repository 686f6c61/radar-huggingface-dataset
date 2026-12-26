# DenRakEiw/microduck-git-pull-force-v17h-169006

## Resumen

microduck-git-pull-force-v17h-169006 es una política de control por refuerzo (reinforcement learning) para el robot microduck de Pollen Robotics, entrenada específicamente para la tarea de "tug of war" (tirar de la cuerda). Lo publica el usuario DenRakEiw como fine-tuning del modelo base jrubiosainz/microduck-tug-r32-ee4ff315, con arquitectura de red neuronal exportada a ONNX y manifiesto en esquema 2 del daemon de microduck.

Resuelve un problema muy concreto: generar una marcha o política perpetua de 14 acciones a 50 Hz a partir de una observación de 61 dimensiones, ejecutable directamente en el robot mediante `robotctl policy load`. Es relevante para la comunidad microduck porque combina una red propia entrenada por self-play con cinco "tapes" de acciones fijas reutilizadas de otros modelos de la misma familia (alinalabaz, jrubiosainz, GinDuck), todos ellos ligados a la competición comunitaria de tug-of-war.

El modelo es explícitamente de simulación y no está destinado a un robot real (según la propia model card). El tamaño del repositorio es de 0,0 GB, lo que indica pesos muy pequeños o metadatos sin binarios pesados; no se proporcionan datos de licencia ni de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para control robótico (política RL), exportada a ONNX; sin detalles de capas disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) con manifiesto manifest.json en esquema 2 |
| Pipeline | robotics |
| Libreria | microduck |
| Modelo base | jrubiosainz/microduck-tug-r32-ee4ff315 |
| Frecuencia de control | 50 Hz |
| Espacio de acciones | 14 acciones |
| Espacio de observacion | 61 dimensiones |
| Normalizador de observacion | integrado en policy.onnx (recibe observaciones crudas) |

## Arquitectura y entrenamiento

La model card describe la política como resultado de reinforcement learning con self-play para la tarea de tug-of-war sobre microduck. El archivo contiene dos componentes: (1) una red de "cup" propia entrenada por self-play y promediada de checkpoints propios, que juega todas las rondas de copa; y (2) cinco "rating bouts" implementados como cintas de acciones fijas (action tapes), obtenidos mediante combinación y búsqueda local de políticas de otros autores. No se especifica el número de capas, neuronas ni el algoritmo RL concreto.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La composición de las cintas de rating proviene de aportaciones encadenadas: seed 5 es el modelo base sin cambios (jrubiosainz/microduck-tug-r32-ee4ff315); seed 4 proviene de jrubiosainz/microduck-tug-r31-42efc183; seeds 2 y 3 provienen de git-pull-force-v17c y alinalabaz/microduck-tug-rating-v25 respectivamente; seed 1 parte de git-pull-force-v17g-169006. Los resultados de cada bout se miden en centímetros (entre 168,55 y 169,47 cm).

## Capacidades

- Generación de una marcha perpetua de 14 acciones a partir de observaciones de 61 dimensiones a 50 Hz.
- Ejecución autónoma hasta recibir orden de parada (política perpetua).
- Carga directa en un slot de política del daemon de microduck mediante `robotctl policy load`.
- Observación normalizada internamente: acepta observaciones crudas del robot.
- Componente de "cup" entrenado por self-play para la fase de copa de tug-of-war.
- Componente de cinco rating bouts fijos para evaluación en competición.
- Compatibilidad con el manifiesto de política esquema 2 del repo del daemon.
- No dispone de tool calling, capacidades multilingües ni generación de texto: es una política de control robótico.

## Casos de uso

- Competiciones comunitarias de tug-of-war en simulación: desplegar la política en competiciones de microduck cargándola en un slot mediante `robotctl policy load` para competir en rondas de copa y bouts de rating con resultados medidos en centímetros.
- Evaluación comparativa de políticas RL: usar los cinco bouts fijos como puntos de referencia reproducibles al comparar nuevas políticas de tug-of-war frente a las cadenas de autoría (alinalabaz, jrubiosainz, GinDuck).
- Benchmarking de simulación en microduck_rl: servir como checkpoint de referencia en la rama `denrakeiw-070` para medir mejoras de self-play y búsqueda local de cintas.
- Investigación en políticas perpetuas: estudiar cómo una red de self-play más cintas fijas mantiene comportamiento continuo a 50 Hz con 14 acciones, sin parada espontánea.
- Docencia en RL aplicado a robótica: ejemplo de pipeline completo que incluye normalización integrada, exportación a ONNX y despliegue con manifiesto en el daemon.
- Reutilización del formato de política: como plantilla para exportar otras políticas al formato ONNX + manifest.json esquema 2 en el ecosistema microduck.

## Benchmarks y rendimiento

| Bout | Resultado (cm) | Origen |
|---|---|---|
| seed 1 | 169,05700 | Mejora local de git-pull-force-v17g-169006 (169,05695 cm) |
| seed 2 | 169,12675 | git-pull-force-v17c-169006 |
| seed 3 | 168,82380 | alinalabaz/microduck-tug-rating-v25 |
| seed 4 | 169,46824 | jrubiosainz/microduck-tug-r31-42efc183 |
| seed 5 | 168,55770 | jrubiosainz/microduck-tug-r32-ee4ff315 (sin cambios) |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) porque el modelo no es de lenguaje; los únicos datos de rendimiento son los cinco bouts de rating en centímetros que aparecen en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la política se exporta a ONNX, por lo que la huella debería ser mínima, pero no se proporcionan cifras.
- GPU recomendadas: no disponible. La card no menciona GPU concreta.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del artefacto (ONNX) y el formato de control a 50 Hz es plausible que se ejecute en CPU y en GPU de consumo, pero no está confirmado en la información disponible.
- Opciones de despliegue: daemon de microduck (`robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17h-169006`), con `policy.onnx` y `manifest.json` (esquema 2). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible; la frecuencia de control objetivo es 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Relación | Resultado de bout | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-tug-r32-ee4ff315 | Modelo base | 168,55770 cm (seed 5) | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r31-42efc183 | Fuente de seed 4 | 169,46824 cm | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v25 | Fuente de seed 3 | 168,82380 cm | no disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17h-169006 | Este modelo | 168,55-169,47 cm según seed | no disponible | Hugging Face |

No se dispone de parámetros totales ni de licencias de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- La model card indica explícitamente: "Simulation only, not for a real robot". No debe desplegarse en hardware físico.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- El entrenamiento se exportó desde un checkout con cambios sin confirmar en la rama `denrakeiw-070` (commit `6c0b5d452`), lo que reduce la reproducibilidad exacta.
- Los bouts de rating reutilizan cintas de acciones de otros autores (alinalabaz, jrubiosainz, GinDuck); la card pide abrir una discusión si algún autor objeta, lo que implica una posible restricción de uso derivada.
- El modelo está diseñado para una tarea y un espacio de observación/acción muy concretos (61-D, 14 acciones, 50 Hz); no es generalizable a otras tareas robóticas ni a otros modelos de lenguaje.
- No hay datos de sesgos, alucinación ni cobertura multilingüe porque no son aplicables a una política de control; el riesgo principal es el sobreajuste a los escenarios de simulación del tug-of-war.
- El tamaño del repo (0,0 GB) y las descargas (0) y likes (0) indican que el artefacto puede no incluir binarios completos o no estar validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17h-169006
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r32-ee4ff315
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL (pollen-robotics/microduck_rl, rama `denrakeiw-070`, commit `6c0b5d452`): no se proporciona URL directa en la información disponible
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon de microduck (no se proporciona URL directa)
- Fuentes citadas en la card: alinalabaz/microduck-tug-rating-v25, jrubiosainz/microduck-tug-r31-42efc183, jrubiosainz/microduck-tug-r32-ee4ff315, jrubiosainz/microduck-tug-r26-ef18844f, jrubiosainz/microduck-tug-r27-8ad6477d, jrubiosainz/microduck-tug-r30-1c749083, jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd, jrubiosainz's tug-cup8-a66-g66-centre, alinalabaz/microduck-tug-rating-v20 a v28, alinalabaz/microduck-tug-rating-v29, alinalabaz/microduck-tug-rating-v30, git-pull-force-v17c-169006, git-pull-force-v17f-169006, git-pull-force-v17g-169006.
