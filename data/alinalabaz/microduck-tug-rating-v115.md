# alinalabaz/microduck-tug-rating-v115

## Resumen

`alinalabaz/microduck-tug-rating-v115` es una política neuronal (checkpoint) para el entorno de simulación Tug of War de Microduck Arena, un simulador de robótica de código abierto asociado al ecosistema Microduck de Pollen Robotics. El modelo lo publica el usuario de Hugging Face alinalabaz y su único propósito es competir en bouts de simulación: no controla ningún robot físico, tal como advierte de forma explícita la model card.

Técnicamente no es un modelo de lenguaje: no procesa ni genera texto, sino observaciones del entorno de simulación para producir acciones de control en cada paso del episodio. Se publica como fichero ONNX bajo la librería `microduck` y con `pipeline_tag: robotics`. La información disponible no detalla arquitectura de red, número de parámetros, ni longitud de contexto, porque estos conceptos no aplican a una política de control.

Su relevancia es de nicho, dentro del ecosistema de competiciones de simulación de Microduck: la model card indica una puntuación de rating de 169,195756 cm en el Tug of War, ligeramente superior a la de su predecesor `tug-rating-v114` (169,195623) y a la del líder anterior `jrubiosainz/microduck-tug-r713 search remix` (169,195740). El checkpoint es un remix de decenas de políticas anteriores del mismo linaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control para simulación robótica; arquitectura concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: es una política de control, no un modelo de Lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tarea | control en Tug of War (Microduck Arena) |
| Relacion con modelo base | merge (remix de decenas de checkpoints previos) |
| Tamano del repositorio | 0.0 GB (según el Hub) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, dimensiones de embeddings o tipo de política). Lo que sí se documenta es el procedimiento de construcción: el modelo es un remix de combinación (`base_model_relation: merge`) cuya red subyacente es, literalmente, la de `tug-rating-v114` del mismo autor; la model card afirma que "la red subyacente es la de `tug-rating-v114`, respuesta por respuesta, de modo que en un bout de copa este fichero se comporta exactamente igual". Aparte de eso, en los bouts de rating los semillas 1, 4 y 5 parten del `tug-r713 search remix` de jrubiosainz.

Los bouts de rating proceden de bouts publicados por jrubiosainz, refinados a lo largo de turnos por la búsqueda local del autor y por la de DenRakEiw, cada uno partiendo de las grabaciones publicadas por el otro. En los bouts de copa, la política se afinó mediante reinforcement learning contra el campo de la copa en siete ejecuciones encadenadas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. La model card indica una ganancia de búsqueda por bout entre 0,00000 y 0,0000 cm, sin más detalle sobre hiperparámetros, función de recompensa ni régimen de datos.

## Capacidades

- Control autónomo en el entorno simulado Tug of War de Microduck Arena.
- Política apta para bouts de copa y bouts de rating.
- Inferencia vía ONNX (formato de pesos declarado).
- Integración con la librería `microduck`.
- Publicación compatible con el Hub de Hugging Face y con el espacio `pollen-robotics/microduck-arena`.
- No soporta tool calling, function calling, agentes multistep, capacidades multilingües ni cualquier otra función de un modelo de lenguaje: no aplica a este tipo de modelo.
- No controla hardware físico: es exclusivamente de simulación.

## Casos de uso

- Competición en Microduck Arena: registrar la política en el Tug of War para que dispute bouts de rating contra otras entradas y actualice su puntuación (169,195756 cm declarada).
- Investigación en búsqueda de políticas: usar el checkpoint como semilla para iteraciones de search local, como ya hicieron los turnos de refinamiento entre alinalabaz y DenRakEiw.
- Evaluación de técnicas de merging de políticas: al ser un merge explícito de decenas de checkpoints del mismo linaje, sirve como caso de estudio de cuánto aporta un merge frente a sus componentes.
- Referencia en bootstrapping de RL: la serie de siete ejecuciones encadenadas partiendo de `tug-cup7-tug14-search-own` es un ejemplo reproducible de fine-tuning en cadena de una política dentro de un ecosistema de simulador.
- Benchmark interno de un pipeline de simulación: medir tiempos de carga de un ONNX pequeño y la estabilidad de las puntuaciones de rating entre versiones consecutivas (v114 vs v115).
- Reproducibilidad de campeonatos: fijar la versión exacta de esta política para reproducir el ranking de una fecha (2026-12-28) en un entorno que se actualiza a diario.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks en el sentido habitual (MMLU, HumanEval, etc.), que no aplican. El único dato de rendimiento es la puntuación de rating del entorno Tug of War:

| Modelo | Rating en Tug of War (cm) |
|---|---|
| alinalabaz/microduck-tug-rating-v115 | 169,195756 |
| jrubiosainz/microduck-tug-r713 search remix | 169,195740 |
| alinalabaz/microduck-tug-rating-v114 | 169,195623 |

Diferencias entre las tres entradas del orden de 1,6 × 10⁻⁵ cm en el mejor caso. No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el Hub informa de un tamaño de repositorio de 0.0 GB, sin detalle de pesos).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumidor: la política está pensada para simulación y se publica en ONNX; el tamaño de fichero no se especifica, por lo que no puede confirmarse.
- Opciones de despliegue: inferencia ONNX a través de la librería `microduck` y el espacio `pollen-robotics/microduck-arena`; vLLM, llama.cpp, Ollama o TGI no son aplicables a una política de control.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rating Tug of War (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v115 | Política ONNX (merge + RL) | 169,195756 | no disponible | Hub de Hugging Face |
| jrubiosainz/microduck-tug-r713 search remix | Política de búsqueda | 169,195740 | no disponible | Hub de Hugging Face |
| alinalabaz/microduck-tug-rating-v114 | Política ONNX | 169,195623 | no disponible | Hub de Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política base de RL | no disponible | no disponible | Hub de Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug14 | Política base | no disponible | no disponible | Hub de Hugging Face |

La comparativa útil es, por tanto, interna a la familia `microduck`: todas las alternativas listadas son políticas de control del mismo ecosistema y con el mismo formato de publicación. No hay datos públicos de consumo de recursos ni de benchmarks estandarizados para contrastar.

## Limitaciones y advertencias

- Solo simulación: la model card advierte de forma explícita de que no es un controlador para un robot real.
- Licencia no disponible: no puede confirmarse el uso comercial; conviene consultar al autor antes de reutilizar el checkpoint en productos.
- Dependencia muy fuerte del linaje: la red es idéntica a la de `tug-rating-v114`, por lo que el comportamiento en copa es el mismo; la mejora numérica de rating es del orden de 10⁻⁵ cm y no debe interpretarse como una capacidad superior real.
- Ratings de validez limitada: el rating depende del entorno de simulación y de la configuración del campeonato en una fecha concreta (2026-12-28).
- Sin documentación de arquitectura, entrenamiento ni datos: no hay forma de auditar sesgos, robustez ni comportamiento fuera de la distribución del simulador.
- Riesgo de sobreajuste al campo de la copa: el RL se hizo contra "el campo de la copa" en siete ejecuciones encadenadas, lo que puede degradar el rendimiento frente a oponentes no vistos.
- Repositorio sin descargas ni likes y con tamaño reportado 0.0 GB: hay que verificar la presencia real de los ficheros ONNX antes de integrar la política en un pipeline.
- Lista de `base_model` saturada: el Hub limita a 100 entradas y la model card solo conserva el linaje más reciente; la trazabilidad completa de dependencias está repartida en las tarjetas de versiones anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v115
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Predecesor directo: https://huggingface.co/alinalabaz/microduck-tug-rating-v114
- Política de referencia de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r713-61723c87
- Política base de RL de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
