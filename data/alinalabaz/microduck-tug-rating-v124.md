# alinalabaz/microduck-tug-rating-v124

## Resumen

`microduck-tug-rating-v124` es una política neuronal publicada por el usuario de Hugging Face `alinalabaz` para la competición Tug of War de la Microduck Arena, un espacio de simulación alojado en Hugging Face Spaces. No es un modelo de lenguaje ni un controlador para un robot real: el propio autor indica de forma explícita que se trata de un artefacto de simulación, una entrada ("entry") destinada a competir en esa arena.

Técnicamente es el resultado de una fusión de pesos (`base_model_relation: merge`) construida a partir de decenas de repositorios previos de la misma familia —principalmente de `jrubiosainz`, `DenRakEiw` y `rumezhak`—, con una búsqueda local propia que aporta ganancias marginales de entre 0,00000 y 0,0003 cm sobre los bouts de origen. La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v123` del mismo autor; cambia el punto de partida de los bouts de clasificación (semilla 5), que ahora arrancan del remix `tug-r773 search remix` de `jrubiosainz`.

Su relevancia es acotada y muy específica: serve como registro reproducible de una cadena de remezclas y de la evolución de una puntuación de clasificación (169,323637 cm en la edición del 28 de diciembre de 2026), dentro de un ecosistema de iteración rápida y comunitaria alrededor de la arena. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere pesos muy pequeños o incompletos en el espejo del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para simulación robótica; el autor no detalla capas ni tipo de red, solo menciona "last layer re-tuned" en el modelo de origen) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica como modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el tag `onnx` sugiere exportación a ONNX, sin detalle de precisiones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio se etiqueta con `onnx` y la librería `microduck` |

## Arquitectura y entrenamiento

El autor no publica detalles de la arquitectura interna: no se especifica número de capas, dimensiones, función de activación ni si se trata de un MLP, un transformer pequeño o una red recurrente. Lo que sí se documenta es el procedimiento de construcción. El modelo es un merge de pesos que combina las redes y los bouts de decenas de repositorios de la familia `microduck-tug` y `microduck-git-pull-force`, con `base_model_relation: merge` y una lista de modelos base que agota el límite de 100 entradas que permite el Hub.

El entrenamiento combina dos fuentes. Por un lado, los bouts de clasificación de la semilla 5 parten ahora de `jrubiosainz/microduck-tug-r773 search remix`; por otro, la red de fondo es la de `tug-rating-v123` "answer for answer", de modo que en un bout de copa el comportamiento es idéntico al de esa versión. Además, el autor describe un ajuste fino por refuerzo contra el campo de la copa realizado en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada). La búsqueda local del autor y la de `DenRakEiw` se han ido encadenando a partir de las cintas ("tapes") publicadas por el otro.

## Capacidades

- Generación de acciones de control dentro de la simulación Tug of War de la Microduck Arena (tarea de tracción por equipos).
- Participación en bouts de clasificación ("rating bouts") de la semilla 5 y en bouts de copa ("cup bouts").
- Comportamiento idéntico al de `tug-rating-v123` en bouts de copa, al compartir red.
- Reproducibilidad del linaje: la model card documenta la fuente de cada bout y la ganancia de la búsqueda local (0,00000 a 0,0003 cm).
- Exportación en formato ONNX (según los tags del repositorio).
- No se documentan capacidades de lenguaje, visión, audio, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: cargar el modelo como entrada en el Space `pollen-robotics/microduck-arena` y enfrentarlo en bouts de copa contra otras políticas, aprovechando que su red coincide con la de `tug-rating-v123` para aislar el efecto del punto de partida de los bouts de clasificación.
- Investigación sobre fusión de pesos ("model merging") en políticas de control: la cadena de 100 modelos base permite estudiar cómo se propaga la puntuación de clasificación a lo largo de sucesivos merges y búsquedas locales.
- Reproducción de experimentos de búsqueda local: el autor documenta ganancias de 0,00000 a 0,0003 cm por bout, lo que sirve como referencia para calibrar el ruido de medida del simulador.
- Análisis de linaje de modelos comunitarios: el repositorio es un caso de estudio de trazabilidad en el Hub, con límite de 100 entradas `base_model` y referencias cruzadas a las cards anteriores.
- Benchmarking de políticas en simulación sin riesgo físico: al ser un artefacto solo de simulación, es adecuado para pipelines de evaluación automática en CI que ejecuten bouts y comparen puntuaciones.
- Docencia sobre entrenamiento por refuerzo aplicado a robótica simulada: el procedimiento descrito (siete ejecuciones de RL contra el campo de la copa, partiendo de un modelo de terceros) es un ejemplo concreto de ajuste fino iterativo en comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico de rendimiento es la puntuación de clasificación declarada por el autor:

| Metrica | Valor |
|---|---|
| Puntuacion de clasificacion (edicion 2026-12-28) | 169,323637 cm |
| Puntuacion de `tug-rating-v123` (mismo autor) | 169,196360 cm |
| Puntuacion de `tug-r773 search remix` (jrubiosainz, lider al construir este modelo) | 169,323611 cm |
| Ganancia de la busqueda local por bout | 0,00000 a 0,0003 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio figura como 0.0 GB y no se publican recuentos de parámetros, por lo que no es posible estimar memoria.
- GPU recomendadas: no disponible. Al tratarse de una política de simulación de tamaño aparentemente reducido, no se documenta hardware de referencia.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: el repositorio se etiqueta con la librería `microduck` y formato `onnx`; la ejecución prevista es a través de la Microduck Arena en Hugging Face Spaces. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (puntuacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v124` (este) | no disponible | no aplica | 169,323637 cm | no disponible | Hub, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | no disponible | no aplica | 169,196360 cm | no disponible | Hub |
| `jrubiosainz/microduck-tug-r773` (search remix) | no disponible | no aplica | 169,323611 cm | no disponible | Hub |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no aplica | no disponible | no disponible | Hub |

La comparación se limita a la familia `microduck-tug`, ya que no se han identificado modelos comparables fuera de ella en la información disponible.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo es "simulation only" y que no es un controlador para un robot real. No debe desplegarse en hardware físico.
- La red subyacente es idéntica a la de `tug-rating-v123`; en bouts de copa el comportamiento es el mismo, por lo que la versión no aporta ninguna mejora funcional más allá del punto de partida de los bouts de clasificación.
- Las ganancias declaradas por la búsqueda local son extremadamente pequeñas (hasta 0,0003 cm) y la diferencia frente al líder previo es de 0,000026 cm, lo que está dentro del ruido plausible de la simulación; no debe interpretarse como una mejora robusta.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribución.
- No se documentan idiomas ni sesgos, porque el artefacto no es un modelo de lenguaje.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la ausencia de especificaciones técnicas impide verificar el comportamiento fuera del entorno de la arena.
- El repositorio muestra 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que puede indicar pesos no espejados o incompletos en el Hub; conviene verificar los archivos antes de intentar su carga.
- La lista de modelos base agota el límite de 100 entradas del Hub, de modo que el linaje completo solo es reconstruible consultando las cards de las entradas anteriores del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v124
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-r773-44abdc88
- Modelo base del ajuste por refuerzo: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de origen: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Versión anterior del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Repositorio de origen de la familia ROCm: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
