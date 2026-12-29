# alinalabaz/microduck-tug-rating-v183

## Resumen

`microduck-tug-rating-v183` es una política neuronal para el simulador de Tug of War de la Microduck Arena, un entorno de competición de robótica publicado por Pollen Robotics en Hugging Face Spaces. Lo desarrolla el usuario `alinalabaz` y se distribuye con la librería `microduck` en formato ONNX, con `pipeline_tag: robotics`. No es un modelo de lenguaje: es un controlador entrenado por refuerzo que produce acciones de tracción en un simulador, y el propio autor advierte explícitamente de que no debe usarse como controlador de un robot real.

El modelo es un "remix" de una entrada anterior (`tug-rating-v182`): la red subyacente es idéntica, y solo cambian las "rating tapes" (los registros de los combates de evaluación) empleados para calcular la puntuación de rating. Su linaje parte de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14`, y sobre esa base el autor aplicó siete rondas consecutivas de ajuste por refuerzo contra el campo de la copa, más búsqueda local sobre los combates publicados por `jrubiosainz`. El interés de esta ficha es documentar un caso de modelo de robótica sim-a-sim con licencia no declarada y metadatos mínimos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal; arquitectura de red no especificada en la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica: política de control, no modelo de secuencia) |
| Tipos de cuantización | No disponible (pesos en ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Relación con modelos base | `merge` sobre 100 repositorios listados en `base_model` |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-28 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red (número de capas, tipo de capa, dimensión de las observaciones o de las acciones). Lo que sí documenta es el proceso de entrenamiento: la política se ajustó por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por `rumezhak`. Sobre esa red se aplicó búsqueda local sobre los registros de combate ("rating tapes") publicados por `jrubiosainz` y por `DenRakEiw`, con ganancias declaradas de entre 0,00000 y 0,0005 cm por combate.

El cambio respecto a `tug-rating-v182` es únicamente en las rating tapes: la red es la misma "respuesta por respuesta", de modo que en un combate de copa este archivo se comporta exactamente igual que su predecesor. El autor indica que el límite de 100 entradas `base_model` de Hugging Face le obliga a conservar en la cabecera solo el linaje de la red, los repositorios nombrados en el texto y los pasos más recientes de la cadena de combates, remitiendo a fichas anteriores para los pasos antiguos. No se documenta número de tokens, composición de dataset ni uso de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Generación de acciones de control para el simulador Tug of War de la Microduck Arena.
- Evaluación mediante "rating tapes": combates registrados que producen una puntuación en centímetros (169,724672 cm en esta versión).
- Participación en combates de copa contra el campo de políticas de la arena.
- Compatibilidad con el formato ONNX y la librería `microduck`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe.
- No incluye modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: el modelo se carga como entrada de la arena y se enfrenta a otras políticas en combates simulados para obtener una puntuación de rating comparable entre entradas.
- Reproducción de resultados de investigación en robótica sim-a-sim: al ser un remix con la misma red que `tug-rating-v182`, permite reproducir exactamente el comportamiento de esa entrada cambiando solo los registros de evaluación.
- Línea base para búsqueda local sobre rating tapes: el autor documenta ganancias de 0,00000 a 0,0005 cm por combate, lo que sirve como referencia para medir el efecto de refinar los registros de evaluación sin tocar la red.
- Estudio de linajes de modelos por fusión: la ficha lista 100 repositorios base con relación `merge`, lo que permite analizar cadenas de derivación y remezclas en un entorno de competición.
- Docencia sobre ajuste por refuerzo en entornos simulados: el proceso de siete ejecuciones consecutivas de RL contra el campo de la copa es un ejemplo compacto de entrenamiento iterativo de políticas.
- Integración en pipelines de simulación con ONNX: al distribuirse en ONNX y con la librería `microduck`, puede cargarse en un entorno de simulación para pruebas de latencia y de comportamiento antes de entrenar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la puntuación de rating declarada por el autor:

| Métrica | Valor |
|---|---|
| Rating (esta entrada, `tug-rating-v183`) | 169,724672 cm |
| Rating de `tug-rating-v182` (entrada previa del autor) | 169,724665 cm |
| Rating de `jrubiosainz/tug-r1192 search remix` (líder al construir esta entrada) | 169,724666 cm |
| Ganancia de búsqueda local por combate | 0,00000 a 0,0005 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB según los metadatos, pero no se especifica el tamaño real de los pesos ONNX ni la memoria necesaria.
- GPU recomendadas: no disponible. Al tratarse de una política de simulación en ONNX, es previsible que se ejecute en CPU, pero la model card no lo confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería `microduck` y ejecución en ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rating | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v183` | Política de control (ONNX) | No disponible | No aplica | 169,724672 cm | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v182` | Política de control (ONNX) | No disponible | No aplica | 169,724665 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r1192` (search remix) | Política de control | No disponible | No aplica | 169,724666 cm | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política de control | No disponible | No aplica | No disponible | No disponible | Hugging Face |

Las diferencias de rating entre las tres primeras entradas son del orden de millonésimas de centímetro, por lo que la comparativa debe interpretarse con cautela: el autor señala que la red de `v183` es idéntica a la de `v182` y que solo cambian los registros de evaluación.

## Limitaciones y advertencias

- El autor advierte de forma explícita: "Simulation only" y "Not a controller for a real robot". No debe desplegarse en hardware físico.
- Licencia no declarada: no hay información sobre permisos de uso comercial o redistribución.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni multilingües, y no debe evaluarse con benchmarks de NLP.
- La puntuación de rating depende de los registros de combate empleados, que el propio autor modifica; las diferencias entre entradas son de millonésimas de centímetro y no implican mejoras sustanciales de la política.
- La arquitectura, el número de parámetros y el tamaño real de los pesos no están documentados, lo que impide estimar requisitos de cómputo.
- La ficha lista 100 repositorios base y remite a fichas anteriores para el linaje completo, lo que dificulta la trazabilidad de la cadena de derivación.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso externo ni de validación independiente.
- Sin datos de sesgos ni de alucinación, que no aplican a una política de control, pero tampoco hay análisis de robustez frente a condiciones fuera de distribución del simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v183
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la cadena: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada previa del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v182
- Entrada de referencia de `jrubiosainz`: https://huggingface.co/jrubiosainz/microduck-tug-r1192
