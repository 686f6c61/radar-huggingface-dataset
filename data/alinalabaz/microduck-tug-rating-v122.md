# alinalabaz/microduck-tug-rating-v122

## Resumen

`alinalabaz/microduck-tug-rating-v122` es una política de control entrenada por refuerzo para la competición Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics. El modelo lo publica el usuario `alinalabaz` y se distribuye con la librería `microduck` y pesos en formato ONNX, con el tag de pipeline `robotics`. No es un modelo de lenguaje: no genera texto ni razona; emite acciones de control para un robot simulado en una tarea de tirar de la cuerda.

El repositorio es un "remix" de una cadena muy larga de políticas antecesoras (más de cien entradas en `base_model`, con relación `merge`). Según la model card, la política subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v121`; lo que cambia es el punto de partida de los combates de rating: ahora arrancan desde el remix de búsqueda `tug-r765 search remix` de `jrubiosainz`. El rating declarado para este fichero es de 169,196352 cm, frente a 169,196328 cm de `tug-rating-v121` y 169,196333 cm del citado `r765`.

Es relevante ahora porque documenta el estado del arte de una liga de políticas de robótica simulada que evoluciona a diario mediante búsqueda local y fusión de pesos entre varios autores (`alinalabaz`, `jrubiosainz`, `DenRakEiw`, `rumezhak`), con incrementos de rendimiento del orden de 0,00000 a 0,0001 cm por iteración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se publican en ONNX |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tarea | Tug of War (Microduck Arena) |
| Modelo base | más de 100 repositorios, relación `merge` (ver enlaces) |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (número de capas, dimensiones, tipo de red). Se sabe que es una política de control entrenada mediante aprendizaje por refuerzo para la tarea Tug of War de la Microduck Arena, y que los pesos se exportan en ONNX para su uso con la librería `microduck`.

El entrenamiento combina dos mecanismos según la model card: por un lado, una política de la cadena de "cup bouts" obtenida mediante RL contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada); por otro, una cadena de combates de rating ("rating bouts") con semilla 1 que en esta versión arranca desde el remix de búsqueda de `jrubiosainz`. Los incrementos de búsqueda local sobre las cintas publicadas por otros autores son muy pequeños, entre 0,00000 y 0,0001 cm. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control de política para la tarea Tug of War en el simulador Microduck Arena.
- Participación en "cup bouts" contra el campo de la copa; según la model card, en esos combates este fichero se comporta exactamente igual que `tug-rating-v121`.
- Participación en "rating bouts" con semilla 1, partiendo de las cintas de `jrubiosainz`.
- Mejora marginal de rating respecto a sus antecesores (del orden de 0,00001 a 0,00003 cm frente a `v121` y `r765`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es exclusivamente una política de control simulado.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: cargar el modelo en el espacio de la arena para obtener su rating oficial en Tug of War y compararlo con las políticas de la cadena (`v121`, `r765`, `cup7`, `songkran-duck-tug14`).
- Investigación en fusión de políticas: usar este repositorio como ejemplo de "remix" con relación `merge` sobre más de cien modelos base, para estudiar cómo se propaga el rendimiento a lo largo de cadenas largas de fusiones.
- Búsqueda local sobre cintas de combate: partir de las cintas publicadas aquí para aplicar búsqueda local propia y medir la ganancia marginal (en el rango de 0,00000 a 0,0001 cm documentado por el autor).
- Reproducción de experimentos de RL: el modelo documenta una receta de siete ejecuciones consecutivas de RL contra el campo de la copa desde `tug-cup7-tug14-search-own`, útil para replicar el procedimiento.
- Benchmarking de infraestructura de simulación: al ser un modelo ONNX pequeño y de repositorio de 0,0 GB, sirve para validar pipelines de carga e inferencia con la librería `microduck` en distintos backends.
- Docencia y divulgación sobre ligas de políticas: ilustra un ecosistema de mejora colaborativa entre autores con incrementos de rendimiento muy finos y trazabilidad completa de linaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de propósito general (tipo MMLU, HumanEval o GSM8K) en la información disponible, ya que no es un modelo de lenguaje. El único dato de rendimiento es el rating interno de la liga:

| Metrica | Valor |
|---|---|
| Rating Tug of War (este modelo) | 169,196352 cm |
| Rating de `alinalabaz/microduck-tug-rating-v121` | 169,196328 cm |
| Rating de `jrubiosainz/microduck-tug-r765 search remix` | 169,196333 cm |
| Ganancia de busqueda local sobre las cintas base | 0,00000 a 0,0001 cm |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño que probablemente cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, aunque no se documenta ningún requisito concreto.
- Opciones de despliegue: librería `microduck` con pesos ONNX; el autor indica que es solo para simulación y que no es un controlador para un robot real. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v122` | Politica RL para Tug of War (ONNX) | 169,196352 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v121` | Politica RL para Tug of War | 169,196328 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r765` (search remix) | Politica RL para Tug of War | 169,196333 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica RL base de la rama cup | no disponible | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Politica RL base de la rama cup | no disponible | no disponible | Hugging Face |

No se dispone de parámetros, contexto ni licencias de los modelos comparados; la comparación se limita al rating publicado y a la relación de linaje.

## Limitaciones y advertencias

- El autor indica explícitamente que es solo para simulación y que no es un controlador para un robot real.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido.
- El modelo no tiene capacidades de lenguaje, visión, razonamiento ni tool calling; no debe evaluarse con benchmarks de LLM.
- La ganancia respecto a `tug-rating-v121` es de 0,000024 cm, un margen prácticamente indistinguible dentro del ruido de la liga; las diferencias entre versiones consecutivas son del orden de 0,0001 cm.
- La política subyacente es idéntica a la de `tug-rating-v121` respuesta por respuesta; en combates de copa se comporta igual, lo que limita su valor como alternativa real.
- La cadena de modelos base supera las cien entradas y la propia model card advierte de que el límite de 100 entradas del Hub obliga a recortar el linaje; partes de la ascendencia solo figuran en tarjetas anteriores.
- No hay datos publicados sobre sesgos, alucinación (no aplica) ni rendimiento fuera del simulador Microduck Arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v122
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `alinalabaz/microduck-tug-rating-v121`: https://huggingface.co/alinalabaz/microduck-tug-rating-v121
- `jrubiosainz/microduck-tug-r765-9a435fe5`: https://huggingface.co/jrubiosainz/microduck-tug-r765-9a435fe5
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
