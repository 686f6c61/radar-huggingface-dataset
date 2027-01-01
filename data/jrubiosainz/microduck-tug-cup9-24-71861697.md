# jrubiosainz/microduck-tug-cup9-24-71861697

## Resumen

`jrubiosainz/microduck-tug-cup9-24-71861697` es una política neuronal para el juego Tug of War de la Microduck Arena, un entorno de simulación competitiva organizado por Pollen Robotics. El modelo se presenta como una entrada de la arena denominada "tug-cup9-24 combat net" y ha sido desarrollado por el usuario de Hugging Face `jrubiosainz` a partir de la fusión y búsqueda sobre catorce políticas publicadas por otros autores (`DenRakEiw`, `alinalabaz` y el propio `jrubiosainz`).

La relevancia del modelo reside en su metodología de mejora iterativa: para cada uno de los cinco "rating bouts" (combates de evaluación con semillas fijas), parte de la mejor política publicada para esa semilla y aplica una búsqueda local sobre las últimas acciones del combate, conservando únicamente los cambios que mejoran la puntuación al reproducirse con el código oficial de la Arena. El resultado es una puntuación media de 169,845545 cm en los cinco combates de rating, frente a puntuaciones individuales de entre 169,41016 cm y 170,31189 cm de las políticas de origen.

El repositorio no contiene pesos de un modelo de lenguaje ni un controlador de robot real: se trata exclusivamente de una política para simulación, exportada en formato ONNX y diseñada para ejecutarse en el runner de la Microduck Arena.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal; el nombre sugiere red de combate, sin detalles de capas) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (el autor indica que las fuentes no declaran licencia) |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (número de capas, dimensión, tipo de operaciones ni mecanismo de atención). La información disponible se limita al pipeline declarado (`robotics`), a la librería `microduck` y al formato de exportación ONNX. El modelo se enmarca en la categoría `microduck-policy` y `microduck-arena` y se ejecuta en MuJoCo 3.10.0 con NumPy 2.4.1 y ONNX Runtime 1.24.4 sobre Linux x86_64.

El proceso de obtención no es un entrenamiento desde cero, sino una **fusión con búsqueda local** (*merge* más *search*). Los cinco combates de rating parten de políticas previas: `alinalabaz/microduck-tug-rating-v123` (semilla 1), `jrubiosainz/microduck-tug-r806-21fea38e` (semilla 2), `alinalabaz/microduck-tug-rating-v205` (semilla 3), `alinalabaz/microduck-tug-rating-v157` (semilla 4) y `alinalabaz/microduck-tug-rating-v206` (semilla 5). La búsqueda modifica únicamente unas pocas acciones cerca del final de cada combate, dejando intactas las primeras 26 acciones de todos ellos, y mantiene el cambio solo si la puntuación mejora al reproducirlo con el código de la Arena. Los combates de copa se juegan con la red de `DenRakEiw/microduck-git-pull-force-v18-cup9` sin modificar.

La reproducción se verificó en dos procesos independientes de Linux x86_64 sobre el runner 5 de la Arena, obteniendo los mismos cinco resultados y la misma traza (véase `x86-replay-receipt.json`). La política tiene SHA-256 `71861697e93045619cccfc36347408b197877027de23715c9aa6cf1611808f74`.

## Capacidades

- Control de política para el juego Tug of War en la Microduck Arena: genera acciones de tracción a partir del estado de la simulación.
- Ejecución en simulación MuJoCo con ONNX Runtime, reproducible bit a bit entre ejecuciones.
- Fusión de múltiples políticas base (`base_model_relation: merge`) con búsqueda local sobre acciones finales.
- Optimización por semilla: cada combate de rating se optimiza de forma independiente sobre su propia trayectoria.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: el modelo puede someterse a los combates de rating con semillas fijas para medir su puntuación media de 169,845545 cm frente a otras entradas del ranking.
- Investigación sobre búsqueda local en políticas robóticas: sirve como ejemplo reproducible de cómo modificar un número reducido de acciones al final de una trayectoria mejora la puntuación sin reentrenar la red.
- Benchmark de fusión de políticas (*model merging*): los tags `base_model_relation: merge` y las catorce políticas base permiten estudiar el efecto de combinar redes de distintos autores sobre una misma tarea.
- Reproducción de experimentos en entornos simulados: el recibo `x86-replay-receipt.json` y el SHA-256 publicado permiten verificar la reproducibilidad en un runner Linux x86_64 con MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Docencia y divulgación sobre robótica simulada: el modelo ilustra el ciclo completo de publicación, verificación y competición en una arena abierta como la de Pollen Robotics.
- Integración en pipelines de evaluación automática: al exportarse en ONNX, puede cargarse en un script de evaluación que recorra las cinco semillas de rating y compare la puntuación media con la de referencia.

## Benchmarks y rendimiento

Los únicos resultados publicados son las puntuaciones de los cinco combates de rating (distancia en centímetros) y su media:

| Combate | Puntuación (cm) | Política de origen | Mejora de la búsqueda (cm) |
|---|---|---|---|
| Semilla 1 | 169,79110 | `alinalabaz/tug-rating-v123` (169,71912) | 0,071985 |
| Semilla 2 | 169,23400 | `jrubiosainz/tug-r806-21fea38e` (169,23400) | 0,000000 |
| Semilla 3 | 170,02033 | `alinalabaz/tug-rating-v205` (170,02033) | 0,000000 |
| Semilla 4 | 170,77109 | `alinalabaz/tug-rating-v157` (170,31189) | 0,459200 |
| Semilla 5 | 169,41121 | `alinalabaz/tug-rating-v206` (169,41016) | 0,001049 |
| **Media** | **169,845545** | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y la política se ejecuta en CPU con ONNX Runtime 1.24.4 y NumPy 2.4.1.
- GPU recomendadas: no disponible. La verificación publicada se realizó en dos procesos Linux x86_64 sobre el runner 5 de la Arena, sin mención a GPU.
- Cabe en GPU de consumo: no disponible; por el formato ONNX y el tamaño nulo del repositorio, es plausible su ejecución en CPU, pero no se documenta.
- Opciones de despliegue: ONNX Runtime 1.24.4 junto con MuJoCo 3.10.0 y NumPy 2.4.1, dentro del entorno de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación media en rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-cup9-24-71861697` | Política ONNX para Tug of War | 169,845545 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política base | 169,71912 (semilla 1) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | Política base | 170,31189 (semilla 4) | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v18-cup9` | Política de combates de copa | No disponible | No disponible | Hugging Face |

La comparación se limita a las políticas base citadas en la model card; no se dispone de datos de parámetros, contexto ni rendimiento de otras entradas de la Arena.

## Limitaciones y advertencias

- **Solo simulación**: la model card indica explícitamente "Simulation only" y "Not a controller for a real robot". No debe emplearse en robótica física.
- **Mejora marginal**: en dos de las cinco semillas la búsqueda no aporta mejora (0,000000 cm) y en otra aporta 0,001049 cm; la ganancia se concentra en la semilla 4 (0,459200 cm).
- **Alcance restringido**: la búsqueda solo actúa sobre las acciones finales de los combates de rating; las primeras 26 acciones son idénticas a las de las políticas de origen y los combates de copa usan la red de `DenRakEiw` sin modificar.
- **Licencia indeterminada**: las fuentes no declaran licencia y el autor no relicencia el trabajo de terceros; no se pidió permiso previo a los autores. Riesgo legal para uso comercial o redistribución.
- **Sesgo y alucinación**: no aplica en el sentido habitual de modelos de lenguaje, pero la política está sobreajustada a las cinco semillas de rating y a las condiciones del runner de la Arena; su generalización a otras semillas o entornos no está documentada.
- **Sin idiomas ni contexto**: no es un modelo de lenguaje; no tiene capacidades lingüísticas ni ventana de contexto.
- **Reproducibilidad dependiente del entorno**: la verificación se hizo con versiones concretas (MuJoCo 3.10.0, ONNX Runtime 1.24.4, NumPy 2.4.1); otras versiones podrían alterar los resultados.
- **Sin métricas de hardware**: no se publican requisitos de VRAM ni latencias, lo que dificulta planificar despliegues fuera del runner de la Arena.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup9-24-71861697
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Políticas base citadas:
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v18-cup9
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v157
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v20
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v205
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v206
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v21
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v22
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Recibo de reproducción: `x86-replay-receipt.json` (en el repositorio del modelo)
- Aviso de créditos y licencias: `NOTICE` (en el repositorio del modelo)
