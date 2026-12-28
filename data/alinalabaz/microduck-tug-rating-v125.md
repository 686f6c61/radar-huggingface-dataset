# alinalabaz/microduck-tug-rating-v125

## Resumen

`microduck-tug-rating-v125` es una política entrenada por el usuario alinalabaz para la prueba de Tug of War de la Microduck Arena, un entorno de simulación de robótica vinculado al ecosistema de Pollen Robotics. El modelo no es un modelo de lenguaje: es una política de control que produce acciones a partir de observaciones del simulador, con el objetivo de arrastrar un objeto (el "duck") la mayor distancia posible en centímetros.

La ficha corresponde a un "rating refresh" del 28 de diciembre de 2026. El autor lo describe explícitamente como un remix: los combates de rating con semillas 1 y 5 parten de `jrubiosainz/microduck-tug-r783 search remix`, y la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v124`. La puntuación de rating declarada es de 169,326780 cm, frente a 169,323637 cm de `tug-rating-v124` y 169,326776 cm de la entrada líder de jrubiosainz en el momento de la construcción.

Su relevancia es acotada: sirve como entrada de ranking en la arena y como referencia de linaje de un proceso de búsqueda evolutiva distribuida entre varios autores. La model card advierte de forma explícita que es solo para simulación y que no es un controlador para un robot real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de política para la librería `microduck`, con capas finales reajustadas por RL según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (tarea de robótica, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según las etiquetas del repositorio) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna: describe el modelo como una red de política (`microduck-policy`) para la tarea Tug of War de la Microduck Arena, empaquetada en ONNX y consumida mediante la librería `microduck`. Sí detalla el proceso de entrenamiento: en los combates de copa, la política se obtiene mediante reinforcement learning contra el campo de competidores de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada.

El linaje declarado es masivo: más de cien entradas `base_model` con relación `merge`, que combinan los repositorios de `jrubiosainz` (serie `microduck-tug-r*`, hasta `r783`), los de `DenRakEiw` (serie `microduck-git-pull-force-v17*` y `microduck-songkran-duck-tug14`) y `rumezhak/microduck-tug-cup7-tug14-search-own`. El autor indica que el Hub limita a 100 las entradas `base_model`, por lo que la lista del encabezado conserva el linaje de la red, los repositorios nombrados en el texto y los pasos más recientes de la cadena de combates. Los cinco combates de rating parten de combates publicados por jrubiosainz y se han mejorado alternativamente por la búsqueda local del autor y por la de DenRakEiw; la ganancia de la búsqueda propia sobre esa base está entre 0,00000 y 0,0003 cm.

## Capacidades

- Control de política para la tarea Tug of War del simulador Microduck Arena.
- Producción de acciones en el entorno simulado; no genera texto ni procesa lenguaje natural.
- Ejecución de combates de copa ("cup bouts") con el comportamiento idéntico al de `tug-rating-v124`.
- Participación en combates de rating con las semillas 1 y 5 partiendo del remix `tug-r783 search remix`.
- Exportación en ONNX para su carga mediante la librería `microduck`.
- Sin soporte declarado de tool calling, agentes, multilingüismo, visión ni audio.

## Casos de uso

- Ranking en la Microduck Arena: presentar esta entrada como candidata en la tabla de Tug of War para comparar su rating (169,326780 cm) con el de `tug-rating-v124` (169,323637 cm) y con el líder de jrubiosainz (169,326776 cm).
- Reproducción de combates de copa: cargar el checkpoint en el simulador para verificar que reproduce el comportamiento de `tug-rating-v124`, útil como control de regresión de la cadena de remixes.
- Investigación en búsqueda evolutiva distribuida: el linaje de más de cien entradas `base_model` documenta un proceso colaborativo entre autores, y sirve para estudiar cómo se acumulan ganancias mínimas (0,00000 a 0,0003 cm) a lo largo de una cadena de fusiones.
- Punto de partida para fusión de políticas: al exponer los pesos en ONNX y declarar la relación `merge`, el repositorio se puede usar como base para nuevas mezclas o reajustes de capa final, igual que el autor hizo con `tug-cup7-tug14-search-own`.
- Evaluación comparativa de políticas de control: medir la distancia de arrastre en el simulador frente a las entradas de la serie `microduck-tug-r*` de jrubiosainz.
- Docencia sobre RL aplicado a robótica simulada: el caso ilustra un ciclo completo de fine-tuning por reinforcement learning contra un campo de oponentes fijo, con artefactos reproducibles en el Hub.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). El único dato de rendimiento es la métrica propia de la tarea, el rating en centímetros:

| Entrada | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v125` | 169,326780 |
| `alinalabaz/microduck-tug-rating-v124` | 169,323637 |
| `jrubiosainz/microduck-tug-r783 search remix` (líder al construir) | 169,326776 |

Las diferencias entre entradas son del orden de milésimas de centímetro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño, pero la model card no da cifras.
- GPU recomendadas: no disponibles.
- Cabeza en GPU de consumo: no confirmado; por el tamaño del repositorio (0,0 GB) y el formato ONNX, es plausible la ejecución en CPU, pero no está declarado.
- Opciones de despliegue: carga mediante la librería `microduck` con pesos ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rating (cm) | Relación | Licencia |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v125` | 169,326780 | remix / merge | no disponible |
| `alinalabaz/microduck-tug-rating-v124` | 169,323637 | versión previa | no disponible |
| `jrubiosainz/microduck-tug-r783` (search remix) | 169,326776 | líder al construir | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | base del entrenamiento RL por copa | no disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | base de la cadena | no disponible |

El resto de parámetros comparables (tamaño, contexto, arquitectura) no está disponible para ninguna de las entradas.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial queda sin garantías jurídicas.
- Idiomas no disponibles: no procede, al no ser un modelo de lenguaje.
- Sin información de arquitectura, número de parámetros ni cuantizaciones: no es posible estimar requisitos de cómputo a partir de la ficha.
- La diferencia de rendimiento frente a la versión anterior y frente al líder es de milésimas de centímetro, dentro del ruido de la métrica; no debe interpretarse como una mejora sustancial.
- El comportamiento en combates de copa es idéntico al de `tug-rating-v124`; la entrada solo cambia el punto de partida de dos combates de rating (semillas 1 y 5).
- El linaje de `base_model` está truncado por el límite de 100 entradas del Hub; la trazabilidad completa depende de las fichas anteriores del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v125
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base del entrenamiento RL por copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de la cadena: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada previa del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v124
