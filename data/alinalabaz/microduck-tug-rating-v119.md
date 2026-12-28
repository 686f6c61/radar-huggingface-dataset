# alinalabaz/microduck-tug-rating-v119

## Resumen

`alinalabaz/microduck-tug-rating-v119` es una política de control para robots simulados publicada en el ecosistema Microduck, orientada específicamente a la competición Tug of War de la Microduck Arena. El modelo lo publica el usuario `alinalabaz` y su pipeline declarado es `robotics`. Se trata de una entrada de competición: según la model card, está destinada únicamente a simulación y no es un controlador válido para un robot real.

La política deriva de una cadena de mezclas y ajustes incrementales: parte de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14`), sobre la que se han aplicado siete ejecuciones sucesivas de aprendizaje por refuerzo contra el campo de rivales de la copa, y posteriormente una búsqueda local sobre cintas de combates («rating tapes») hasta la versión `tug-rating-v118`. La v119 es una actualización diaria de esas cintas de rating: la red subyacente es idéntica a la de v118 y solo cambian las cintas de los combates de rating.

Es relevante ahora porque la Microduck Arena mantiene una clasificación competitiva continua en la que líderes como `jrubiosainz/microduck-tug-r745-search-remix` marcan referencias muy próximas (169,196221 cm frente a los 169,196242 cm de esta entrada). El repositorio ocupa 0,0 GB, con 0 descargas y 0 likes en el momento de la consulta, y la librería declarada es `microduck` con etiquetas que incluyen `onnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política de control para robótica simulada (detalles de capas no disponibles); librería `microduck`, etiqueta `onnx` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (política de control, sin interfaz de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según etiqueta `onnx`); no se detallan otros artefactos |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (número de capas, anchura, tipo de entrada o salida). Lo que sí documenta es el procedimiento de obtención: una política inicial tomada de `rumezhak/microduck-tug-cup7-tug14-search-own`, refinada mediante aprendizaje por refuerzo en siete ejecuciones consecutivas contra el campo de la copa Microduck. Sobre ese resultado se ha aplicado búsqueda local compartida con otros autores (`jrubiosainz` y `DenRakEiw`), donde cada participante parte de las cintas publicadas por los demás y aporta mejoras propias.

La versión v119 es un «remix» de rating: la red es, respuesta por respuesta, la misma que la de `tug-rating-v118`, y solo difieren las cintas de rating, con más búsqueda local sobre los mismos combates. Las cinco cintas de rating proceden de combates publicados por `jrubiosainz` y han sido mejoradas por búsqueda local del autor y de `DenRakEiw`, con ganancias declaradas de entre 0,00000 y 0,0008 cm sobre la fuente. La model card advierte que el Hub limita a 100 entradas de `base_model`, por lo que la lista de cabecera conserva el linaje de la red, los repositorios nombrados en el texto y los pasos más recientes de la cadena de combates.

## Capacidades

- Control de políticas para la tarea de Tug of War en la Microduck Arena (simulación).
- Generación de cintas de rating optimizadas por búsqueda local para combates de copa.
- Integración con el formato de políticas `microduck` y artefactos en ONNX.
- Compatibilidad de linaje con modelos de la misma familia (`microduck-tug-*`, `microduck-git-pull-force-*`, `microduck-songkran-*`).
- Capacidad verbalizable de razonamiento, código, matemáticas, visión, tool calling o multilingüismo: no disponible; no son capacidades de este tipo de modelo.
- Capacidad de agente o multi-step reasoning: no disponible.

## Casos de uso

- Evaluación en la Microduck Arena (Tug of War): la entrada está pensada para competir en la modalidad de rating; en un combate de copa se comporta exactamente como `tug-rating-v118` porque comparte red.
- Reproducción de resultados de la clasificación: las cinco cintas de rating documentadas permiten replicar la puntuación declarada de 169,196242 cm y auditar el origen de cada combate.
- Benchmarking de políticas rivales en simulación: sirve como referencia cercana al líder actual (169,196221 cm) para medir mejoras milimétricas de otras políticas.
- Investigación en búsqueda local sobre cintas de combate: el modelo documenta explícitamente las ganancias por búsqueda (0,00000 a 0,0008 cm), lo que facilita estudiar el efecto de la optimización sobre resultados de competición.
- Punto de partida para futuros fines de ajuste: al conservar el linaje completo de la red, es una base trazable para nuevas rondas de RL o de mezcla por otros autores.
- Análisis de linajes de modelos de robótica simulada: la lista extensa de `base_model` y relaciones `merge` permite reconstruir la evolución de la familia Microduck Tug.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento declarado es la puntuación de rating de la competición: 169,196242 cm.

| Metrica | microduck-tug-rating-v119 | microduck-tug-rating-v118 | jrubiosainz/microduck-tug-r745 (líder al construir) |
|---|---|---|---|
| Rating declarado (cm) | 169,196242 | 169,196219 | 169,196221 |
| Red subyacente | Igual a v118 | — | — |
| Cintas de rating | Más búsqueda local sobre los mismos combates | — | — |

## Requisitos de hardware

- El repositorio ocupa 0,0 GB según el Hub, por lo que el artefacto es de tamaño muy reducido; no se publica el número de parámetros ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del repositorio es previsible que sí, pero no se documenta.
- El autor indica que el modelo es solo para simulación y no es un controlador para un robot real; el despliegue se hace a través del entorno Microduck y de la Microduck Arena (Space de Pollen Robotics).
- vLLM, llama.cpp, Ollama o TGI no son aplicables: el formato es ONNX y la librería es `microduck`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v119 | no disponible | no disponible | 169,196242 | no disponible | Hugging Face (0 descargas) |
| alinalabaz/microduck-tug-rating-v118 | no disponible | no disponible | 169,196219 | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r745 (search remix) | no disponible | no disponible | 169,196221 | no disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | no disponible | no disponible | no disponible | no disponible | Hugging Face (base de este modelo) |

## Limitaciones y advertencias

- Solo simulación: la model card afirma explícitamente que no es un controlador para un robot real; usar sus salidas en hardware físico no está respaldado por el autor.
- En combates de copa se comporta de forma idéntica a `tug-rating-v118`, porque la red es la misma; la diferencia solo existe en las cintas de rating.
- Las ganancias sobre la versión anterior son del orden de 0,00002 cm (169,196242 frente a 169,196219), lo que sitúa el resultado dentro de una horquilla de optimización muy estrecha; no debe interpretarse como una mejora cualitativa de capacidad.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Idiomas no disponibles: no aplica como modelo de lenguaje.
- Linaje muy largo y dependiente de mezclas: la lista de `base_model` está truncada por el límite de 100 entradas del Hub, y la propia model card remite a tarjetas anteriores para los pasos antiguos, lo que complica la trazabilidad completa.
- Sin datos de sesgos, alucinación o evaluación fuera de la competición; cualquier uso distinto del Tug of War de Microduck no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v119
- Modelo anterior: https://huggingface.co/alinalabaz/microduck-tug-rating-v118
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Líder competidor `jrubiosainz/microduck-tug-r745`: https://huggingface.co/jrubiosainz/microduck-tug-r745
- Perfil del autor: https://huggingface.co/alinalabaz
