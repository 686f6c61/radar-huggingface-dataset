# alinalabaz/microduck-tug-rating-v129

## Resumen

`alinalabaz/microduck-tug-rating-v129` es una política de control para robótica publicada en Hugging Face por el usuario `alinalabaz`, etiquetada con el pipeline `robotics` y la librería `microduck`. No es un modelo de lenguaje: se trata de un agente entrenado por refuerzo para la prueba Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics. La model card es explícita al advertir de que el artefacto es de simulación y no un controlador válido para un robot físico.

La ficha corresponde a una actualización diaria de rating del 28 de diciembre de 2026. El modelo reporta una puntuación de 169,337630 cm en la arena, ligeramente por encima de su versión anterior `tug-rating-v128` (169,337595) y de la entrada líder en el momento de la construcción, `jrubiosainz/tug-r814 search remix` (169,337610). La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v128`, de modo que en un combate de copa se comporta exactamente igual que aquella.

Su relevancia es acotada pero concreta: sirve como referencia de un linaje de políticas obtenidas mediante fusión de checkpoints y búsqueda local iterativa sobre un campo de oponentes de la arena. El repositorio tiene un tamaño de 0,0 GB, lo que indica que los pesos no se han publicado o que el contenido es mínimo, y la información pública sobre arquitectura y entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación, librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (etiqueta `onnx` presente en los tags) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio ocupa 0,0 GB y los tags incluyen `onnx` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de la red. Los tags indican `microduck`, `microduck-policy`, `microduck-arena`, `robotics` y `onnx`, lo que sitúa el artefacto como una política exportable a ONNX dentro del ecosistema Microduck, pero no se detalla número de capas, tipo de red (MLP, transformer u otra) ni dimensión de las observaciones.

El entrenamiento descrito en la model card combina tres procedimientos: aprendizaje por refuerzo contra el campo de oponentes de la copa, ejecutado en siete rondas consecutivas partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada); fusión de checkpoints, con relación `base_model_relation: merge` y un linaje de más de cien repositorios base; y búsqueda local iterativa sobre las grabaciones publicadas por otros participantes. Según la card, las cinco partidas de rating del modelo parten de las partidas publicadas por `jrubiosainz`, mejoradas por turnos mediante búsqueda local propia y de `DenRakEiw`, con ganancias declaradas de entre 0,00000 y 0,0003 cm. No se indica volumen de episodios, hiperparámetros ni composición del conjunto de entrenamiento.

## Capacidades

- Control de agente en la prueba Tug of War de la Microduck Arena, en modalidad de simulación.
- Evaluación en combates de copa contra el campo de oponentes de la arena.
- Exportación a ONNX según los tags del repositorio.
- Participación en cadenas de fusión de checkpoints (`base_model_relation: merge`) con más de cien modelos base declarados.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: cargar la política en el espacio `pollen-robotics/microduck-arena` y medir su distancia en la prueba Tug of War frente a otras entradas; la puntuación declarada de 169,337630 cm permite situarla en la clasificación.
- Referencia de línea base para búsqueda local: usar la política como punto de partida de búsquedas iterativas sobre grabaciones propias, tal como el autor ha hecho a partir de las partidas de `jrubiosainz`.
- Estudio de métodos de fusión de políticas: el modelo es un caso documentado de fusión de más de cien checkpoints con relación `merge`, útil para analizar si la fusión aporta ganancias reales frente a la búsqueda local (la mejora declarada sobre `tug-rating-v128` es de 0,000035 cm).
- Integración en pipelines de simulación con inferencia ONNX: los tags indican exportación a ONNX, lo que permite ejecutar la política en un runtime de ONNX dentro de un bucle de simulación sin depender del framework original.
- Reproducción de experimentos de RL por rondas: el historial de siete rondas sucesivas contra el campo de la copa sirve como plantilla para diseñar experimentos de entrenamiento incremental contra oponentes fijos.
- Auditoría de linajes de modelos: la lista de modelos base y la cadena de remezclas documentadas permiten rastrear qué política contribuyó a cada paso del historial de rating.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son las puntuaciones internas de la arena:

| Metrica | Valor |
|---|---|
| Rating Tug of War (esta version) | 169,337630 cm |
| Rating de `tug-rating-v128` | 169,337595 cm |
| Rating de `jrubiosainz/tug-r814 search remix` (lider al construir) | 169,337610 cm |
| Ganancia declarada de la busqueda local | 0,00000 a 0,0003 cm |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, por lo que no se puede estimar el tamaño real de los pesos.
- GPU recomendadas: no disponibles; al tratarse de una política de simulación con tag `onnx`, es previsible que se ejecute en CPU, pero no se documenta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; la librería declarada es `microduck` y el formato etiquetado es `onnx`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Puntuacion declarada | Linea base | Notas |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v129` | 169,337630 cm | Red de `tug-rating-v128` sin cambios | Remezcla con partidas de `jrubiosainz`; ganancia de busqueda de hasta 0,0003 cm |
| `alinalabaz/microduck-tug-rating-v128` | 169,337595 cm | no disponible | Version anterior del mismo autor |
| `jrubiosainz/microduck-tug-r814-search-remix` | 169,337610 cm | no disponible | Lider en el momento de construir `v129` |
| `jrubiosainz/microduck-tug-r814` | no disponible | no disponible | Checkpoint del que parte la busqueda de `v129` |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | no disponible | Origen del linaje de copa reajustado por `rumezhak` |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | `songkran-duck-tug14` | Punto de partida declarado del RL de `v129` |

Las diferencias de puntuación entre los tres primeros modelos son inferiores a 0,0001 cm, por lo que la comparativa se basa en una métrica interna de la arena sin escala publicada ni benchmarks externos.

## Limitaciones y advertencias

- La model card advierte de forma explícita de que el modelo es solo de simulación y no un controlador para un robot real.
- La red subyacente es idéntica a la de `tug-rating-v128`: la mejora respecto a esa versión es de 0,000035 cm y no procede de cambios en la política.
- El repositorio ocupa 0,0 GB, por lo que puede no contener pesos descargables; conviene verificar los ficheros antes de integrarlo.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es de lenguaje; no se dispone de evaluaciones fuera de la arena.
- La lista de modelos base está truncada por el límite de 100 entradas de Hugging Face y remite a fichas anteriores para ver el linaje completo.
- El autor, la fecha y las métricas corresponden a una actualización diaria automatizada de rating; la información puede quedar obsoleta en pocos días.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v129
- Microduck Arena (Space de Pollen Robotics citado en la model card): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Version anterior: https://huggingface.co/alinalabaz/microduck-tug-rating-v128
- Checkpoint de la arena: https://huggingface.co/jrubiosainz/microduck-tug-r814
- Origen del linaje de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Punto de partida del RL: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Partida base de la rama ROCm: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Partida base de la rama git-pull-force: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17g-169006
