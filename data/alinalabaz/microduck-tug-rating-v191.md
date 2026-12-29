# alinalabaz/microduck-tug-rating-v191

## Resumen

`microduck-tug-rating-v191` es una política de control para robótica publicada por alinalabaz en Hugging Face (29 de diciembre de 2026), etiquetada con `pipeline_tag: robotics` y la librería `microduck`. No es un modelo de lenguaje: es una entrada para la competición Tug of War de la Microduck Arena (Space de pollen-robotics), es decir, un controlador entrenado para un entorno de simulación física. El propio autor advierte que no es un controlador válido para un robot real.

Se trata de un remix de una cadena extensa de modelos base (jrubiosainz, rusmezhak, DenRakEiw), con más de cien entradas en el campo `base_model` y relación `merge`. La innovación de esta versión respecto a su predecesora (`tug-rating-v190`) es exclusivamente en las "rating tapes": el autor añadió más búsqueda local sobre los mismos combates, obteniendo una puntuación de 169,726824 cm frente a 169,726655 cm de v190 y 169,726809 cm del líder jrubiosainz en el momento de construir la ficha. La red subyacente es idéntica a la de v190, de modo que en combates de copa se comporta exactamente igual.

El modelo destaca por su especialización estrecha: la política de la red fue afinada por refuerzo (RL) contra el campo de copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. El repo ocupa 0,0 GB, cuenta con 0 descargas y 0 likes en el momento de la consulta, y el peso se distribuye en formato ONNX según las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control; formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo (tipo de red, número de capas, número de parámetros). Las etiquetas indican un artefacto ONNX con la librería `microduck` y la categoría `microduck-policy`, encuadrado en la Microduck Arena. El autor indica que la red subyacente corresponde a la de `tug-rating-v190` y que las únicas diferencias de esta versión respecto a v190 son las rating tapes, resultado de más búsqueda local sobre los mismos combates.

El procedimiento de entrenamiento documentado es: fine-tuning por refuerzo (RL) contra el campo de copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak. Las cinco bouts de rating se heredan de las publicadas por jrubiosainz y han sido mejoradas de forma iterativa por búsqueda local del autor y de DenRakEiw, cada uno partiendo de las cintas publicadas del otro. El autor indica que su búsqueda aporta una ganancia de entre 0,00000 y 0,0013 cm sobre cada bout.

## Capacidades

- Control de un agente en la tarea Tug of War de la Microduck Arena, en entorno simulado.
- Inferencia exportada a ONNX (consumo mediante la librería `microduck`).
- Comprobado en combates de copa equivalentes a `tug-rating-v190` (mismo comportamiento que v190 en ese modo).
- Participación en la clasificación de rating de la Arena con puntuación de 169,726824 cm.
- No hay capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling: el pipeline es `robotics`.

## Casos de uso

- Competición en la Microduck Arena: subir el modelo como entrada para la modalidad Tug of War y compararlo contra otras políticas públicas del Space `pollen-robotics/microduck-arena`.
- Investigación en optimización de políticas por RL: tomar la red como base y reintentar búsqueda o refuerzo sobre la cadena de merges para mejorar la puntuación de rating, que aquí sólo mejora 0,00017 cm respecto a v190.
- Reproducción de experimentos de remix/merge: usar el listado exhaustivo de `base_model` (más de 100 entradas) para trazar la genealogía de variantes y estudiar cómo evoluciona la puntuación a lo largo de la cadena de bouts.
- Evaluación comparativa de políticas: medir el rendimiento de `tug-rating-v191` frente a los "search remix" de jrubiosainz y las variantes de DenRakEiw bajo reglas de la Arena.
- Validación de pipelines ONNX en robótica simulada: integrar el artefacto en un flujo de inferencia ONNX (runtime no especificado) para tareas de control en simulación antes de transferir ideas a hardware real.
- Generación de datos de combate para análisis: usar la política como oponente/simulacro y recoger trayectorias de bouts para entrenar o depurar nuevos controladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Sí consta, en el texto de la model card, la puntuación de competición (rating) en unidades cm, que se transcribe a continuación:

| Modelo | Rating (cm) | Notas |
|---|---|---|
| `alinalabaz/microduck-tug-rating-v191` | 169,726824 | Esta versión |
| `alinalabaz/microduck-tug-rating-v190` | 169,726655 | Red subyacente idéntica |
| `jrubiosainz/tug-r1262` (search remix) | 169,726809 | Líder en el momento de construir v191 |

No hay otras métricas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni tamaño de tensor).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no obstante, el tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto muy ligero y compatible en principio con CPU y GPU de consumo, aunque el dato no está confirmado.
- Opciones de despliegue: el fichero se publica en ONNX, por lo que puede ejecutarse con un runtime ONNX; el autor y las etiquetas indican la librería `microduck`. No hay referencias a vLLM, llama.cpp, Ollama ni TGI (no aplicables a la categoría).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (rating cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v191` | no disponible | no disponible | 169,726824 | no disponible | Hugging Face (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v190` | no disponible | no disponible | 169,726655 | no disponible | Hugging Face |
| `jrubiosainz/tug-r1262` (search remix) | no disponible | no disponible | 169,726809 | no disponible | Hugging Face |

Las tres variantes pertenecen a la misma familia de políticas `microduck` para la modalidad Tug of War. La diferencia de puntuación entre v191 y el líder jrubiosainz es de 0,000015 cm, y respecto a v190 de 0,000169 cm. No se dispone de otros modelos comparables fuera de esta familia.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor indica explícitamente "Simulation only" y "Not a controller for a real robot". No debe desplegarse en hardware.
- Licencia no disponible: no consta el tipo de licencia ni las condiciones de uso comercial; la ausencia del campo impide asumir permisos de redistribución o uso comercial.
- Comportamiento idéntico a v190: la única diferencia es la rating tape, de modo que en combates de copa el rendimiento es exactamente el mismo que en v190.
- Margen de mejora mínimo respecto a competidores: la diferencia con jrubiosainz es de 0,000015 cm, dentro del orden de las variaciones menores; no hay garantía de que la mejora se sostenga en una nueva evaluación.
- Cadena de dependencias muy masiva: el campo `base_model` incluye más de 100 entradas; el propio autor admite que el límite de 100 entradas de Hugging Face obliga a resumir el linaje, con pasos antiguos sólo consultables en fichas anteriores. Reproducir el entrenamiento exacto es laborioso.
- Ausencia total de documentación técnica: no hay arquitectura, parámetros, contexto, datos de entrenamiento detallados ni benchmarks de la red subyacente; la ficha se limita a la parte de rating y al proceso de remix.
- Sin señales de tracción: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso.
- Riesgo de sobreajuste a los bouts específicos de la Arena: el ajuste se realizó frente al campo de copa y a cintas concretas, por lo que la generalización fuera de esas condiciones no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v191
- Microduck Arena (Space de pollen-robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entradas previas del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v190
- Familias competidoras en la Arena: https://huggingface.co/jrubiosainz (variantes `microduck-tug-r*` y `microduck-tug-cup7-rocm-*`)
