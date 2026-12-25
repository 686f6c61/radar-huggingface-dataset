# jrubiosainz/microduck-tug-rating-r25-2066e92b

## Resumen

`microduck-tug-rating-r25-2066e92b` es una política neuronal de simulación publicada por `jrubiosainz` para la categoría Tug of War de Microduck Arena, un entorno de robótica simulado en MuJoCo. No es un modelo de lenguaje ni un controlador válido para un robot real: es una red de control entrenada para maxiimizar la distancia de arrastre en dicho campeonato, exportada en formato ONNX y compatible con la librería `microduck`.

La política es el resultado de un merge de las ramas ganadoras de una veintena de repositorios (de autores como alinalabaz, DenRakEiw, rumezhak, alexhegit o el propio jrubiosainz), al que se añade una búsqueda local sobre las acciones finales de cada combate de rating. El resultado reportado es una media de 169,005533 cm sobre cinco semillas, mejorando ligeramente las referencias previas.

Su interés ahora es acotado pero concreto: sirve como referencia reproducible de una entrada de arena con trazabilidad estricta (SHA-256 de la política, recibos de repetición, créditos de cada fuente), y muestra la mecánica de trabajo colaborativo por fusión de políticas y búsqueda local en entornos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para robótica; familia `microduck-policy`, exportada a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control, no de lenguaje) |
| Licencia | No disponible (las fuentes declaran licencia no disponible salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | `microduck` |
| Pipeline | `robotics` |
| Relacion con modelos base | `merge` sobre 15 modelos base |
| SHA-256 de la politica | `2066e92b71d3b746f2333f2d5c95df789d87297b7aac4d72a10e344ace540c31` |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, neuronas, tipo de observación o de acción). Sabemos que se trata de una política de control de la familia `microduck-policy`, consumida por el entorno Microduck Arena y empaquetada como grafo ONNX para inferencia con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y NumPy 2.4.1.

El entrenamiento combina dos procesos. Por un lado, un `merge` de las ramas de 15 modelos base: dos versiones de `microduck-tug-cup7-rocm` de jrubiosainz, varias `microduck-tug-rating-v*` de alinalabaz (`v7`, `v19`, `v20`, `v21`, `v22`), `microduck-tug-cup8`, `microduck-git-pull-force-v16-169004`, `v17-169005`, `rating-v2-169002` y `songkran-duck-tug14` de DenRakEiw, `microduck-tug-cup7-tug14-search-own` de rumezhak, `microduck-tug-rocm` de alexhegit y `microduck-tug-cup8-a66-g66-centre` del propio autor. Por otro, una búsqueda local que modifica únicamente acciones próximas al final de cada combate: se reproduce el episodio con el código de la Arena y se conserva la alteración solo si la puntuación sube. Las primeras 26 acciones de cada combate no se tocan.

Los combates de *cup* los juega la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` (de rumezhak, a su vez sobre `songkran-duck-tug14` de DenRakEiw), con un pequeño ajuste propio del autor. No se reporta información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Control de una articulación/política de arrastre en el entorno simulado Tug of War de Microduck Arena.
- Inferencia determinista en ONNX, verificada con dos procesos Linux x86_64 independientes que producen los mismos resultados y la misma traza.
- Reproducibilidad: se incluyen recibos de repetición (`x86-replay-receipt.json`) y un manifiesto de créditos (`NOTICE`) con la revisión exacta de cada fuente.
- Fusión de políticas: el modelo es un merge de 15 modelos base, lo que permite consolidar mejoras dispersas en una única política.
- Búsqueda local de acciones en la fase final del episodio, manteniendo las primeras 26 acciones intactas.
- No ofrece generación de texto, razonamiento, código, visión, audio, tool calling, agentes ni capacidades multilingües.
- No es un controlador para un robot real.

## Casos de uso

- Participación en Microduck Arena, categoría de rating: la política puntúa 169,005533 cm de media sobre cinco semillas, lo que la hace apta como entrada competitiva verificada y reproducible en el ranking.
- Reproducción de referencia en investigación: dos procesos Linux x86_64 con ONNX Runtime 1.24.4, MuJoCo 3.10.0 y NumPy 2.4.1 dan los mismos resultados y la misma traza, así que sirve como línea base para comprobar que un entorno de evaluación propio coincide con el de la Arena.
- Estudio de métodos de fusión de políticas: el caso documenta el `merge` de 15 políticas y cuantifica su aportación (la búsqueda local añade entre 0,000012 cm y 0,000036 cm sobre cada base en las semillas 1, 2 y 3).
- Análisis de búsqueda local en el horizonte de un episodio: el modelo demuestra la estrategia de alterar solo acciones tardías (con las primeras 26 fijas) y validar con repetición en el código oficial.
- Auditoría de atribución de autoría: gracias al `NOTICE` y a la tabla de créditos es posible rastrear la contribución de cada autor (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck, jrubiosainz) por semilla.
- Integración como política de ejemplo en pipelines de terceros con `microduck` y ONNX Runtime: el repositorio ocupa 0,0 GB y la exportación a ONNX evita depender del framework original de entrenamiento.
- Comparativas internas de familia: sirve como cota superior documentada frente a `microduck-tug-rating-v22`, `v21` o `v20` en la misma tarea, con puntuaciones por semilla publicadas.

## Benchmarks y rendimiento

Resultados de la Arena sobre las cinco semillas de rating (puntuación en centímetros, mayor es mejor):

| Semilla | Resultado (cm) | Punto de partida y contribución de la búsqueda |
|---|---|---|
| 1 | 169,05406 | Base: `git-pull-force-v17-169005` de DenRakEiw (169,05403 cm), construido sobre `tug-rating-v20` de alinalabaz; suma 0,000036 cm |
| 2 | 169,12663 | Base: `tug-cup8-a66-g66-centre` del autor (169,12659 cm); suma 0,000036 cm |
| 3 | 168,82328 | Base: combate de `tug-rating-v21` de alinalabaz (168,82327 cm), sobre `git-pull-force-v16-169004` de DenRakEiw; suma 0,000012 cm |
| 4 | 169,46693 | Base: `tug-cup8-a66-g66-centre` del autor (169,46693 cm); sin cambios |
| 5 | 168,55677 | Base: `tug-cup8` de alinalabaz (168,55677 cm), sobre `git-pull-force-rating-v2-169002` de DenRakEiw; sin cambios |
| **Media** | **169,005533** | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, pero no se detalla el tamaño del grafo ONNX ni de las capas.
- GPU recomendadas: no disponibles; la validación de referencia se hizo en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño reportado (0,0 GB) es plausible ejecutar en CPU o GPU de gama baja, pero no hay datos confirmados.
- Opciones de despliegue: `microduck` (librería declarada) y ONNX Runtime 1.24.4; el entorno de simulación usa MuJoCo 3.10.0 con NumPy 2.4.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se reporta que dos procesos x86_64 independientes en el runner 5 produjeron las mismas cinco puntuaciones y la misma traza.

## Comparativa con modelos similares

Todos los comparables pertenecen a la misma familia Microduck y a la misma tarea de Tug of War. Los datos de arquitectura y parámetros no están disponibles para ninguno.

| Modelo | Fuente | Resultado de referencia | Relación con esta ficha | Licencia |
|---|---|---|---|---|
| `microduck-tug-rating-r25-2066e92b` (esta ficha) | jrubiosainz | 169,005533 cm (media de 5 semillas) | — | No disponible |
| `microduck-tug-cup8-a66-g66-centre` | jrubiosainz | Semillas 2 y 4 base: 169,12659 y 169,46693 cm | Modelo base del propio autor; usado además en los combates de cup | No disponible |
| `microduck-tug-rating-v21` | alinalabaz | Semilla 3 base: 168,82327 cm | Modelo base; sobre `git-pull-force-v16-169004` | No disponible |
| `microduck-tug-rating-v20` | alinalabaz | Semilla 1 base (vía DenRakEiw): 169,05403 cm | Modelo base | No disponible |

No se ha identificado en la información disponible ningún modelo comparable fuera de la familia Microduck.

## Limitaciones y advertencias

- Es una política de simulación: la propia model card indica explícitamente que no es un controlador para un robot real. Cualquier despliegue físico requeriría un trabajo de transferencia no documentado.
- Licencia no disponible: las fuentes declaran licencia no disponible salvo alexhegit, cuyo material es Apache-2.0 y cuya licencia se incluye en el repositorio. El resto no se relicencia; el autor señala que no se pidió permiso y pide abrir una discusión si alguien objetara. Para uso comercial o redistribución hay que verificar caso por caso.
- Alcance de la optimización: la búsqueda local solo toca unas pocas acciones cerca del final de cada episodio, con las primeras 26 fijas; las mejoras reportadas son de entre 0,000012 cm y 0,000036 cm, es decir, del orden de la milésima de milímetro.
- El resultado de las semillas 4 y 5 es idéntico al de la base, sin mejora atribuible.
- Las puntuaciones corresponden a cinco semillas y un solo tipo de combate; las máquinas (cup) se juegan con otra red (`tug-cup8-a66-g66-centre`), por lo que la cobertura experimental es limitada.
- Riesgo de sobreajuste al entorno de la Arena: la validación se hace con el código oficial y la versión concreta del runner 5 (ONNX Runtime 1.24.4, MuJoCo 3.10.0, NumPy 2.4.1); versiones distintas pueden alterar los resultados.
- No se documentan sesgos, riesgos de alucinación ni limitaciones lingüísticas porque el modelo no procesa lenguaje.
- Idiomas: no disponibles; no aplica.
- No hay datos de parámetros, arquitectura interna ni requisitos de memoria, lo que dificulta estimar costes de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-rating-r25-2066e92b
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados en la model card:
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v7
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v19
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v20
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v21
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v22
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Recibos y créditos incluidos en el repositorio: `x86-replay-receipt.json`, `NOTICE`
