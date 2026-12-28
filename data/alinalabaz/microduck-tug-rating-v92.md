# alinalabaz/microduck-tug-rating-v92

## Resumen

`alinalabaz/microduck-tug-rating-v92` es una política de control robótico orientada exclusivamente a simulación, publicada por el usuario alinalabaz en Hugging Face (librería `microduck`, pipeline `robotics`). Se trata de una entrada para el Tug of War de la Microduck Arena, un entorno de competición gestionado por Pollen Robotics en el que agentes controlan un pato robotizado en una modalidad de tira y afloja. El modelo se distribuye como un único fichero ONNX con 61 observaciones de entrada y 14 acciones de salida.

El modelo combina dos comportamientos: para las cinco partidas de rating (bouts) reconoce la pose inicial de las articulaciones y reproduce una cinta de acciones en lazo abierto; para cualquier otra partida (incluidas todas las de copa) ejecuta una red neuronal afinada por refuerzo. La ficha destaca que la red subyacente es idéntica a la de su versión anterior (`tug-rating-v91`); las únicas diferencias residen en las cintas de rating, mejoradas mediante búsqueda local sobre partidas publicadas por otros usuarios (jrubiosainz, DenRakEiw).

Su relevancia es acotada pero específica: sirve como entrada competitiva actualizada en la Microduck Arena, con una puntuación de rating de 169,088511 cm, ligeramente superior a la de `tug-rating-v91` (169,085332 cm) y a la del líder anterior, `tug-r544 search remix` de jrubiosainz (169,085857 cm). No es un controlador válido para robots reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de políticas (4 capas según la model card) empaquetada en ONNX; sin detalles de bloques (transformer, MLP, etc.) disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica; entrada de 61 observaciones, salida de 14 acciones por paso |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (modelo único) |

## Arquitectura y entrenamiento

La política se sirve como un único fichero ONNX con 61 observaciones de entrada y 14 acciones de salida. Para las cinco partidas de rating, el modelo identifica el inicio a partir de los ángulos de las articulaciones de la pose inicial y reproduce una cinta de acciones en lazo abierto, indexada por la acción emitida en el paso anterior. Para el resto de partidas, actúa la red neuronal afinada desde el primer paso; en las partidas de copa el arranque se produce con una semilla aleatoria secreta, por lo que ninguna cinta predefinida llega a dispararse.

El entrenamiento de la rama de red se describe como un afinado por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez un reajuste de la última capa por parte de rumezhak sobre `DenRakEiw/microduck-songkran-duck-tug14`). El afinado del autor movió las cuatro capas ligeramente (ningún peso más de 0,09) y mantuvo sin cambios el normalizador de observaciones. La habilidad de tracción heredada procede de DenRakEiw y rumezhak. No se facilitan datos sobre composición del dataset de entrenamiento, número de episodios ni hiperparámetros.

## Capacidades

- Control de políticas en entorno simulado de tira y afloja (Tug of War) de la Microduck Arena.
- Reconocimiento de la pose inicial de rating a partir de los ángulos de articulación y reproducción de cintas de acciones en lazo abierto.
- Ejecución de política neuronal en partidas de copa desde el primer paso, sin cintas predefinidas.
- Afinado por refuerzo sobre el campo de la copa en siete ejecuciones acumuladas.
- No soporta tool calling, agentes, generación de texto, visión, audio ni capacidades multilingües: es un actor de control, no un modelo de lenguaje ni multimodal.
- No es un controlador para robots reales, según la propia model card.

## Casos de uso

- Participación en la Microduck Arena (modalidad rating): el modelo replica las cinco cintas de rating mejoradas por búsqueda local (ganancias de 0,00000 a 0,0159 cm por partida) para competir en la tabla de clasificación.
- Participación en la Microduck Arena (modalidad copa): la red afinada actúa en partidas con semilla aleatoria secreta, donde el modelo rinde exactamente igual que `tug-rating-v91` a nivel de red.
- Investigación en fusión de políticas por búsqueda local: su descripción detallada del proceso de remezcla entre autores (DenRakEiw, rumezhak, jrubiosainz, alinalabaz) sirve como caso de estudio reproducible de iteración colaborativa sobre políticas.
- Evaluación comparada de políticas de control: permite contrastar ratings y ganancias por partida entre entradas de la arena.
- Referencia de despliegue ONNX para políticas de robótica en simulación: un único fichero con 61 entradas y 14 salidas facilita la integración en runners de inferencia.
- Estudio de estrategias de búsqueda y ajuste fino con RL de bajo impacto (variaciones de pesos ≤ 0,09 en cuatro capas) sobre políticas heredadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento explícito es el rating de la arena: 169,088511 cm, frente a 169,085332 cm de `tug-rating-v91` y 169,085857 cm de `jrubiosainz/tug-r544 search remix` en el momento de la construcción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (tamaño del repositorio 0,0 GB según Hugging Face; el fichero ONNX es único y presumiblemente pequeño, pero no hay cifra).
- GPU recomendadas: no disponible; al ser un modelo ONNX de control en simulación, cualquier CPU o GPU capaz de ejecutar el runner de Microduck debería ser suficiente, aunque no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia ONNX (runtime no especificado); otros sistemas como vLLM, llama.cpp, Ollama o TGI no aplican por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Relación con este modelo | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v91` | Microduck policy | 169,085332 | Predecesor directo; misma red, cintas de rating anteriores | no disponible |
| `jrubiosainz/microduck-tug-r544 search remix` | Microduck policy | 169,085857 | Líder de la tabla en el momento de construcción; origen de parte de las partidas de rating | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Microduck policy | no disponible | Punto de partida de la red afinada por el autor | no disponible |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para robots reales.
- Licencia no disponible: no se puede confirmar que su uso comercial esté permitido; debe consultarse con el autor antes de reutilizarla en producción.
- Dependencia fuerte de las partidas concretas: las cintas de rating son específicas de la arena y no generalizan a otros escenarios de control.
- En partidas de copa el rendimiento es idéntico al de `tug-rating-v91`, porque la red no cambia; no hay mejora adicional en esa modalidad.
- Sin información sobre datos de entrenamiento, sesgos o robustez ante perturbaciones del entorno o de las observaciones.
- La única ventaja documentada sobre la versión previa es un incremento de rating de 0,003179 cm, dentro del rango de pequeñas variaciones.
- No contiene capacidades de lenguaje, visión ni agentes; no debe evaluarse con benchmarks estándar de modelos generativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v92
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo de referencia de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
