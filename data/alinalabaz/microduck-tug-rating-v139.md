# alinalabaz/microduck-tug-rating-v139

## Resumen

`alinalabaz/microduck-tug-rating-v139` es una política entrenada para la competición de robótica simulada Tug of War de la Microduck Arena, alojada en Hugging Face Spaces por Pollen Robotics. El modelo no controla un robot real: es una entrada de simulación que compite en "bouts" (combates) dentro de la arena, optimizando la métrica de distancia de arrastre (rating en centímetros). Lo publica el usuario `alinalabaz` como actualización diaria de su cadena de remixes.

La ficha corresponde al refresco de rating del 28 de diciembre de 2026 (versión v139). Según la model card, la red subyacente es idéntica a la de su entrada anterior `tug-rating-v138` ("answer for answer"): el único cambio son las cintas de rating, que incorporan más búsqueda local sobre los mismos combates. El rating declarado es 169,640049 cm, frente a 169,639450 cm de v138 y 169,639452 cm de la entrada de `jrubiosainz` que lideraba el ranking en el momento de construirla.

La política se entrenó por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`. El repositorio es de tamaño 0,0 GB, con librería `microduck`, pipeline `robotics` y formato de pesos ONNX según las etiquetas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación robótica; red neuronal de la que no se detalla topología) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en ONNX; no se listan niveles de cuantización) |
| Idiomas soportados | no disponibles (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la topología de la red (número de capas, dimensiones, tipo de capa), por lo que la arquitectura concreta no está disponible. Sí se documenta el proceso de entrenamiento: la política se obtuvo mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones encadenadas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. Ese modelo base es a su vez un ajuste de la última capa de `DenRakEiw/microduck-songkran-duck-tug14` realizado por `rumezhak`.

La entrada v139 es un remix con una parte propia: sus cinco combates de rating parten de combates publicados por `jrubiosainz` y han sido mejorados sucesivamente por búsqueda local del autor y de `DenRakEiw`, cada uno partiendo de las cintas publicadas por el otro. La model card indica una ganancia de búsqueda local de entre 0,00000 y 0,0030 cm por combate. El campo `base_model` del repositorio declara relación `merge` y lista decenas de repositorios previos de la cadena (límite de 100 entradas en el Hub), lo que refleja la naturaleza acumulativa del linaje.

## Capacidades

- Control de política para el entorno simulado Tug of War de la Microduck Arena (pipeline `robotics`).
- Evaluación en combates ("bouts") contra el campo de la copa, con métrica de distancia de arrastre en centímetros.
- Ejecución en formato ONNX, coherente con el despliegue en la arena de Hugging Face Spaces.
- Reproducción exacta del comportamiento de red de `tug-rating-v138` en combates de copa (la model card afirma que responde igual "answer for answer").
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo: es un modelo de control, no un modelo de lenguaje.
- No se documentan modos especiales (thinking, visión, audio) ni cuantizaciones alternativas.

## Casos de uso

- Competición en la Microduck Arena: participar en el ranking de Tug of War con la métrica de rating en centímetros, donde esta entrada declara 169,640049 cm, ligeramente por encima de v138 y de la entrada líder de `jrubiosainz` en el momento de su construcción.
- Investigación en búsqueda local sobre cintas de rating: el modelo documenta explícitamente ganancias de 0,00000 a 0,0030 cm por combate, útil como referencia para estudiar cómo pequeñas mejoras de búsqueda se acumulan en el ranking.
- Reproducción de experimentos de RL encadenado: el linaje de siete ejecuciones partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` sirve como caso de estudio de ajuste iterativo contra un campo de oponentes fijo.
- Benchmarking de políticas en simulación robótica: al ser un entorno de simulación con métrica numérica objetiva, permite comparar políticas de control de forma reproducible.
- Estudio de remixes y fusión de pesos: la relación `merge` y el uso de decenas de modelos base documentan un flujo de trabajo de mezcla y refinamiento incremental.
- Evaluación de formatos de despliegue ONNX en Spaces: el repositorio usa el formato ONNX y la librería `microduck`, lo que permite probar la integración en la arena sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es el rating de la competición: 169,640049 cm para v139, frente a 169,639450 cm de `tug-rating-v138` y 169,639452 cm de la entrada de `jrubiosainz` ("tug-r891 search remix") que lideraba el ranking cuando se construyó esta versión.

| Métrica | v139 | v138 | jrubiosainz tug-r891 (líder al construir) |
|---|---|---|---|
| Rating (cm) | 169,640049 | 169,639450 | 169,639452 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0,0 GB y la model card no detalla el tamaño de la red.
- GPU recomendadas: no disponible; no se especifican modelos de GPU en la documentación.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX y el tamaño de repositorio nulo sugieren que la inferencia es ligera, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: librería `microduck` y formato ONNX; la model card enlaza la Microduck Arena en Hugging Face Spaces como entorno de ejecución. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Relación con v139 |
|---|---|---|---|
| alinalabaz/microduck-tug-rating-v139 | Política RL, ONNX | 169,640049 | Esta entrada |
| alinalabaz/microduck-tug-rating-v138 | Política RL, ONNX | 169,639450 | Misma red; solo cambian las cintas de rating |
| jrubiosainz/microduck-tug-r891 (search remix) | Política RL | 169,639452 | Líder del ranking al construir v139 |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política RL | no disponible | Punto de partida del entrenamiento RL de v139 |
| DenRakEiw/microduck-songkran-duck-tug14 | Política RL | no disponible | Base de `rumezhak/microduck-tug-cup7-tug14-search-own` |

No se dispone de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada; la comparación se limita a la métrica de rating y a la relación de linaje.

## Limitaciones y advertencias

- La model card advierte explícitamente: "Simulation only" y "Not a controller for a real robot". No debe usarse en robótica física.
- Licencia no disponible: no se puede asumir uso comercial sin verificar los términos con el autor.
- Idiomas y contexto no disponibles; no es un modelo de lenguaje, por lo que no aplica evaluación de sesgos lingüísticos.
- La diferencia de rating frente a v138 es de 0,000599 cm y frente a la entrada líder de `jrubiosainz` es de 0,000597 cm: la mejora reportada es marginal y depende de la precisión de la métrica de la arena.
- La red subyacente es idéntica a la de v138; en combates de copa el comportamiento es el mismo, por lo que el cambio real de rendimiento proviene únicamente de las cintas de rating incluidas.
- El campo `base_model` está limitado a 100 entradas en el Hub; la model card indica que el linaje completo está repartido entre las fichas de entradas anteriores, lo que dificulta auditar la cadena completa desde este repositorio.
- No hay benchmarks externos (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0,0 GB; conviene verificar la integridad de los artefactos antes de usarlo en producción o en pipelines automatizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal del RL: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la cadena: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada de referencia del ranking: https://huggingface.co/jrubiosainz/microduck-tug-r891 (search remix; el identificador exacto no aparece completo en la información proporcionada)
