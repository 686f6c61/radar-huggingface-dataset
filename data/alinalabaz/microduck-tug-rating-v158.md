# alinalabaz/microduck-tug-rating-v158

## Resumen
`alinalabaz/microduck-tug-rating-v158` es una política para el entorno de simulación Tug of War de la Microduck Arena de Pollen Robotics, publicada por el usuario alinalabaz. No es un modelo de lenguaje ni un controlador para un robot real: la propia model card indica explícitamente que se trata de una entrada de simulación, con pipeline de robotics y librería `microduck`, orientada a competir en las eliminatorias (bouts) del torneo.

El archivo es una actualización diaria ("rating refresh") fechada el 28 de diciembre de 2026 y de tipo remix: las cinco eliminatorias de clasificación parten del remix de búsqueda `tug-r1031 search remix` de jrubiosainz y la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v157`. La model card reporta una puntuación de 169,721314 cm frente a los 169,720690 cm de la versión anterior y los 169,721311 cm del liderbord provisional de jrubiosainz.

Su relevancia es acotada pero clara para quien trabaja con el ecosistema Microduck: documenta el linaje de fusiones y la cadena de semillas de las eliminatorias, y sirve como referencia de trazabilidad de una política muy próxima al límite superior del ranking. El tamaño del repositorio es de 0,0 GB y no se han publicado descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política para simulador de robotics, formato ONNX; no se detalla si es red neuronal densa, MLP o transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (etiqueta `onnx`; tamaño del repositorio 0,0 GB) |
| Libreria / framework | microduck |
| Pipeline tag | robotics |
| Tipo de artefacto | policy / arena entry (`microduck-policy`, `microduck-arena`) |
| Relacion con el modelo base | merge |
| Entradas de `base_model` | más de 100, limitadas al máximo de 100 permitidas por el Hub |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de la red: no indica número de capas, dimensión de las activaciones, tipo de bloque ni función de pérdida. Lo único confirmado es que los pesos se publican en formato ONNX con la librería `microduck` y que la red es exactamente la misma que la de `tug-rating-v157`, por lo que en un combate de copa se comporta de forma idéntica.

El proceso de obtención descrito es el siguiente: los cinco bouts de rating parten de los bouts publicados por jrubiosainz y se refinan de forma iterativa mediante búsqueda local del propio autor, con ganancias declaradas entre 0,00000 y 0,0021 cm respecto al punto de partida. Para los combates de copa, la model card describe un ajuste por aprendizaje por refuerzo (RL) contra el campo de la copa en siete ejecuciones consecutivas, partiendo del modelo `tug-cup7-tug14-search-own` de rumezhak, que a su vez deriva de `songkran-duck-tug14` de DenRakEiw con su última capa reajustada. No se detallan el número de tokens, la composición del dataset ni si se empleó RLHF, DPO u otros métodos; en un entorno de robótica simulada, el equivalente son episodios de interacción, pero no se especifica su volumen.

## Capacidades
- Control de una política de tracción en el simulador Microduck Tug of War.
- Participación en eliminatorias de clasificación (rating bouts) y en combates de copa (cup bouts).
- Ejecución en formato ONNX, lo que facilita la integración en pipelines de inferencia de la librería `microduck`.
- Capacidad de fusionarse (etiqueta `merge`) con los modelos base del linaje, lo que permite combinar pesos de distintas iteraciones.
- No se ha documentado ninguna capacidad de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, porque el modelo no pertenece a esa categoría.
- No se ha documentado ningún modo especial (thinking mode, audio u otros).

## Casos de uso
- **Investigación sobre fusión de políticas en robótica simulada**: reproducir el linaje declarado en `base_model` (jrubiosainz, DenRakEiw, rumezhak y el propio historial de rating) y medir cómo la fusión de pesos afecta a la puntuación de la arena.
- **Benchmarking de búsqueda local en política continua**: emplear la diferencia reportada (0,00000 a 0,0021 cm por bout) como señal para calibrar el presupuesto de búsqueda y la ganancia marginal de cada iteración.
- **Validación de una política de torneo antes de subirla**: usar `tug-rating-v158` como referencia de puntuación (169,721314 cm) para comprobar si una variante candidata se acerca o supera ese umbral.
- **Auditoría de trazabilidad de artefactos en Hugging Face**: la model card enumera explícitamente todos los repositorios base y el orden de las iteraciones, útil para reconstruir el historial de una competición simulada.
- **Integración de inferencia ONNX en un servidor de simulación de bajo coste**: al publicarse en ONNX y ocupar 0,0 GB, el modelo puede cargarse en un proceso de Python con la librería `microduck` en máquinas modestas sin acelerador dedicado.
- **Comparación de metodologías de RL frente a búsqueda local**: la política de copa proviene de siete ejecuciones de RL y la de rating de búsqueda local sobre bouts, lo que permite contrastar ambas aproximaciones dentro del mismo entorno.
- **Estudio de artefactos derivados de remixes**: la model card indica que este archivo tapa un límite del Hub (100 entradas de `base_model`) y documenta cómo se trunca el linaje; puede usarse para diseñar estrategias de versionado en repos de entradas de arena.

## Benchmarks y rendimiento
La model card no publica métricas convencionales (MMLU, HumanEval, GSM8K no aplican). El único indicador de rendimiento declarado es la puntuación de la arena, expresada en centímetros:

| Metrica | Valor |
|---|---|
| Rating de `microduck-tug-rating-v158` | 169,721314 cm |
| Rating de `microduck-tug-rating-v157` (versión anterior del propio autor) | 169,720690 cm |
| Rating del liderbord provisional de jrubiosainz (`tug-r1031 search remix`) en el momento de la construcción | 169,721311 cm |
| Ganancia por bout de búsqueda local | entre 0,00000 y 0,0021 cm |

No se han publicado resultados de benchmarks adicionales en la información disponible. La diferencia entre las tres puntuaciones es de magnitud inferior a los 0,001 cm, lo que apunta a una convergencia al límite de precisión reportada y no permite afirmar superioridad robusta.

## Requisitos de hardware
- **VRAM estimada**: no disponible en la documentación; el tamaño del repositorio es de 0,0 GB, por lo que la memoria requerida es mínima, aunque no se cuantifica.
- **GPU recomendadas**: no disponible; no hay indicación de que se necesite GPU. El entorno de referencia de la Microduck Arena y la librería `microduck` suelen ejecutarse en CPU, y los nombres de los modelos base incluyen referencias a ROCm (jrubiosainz), pero no se detalla el hardware objetivo de este archivo.
- **Compatibilidad con GPU de consumo**: probablemente sí, dado el tamaño del artefacto, pero no se confirma en la documentación.
- **Opciones de despliegue**: inferencia ONNX con la librería `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Puntuacion en la arena | Relacion con este archivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v158` | 169,721314 cm | Este archivo; red idéntica a `v157` | no disponible | Pública (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v157` | 169,720690 cm | Versión inmediatamente anterior del mismo autor, red compartida | no disponible | Pública |
| `jrubiosainz/microduck-tug-r1031` (remix de búsqueda) | 169,721311 cm | Líder del liderbord en el momento de la construcción; semilla de las eliminatorias de este archivo | no disponible | Pública |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | Base de partida del ajuste por RL de la política de copa | no disponible | Pública |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | Base de `tug14` reajustada por rumezhak | no disponible | Pública |

## Limitaciones y advertencias
- La propia model card advierte: "Simulation only" y "Not a controller for a real robot". No debe desplegarse sobre hardware físico.
- La licencia no está declarada, por lo que las restricciones para uso comercial son indeterminadas y deben consultarse con el autor antes de cualquier explotación.
- No hay resultados de benchmarks externos ni evaluaciones independientes; las puntuaciones proceden del propio autor y del ranking de la arena.
- La diferencia respecto a `tug-rating-v157` y al modelo de jrubiosainz es del orden de 10⁻⁶ cm y está dentro del ruido de la métrica, por lo que no debe interpretarse como una mejora técnica significativa.
- La lista de `base_model` está truncada al límite de 100 entradas impuesto por el Hub, de modo que el linaje completo solo puede reconstruirse consultando las tarjetas de entradas anteriores del autor.
- El número de descargas es 0 y el archivo se ha creado y actualizado en el mismo intervalo de segundos el 28 de diciembre de 2026, lo que indica que no ha sido validado por la comunidad.
- Sesgos conocidos: no disponibles. Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje). Limitaciones de contexto o idioma: no aplican.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v158
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal nombrado para los bouts de rating: https://huggingface.co/jrubiosainz/microduck-tug-r1031
- Modelo base del ajuste por RL de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Versión anterior del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
