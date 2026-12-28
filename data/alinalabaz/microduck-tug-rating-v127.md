# alinalabaz/microduck-tug-rating-v127

## Resumen

`alinalabaz/microduck-tug-rating-v127` es una política entrenada por refuerzo (RL) para la prueba de Tug of War de la Microduck Arena, una competición de simulación organizada por Pollen Robotics. El modelo no es un modelo de lenguaje: es un controlador neuronal que produce acciones de robot en un entorno simulado, y su autor advierte explícitamente de que no sirve como controlador para un robot real.

Se trata de un remix construido sobre la red de `tug-rating-v126` (idéntica capa a capa, "answer for answer"), pero con los combates de calificación del seed 2 reiniciados desde el remix de búsqueda de jrubiosainz (`tug-r806`). La calificación declarada es 169,337562 cm, frente a 169,337560 cm de su versión anterior y 169,337561 cm del líder jrubiosainz; la ganancia del propio autor sobre sus fuentes de partida se sitúa entre 0,00000 y 0,0538 cm.

Es relevante ahora porque ejemplifica una práctica incipiente en la comunidad open source: torneos de políticas robóticas publicadas en el Hub, con fusiones encadenadas (`base_model_relation: merge`), búsqueda local iterativa y cadenas de linaje que superan los 100 repositorios base. El repositorio ocupa 0,0 GB, no acumula descargas ni likes y se sirve en formato ONNX con la librería `microduck`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para simulación; el tag `onnx` indica exportación a ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según tags y `library_name: microduck`) |
| Pipeline | robotics |
| Librería / runtime | `microduck` |
| Relación con modelos base | `merge` (más de 100 repositorios en `base_model`) |
| Tamaño del repositorio | 0,0 GB |
| Fecha de creación | 2026-12-28 (actualizado el mismo día) |

## Arquitectura y entrenamiento

La model card no describe la topología de la red (capas, dimensiones, entradas ni salidas). Lo que sí documenta es el procedimiento: la red fue afinada por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak. Los combates de calificación del seed 2 arrancan ahora desde el remix de búsqueda de jrubiosainz (`tug-r806`), el líder en el momento de construir esta versión.

La innovación técnica destacable es metodológica, no de arquitectura: el autor y DenRakEiw alternan mejoras mediante búsqueda local partiendo cada uno de las cintas publicadas por el otro, y el resultado se publica como fusión con linaje exhaustivo en `base_model`. La red subyacente es exactamente la de `tug-rating-v126`, de modo que en un combate de copa este archivo se comporta igual que esa versión; solo cambia el origen de los combates de calificación. No se documenta número de tokens, composición de datos ni uso de RLHF/DPO (no aplica al tratarse de RL sobre simulación).

## Capacidades

- Control de política en el entorno simulado Tug of War de la Microduck Arena (tracción por equipos).
- Rendimiento medido en calificación: 169,337562 cm, con una ganancia declarada de entre 0,00000 y 0,0538 cm sobre cada cinta de partida.
- Participación en combates de copa con comportamiento idéntico a `tug-rating-v126`.
- Exportación a ONNX para inferencia mediante la librería `microduck`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multietapa.
- No dispone de capacidades multilingües (no es un modelo lingüístico).

## Casos de uso

- Evaluación comparativa en la Microduck Arena: el modelo se envía como entrada al space de la arena y compite en la prueba de Tug of War contra otras políticas, lo que permite medir su calificación de forma reproducible con el protocolo del torneo.
- Investigación en búsqueda local sobre políticas: el autor documenta que la mejora respecto a cada fuente va de 0,00000 a 0,0538 cm, por lo que este archivo sirve como punto de partida para continuar la escalada de búsqueda sobre las cintas de jrubiosainz y DenRakEiw.
- Estudio de linajes de fusión en el Hub: con más de 100 entradas en `base_model` y `base_model_relation: merge`, es un caso práctico para analizar cómo se documenta y se reconstruye una cadena de derivaciones larga.
- Línea base de calificación para nuevas versiones: al ser la red idéntica a `tug-rating-v126`, permite separar el efecto del origen de los combates de calificación (seed 2 desde `tug-r806`) del efecto de la red en sí.
- Análisis de reproducibilidad de torneos: las diferencias reportadas son del orden de millonésimas de centímetro (169,337560 frente a 169,337562), un caso útil para estudiar la sensibilidad del protocolo de calificación y el ruido de la simulación.
- Integración en pipelines de inferencia ONNX: al estar exportado a ONNX y usar la librería `microduck`, puede cargarse en un runner local para repetir combates de evaluación sin depender del space público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la calificación declarada por el autor en el protocolo de la Microduck Arena, que compara consigo mismo y con el líder del momento:

| Métrica | Valor |
|---|---|
| Calificación declarada (`tug-rating-v127`) | 169,337562 cm |
| Calificación de `tug-rating-v126` (versión anterior del autor) | 169,337560 cm |
| Calificación de `jrubiosainz/tug-r806 search remix` (líder al construir) | 169,337561 cm |
| Ganancia de búsqueda sobre cada bout de partida | 0,00000 a 0,0538 cm |

No se reportan MMLU, HumanEval, GSM8K ni métricas equivalentes, dado que el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es 0,0 GB y no se publican cifras de parámetros).
- GPU recomendadas: no disponibles.
- Viabilidad en GPU de consumo: no disponible; el formato ONNX y el tamaño del repositorio no permiten descartarlo en hardware modesto, pero no hay datos publicados para confirmarlo.
- Opciones de despliegue: inferencia con la librería `microduck` sobre el archivo ONNX; ejecución en el space de la Microduck Arena. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.
- Entorno de ejecución previsto: simulación, no hardware robótico real.

## Comparativa con modelos similares

| Modelo | Tipo | Calificación (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v127` | Política RL, remix con calificación reiniciada | 169,337562 | no disponible | Hub, ONNX, 0 descargas |
| `alinalabaz/microduck-tug-rating-v126` | Política RL, red subyacente idéntica | 169,337560 | no disponible | Hub |
| `jrubiosainz/microduck-tug-r806` (search remix) | Política RL, líder al construir v127 | 169,337561 | no disponible | Hub, citado como `base_model` |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política RL, punto de partida del afinado de 7 ejecuciones | no disponible | no disponible | Hub, citado como `base_model` |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política RL, base de la cadena | no disponible | no disponible | Hub, citado como `base_model` |

Las tres calificaciones publicadas difieren en 2 millonésimas de centímetro entre sí; el autor declara explícitamente que la red es la misma que la de v126, por lo que la comparativa real se reduce al efecto del origen de los combates de calificación.

## Limitaciones y advertencias

- Solo simulación: "Simulation only" y "Not a controller for a real robot" son las dos advertencias literales de la model card; no debe usarse para controlar hardware robótico físico.
- Diferencia de calificación no discriminativa: 169,337562 frente a 169,337561 y 169,337560 cm, del orden de millonésimas de centímetro; no debe interpretarse como una superioridad real de la política.
- Equivalencia funcional con v126: el autor declara que la red subyacente es idéntica "answer for answer", de modo que cualquier mejora atribuida a esta versión proviene del protocolo de calificación, no del entrenamiento de la red.
- Licencia no disponible: no se especifica licencia, por lo que no puede presumirse uso comercial ni redistribución.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto o idioma: no aplican en el sentido habitual al no ser un modelo de lenguaje; no se documentan sesgos ni riesgos específicos del entorno simulado.
- Linaje incompleto en la cabecera: el límite de 100 entradas en `base_model` obliga al autor a remitir a las model cards de versiones anteriores para las etapas más antiguas de la cadena de derivaciones.
- Sin métricas de robustez: no se publican resultados de generalización a otras semillas, variantes del entorno ni perturbaciones.
- Sin actividad comunitaria: 0 descargas, 0 likes y repositorio de 0,0 GB, sin evidencia de validación independiente.
- Runtime específico: requiere la librería `microduck`, lo que limita la portabilidad fuera de ese ecosistema.

## Enlaces

- [alinalabaz/microduck-tug-rating-v127](https://huggingface.co/alinalabaz/microduck-tug-rating-v127)
- [Microduck Arena (space)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [jrubiosainz/microduck-tug-r806-21fea38e](https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e)
- [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [DenRakEiw/microduck-songkran-duck-tug14](https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14)
- [jrubiosainz/microduck-tug-cup7-rocm-2c9884b2](https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2)
