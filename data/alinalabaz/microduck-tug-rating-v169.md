# alinalabaz/microduck-tug-rating-v169

## Resumen

`alinalabaz/microduck-tug-rating-v169` es una política de control para robótica simulada, publicada por el usuario alinalabaz en Hugging Face, destinada al juego Tug of War de la Microduck Arena (un espacio de simulación de Pollen Robotics). No es un modelo de lenguaje ni un controlador para un robot real: la propia model card advierte explícitamente que es "simulation only" y que no debe usarse en hardware físico. Se trata de una entrada de competición, generada como "remix" de un linaje muy extenso de políticas previas (más de cien repositorios base listados en los metadatos).

El modelo se distribuye en formato ONNX y se carga con la librería `microduck`, con pipeline `robotics`. La tarjeta describe una "actualización de rating" del 28 de diciembre de 2026: la política obtiene una puntuación de 169,723158 cm en los combates de rating, frente a 169,723121 cm de su predecesor `tug-rating-v168` y 169,723145 cm del líder anterior, `jrubiosainz/tug-r1094 search remix`. La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v168`, de modo que en un combate de copa se comporta exactamente igual que esta.

La relevancia es acotada pero clara para quien sigue la Microduck Arena: documenta un ciclo de mejora iterativa mediante búsqueda local y aprendizaje por refuerzo sobre redes pequeñas, con ganancias de apenas 0,00000 a 0,0004 cm por iteración. Tamaño de parámetros, arquitectura interna y contexto no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para robótica simulada; detalles de capas no publicados) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica / no disponible (política de control, no modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repositorio | 0,0 GB |
| Relación con modelos base | merge (remix de más de 100 repositorios base) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red (número de capas, dimensiones, tipo de capa de salida). La model card sí describe el procedimiento de entrenamiento en dos frentes. Por un lado, los cinco combates de rating parten de combates publicados por jrubiosainz y han sido refinados sucesivamente por búsqueda local del propio autor y de DenRakEiw, cada uno partiendo de las grabaciones publicadas por el otro; la ganancia de la búsqueda local se sitúa entre 0,00000 y 0,0004 cm. Por otro, la política de copa es una red ajustada mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/songkran-duck-tug14` con su última capa reajustada por rumezhak.

No se indica el número de tokens, la composición de datos ni si hubo etapas de RLHF o DPO, que por otra parte no aplican a una política de control. La tarjeta menciona que la red subyacente coincide respuesta por respuesta con la de `tug-rating-v168`, lo que sugiere que el cambio entre versiones afecta únicamente a las condiciones iniciales de los combates de rating y no a los pesos de la política.

## Capacidades

- Control de políticas en simulación para el juego Tug of War de la Microduck Arena.
- Ejecución de combates de rating y de copa dentro del entorno simulado de Pollen Robotics.
- Compatible con el formato ONNX y la librería `microduck`.
- Linaje de remix que hereda el comportamiento de políticas previas (r1094, cup7, songkran-duck-tug14).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües.
- No es apta para control de robots reales según la propia model card.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: la política puede inscribirse en combates de rating y de copa para medir su rendimiento (169,723158 cm) frente a otras entradas del espacio de simulación.
- Investigación en búsqueda local sobre políticas pequeñas: sirve como punto de partida para estudiar cómo ganancias de entre 0,00000 y 0,0004 cm por iteración se acumulan a lo largo de un linaje de más de cien versiones.
- Análisis de linajes de remix: el listado de más de cien `base_model` permite reconstruir la genealogía de una política de competición y comparar qué ramas aportaron mejoras.
- Reproducción de experimentos de aprendizaje por refuerzo: la descripción del ajuste en siete ejecuciones consecutivas sobre el campo de la copa permite replicar el procedimiento en entornos simulados equivalentes.
- Docencia y divulgación sobre RL en robótica simulada: es un ejemplo compacto (repositorio de 0,0 GB, formato ONNX) de ciclo iterativo de publicación y evaluación en un leaderboard comunitario.
- Integración en pipelines de evaluación automatizada: al cargarse con `microduck` y exportarse a ONNX, puede incorporarse a scripts que ejecuten combates de forma desatendida y registren puntuaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la puntuación de rating en la Microduck Arena, que se recoge en la tabla siguiente junto a las referencias citadas en la model card.

| Modelo | Puntuación de rating (cm) |
|---|---|
| alinalabaz/microduck-tug-rating-v169 | 169,723158 |
| alinalabaz/microduck-tug-rating-v168 | 169,723121 |
| jrubiosainz/microduck-tug-r1094 (search remix) | 169,723145 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y los pesos están en ONNX, pero no se publica el tamaño de la red.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio (0,0 GB) es plausible que quepa en cualquier GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: carga mediante la librería `microduck` y ejecución de pesos ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v169 | Política ONNX (remix) | 169,723158 | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v168 | Política ONNX | 169,723121 | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r1094 (search remix) | Política (base del remix) | 169,723145 | no disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política (base del ajuste de copa) | no disponible | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug14 | Política (base del linaje de copa) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card indica explícitamente "Simulation only" y "Not a controller for a real robot": no debe desplegarse en hardware físico.
- La red subyacente es idéntica a la de `tug-rating-v168`; las diferencias entre ambas versiones se limitan a las condiciones iniciales de los combates de rating.
- Las ganancias de la búsqueda local son extremadamente pequeñas (0,00000 a 0,0004 cm), por lo que la mejora sobre el líder anterior es de 0,000013 cm y puede no ser estadísticamente significativa.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- No se publican datos de arquitectura, parámetros, sesgos ni riesgos de alucinación, que no aplican a una política de control pero impiden evaluar su robustez fuera del entorno simulado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validación.
- El linaje de más de cien repositorios base puede dificultar la trazabilidad de los pesos y de las condiciones de licencia heredadas.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v169
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado como líder previo: https://huggingface.co/jrubiosainz/microduck-tug-r1094-884c65c2
- Modelo base del ajuste de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base del linaje songkran: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
