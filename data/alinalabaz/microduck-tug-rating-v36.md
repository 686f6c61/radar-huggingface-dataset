# alinalabaz/microduck-tug-rating-v36

## Resumen

`microduck-tug-rating-v36` es una política de control para robótica publicada por el usuario alinalabaz en Hugging Face, diseñada exclusivamente para la competición de simulación Tug of War de la Microduck Arena. No es un modelo de lenguaje: es un archivo ONNX que recibe 61 observaciones (ángulos articulares y estado de la simulación) y emite 14 acciones, por lo que pertenece a la categoría de políticas de control entrenadas para una tarea concreta de una sola arena.

El modelo combina dos comportamientos: para los cinco combates de rating (aquellos que parten de una pose inicial conocida) reproduce cintas de acciones grabadas de otros participantes y refinadas mediante búsqueda local; para cualquier otro combate, incluidos los de copa que parten de una semilla aleatoria secreta, utiliza una red neuronal afinada con aprendizaje por refuerzo en siete ejecuciones consecutivas partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`.

Su relevancia es acotada pero clara dentro de su nicho: obtiene una puntuación de rating de 169,006946 cm, prácticamente idéntica a la de la entrada líder de la arena en el momento de su publicación (169,006945 cm). Es un ejemplo de cómo el ecosistema de políticas robóticas simuladas se construye por remezcla iterativa de pesos y cintas de acción, no por entrenamiento desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de 4 capas (perceptrón multicapa) exportada a ONNX; 61 entradas, 14 salidas |
| Parametros totales | no disponible (el autor indica que las cuatro capas fueron ajustadas, sin cifra de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera por paso de simulación) |
| Tipos de cuantizacion | no disponible; el artefacto es un único archivo ONNX |
| Idiomas soportados | no aplica (política de control, no modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es una red de cuatro capas con interfaz de 61 observaciones de entrada y 14 acciones de salida. El autor describe que la normalización de observaciones hereda intacta el punto de partida y que el entrenamiento se realizó contra el campo de la copa, sin modificar el normalizador.

El proceso de entrenamiento consta de dos vías. Para la parte de competición en copa, siete ejecuciones de aprendizaje por refuerzo sobre la red de `rumezhak/microduck-tug-cup7-tug14-search-own` en revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez parte de `DenRakEiw/microduck-songkran-duck-tug14`; el mayor cambio aplicado a cualquier peso fue de 0,088, con un cambio típico de 0,01. Para los cinco combates de rating, se recopilaron cintas de acción de entradas de otros participantes (DenRakEiw y jrubiosainz) y se refinaron mediante búsqueda local propia, con ganancias declaradas de entre 0,00000 y 0,00121 cm.

La tarea concreta es tirar de un objeto 169 cm en una simulación física; las métricas son distancias en centímetros, no pérdidas de entrenamiento convencionales. No hay información sobre hiperparámetros, número de pasos, episodios de entrenamiento ni función de recompensa.

## Capacidades

- Política de control robótico en simulación: emite 14 acciones a partir de 61 observaciones por paso.
- Reconocimiento de inicio de combate de rating: identifica la pose inicial por los ángulos articulares y reproduce la cinta correspondiente, encadenada con la acción emitida en el paso anterior.
- Comportamiento generalista fuera de los inicios de rating: la red afinada actúa desde el primer paso, lo que cubre todos los combates de copa con semilla aleatoria secreta.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de razonamiento ni etiquetas think, visión, audio ni generación de texto.

## Casos de uso

- Competición en Microduck Arena: es el uso declarado. El modelo se presenta como entrada para la competición Tug of War del espacio `pollen-robotics/microduck-arena`, donde la puntuación de rating determina su posición en la clasificación.
- Investigación en aprendizaje por refuerzo aplicado a políticas de control: sirve como referencia histórica de una cadena de remezclas (de `songkran-duck-tug14` a `tug-cup7-tug14-search-own` y de ahí a siete ejecuciones de RL) y permite estudiar qué ganancia aporta cada paso de afinamiento sobre pesos heredados.
- Análisis de estrategias de búsqueda local sobre cintas de acciones: las ganancias declaradas (0,00000 a 0,00121 cm) permiten evaluar si una búsqueda local sobre tapes publicados mejora de forma medible el rating o si el margen es despreciable.
- Evaluación de funcionamiento en régimen de dos modos: útil para estudiar redes que alternan memoria explícita (reproducción de cintas) y control reactivo (red afinada) dentro de una misma política.
- Reproducción de resultados de la arena: las referencias cruzadas de autor, revisión y run ID permiten auditar el origen de cada cinta y comprobar la cadena de procedencia.
- Despliegue en entornos con ONNX Runtime: al ser un único archivo ONNX, puede cargarse con cualquiera de los runtimes compatibles dentro del simulador de la arena.
- No se recomienda ningún uso fuera de simulación: el propio autor indica explícitamente que no es un controlador para un robot real.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las puntuaciones de rating de la arena, expresadas en centímetros, en cada uno de los cinco combates de rating:

| Combate de rating | Puntuacion (cm) | Origen de la cinta | Ganancia de busqueda local |
|---|---|---|---|
| Semilla 1 | 169,05816 | `DenRakEiw/microduck-git-pull-force-v17g-169006@f40493f7` | +0,00121 cm |
| Semilla 2 | 169,12675 | `DenRakEiw/microduck-git-pull-force-v17b-169006@a880221b` | +0,00000 cm |
| Semilla 3 | 168,82380 | `jrubiosainz/microduck-tug-r27-8ad6477d@09609730` | +0,00000 cm |
| Semilla 4 | 169,46828 | `jrubiosainz/microduck-tug-r40-770a457e@d7bc3d7f` | +0,00000 cm |
| Semilla 5 | 168,55774 | `DenRakEiw/microduck-git-pull-force-v17f-169006@27a21a7f` | +0,00007 cm |
| Rating agregado | 169,006946 | remezcla de las cinco cintas | — |

| Entrada comparable | Rating (cm) |
|---|---|
| `microduck-tug-rating-v36` (esta entrada) | 169,006946 |
| `alinalabaz/microduck-tug-rating-v35` | 169,006941 |
| `jrubiosainz/microduck-tug-r40 search remix` | 169,006945 |

No se han publicado resultados de benchmarks en la informacion disponible fuera de estas puntuaciones propias de la arena.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único archivo ONNX, por lo que el consumo de memoria es mínimo y dominado por el propio simulador.
- GPU recomendadas: no se especifican; al ser una red de cuatro capas con 61 entradas y 14 salidas, puede ejecutarse en CPU sin problemas apreciables dentro del bucle de simulación.
- Cabe en cualquier GPU de consumo y en CPU: no hay indicación de requisito de aceleración por GPU.
- Opciones de despliegue: el autor indica el formato ONNX y la librería `microduck`, por lo que el despliegue esperado pasa poryer el archivo ONNX dentro del pipeline de la Microduck Arena; no se declaran pilas alternativas como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y rendimiento: no disponibles. El autor señala que en los combates de copa esta entrada se comporta exactamente igual que su `tug-rating-v35`, al compartir la misma red subyacente.

## Comparativa con modelos similares

| Entrada | Tipo | Rating (cm) | Relacion con esta entrada |
|---|---|---|---|
| `alinalabaz/microduck-tug-r36` | remezcla con red afinada | 169,006946 | red idéntica a v35; cintas de rating refrescadas |
| `alinalabaz/microduck-tug-r35` | remezcla con red afinada | 169,006941 | versión anterior; mismo comportamiento en copa |
| `jrubiosainz/microduck-tug-r40-770a457e` | política de la cadena jrubiosainz | 169,006945 (search remix) | líder de la arena al construir esta entrada; fuente de la cinta de la semilla 4 |
| `jrubiosainz/microduck-tug-reocm-2c9884b2` | otra política de la arena | no disponible | el autor indica que la entrada «Tug Norris» de GinDuck puntúa igual en los cinco combates de rating, pero no se conoce el orden de creación |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | red base de la arena | no disponible | punto de partida de las siete ejecuciones de RL para la red de copa |
| `DenRakEiw/microduck-songkran-duck-tug14` | red base | no disponible | origen de las capas ocultas y la escala de observaciones de la red de copa |

No se dispone de datos de comparación con modelos de la misma categoría fuera del ecosistema Microduck: no se han publicado resultados independientes de benchmarks en la información disponible.

## Limitaciones y advertencias

- Uso restringido a simulación: el autor indica de forma explícita que es «simulation only» y que no es un controlador para un robot real.
- La red de copa es materialmente idéntica a la de `microduck-tug-r35`: la única diferencia en esa parte es documental. Las mejoras respecto a v35 se limitan a una ganancia de 0,000005 cm en el rating agregado.
- Las cintas de rating están duplicadas de otros participantes y son casi enteras heredadas; la búsqueda local del autor solo aporta ganancia en dos de los cinco combates, y en cuatro de ellos la mejora es de 0,00000 o 0,00007 cm.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Cadena de procedencia compleja: las capas ocultas y la escala de observaciones provienen de `sankran-duck-tug14`, la última capa y la media del normalizador de `tug-cup7-tug14-search-own`, y el afinamiento de siete ejecuciones de este autor; la atribución de cualquier resultado debe remitirse a la tabla «What is whose» de la model card original.
- Incertidumbre declarada por el propio autor sobre la autoría de las cintas: Tue Norris de GinDuck (2026-12-13) puntúa igual que `rocm-2c9884b2`, y se desconoce cuál se publicó primero.
- Riesgo de sobreajuste a las condiciones de la arena: los combates de rating dependen de reconocer la pose inicial exacta; cualquier variación en la pose de arranque hará que la política utilice la red en lugar de la cinta.
- Solo se declarará compatibilidad con la librería `microduck` y el formato ONNX; no se documentan entradas, salidas ni preprocesado fuera de ese ecosistema.
- No hay información sobre sesgos, idioma ni alucinación, porque no son categorías aplicables a una política de control.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v36
- Microduck Arena (espacio): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de las capas ocultas: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de la cinta de la semilla 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17g-169006
- Fuente de la cinta de la semilla 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Fuente de la cinta de la semilla 3: https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
- Fuente de la cinta de la semilla 4: https://huggingface.co/jrubiosainz/microduck-tug-r40-770a457e
- Fuente de la cinta de la semilla 5: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17f-169006
- Entrada comparable de este autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v35
