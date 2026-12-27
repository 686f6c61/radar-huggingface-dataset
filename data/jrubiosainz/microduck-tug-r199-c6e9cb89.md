# jrubiosainz/microduck-tug-r199-c6e9cb89

## Resumen

`microduck-tug-r199-c6e9cb89` es una política de control entrenada para la competición Tug of War de la Microduck Arena, una arena de simulación robótica impulsada por MuJoCo y publicada por Pollen Robotics en Hugging Face Spaces. El repositorio lo mantiene el usuario `jrubiosainz` y expone un modelo en formato ONNX pensado únicamente para su ejecución en el simulador: la propia model card advierte explícitamente de que no es un controlador para un robot real.

El modelo es un *remix* por fusión (*merge*) de veinte políticas publicadas por varios autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Combina los mejores episodios (*bouts*) publicados para cinco semillas de competición y aplica encima una búsqueda propia de ajuste de acciones en la parte final de cada episodio, conservando intactas las primeras 26 acciones.

La relevancia es acotada al ecosistema Microduck: sirve como entrada de leaderboard y como referencia reproducible de optimización por búsqueda local sobre políticas ONNX, verificada con dos ejecuciones independientes en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). El promedio de puntuación declarado es de 169,009835 cm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control (no se detalla arquitectura de red en la model card); librería `microduck`, pipeline `robotics` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia; solo el trabajo de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, dimensión de observaciones o acciones, número de parámetros). Lo que sí documenta es el procedimiento de construcción: el modelo resulta de una operación `merge` sobre veinte modelos base, entre ellos `alinalabaz/microduck-tug-rating-v58`, `DenRakEiw/microduck-git-pull-force-v17zj-169009`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `alexhegit/microduck-tug-rocm` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`.

El entrenamiento posterior consiste en una búsqueda local sobre las acciones finales de cada episodio: se parte del mejor *bout* publicado para cada semilla, se modifican unas pocas acciones cerca del final, se reproduce el episodio con el código propio de la Arena y se conserva el cambio solo si la puntuación mejora. Las 26 primeras acciones de cada *bout* no se tocan. Los *bouts* de copa(*cup bouts*) se resuelven con la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez encadena ajustes de alinalabaz, rumezhak y DenRakEiw.

## Capacidades

- Control de política para la tarea Tug of War de la Microduck Arena en simulación.
- Reproducción determinista verificada: dos procesos Linux x86_64 independientes produjeron los mismos cinco resultados y la misma traza (`x86-replay-receipt.json`).
- Optimización por búsqueda local guiada por la métrica de la Arena (centímetros de distancia en cada *bout*).
- Ejecución en ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1.
- Soporte de las cinco semillas de competición de la Arena de Tug of War.
- Integración como entrada en el leaderboard de la Microduck Arena.
- No dispone de capacidades lingüísticas, de razonamiento simbólico, de visión ni de *tool calling*: es una política numérica de control.

## Casos de uso

- Evaluación en la Microduck Arena: el modelo se registra como entrada del leaderboard de Tug of War y se puntúa automáticamente contra las políticas rivales; sus cinco resultados por semilla están documentados, lo que facilita comparaciones reproducibles.
- Reproducción de experimentos de *merging* de políticas: los tags `base_model` y `base_model_relation: merge` permiten auditar qué políticas aportaron cada *bout* y qué añadió la búsqueda propia, útil para estudiar técnicas de combinación de políticas en robótica simulada.
- Validación de un pipeline de búsqueda local de acciones: el modelo sirve como referencia de un método sencillo (mutación de acciones finales + re-evaluación en el simulador) que se puede portar a otras tareas de la Arena.
- Verificación de reproducibilidad en simulación: al incluir el SHA-256 de la política (`c6e9cb89…106f5b`) y un recibo de repetición en dos procesos, es útil como caso práctico de auditoría de resultados en MuJoCo + ONNX Runtime.
- Estudio de efectos de licencias en modelos derivados: el repositorio documenta explícitamente qué fuentes no tienen licencia declarada y cómo se gestiona la atribución, lo que lo convierte en un ejemplo realista de problemas legales en *merges* de modelos.
- Benchmark de rendimiento de inferencia ONNX en entornos ligeros: al ser una política de pequeño tamaño ejecutada con ONNX Runtime, permite medir latencia de paso en CPU x86_64 con MuJoCo, un escenario habitual de experimentación en laboratorio.

## Benchmarks y rendimiento

Resultados declarados en la model card para las cinco semillas de la Arena de Tug of War (el score es una distancia en centímetros; mayor es mejor):

| Bout | Puntuación (cm) | Origen del *bout* | Mejora atribuida a la búsqueda propia |
|---|---|---|---|
| Seed 1 | 169,07101 | `alinalabaz/tug-rating-v58` (169,07101 cm) | mismo score; 48 valores de acción ajustados |
| Seed 2 | 169,12693 | `DenRakEiw/git-pull-force-v17zj-169009` (169,12692 cm) | +0,000012 cm |
| Seed 3 | 168,82381 | `alinalabaz/tug-rating-v23` (168,82331 cm) | +0,000495 cm |
| Seed 4 | 169,46942 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935 cm) | +0,000066 cm |
| Seed 5 | 168,55801 | `alinalabaz/tug-rating-v49` (168,55801 cm) | +0,000006 cm |
| **Media** | **169,009835** | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a una política de control robótico.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB, por lo que el peso del artefacto ONNX no está publicado.
- GPU recomendadas: no disponible. La model card documenta la ejecución en Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0; no especifica aceleración GPU.
- Cabe en GPU de consumo: no confirmado; dado el tamaño del repositorio (0,0 GB), es plausible ejecutarlo en CPU, pero no hay datos que lo respalden.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 (el único entorno documentado). La integración se realiza a través de la Microduck Arena de Hugging Face Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r199-c6e9cb89` | Política ONNX, *merge* + búsqueda local | 169,009835 cm (media de 5 semillas) | No disponible | Hugging Face, ONNX |
| `alinalabaz/microduck-tug-rating-v58` | Política base, fuente del *bout* de Seed 1 | 169,07101 cm en Seed 1 | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política base, fuente del *bout* de Seed 4 | 169,46935 cm en Seed 4 | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base de la cadena de *cup bouts* | no disponible | No disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política base | no disponible | Apache-2.0 | Hugging Face |

Las últimas cuatro son modelos base del *merge*, por lo que la comparación no es entre alternativas independientes sino entre la política final y sus componentes.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo es solo de simulación y que no es un controlador para un robot real.
- Se desconoce la arquitectura y el número de parámetros; sin esa información no es posible dimensionar su complejidad ni reproducir la red desde cero.
- Las primeras 26 acciones de cada *bout* no se modificaron por el autor; las mejoras propias son marginales en cuatro de las cinco semillas (entre 0,000006 y 0,000495 cm).
- La licencia no está declarada. Los modelos base de alinalabaz, DenRakEiw y rumezhak no tienen licencia publicada; solo el trabajo de alexhegit es Apache-2.0 y se incluye su texto. El autor indica que no pidió permiso previo a esos autores y que abrirá una discusión si alguno objeta, lo que constituye un riesgo de uso comercial o de redistribución.
- Al ser un *merge* de veinte políticas de distinta procedencia, la trazabilidad completa depende de cada model card base y de `NOTICE`/`x86-replay-receipt.json`, no del repositorio en sí.
- No tiene capacidades de lenguaje, visión ni interacción con usuarios; cualquier aplicación fuera de la Microduck Arena no está soportada.
- No hay datos de latencia, throughput o requisitos de memoria, por lo que no se puede garantizar su comportamiento en producción fuera del entorno documentado.
- Riesgo de sobreajuste a las cinco semillas evaluadas: la búsqueda local optimiza directamente la métrica de cada semilla, y no se han publicado resultados en semillas nuevas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r199-c6e9cb89
- Microduck Arena (Hugging Face Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado (`alinalabaz/microduck-tug-rating-v58`): https://huggingface.co/alinalabaz/microduck-tug-rating-v58
- Modelo base destacado (`alinalabaz/microduck-tug-rating-v23`): https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base destacado (`DenRakEiw/microduck-git-pull-force-v17zj-169009`): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zj-169009
- Modelo base destacado (`DenRakEiw/microduck-git-pull-force-v17zm-169009`): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Modelo base destacado (`alinalabaz/microduck-tug-rating-v49`): https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Modelo base de la cadena de copa (`jrubiosainz/microduck-tug-cup8-a66-g66-centre`): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base (`rumezhak/microduck-tug-cup7-tug14-search-own`): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base con licencia Apache-2.0 (`alexhegit/microduck-tug-rocm`): https://huggingface.co/alexhegit/microduck-tug-rocm
- Documentación de la biblioteca `microduck`: no disponible en la información proporcionada.
- Paper o blog técnico del modelo: no disponible.
