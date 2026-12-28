# alinalabaz/microduck-tug-rating-v150

## Resumen

`alinalabaz/microduck-tug-rating-v150` es una política neuronal publicada en Hugging Face para la competición Tug of War de Microduck Arena, un entorno de simulación de robótica. Lo desarrolla el usuario `alinalabaz` y se distribuye dentro del ecosistema `microduck` (librería propia, pipeline `robotics`, pesos en ONNX). El autor indica de forma explícita que es un modelo de simulación y que no sirve como controlador para un robot real.

El modelo es un remix: la red neuronal subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v149`, pero los combates de clasificación («rating bouts») del seed 4 parten de `jrubiosainz/microduck-tug-r966`. El resultado de clasificación declarado es 169,719722 cm, frente a los 169,719658 cm de `tug-rating-v149` y los 169,719691 cm de `tug-r966 search remix`. Las mejoras conseguidas por búsqueda local sobre cada bout son de entre 0,00000 y 0,0004 cm, es decir, del orden de milésimas de centímetro.

Su relevancia es acotada pero concreta: es una instantánea más de una cadena de iteraciones diarias en la que varios autores (`jrubiosainz`, `DenRakEiw`, `rumezhak`, `alinalabaz`) van mejorando políticas por RL y búsqueda y publicando los resultados para el ranking de la arena. Para un investigador de robótica es un ejemplo de optimización fina (fine-tuning de RL y búsqueda local) sobre políticas pequeñas, con trazabilidad completa de linaje mediante el campo `base_model` (más de 100 entradas, límite que impone el Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal (red de la versión `tug-rating-v149`, sin cambios); estructura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en ONNX |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

Otros metadatos: pipeline `robotics`, librería `microduck`, tamaño del repositorio 0,0 GB (hay que tener en cuenta que la tarjeta puede no reflejar aún todos los ficheros o que el peso es muy pequeño), 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

La ficha del autor no describe capas, dimensiones ni función de pérdida. Lo que sí documenta es el procedimiento de entrenamiento y la procedencia de los pesos. La red es la de `tug-rating-v149`, de modo que la arquitectura coincide con la de ese modelo (no disponible en detalle). En los combates de tipo «cup», el autor indica que la red se afinó por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`.

En los combates de tipo «rating» («rating bouts» del seed 4), los datos de partida son los bouts publicados por `jrubiosainz/microduck-tug-r966`, sobre los que `alinalabaz`, `DenRakEiw` y otros autores aplican búsqueda local de forma alternada, partiendo cada uno de las grabaciones publicadas por el anterior. El autor cuantifica la ganancia de su búsqueda entre 0,00000 y 0,0004 cm. La cadena de `base_model` refleja esta evolución colaborativa: incluye más de un centenar de checkpoints (`tug-r156` hasta `tug-r966`, además de los `git-pull-force-v17`, `songkran-duck-tug14`, `tug-cup7-rocm` y `tug-cup7-tug14-search-own`).

## Capacidades

- Control de una política para el entorno Tug of War de Microduck Arena (simulación).
- Participación en dos modalidades: combates de clasificación («rating») y combates de copa («cup»).
- Inferencia mediante ONNX, ejecutable con la librería `microduck` del ecosistema del autor.
- Exactamente las mismas respuestas que `tug-rating-v149` en combates de copa, según el autor.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling: no es un modelo de lenguaje.
- No se documentan capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Estrategia de referencia en Microduck Arena: el modelo sirve como oponente publicado para comparar políticas en los combates Tug of War, ya que la arena solo admite ficheros ONNX y este cumple el formato.
- Reproducción de la cadena de búsqueda: un investigador puede partir de este checkpoint e intentar mejorarlo con su propia búsqueda local, siguiendo el método que documenta el autor (`DenRakEiw` / `alinalabaz` / `jrubiosainz`) y publicando la variante con el campo `base_model`.
- Estudio de linaje y reproducibilidad: con más de 100 entradas de `base_model` y marcas de tiempo diarias, sirve como caso de estudio de cómo se encadena una cadena de mejora incremental entre varios autores en un repositorio público.
- Benchmark de búsqueda local: con ganancias de entre 0,00000 y 0,0004 cm, permite calibrar cuánto rinde la búsqueda local sobre una política ya muy afinada por RL.
- Prueba de integración de ONNX en el ecosistema `microduck`: útil como fichero de validación para pipelines de carga de modelos en la librería del autor.
- Comparación de remixes: al ser una copia exacta de `tug-rating-v149` en comportamiento de copa pero distinta en el punto de partida de los combates de clasificación, puede emplearse para verificar cómo afecta el seed/bout inicial al ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Sí se documenta un único valor de clasificación en la modalidad Tug of War de la arena:

| Métrica | Modelo | Valor |
|---|---|---|
| Retirada de clasificación | `alinalabaz/microduck-tug-rating-v150` | 169,719722 cm |
| Retirada de clasificación | `alinalabaz/microduck-tug-rating-v149` | 169,719658 cm |
| Retirada de clasificación | `jrubiosainz/microduck-tug-r966 search remix` | 169,719691 cm |
| Ganancia de búsqueda local sobre el bout | `alinalabaz/microduck-tug-rating-v150` | 0,00000–0,0004 cm |

## Requisitos de hardware

- No se dispone de medidas de VRAM; los pesos se publican en ONNX y el repositorio figura con 0,0 GB en el Hub, lo que sugiere un modelo de muy pocos parámetros (no confirmado).
- Por su formato y tamaño aparente, cabe presumir que se ejecuta en CPU y en GPUs consumer (RTX 4090 y similares), pero no hay datos de tamaño ni de consumo que lo confirmen.
- No hay información sobre A100, H100 u otros aceleradores.
- Opciones de despliegue: librería `microduck` (asociada al pipeline `robotics`) y runtime de ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de este tipo).
- No se conocen datos de latencia ni de throughput.

## Comparativa con modelos similares

Los comparables más directos son los otros checkpoints de la misma cadena, todos con el mismo formato (ONNX) y disponibles en el Hub:

| Modelo | Tipo | Retirada de clasificación (cm) | Relación con este modelo |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v150` | Remix / RL + búsqueda local | 169,719722 | Este modelo |
| `alinalabaz/microduck-tug-rating-v149` | RL + búsqueda local | 169,719658 | Red idéntica; base de esta versión |
| `jrubiosainz/microduck-tug-r966` (search remix) | RL + búsqueda local | 169,719691 | Punto de partida de los bouts del seed 4 |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | RL + última capa reajustada | No disponible | Origen del fine-tuning de los combates de copa |

No hay datos de parámetros, contexto ni licencia de estos checkpoints en la información disponible, por lo que la comparación se limita a la métrica de la arena y al linaje.

## Limitaciones y advertencias

- El autor advierte de forma explícita: «Simulation only. Not a controller for a real robot». No debe usarse en hardware físico.
- El modelo no es un modelo de lenguaje ni un modelo visión-lenguaje; no tiene generación de texto, razonamiento, código ni tool calling.
- La ganancia declarada sobre la versión anterior es de 0,000064 cm (169,719722 frente a 169,719658), y la ganancia de búsqueda local sobre cada bout es de entre 0,00000 y 0,0004 cm: las cifras son de precisión muy fina y cualquier efecto práctico fuera de la comparativa de la arena es marginal.
- No hay licencia declarada, por lo que no se acredita permiso para uso comercial ni para redistribución en productos.
- No hay información sobre sesgos; al ser una política de control en simulación, el riesgo de sesgo tal como se entiende en modelos generativos no es aplicable.
- Riesgo de «alucinación»: no aplica a este tipo de modelo, pero conviene recordar que la retirada de clasificación se obtiene en un entorno simulado concreto y no garantiza transferencia a otras distribuciónes o tareas.
- Idiomas, contexto y cuantizaciones no disponibles; no se puede asumir compatibilidad con otros runners distintos de ONNX sin probarlo.
- El repositorio tiene 0 descargas y 0 likes y tamaño 0,0 GB en el momento de la consulta; la disponibilidad de ficheros pesados no está confirmada por la metadata.
- El campo `base_model` supera las 100 entradas permitidas por el Hub; el autor indica que las más antiguas están descritas únicamente en la tarjeta de versiones anteriores, lo que dificulta auditar el linaje completo desde esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Versión anterior: https://huggingface.co/alinalabaz/microduck-tug-rating-v149
- Base directa de los bouts: https://huggingface.co/jrubiosainz/microduck-tug-r966
- Base del fine-tuning RL de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de esa base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Otros checkpoints de la cadena: https://huggingface.co/jrubiosainz (perfil con los repositorios `microduck-tug-*`)
