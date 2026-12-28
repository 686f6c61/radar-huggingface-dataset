# alinalabaz/microduck-tug-rating-v171

## Resumen

`microduck-tug-rating-v171` es una política de control para robótica, publicada por el usuario alinalabaz en Hugging Face dentro del ecosistema Microduck (Pollen Robotics). No es un modelo de lenguaje: es una red neuronal pequeña exportada en ONNX que genera acciones de control para el juego "Tug of War" de la Microduck Arena, un entorno de simulación. El modelo se distribuye como un "remix" que fusiona (merge) más de cien checkpoints previos de la cadena de búsqueda de la comunidad, y añade una búsqueda local propia sobre las cinco "rating bouts" del autor.

La model card es explícita: "Simulation only. An entry for the Microduck Arena Tug of War. Not a controller for a real robot." Es decir, el modelo está pensado exclusivamente para competir en la arena simulada, no para desplegarse en un robot físico. El repositorio tiene un tamaño de 0.0 GB (vacío o con pesos mínimos), 0 descargas y 0 likes en el momento de la consulta, lo que indica un experimento de nicho dentro de una comunidad reducida de búsqueda evolutiva de políticas.

Su relevancia es acotada: sirve como ejemplo de entrenamiento por refuerzo y búsqueda iterativa (remixes encadenados) aplicado a políticas de control de dimensión muy reducida, y como referencia para entender el formato de competición de la Microduck Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy network) para control robótico; arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a una política de control) |
| Tipos de cuantizacion | no disponible; el formato publicado es ONNX |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repo | 0.0 GB |
| Modelo base | merge de más de 100 checkpoints (jrubiosainz/microduck-tug-*, DenRakEiw/microduck-songkran-duck-tug14, rumezhak/microduck-tug-cup7-tug14-search-own, entre otros) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, dimensiones, función de activación). Lo que sí se detalla es el proceso de construcción: el modelo es un **merge** de más de cien checkpoints de la cadena de búsqueda de la comunidad, con `base_model_relation: merge`. La model card indica que la red subyacente es idéntica, "answer for answer", a la de `tug-rating-v170`, por lo que en un "cup bout" este fichero se comporta exactamente igual que aquel.

El entrenamiento combina dos fuentes. Por un lado, las cinco "rating bouts" parten de los bouts publicados por jrubiosainz y han sido mejoradas iterativamente por búsqueda local del propio autor y de DenRakEiw, cada uno partiendo de las cintas publicadas por el otro. Por otro, la red del "cup bout" se obtuvo por **reinforcement learning** contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak). La ganancia de la búsqueda local del autor sobre cada bout fuente se sitúa entre 0.00000 y 0.0004 cm.

El resultado reportado es una puntuación de rating de **169.723438 cm**, ligeramente por encima de `tug-rating-v170` (169.723324) y de `jrubiosainz/microduck-tug-r1114 search remix` (169.723432), que era el líder en el momento de construir este modelo.

## Capacidades

- Generación de acciones de control para el juego Tug of War en la Microduck Arena (simulación).
- Participación en "rating bouts" y "cup bouts" de la arena.
- Comportamiento idéntico a `tug-rating-v170` en cup bouts (misma red subyacente).
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Ejecución en formato ONNX, apta para inferencia ligera.

## Casos de uso

- Competición en la Microduck Arena: el modelo se carga como participante en los bouts de Tug of War del espacio de Pollen Robotics, donde compite contra otras políticas de la comunidad. Es su único uso previsto según la model card.
- Benchmark de búsqueda evolutiva de políticas: investigadores que estudian remixes encadenados y búsqueda local pueden usar este checkpoint como referencia de una cadena de más de cien merges y medir la ganancia marginal (0.00000–0.0004 cm) de cada paso.
- Estudio de entrenamiento por refuerzo en entornos simulados de bajo coste: las siete ejecuciones de RL contra el campo de la copa sirven como caso práctico de ajuste fino de políticas pequeñas partiendo de un checkpoint de la comunidad.
- Reproducción de experimentos de merge de modelos: el listado exhaustivo de `base_model` permite reconstruir la genealogía de la política y reproducir el proceso de fusión.
- Evaluación de robustez de políticas en simulación: comparar el comportamiento de esta política frente a `tug-rating-v170` y `tug-r1114 search remix` en condiciones idénticas de bout.
- Docencia sobre formatos ONNX para robótica: el modelo ilustra el empaquetado de una política de control como artefacto ONNX con pipeline `robotics` y librería `microduck`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la puntuación de rating en la arena:

| Metrica | Valor |
|---|---|
| Rating (cm) | 169.723438 |
| Rating de `tug-rating-v170` | 169.723324 |
| Rating de `jrubiosainz/microduck-tug-r1114 search remix` | 169.723432 |
| Ganancia de búsqueda local por bout | 0.00000 a 0.0004 cm |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el formato es ONNX, por lo que la huella es mínima.
- GPU recomendadas: no disponible; por el tamaño del artefacto, cualquier GPU consumer es suficiente, aunque no se especifica.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño del repositorio.
- Opciones de despliegue: inferencia ONNX (ONNX Runtime); la librería `microduck` y el espacio Microduck Arena de Pollen Robotics.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-rating-v171 | no disponible | no aplica | 169.723438 | no disponible | Hugging Face (0 descargas) |
| microduck-tug-rating-v170 | no disponible | no aplica | 169.723324 | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r1114 search remix | no disponible | no aplica | 169.723432 | no disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug14 | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente que no es un controlador para un robot real.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje).
- Limitaciones de contexto o idioma: no aplica.
- El modelo depende de la cadena de checkpoints de la comunidad; su comportamiento en cup bouts es idéntico a `tug-rating-v170`, por lo que la mejora es marginal (del orden de 0.0001 cm en rating).
- Repositorio de 0.0 GB y sin descargas ni likes: la disponibilidad efectiva de los pesos no está garantizada por los metadatos.
- La lista de `base_model` está limitada a 100 entradas por el Hub; la genealogía completa solo se reconstruye consultando las cards de entradas anteriores del autor.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v171
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base citado: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base citado: https://huggingface.co/jrubiosainz/microduck-tug-r1114-8a556feb
