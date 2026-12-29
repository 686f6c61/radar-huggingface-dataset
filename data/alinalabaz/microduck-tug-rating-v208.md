# alinalabaz/microduck-tug-rating-v208

## Resumen

`alinalabaz/microduck-tug-rating-v208` es una política de control entrenada para la prueba de "Tug of War" del entorno simulado Microduck Arena, de Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: es una política de robótica que actúa dentro de una simulación y se publica como entrada para la competición de la arena.

El autor, `alinalabaz`, lo describe como un "remix": la red subyacente es idéntica, respuesta por respuesta, a la de su entrada anterior `tug-rating-v207`; lo único que cambia son las "cintas de rating" (los registros de combates) que alimentan la tabla de clasificación. Según la model card, la red se obtuvo por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`.

La relevancia es acotada y experimental: sirve como referencia reproducible de una política de rating dentro de una cadena de fusiones y búsquedas locales entre varios autores. El repositorio ocupa 0,0 GB y el modelo se distribuye en formato ONNX con la librería `microduck`, con pipeline `robotics`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX; arquitectura de red no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (capas, número de parámetros ni tipo de bloque). Lo que sí indica es el proceso de obtención: una red fine-tuneada mediante aprendizaje por refuerzo contra el campo de la copa ("cup field") en siete ejecuciones sucesivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por `rumezhak`.

El historial de `base_model` refleja una cadena larga de fusiones (`base_model_relation: merge`) que combina entradas de `jrubiosainz` (series `tug-cup7-rocm`, `tug-r560` a `tug-r1485`), `rumezhak` y `DenRakEiw`. Sobre esa red, esta entrada solo cambia las cintas de rating: según el autor, los cinco combates de rating proceden de combates publicados por `jrubiosainz` y fueron mejorados por búsqueda local del propio `alinalabaz` y de `DenRakEiw`, con una ganancia declarada de entre 0,00000 y 0,0001 cm.

El dato numérico que el autor reporta es el rating: 169,841079 cm para esta entrada, frente a 169,841075 cm de `tug-rating-v207` y 169,841076 cm de `jrubiosainz/tug-r1484 search remix`, que era el líder en el momento de construirla. En un combate de copa esta política se comporta exactamente igual que `tug-rating-v207`.

## Capacidades

- Control de políticas en simulación para la prueba Tug of War de Microduck Arena.
- Ejecución en formato ONNX compatible con la librería `microduck`.
- Comportamiento idéntico a `tug-rating-v207` en combates de copa (misma red).
- Generación de cintas de rating a partir de combates registrados.
- El autor la etiqueta con `microduck-policy`, `microduck-arena` y `robotics`.
- No se documentan capacidades de generación de texto, visión, audio, razonamiento ni uso de herramientas.
- No se documenta soporte multilingüe ni de agentes.

## Casos de uso

- Evaluación de políticas en Microduck Arena: sirve como entrada para los combates de la prueba de Tug of War de la arena de Pollen Robotics, donde se compara por rating con otras entradas publicadas.
- Reproducción de baseline de rating: permite reproducir el comportamiento de `tug-rating-v207` de forma exacta, útil para verificar que los cambios en las cintas no alteran la política.
- Análisis de cadenas de merges y búsqueda local: el historial de `base_model` y las ganancias declaradas permiten estudiar cómo la búsqueda local sobre cintas de combates se traduce en mejoras de rating del orden de 0,00001 a 0,0001 cm.
- Validación de tuberías de despliegue ONNX: al ser un artefacto ONNX con la librería `microduck`, sirve para probar la carga, ejecución y registro de políticas en ese entorno.
- Benchmarking interno entre variantes de la familia `microduck-tug`: las series de `jrubiosainz`, `rumezhak`, `DenRakEiw` y `alinalabaz` forman un conjunto comparable para medir efectos de fusión y ajuste.
- Divulgación y trazabilidad: la model card documenta el origen de cada combate de rating, lo que facilita auditar la procedencia de un resultado en un entorno competitivo experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares). El único dato cuantitativo disponible es el rating de la arena, comparado con entradas de la misma cadena:

| Entrada | Rating declarado (cm) |
|---|---|
| alinalabaz/microduck-tug-rating-v208 | 169,841079 |
| alinalabaz/microduck-tug-rating-v207 | 169,841075 |
| jrubiosainz/tug-r1484 search remix | 169,841076 |

La model card también indica que la ganancia de la búsqueda local sobre cada combate de origen oscila entre 0,00000 y 0,0001 cm.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio declara un tamaño de 0,0 GB y el autor no publica cifras de memoria.
- GPU recomendadas: no disponible. No hay recomendaciones explícitas en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; el formato ONNX y el tamaño mínimo sugieren que no requiere hardware de gran capacidad, pero no hay dato confirmado.
- Opciones de despliegue: ejecución como política con la librería `microduck` sobre el artefacto ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible.
- Restricción funcional importante: es una política de simulación, no un controlador para un robot real.

## Comparativa con modelos similares

Comparación con entradas de la misma familia (políticas `microduck-tug`):

| Modelo | Tipo | Formato | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v208 | Política de control (remix de cintas de rating) | ONNX | 169,841079 | no disponible | Hub de Hugging Face |
| alinalabaz/microduck-tug-rating-v207 | Política de control | ONNX | 169,841075 | no disponible | Hub de Hugging Face |
| jrubiosainz/tug-r1484 search remix | Política de control | no disponible | 169,841076 | no disponible | Hub de Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política base de la que parte el ajuste por RL | no disponible | no disponible | no disponible | Hub de Hugging Face |

Las diferencias de rating entre estas entradas son del orden de millonésimas de centímetro; la red subyacente de esta entrada y la de `tug-rating-v207` es la misma.

## Limitaciones y advertencias

- Solo para simulación: la model card advierte explícitamente que no es un controlador para un robot real.
- Licencia no disponible: sin licencia declarada no se puede asumir su uso comercial ni la redistribución; hay que consultar al autor.
- Cambio funcional nulo respecto a la versión anterior: la red es idéntica a la de `tug-rating-v207`, por lo que usar esta entrada en lugar de aquella no altera el comportamiento en combate.
- Dependencia de un ecosistema concreto: la política se publica para la librería `microduck` y la Microduck Arena de Pollen Robotics, lo que limita su reutilización fuera de ese entorno.
- Cadena de linaje larga y parcialmente truncada: el Hub limita a 100 entradas `base_model`, y la propia model card indica que los pasos más antiguos de la cadena aparecen en las fichas de entradas anteriores del autor, lo que dificulta la trazabilidad completa.
- Sin datos de rendimiento reproducibles: no hay benchmarks, cifras de hardware, latencia ni composición del dataset de entrenamiento más allá de la descripción del proceso de RL.
- Cifras de mejora muy pequeñas: las ganancias declaradas (0,00000 a 0,0001 cm) están cerca del ruido de medida y no se documenta la metodología estadística.
- Idiomas: no aplica ni está documentado; no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v208
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de la cadena de RL: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la rumezhak: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada previa del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v207
- Líder citado: https://huggingface.co/jrubiosainz/microduck-tug-r1484
- Papers, repos adicionales y demos: no disponibles en la información proporcionada.
