# alinalabaz/microduck-tug-rating-v148

## Resumen

`microduck-tug-rating-v148` es una política neuronal experimental publicada por el usuario `alinalabaz` en el Hub de Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. Su propósito declarado es competir en la prueba de "Tug of War" de la Microduck Arena, un espacio de simulación mantenido por Pollen Robotics. La model card advierte de forma explícita que se trata de un modelo exclusivamente de simulación y que no es un controlador válido para un robot físico.

El modelo es el resultado de una cadena de remezclas y fusiones (`base_model_relation: merge`) sobre casi un centenar de repositorios previos de los usuarios `jrubiosainz`, `DenRakEiw` y `rumezhak`, todos ellos variantes de la familia `microduck-tug`. La versión v148 corresponde a un "rating refresh" fechado el 28 de diciembre de 2026: las rondas de rating con semilla 4 parten del remix `tug-r958 search remix` de `jrubiosainz`, y la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v147`.

Su relevancia es acotada: no es un modelo de lenguaje ni un sistema de propósito general, sino una entrada más en una competición de robótica simulada con métricas muy específicas (calificación de 169,716934 cm, frente a 169,716846 cm de `tug-rating-v147` y 169,716855 cm del remix líder). El repositorio ocupa 0,0 GB y registra 0 descargas y 0 "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal de la librería `microduck`; la model card menciona "red" y "última capa reajustada" en los modelos base, sin detallar capas ni tipo de bloque) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (etiqueta `onnx` del repositorio; no se detalla el nombre de archivo) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna. Los datos de la model card permiten reconstruir el procedimiento de entrenamiento: la red del modo "cup" se obtuvo por aprendizaje por refuerzo contra el campo de la copa a lo largo de siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por `rumezhak`. Para las rondas de rating, el autor parte de las cintas publicadas por `jrubiosainz` y aplica búsqueda local propia (con ganancias declaradas de entre 0,00000 y 0,0014 cm) y búsqueda de `DenRakEiw`, cada uno partiendo de las cintas publicadas por el otro.

No se especifican número de tokens, composición de dataset, ni uso de RLHF o DPO, que no aplican al dominio. La innovación técnica destacable es metodológica: el intercambio iterativo de "cintas" (trayectorias de episodios) entre autores distintos para mejorar una puntuación de rating, más una fusión (`merge`) de pesos de decenas de modelos base.

## Capacidades

- Política de control para la tarea "Tug of War" del entorno simulado Microduck Arena.
- Dos modos de uso diferenciados en la documentación: modo "rating" (rondas de evaluación con semilla 4) y modo "cup" (competición contra el campo de la copa).
- Herencia directa de las capacidades de `tug-rating-v147`: la red es idéntica, respuesta por respuesta, por lo que el comportamiento en copa reproduce el de v147.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni multilingüismo: fuera de dominio.
- Sin modo de pensamiento ni etiquetas think.

## Casos de uso

- Clasificación de una política en la tabla de rating de Microduck Arena: el modelo existe para alterar la puntuación de rating (169,716934 cm), de modo que su uso natural es someterlo a las rondas con semilla 4 y comprobar si mejora la marca de los remixes previos.
- Competición en la copa frente a políticas rivales: mediante el modo "cup", sirve como oponente reproducible porque su red es exactamente la de `tug-rating-v147`, lo que permite aislar el efecto de otros cambios en la clasificación.
- Investigación en optimización por búsqueda local: el autor documenta ganancias de 0,00000 a 0,0014 cm sobre las cintas de partida, por lo que el modelo es útil como banco de pruebas para medir el rendimiento de algoritmos de búsqueda en un dominio con métrica continua y de alta precisión.
- Estudio de fusiones por `merge` de pesos: con cerca de cien modelos base declarados y relación `merge`, el repositorio es un caso práctico para analizar cómo se combina una cadena larga de variantes y qué se conserva del linaje (idiomas, formato ONNX, etiquetas de pipeline).
- Validación de pipelines ONNX: al estar etiquetado como `onnx`, puede integrarse como prueba de humo en un flujo de exportación e inferencia ONNX en el entorno Microduck, comprobando que el grafo resultante se ejecuta en el simulador.
- Reproducibilidad de puntuaciones de referencia: los datos de la model card dan tres valores de rating muy próximos (169,716934, 169,716846 y 169,716855) que pueden usarse para verificar que una infraestructura de evaluación reproduce los resultados publicados con tolerancia de microcentímetros.
- Banco de pruebas de robustez del simulador: al ser una política débil y muy especializada, es un candidato cómodo para medir estabilidad del entorno, latencia de episodios y variabilidad entre semillas.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K ni similares), que no aplican a esta tarea. Los únicos resultados disponibles son las calificaciones de rating que el autor cita:

| Metrica | microduck-tug-rating-v148 | tug-rating-v147 (autor) | tug-r958 search remix (jrubiosainz) |
|---|---|---|---|
| Rating (cm) | 169.716934 | 169.716846 | 169.716855 |
| Red subyacente | Identica a v147 | propia | propia |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio declara un tamaño de 0,0 GB y no se detallan parámetros, por lo que no procede estimar memoria de pesos.
- GPU recomendadas: no disponibles. Ninguno de los modelos base del linaje declara requisitos de GPU; algunos nombres de repositorio base incluyen el sufijo `rocm`, lo que sugiere interés en hardware AMD, sin datos confirmados.
- Compatibilidad con GPU de consumo: no disponible; al no conocerse el tamaño de la política ni el formato exacto de los archivos ONNX, no puede confirmarse.
- Opciones de despliegue: el único entorno documentado es la librería `microduck` y la Microduck Arena (Space de Pollen Robotics) en su versión simulada. No hay indicios de soporte en vLLM, llama.cpp, Ollama o TGI, que corresponden a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-rating-v148 (alinalabaz) | Este modelo; red igual a v147 | no disponible | 169.716934 | no disponible | Repo Hub, 0 descargas |
| microduck-tug-rating-v147 (alinalabaz) | Red idéntica, remix previo | no disponible | 169.716846 | no disponible | Repo Hub |
| microduck-tug-r958 (jrubiosainz) | Remix líder al construirse v148 | no disponible | 169.716855 | no disponible | Repo Hub |
| microduck-tug-cup7-tug14-search-own (rumezhak) | Punto de partida del modo copa | no disponible | no disponible | no disponible | Repo Hub |

No hay información sobre parámetros ni licencias de ninguno de los comparables, por lo que la comparación queda limitada a linaje y calificación declarada.

## Limitaciones y advertencias

- La model card señala de forma explícita que el modelo es solo de simulación y que "no es un controlador para un robot real"; usarlo en hardware físico no está respaldado y puede provocar daños.
- La mejora sobre `tug-rating-v147` es de ~0,000088 cm, diez veces menor que el margen de ganancia típico declarado por búsqueda local (hasta 0,0014 cm), por lo que la superioridad frente al líder previo (169.716855 cm) es marginal y debe interpretarse como ruido hasta verificación independiente.
- No se declara licencia: no hay autorización explícita para uso comercial, redistribución ni trabajos derivados.
- No se declaran idiomas ni parámetros; la ausencia de estos datos impide evaluar reproducibilidad desde el repositorio.
- La cadena de `base_model` está truncada por el límite de 100 entradas del Hub, según reconoce el propio autor; las etapas antiguas solo figuran en las model cards de entradas anteriores.
- El modelo es dependiente del entorno, de la semilla y de las cintas de partida: los resultados de rating no son comparables fuera de la Microduck Arena.
- No hay datos de sesgo ni de riesgo de alucinación aplicables, dado que no es un modelo de lenguaje; el riesgo relevante es de sobreajuste al campo de la copa y de no generalización.
- Repositorio sin descargas ni validación por terceros: el estado de los artefactos ONNX debe comprobarse antes de integrarlos en cualquier flujo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v148
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base del modo copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de rumezhak: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Remix líder citado: https://huggingface.co/jrubiosainz/microduck-tug-r958-e057ca1f
- Remixes citados en el modo rating: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
