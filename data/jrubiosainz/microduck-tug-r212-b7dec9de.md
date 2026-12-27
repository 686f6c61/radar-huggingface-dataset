# jrubiosainz/microduck-tug-r212-b7dec9de

## Resumen

`jrubiosainz/microduck-tug-r212-b7dec9de` es una política de control entrenada en simulación y publicada como entrada para la competición Tug of War de Microduck Arena, un espacio de Hugging Face impulsado por Pollen Robotics. No es un modelo de lenguaje: es una política neuronal de robótica que produce acciones de control para un agente Microduck en MuJoCo, evaluada mediante bouts de "tira y afloja" (tug of war) con métricas en centímetros.

El modelo es un *remix* de búsqueda sobre políticas preexistentes de la comunidad (alinalabaz, DenRakEiw, rumezhak, entre otros). Cada bout de rating parte del mejor bout publicado para su semilla y aplica una búsqueda local que modifica unas pocas acciones cerca del final de la trayectoria, conservando el cambio solo si mejora la puntuación al reproducirlo con el código de la Arena. El resultado es una media de 169,009922 cm en las cinco semillas de rating, con datos verificados mediante hash SHA-256 y trazabilidad en `x86-replay-receipt.json`.

Es relevante como ejemplo de metodología de optimización ligera y reproducible sobre políticas de robótica en entornos simulados, y como artefacto de una competición abierta donde el rendimiento se mide con criterios cuantitativos y verificables. El autor advierte explícitamente que el modelo es solo para simulación y no sirve como controlador de un robot real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de robótica (tag `microduck-policy`); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; distribución en formato ONNX |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor declara que las fuentes no declaran licencia; el texto Apache-2.0 de alexhegit se incluye sin relicenciar) |
| Formato de pesos | ONNX (policy SHA-256: `b7dec9debea6a1aa5b6d4090cd7db6215221e852bf80a73c6f0bd996b18b0daa`) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna del modelo en la información proporcionada. Se sabe que es una política de control entrenada para la tarea Tug of War de Microduck Arena y que se ejecuta bajo ONNX Runtime 1.24.4 con NumPy 2.4.1 y MuJoCo 3.10.0 sobre Linux x86_64. La librería declarada es `microduck` y el `pipeline_tag` es `robotics`.

El método de construcción es una fusión (*merge*) de 20 modelos base seguida de una búsqueda local. Cada uno de los cinco bouts de rating arranca del mejor bout publicado para su semilla y se inspira en los modelos de alinalabaz, DenRakEiw y otros autores de la comunidad. La búsqueda modifica unas pocas acciones cerca del final del bout, lo reproduce con el código de la Arena y conserva la modificación solo si la puntuación mejora. Las primeras 26 acciones de cada bout permanecen intactas. Los demás bouts (todos los bouts de copa) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, que a su vez parte de `songkran-duck-tug14` de DenRakEiw. La reproducibilidad se verificó con dos procesos separados de Linux x86_64 que obtuvieron las mismas cinco puntuaciones y la misma traza.

## Capacidades

- Control de agentes Microduck en simulación MuJoCo para la tarea Tug of War.
- Producción de acciones de control a partir del estado simulado, consumibles vía ONNX Runtime.
- Mejora local de bouts existentes sobre las políticas base.
- Ejecución determinista: dos procesos independientes obtuvieron las mismas puntuaciones y traza.
- No soporta tool calling, ni capacidades multilingües, ni razonamiento multi-paso, ni visión o audio (no es un modelo de lenguaje).
- No apto como controlador de robots físicos (advertencia del autor).

## Casos de uso

- Envío a Microduck Arena: la política se publica como entrada para el espacio `pollen-robotics/microduck-arena` y se evalúa en la tarea Tug of War frente a otras políticas de la comunidad.
- Investigación en optimización de políticas: replicar y extender la metodología de búsqueda local sobre acciones finales, midiendo las mejoras con el código oficial de la Arena.
- Reproducción de resultados: verificar con `x86-replay-receipt.json` y el hash SHA-256 que las cinco puntuaciones son reproducibles en otros entornos.
- Comparativa de políticas base: usar el modelo como referencia para evaluar políticas de DenRakEiw, alinalabaz, rumezhak, GinDuck y alexhegit en condiciones equivalentes.
- Análisis de sensibilidad en robótica simulada: medir cuánto cambia la puntuación con modificaciones menores en las acciones finales de un bout.
- Benchmarking de infraestructura de simulación: comparar el comportamiento de Microduck Arena en distintos runners (NumPy, MuJoCo y ONNX Runtime) usando este artefacto como caso de prueba.

## Benchmarks y rendimiento

Resultados publicados en la model card para los cinco bouts de rating:

| Bout | Resultado (cm) | Origen | Mejora aportada por la búsqueda |
|---|---|---|---|
| Semilla 1 | 169,07141 | Sobre `git-pull-force-v17zn-169009` de DenRakEiw (169,07105 cm) | +0,000364 cm |
| Semilla 2 | 169,12695 | Sobre `git-pull-force-v17zp-169009` de DenRakEiw (169,12695 cm) | Sin cambios |
| Semilla 3 | 168,82381 | Sobre `tug-rating-v23` de alinalabaz (168,82331 cm), búsqueda de alinalabaz sobre `git-pull-force-v16-169004` | +0,000495 cm |
| Semilla 4 | 169,46942 | Sobre `git-pull-force-v17zm-169009` de DenRakEiw (169,46935 cm) | +0,000072 cm |
| Semilla 5 | 168,55801 | Sobre `tug-rating-v49` de alinalabaz (168,55801 cm) | +0,000006 cm |
| Media | 169,009922 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB y el formato es ONNX, por lo que la huella de memoria del modelo es muy pequeña, aunque no se detalla.
- GPU recomendadas: no especificadas; al ser una política de tamaño reducido en ONNX, la inferencia en CPU es viable. Se confirma ejecución en Linux x86_64 con ONNX Runtime 1.24.4.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño del repositorio (0,0 GB) sugiere que sí, pero no hay confirmación del autor.
- Opciones de despliegue: ONNX Runtime (versión confirmada 1.24.4), junto con MuJoCo 3.10.0 y NumPy 2.4.1 para la simulación. Otras opciones como llama.cpp, vLLM, Ollama o TGI no aplican (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado métricas comparables de otros modelos de la familia Microduck en la información proporcionada; la ficha de cada modelo base contiene su propio detalle de puntuaciones y fuentes. La comparativa directa más fiable es la tabla de bouts de la propia model card, donde el modelo supera marginalmente a los bouts base de DenRakEiw y alinalabaz en las semillas 1, 3, 4 y 5, y mantiene el resultado en la semilla 2.

| Modelo | Categoría | Resultado (media/observación) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r212-b7dec9de` (este modelo) | Política Microduck Tug of War | 169,009922 cm (media de 5 semillas) | no disponible | Hugging Face, descargas 0, likes 0 |
| `DenRakEiw/microduck-git-pull-force-v17zn-169009` | Política Microduck | 169,07105 cm (semilla 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | Política Microduck | 168,55801 cm (semilla 5) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | Política Microduck | 168,82331 cm (semilla 3) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor indica explícitamente: "Simulation only. An entry for the Microduck Arena Tug of War. Not a controller for a real robot."
- Las mejoras aportadas por la búsqueda local son marginales (del orden de 10^-4 a 10^-6 cm en cuatro de las cinco semillas) y nulas en la semilla 2.
- Licencias de las fuentes: el autor declara que las políticas de alinalabaz, DenRakEiw, rumezhak y GinDuck no declaran licencia; solo el trabajo de alexhegit es Apache-2.0 (texto incluido). No se relicencia el trabajo de terceros y no se pidió permiso a los autores.
- Reproducibilidad verificada solo en Linux x86_64 con las versiones específicas de NumPy, MuJoCo y ONNX Runtime; otros entornos pueden variar.
- El modelo no es apto para tareas de lenguaje natural, visión, audio, agentes ni tool calling.
- No se han publicado sesgos, riesgos de alucinación ni datos de entrenamiento detallados; al tratarse de una política de control en simulación, estos conceptos no aplican en el sentido habitual.
- Descargas y likes a 0 en el momento de la consulta; se trata de un artefacto de competición sin validación externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r212-b7dec9de
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Modelo base `microduck-tug-rating-v49`: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Modelo base `microduck-tug-rating-v23`: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
