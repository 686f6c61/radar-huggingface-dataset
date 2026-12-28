# alinalabaz/microduck-tug-rating-v153

## Resumen

`alinalabaz/microduck-tug-rating-v153` es una política de control neuronal publicada en Hugging Face para la prueba de "Tug of War" del banco de simulación Microduck Arena, impulsado por Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: el propio autor indica de forma explícita que se trata de un modelo de simulación destinado a competir en el ranking de la arena.

Técnicamente es un remix construido sobre una cadena muy larga de variantes previas (más de cien repositorios declarados en `base_model`), con la red de `tug-rating-v152` como base y un ajuste por aprendizaje por refuerzo derivado de `tug-cup7-tug14-search-own` de rumezhak, a su vez una capa final reentrenada sobre `songkran-duck-tug14` de DenRakEiw. La métrica declarada es un rating de 169,720033 cm en los combates de la semilla 4, una mejora de entre 0,00000 y 0,0006 cm sobre los combates de origen, y una diferencia de 0,000151 cm respecto a su versión anterior `tug-rating-v152`.

Su relevancia es acotada pero ilustrativa: muestra un flujo de trabajo de búsqueda evolutiva y RL aplicado a políticas de robótica simulada, distribuido en formato ONNX con la librería `microduck`. Con 0 descargas, 0 likes y un tamaño de repositorio de 0,0 GB en el momento de la consulta, el artefacto es experimental y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal de control para simulación, librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tarea | microduck-policy, microduck-arena |
| Tamano del repositorio | 0,0 GB |
| Fecha de creacion | 2026-12-28T14:53:09Z |
| Ultima actualizacion | 2026-12-28T14:53:14Z |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna: solo indica que el artefacto es una política neuronal exportada a ONNX y etiquetada con `microduck-policy` y `microduck-arena`. No se especifica número de capas, dimensiones, tipo de red ni función de pérdida.

El proceso de entrenamiento sí está descrito a alto nivel. La red subyacente es idéntica a la de `tug-rating-v152`, "respuesta por respuesta", por lo que en un combate de copa este fichero se comporta exactamente igual que su predecesor. La parte nueva son los cinco combates de rating (bouts) de la semilla 4, que parten de `tug-r993 search remix` de jrubiosainz y se han mejorado de forma iterativa mediante búsqueda local del autor y de DenRakEiw, cada uno partiendo de las grabaciones publicadas por el otro. El modelo se fine-tuneó por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `tug-cup7-tug14-search-own` de rumezhak, que a su vez es `songkran-duck-tug14` de DenRakEiw con la última capa reajustada.

El rating declarado es 169,720033 cm, frente a 169,719882 cm de `tug-rating-v152` y 169,720027 cm de `tug-r993 search remix` de jrubiosainz, que era el líder en el momento de construir este artefacto. La ganancia de la búsqueda local del autor se sitúa entre 0,00000 y 0,0006 cm por combate.

## Capacidades

- Política de control para la prueba de Tug of War del Microduck Arena, en entorno simulado.
- Generación de acciones de control en formato ONNX, consumible por la librería `microduck`.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no tiene ventana de contexto.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; estas capacidades no aplican a este artefacto.
- Capacidades multilingües: no aplicables.
- No hay soporte declarado de visión, audio ni modo de razonamiento.
- La única capacidad evaluada y reportada es la puntuación de rating en combates de la arena.

## Casos de uso

- Competición en Microduck Arena: el modelo se sube a la arena de Pollen Robotics como entrada para los combates de Tug of War del ranking diario, donde su puntuación de 169,720033 cm compite con el resto de políticas publicadas.
- Evaluación comparativa de políticas de control: sirve como referencia frente a `tug-rating-v152` y `tug-r993 search remix` para medir el efecto marginal de la búsqueda local y del RL sobre una red ya congelada.
- Reproducción de experimentos de búsqueda evolutiva: los combates de origen (semilla 4) y la tabla de procedencia permiten replicar el linaje de remezclas y comprobar las ganancias declaradas de 0,00000 a 0,0006 cm.
- Investigación en ajuste por RL sobre políticas de robótica simulada: el proceso de siete ejecuciones contra el campo de la copa es un ejemplo concreto de entrenamiento por refuerzo con currículo de oponentes.
- Benchmark interno de tuberías ONNX: al ser un artefacto ONNX pequeño (repositorio de 0,0 GB), resulta útil como carga de prueba para validar la exportación e inferencia con la librería `microduck`.
- Docencia y demostración de linajes de modelos: la cadena de más de cien entradas `base_model` con `base_model_relation: merge` ilustra cómo se documenta la procedencia en remezclas sucesivas, con el límite de 100 entradas que impone el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la puntuación de rating en la arena, que se recoge en la tabla siguiente junto con la de las versiones de comparación citadas en la model card:

| Modelo | Rating (cm) | Diferencia frente a v153 (cm) |
|---|---|---|
| `alinalabaz/microduck-tug-rating-v153` | 169,720033 | 0 |
| `alinalabaz/microduck-tug-rating-v152` | 169,719882 | -0,000151 |
| `jrubiosainz` `tug-r993 search remix` | 169,720027 | -0,000006 |

No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra batería estándar, y no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y no se publican detalles del grafo ONNX ni del número de parámetros.
- GPU recomendadas: no disponibles. No se especifican modelos de GPU en la documentación.
- Compatibilidad con GPU de consumo: no confirmada, aunque el tamaño del repositorio sugiere que la inferencia en CPU y en GPU de gama baja debería ser viable; este punto no está verificado en la información disponible.
- Opciones de despliegue: la librería `microduck` con pesos en formato ONNX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no serían aplicables a una política de control.
- Latencia y throughput: no disponibles.
- Entorno de ejecución previsto: el banco de simulación Microduck Arena; el autor advierte de que no es un controlador para un robot real.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v153` | Política para Tug of War (ONNX) | 169,720033 | no disponible | Hub, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v152` | Política para Tug of War | 169,719882 | no disponible | Hub (versión anterior del mismo autor) |
| `jrubiosainz` `tug-r993 search remix` | Política para Tug of War | 169,720027 | no disponible | Hub (líder en el momento de la construcción) |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base de la cadena de RL | no disponible | no disponible | Hub |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política base de la cadena de RL | no disponible | no disponible | Hub |

Las diferencias de rating entre las tres primeras entradas son inferiores a 0,0002 cm. No hay información sobre parámetros, contexto ni otros modelos comparables de la misma categoría fuera de esta familia de remezclas.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es solo para simulación y que no debe usarse como controlador de un robot real.
- Licencia no disponible: no hay autorización explícita registrada para uso comercial ni para redistribución, por lo que conviene contactar con el autor antes de cualquier uso fuera de la arena.
- Las mejoras de rating son del orden de 0,0001 a 0,0006 cm, indistinguibles de ruido en muchos contextos; las comparaciones entre versiones deben interpretarse con cautela.
- La red de la versión v153 es idéntica a la de `tug-rating-v152`: en combates de copa no hay comportamiento diferenciado, solo cambian los combates de rating de la semilla 4.
- La métrica está atada a la semilla 4 y al campo de la copa concreto empleado durante el RL; no hay evidencia de generalización a otras semillas u otros campos de oponentes.
- La cadena de procedencia es extremadamente larga (más de cien repositorios en `base_model`, truncada por el límite de 100 entradas del Hub), lo que dificulta reconstruir el linaje completo a partir de esta ficha.
- No hay información sobre sesgos, riesgos de alucinación ni comportamientos fuera de distribución; estas categorías del análisis no aplican a una política de control, pero se desconocen sus fallos ante condiciones no vistas.
- Con 0 descargas y 0 likes, el artefacto no tiene validación independiente por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v153
- Espacio Microduck Arena de Pollen Robotics: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio base citado: jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd, jrubiosainz/microduck-tug-r993-8138dca5, rumezhak/microduck-tug-cup7-tug14-search-own, DenRakEiw/microduck-songkran-duck-tug14
- Otros enlaces (paper, blog, demo): no disponible
