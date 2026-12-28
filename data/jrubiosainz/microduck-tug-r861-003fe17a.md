# jrubiosainz/microduck-tug-r861-003fe17a

## Resumen

`jrubiosainz/microduck-tug-r861-003fe17a` es una política para el entorno de simulación Microduck Arena, concretamente para la prueba Tug of War. El modelo pertenece al ecosistema de robótica simulada de Microduck, se distribuye en formato ONNX y declara una huella SHA-256 concreta (`003fe17a...4ef37a`). No es un modelo pensado para charla ni para robótica real: la propia model card lo presenta explícitamente como "simulation only" y no una controladora para un robot físico.

El modelo es un remix construido por fusión de 20 políticas base publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y jrubiosainz). La contribución propia se centra en una búsqueda sobre las cinco rondas de rating (seeds 1 a 5), que modifica unas pocas acciones cerca del final de cada ronda y conserva el cambio solo si mejora la puntuación re-ejecutada con el código de la Arena. En el resto del campeonato, cada ronda es jugada por la red de `microduck-tug-cup8-a66-g66-centre`.

La relevancia de este modelo es acotada: sirve como entrada pública para la Microduck Arena y como ejemplo de método de búsqueda sobre políticas ya entrenadas. No reporta datos de parámetros, contexto ni arquitectura, y el repositorio ocupa 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (las fuentes declaran distintas licencias; alexhegit Apache-2.0, resto sin licencia) |
| Formato de pesos | ONNX (librería `microduck`; SHA-256 del policy `003fe17a98eadf0c480a6f40e54f30a9f7879d71deb4f9abedb6f1c01c4ef37a`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna (tipo de red, número de capas, dimensión de activaciones o mecanismo de atención). El modelo se etiqueta como `microduck-policy` y `microduck-arena` dentro del pipeline `robotics`, se ejecuta sobre ONNX Runtime y está destinado a la simulación de Tug of War en MuJoCo (la evidencia del autor usa MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en numpy 2.4.1, Linux x86_64).

El entrenamiento no es un entrenamiento clásico desde cero: es un remix por fusión de 20 políticas base combinadas con una búsqueda de acciones puntuales. Cada ronda de rating parte de la mejor ronda publicada para ese seed; la contribución del autor modifica las últimas acciones de la ronda y solo conserva el cambio si la puntuación re-evaluada en el código de la Arena mejora. Las primeras 26 acciones de cada ronda quedan fijas. Los resultados reportados (centímetros de la prueba de Tug of War) son: seed 1: 169.71931 (desde `tug-rating-v123`, +0.000191); seed 2: 169.23400 (desde `tug-rating-v66`, +0.101489); seed 3: 169.62672 (desde `tug-rating-v88`, +0.688976); seed 4: 170.29476 (desde `tug-rating-v116`, +0.820208); seed 5: 169.32170 (desde `tug-rating-v133`, sin cambios), con media 169.639295 cm. Se verificó que dos procesos separados de Linux x86_64 con el runner 5 de la Arena arrojaron los mismos cinco resultados y la misma traza (archivo `x86-replay-receipt.json`).

## Capacidades

- Política de control para la tarea Tug of War en la Microduck Arena (simulación en MuJoCo).
- Ejecución reproducible en CPU x86_64 mediante ONNX Runtime 1.24.4 con numpy 2.4.1 (condiciones verificadas por el autor).
- Reproducción determinista documentada: dos procesos separados producen los mismos resultados y la misma traza.
- Búsqueda y refinamiento de acciones finales sobre rondas ya publicadas por otros autores.
- No soporta tool calling, function calling, agentes ni multi-step reasoning.
- No dispone de capacidades de visión, audio, matemáticas, generación de texto ni multilingües.
- No interviene sobre un robot real: solo simulación.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: se usa como entrada de referencia para las cinco rondas de rating (seeds 1 a 5), con resultados reproducibles y trazables.
- Investigación en búsqueda de políticas: sirve de ejemplo práctico de refinamiento local de acciones a partir de políticas ya publicadas, comparando métricas antes y después.
- Replicación de experimentos en CPU: al ser ONNX y ejecutable con numpy y ONNX Runtime, se puede re-ejecutar en máquinas x86_64 sin GPU, según el procedimiento del autor.
- Control de políticas en entornos MuJoCo 3.10.0: puede integrarse como agente en simulaciones de la Arena que implementen la misma interfaz `microduck-policy`.
- Integración en benchmarks comunitarios: el modelo tiene un SHA-256 de policy bien definido, lo que permite trazabilidad en comparaciones de terceros.
- Inspección de fusiones (merges) de modelos pequeños: sus metadatos de `base_model` y `base_model_relation: merge` documentan un caso real de fusión de 20 fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). La única métrica disponible es la puntuación de las rondas de rating de Tug of War en la Microduck Arena:

| Rating bout | Puntuacion (cm) | Fuente base | Mejora anadida |
|---|---|---|---|
| Seed 1 | 169.71931 | alinalabaz/tug-rating-v123 (169.71912) | +0.000191 |
| Seed 2 | 169.23400 | alinalabaz/tug-rating-v66 (169.13251) | +0.101489 |
| Seed 3 | 169.62672 | alinalabaz/tug-rating-v88 (168.93774) | +0.688976 |
| Seed 4 | 170.29476 | alinalabaz/tug-rating-v116 (169.47455) | +0.820208 |
| Seed 5 | 169.32170 | alinalabaz/tug-rating-v133 (169.32170) | sin cambios |
| Media | 169.639295 | — | — |

## Requisitos de hardware

- No se han publicado requisitos de VRAM ni de hardware específicos.
- El formato es ONNX y la evidencia del autor procede de CPU Linux x86_64 con MuJoCo 3.10.0, ONNX Runtime 1.24.4 y numpy 2.4.1, por lo que la inferencia documentada es en CPU.
- No requiere GPU para la reproducción verificada.
- Opciones de despliegue: ONNX Runtime; el resto de infraestructura (vLLM, llama.cpp, Ollama, TGI) no aplica a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Los modelos comparables son las políticas base de las que deriva:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-tug-r861-003fe17a | Política ONNX para Tug of War | no disponible | no disponible | no disponible | Pública |
| alinalabaz/microduck-tug-rating-v123 | Política base | no disponible | no disponible | sin declarar | Pública |
| DenRakEiw/microduck-songkran-duck-tug14 | Política base | no disponible | no disponible | sin declarar | Pública |
| alexhegit/microduck-tug-rocm | Política base | no disponible | no disponible | Apache-2.0 | Pública |

La diferencia principal respecto a sus bases es la búsqueda local sobre las acciones finales de cinco rondas, con ganancias de hasta 0.820208 cm en seed 4.

## Limitaciones y advertencias

- Uso exclusivo en simulación: no es un controlador válido para un robot real, según la propia model card.
- Sin licencia declarada: el modelo principal figura como "no disponible"; además, las fuentes de fusión en su mayoría no declaran licencia (solo alexhegit es Apache-2.0), y el autor indica que no pidió permiso previo a los autores.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el riesgo es de sobreajuste a las métricas de la Arena y de invalidación si el código de la Arena cambia.
- Reproducibilidad condicionada: los resultados se verificaron en una configuración concreta (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); no hay garantía en otras versiones.
- Reinicio de rondas: las primeras 26 acciones de cada ronda no se han optimizado; la mejora solo afecta al tramo final.
- El repositorio tiene tamaño 0.0 GB y 0 descargas/0 likes en el momento de la consulta, lo que limita el respaldo comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r861-003fe17a
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes de fusión (ejemplos):
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v88
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v116
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v133
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
