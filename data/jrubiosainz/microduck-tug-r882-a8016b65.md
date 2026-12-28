# jrubiosainz/microduck-tug-r882-a8016b65

## Resumen

`microduck-tug-r882-a8016b65` es una política de control para robótica simulada publicada por jrubiosainz en el ecosistema Microduck, orientada a la prueba "Tug of War" de la Microduck Arena (Pollen Robotics). No es un modelo de lenguaje ni un controlador para un robot real: la propia model card indica explícitamente "Simulation only" y "Not a controller for a real robot". Se distribuye en formato ONNX y se ejecuta con la librería `microduck` sobre MuJoCo y ONNX Runtime.

El modelo es un *merge* y remezcla de 20 políticas publicadas por distintos autores (alinalabaz, jrubiosainz, DenRakEiw, rumezhak, alexhegit), combinado con una búsqueda propia de jrubiosainz sobre los últimos pasos de cada combate de rating. La model card reporta una media de 169,639204 cm en cinco combates de rating, con incrementos marginales respecto a las políticas de origen en tres de los cinco seeds.

Es relevante dentro de la competición Microduck Arena como entradas de "rating" optimizadas localmente (búsqueda de acciones tras los primeros 26 pasos), pero no aporta información útil fuera de ese entorno: no hay pesos de lenguaje, no hay contexto de texto y el repositorio ocupa 0,0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control en red neuronal (arquitectura interna no disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de contexto de texto; la arena usa horizontes de combate, sin cifra publicada) |
| Tipos de cuantización | No disponible (se distribuye ONNX; la model card no detalla precisiones) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible (los fuentes declaran "no licence"; el texto Apache-2.0 de alexhegit se incluye en el repo) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se detalla la arquitectura de la política: la model card solo informa del formato ONNX, del pipeline `robotics` y de la etiqueta `microduck-policy`. Se trata de una política de control de un agente en simulación, entrenada por el procedimiento de la Microduck Arena (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1), sin información pública sobre número de capas, dimensiones de capa, función de recompensa ni número de pasos de entrenamiento.

El proceso de construcción es un *model soup* (merge) de 20 modelos base, combinado con una búsqueda local de acciones. Según la model card, "cada combate de rating parte del mejor combate publicado para ese seed" y la búsqueda "cambia unas pocas acciones cerca del final de un combate, lo reproduce con el código propio de la Arena y conserva el cambio cuando obtiene una puntuación mayor". Las primeras 26 acciones de cada combate no se modifican. Para todos los combates que no son de rating (incluidos los de copa) se usa la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Control de agente en el escenario "Tug of War" de la Microduck Arena (simulación exclusivamente).
- Política de rating optimizada por seed: puntuaciones de 169,71931 cm (seed 1), 169,23400 cm (seed 2), 169,62708 cm (seed 3), 170,29390 cm (seed 4) y 169,32173 cm (seed 5); media de 169,639204 cm.
- Ejecución verificada de forma reproducible: dos procesos Linux x86_64 independientes en el runner 5 de la Arena dieron los mismos cinco resultados y la misma traza (recibo en `x86-replay-receipt.json`).
- Política de rating emparejada con la red de copa del modelo `microduck-tug-cup8-a66-g66-centre` para la totalidad de combates de copa.
- Integridad identificable por SHA-256 de la política: `a8016b65842da68eec09d1b0e710df38d884438e147a2780a3c87a2e081d8a50`.
- Sin capacidades de texto, razonamiento lingüístico, visión, audio, tool calling ni razonamiento multi-paso más allá de la ejecución paso a paso de la política.

## Casos de uso

- Participación en la competición Microduck Arena (categoría Tug of War): el modelo se sube como entrada de rating y se evalúa con el código oficial de la Arena para obtener la distancia en centímetros en cada seed.
- Referencia reproducible en benchmarks de políticas de robótica simulada: el recibo `x86-replay-receipt.json` y el SHA-256 permiten auditar exactamente qué política produjo qué puntuación.
- Punto de partida para búsquedas locales de acciones: la model card documenta la receta (búsqueda sobre los últimos pasos, validación con el replay de la Arena, conservación si la puntuación mejora), reutilizable por otros autores.
- Estudio de *merging* de políticas de control: al combinar 20 entradas de distintos autores, sirve como caso de análisis del efecto de un model soup en tareas de control continuo de corto horizonte.
- Depuración de pipelines MuJoCo + ONNX Runtime: al ejecutarse por dos procesos separados y dar trazas idénticas, es útil como caso de prueba determinista de entorno de evaluación.
- Base para una transferencia futura a entornos más realistas: el propio repo advierte que no es un controlador real, pero el formato ONNX y la cadena de créditos permiten trazar su procedencia si se decide adaptarlo.

## Benchmarks y rendimiento

| Combate de rating | Resultado (cm) | Punto de partida | Incremento de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912) | +0,000197 |
| Seed 2 | 169,23400 | `alinalabaz/tug-rating-v66` (169,13251) | +0,101489 |
| Seed 3 | 169,62708 | `alinalabaz/tug-rating-v88` (168,93774) | +0,689334 |
| Seed 4 | 170,29390 | `jrubiosainz/tug-r856-4beb07eb` (170,29390) | sin cambios |
| Seed 5 | 169,32173 | `alinalabaz/tug-rating-v136` (169,32173) | sin cambios |
| Media | 169,639204 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este modelo; la model card no incluye más métricas de la Arena que las anteriores).

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único ONNX de política, pero la model card no publica tamaño del fichero ni número de parámetros.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo?: no confirmado por la documentación; por el tamaño global del repo (0,0 GB) es de esperar que quepa en cualquier GPU de consumo e incluso en CPU, pero no hay dato publicado.
- Despliegue: la model card cita ONNX Runtime 1.24.4, MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64 (runner 5 de la Arena); no menciona vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rama | Resultado publicado | Licencia | Observaciones |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r882-a8016b65` | Tug of War (rating) | Media 169,639204 cm | No disponible (fuentes sin licencia; Apache-2.0 de alexhegit incluida) | Merge de 20 políticas + búsqueda local |
| `alinalabaz/microduck-tug-rating-v123` | Tug of War (rating) | 169,71912 cm (seed 1) | No disponible | Fuente del seed 1 del modelo |
| `alinalabaz/microduck-tug-rating-v88` | Tug of War (rating) | 168,93774 cm (seed 3) | No disponible | Fuente del seed 3 del modelo |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Tug of War (copa) | No disponible | No disponible | Red de copa usada por este modelo |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Tug of War (copa) | No disponible | No disponible | Base de la cadena de fine-tuning |

La comparativa es homogénea en el sentido de que todas las entradas pertenecen a la misma arena y tipo de torneo; no se han publicado tablas comparativas de parámetros ni de latencia entre estas políticas.

## Limitaciones y advertencias

- Uso restringido a simulación: la model card indica explícitamente "Simulation only" y "Not a controller for a real robot".
- Licencias poco claras: los modelos de origen (alinalabaz, DenRakEiw, rumezhak, GinDuck) y alexhegit declaran ausencia de licencia o bien licencia Apache-2.0 en el caso de alexhegit; según la model card, este repositorio no relicencia el trabajo ajeno y "no se pidió permiso a los autores antes de publicar esta entrada".
- No hay información de sesgos, riesgo de alucinación ni comportamiento fuera de la Arena; no procede evaluarlo con métricas lingüísticas.
- El modelo no es un LLM: no hay ventana de contexto de texto, ni idiomas, ni cuantizaciones publicadas.
- La ganancia de la búsqueda local sobre la mejor política pública es muy pequeña en la mayoría de los seeds (0,000197 cm en el seed 1; 0,101489 cm en el seed 2; 0,689334 cm en el seed 3), y nula en los seeds 4 y 5; conviene no sobreinterpretar la mejora.
- Las puntuaciones dependen del runner y del software exactos (MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios de versión pueden alterar el replay.
- Los cambios de la búsqueda conciernen únicamente a los pasos posteriores al 26 de cada combate: el comportamiento inicial está congelado por diseño.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; el soporte de la comunidad no está establecido.

## Enlaces

- Página en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r882-a8016b65
- Modelo base principal (copa): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la cadena de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente del seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente del seed 4: https://huggingface.co/jrubiosainz/microduck-tug-r856-4beb07eb
