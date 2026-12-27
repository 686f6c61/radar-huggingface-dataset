# alinalabaz/microduck-tug-rating-v49

## Resumen

`alinalabaz/microduck-tug-rating-v49` es una política de control para robótica simulada publicada por el usuario alinalabaz en la librería `microduck`, orientada al benchmark Microduck Arena. El modelo resuelve la tarea de Tug of War (tirar de un oponente en un entorno simulado) mediante un único archivo ONNX de 61 observaciones de entrada y 14 acciones de salida. No es un modelo de lenguaje: es una política compacta con dos modos de funcionamiento declarados.

El artefacto combina dos mecanismos. Para las cinco "rating bouts" (combates de clasificación) almacena cintas de acciones en bucle abierto que se reproducen al reconocer la pose inicial, mejoradas mediante búsqueda local sobre cintas publicadas por otros autores. Para el resto de combates, incluidos todos los de copa, emplea una red neuronal de cuatro capas afinada mediante aprendizaje por refuerzo en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`.

Su relevancia es acotada pero concreta: es una entrada de competición con fecha del 27 de diciembre de 2026, con una puntuación de rating de 169,008737 cm, y sirve como ejemplo de artefacto de remezcla (merge) sobre una cadena larga de modelos base. El tamaño del repositorio figura como 0,0 GB y no hay descargas ni valoraciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas (perceptrón multicapa) exportada a ONNX, con normalizador de observaciones |
| Parametros totales | no disponible (el repositorio ocupa 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada fija de 61 observaciones y salida de 14 acciones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Dimensión de entrada / salida | 61 observaciones / 14 acciones |
| Pipeline declarado | robotics |
| Libreria | microduck |
| Relación con modelos base | merge |

## Arquitectura y entrenamiento

La política es una red de cuatro capas cuyo punto de partida es `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bd`), que a su vez recoge las capas ocultas y la escala de observaciones de `DenRakEiw/microduck-songkran-duck-tug14` (revisión `b4d99d68`) con la última capa y la media del normalizador reajustadas por rumezhak. Sobre ese punto de partida, el autor aplicó siete ejecuciones de ajuste fino con aprendizaje por refuerzo contra el campo de la copa. El cambio máximo en cualquier peso fue de 0,088 y el típico de 0,01; el normalizador de observaciones no se modificó.

El artefacto combina esa red con cinco cintas de acciones en bucle abierto correspondientes a los cinco combates de rating. La política detecta un inicio de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta asociada, indexándola por la acción emitida en el paso anterior. Las cinco cintas provienen de entradas publicadas por jrubiosainz y DenRakEiw y fueron mejoradas mediante búsqueda local del autor, con ganancias declaradas entre 0,00000 y 0,00425 cm. En los combates de copa, que parten de una semilla aleatoria secreta, ninguna cinta llega a activarse y actúa únicamente la red.

## Capacidades

- Control de una política de tracción en entorno simulado (Tug of War) con 61 entradas y 14 salidas.
- Reconocimiento de poses iniciales de rating y reproducción de cintas de acciones en bucle abierto.
- Ejecución de política neuronal entrenada por RL en combates con semilla aleatoria (copas).
- Comportamiento idéntico al de `tug-rating-v48` en combates de copa, según declara el autor ("answer for answer").
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni soporte multilingüe.
- No dispone de modo de pensamiento ni de capacidades de audio.

## Casos de uso

- Participación en la Microduck Arena (Tug of War): el modelo es una entrada directa al espacio de competición y reproduce sus cintas de rating al recibir las poses iniciales correspondientes.
- Evaluación comparada de políticas de control en robótica simulada: sirve como referencia para medir ganancias de búsqueda local sobre cintas publicadas por otros autores.
- Línea base de RL para ajuste fino posterior: su red de cuatro capas puede tomarse como punto de partida para nuevas ejecuciones de entrenamiento contra el campo de la copa.
- Estudio de remezclas y cadenas de modelos base: ilustra un merge con 37 ancestros declarados y trazabilidad de cada componente.
- Test de despliegue en inferencia ONNX ligera: al caber en un único archivo ONNX y ocupar 0,0 GB, permite verificar pipelines de carga de modelos de robótica en entornos con recursos mínimos.
- Auditoría de reproducibilidad experimental: la model card documenta run IDs, revisiones y fuentes de cada cinta, apto para comprobar reproducibilidad de resultados.
- No se recomienda ningún uso fuera del entorno simulado: el propio autor indica que no es un controlador para un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido de MMLU, HumanEval o GSM8K. El único dato de rendimiento declarado es el rating del benchmark Microduck Arena:

| Metrica | Valor |
|---|---|
| Rating global | 169,008737 cm |
| Rating de `alinalabaz/tug-rating-v48` | 169,008635 cm |
| Rating de `jrubiosainz/tug-r157 search remix` (líder en el momento de creación) | 169,008689 cm |
| Rating, semilla 1 | 169,06574 cm |
| Rating, semilla 2 | 169,12681 cm |
| Rating, semilla 3 | 168,82381 cm |
| Rating, semilla 4 | 169,46931 cm |
| Rating, semilla 5 | 168,55801 cm |
| Ganancia máxima de la búsqueda local | 0,00425 cm |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único ONNX de cuatro capas, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; el tamaño permite ejecución en CPU y en cualquier GPU consumer.
- Cabe en GPU consumer: sí, por el tamaño del artefacto (0,0 GB de repositorio).
- Opciones de despliegue: inferencia ONNX (runtime estándar de ONNX); la librería declarada es `microduck`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Observaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v49` | Política ONNX con cintas de rating | 169,008737 | Este artefacto | no disponible | Pública en HF, 0 descargas |
| `alinalabaz/tug-rating-v48` | Política ONNX, red idéntica en copa | 169,008635 | Red compartida con v49 | no disponible | Pública en HF |
| `jrubiosainz/tug-r157 search remix` | Política de rating | 169,008689 | Líder en el momento de creación de v49 | no disponible | Pública en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida de la red | no aplica (entrada de copa) | Ancestro directo de la red de v49 | no disponible | Pública en HF, revisión `916771bd` |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política de copa | no aplica | Origen de las capas ocultas del ancestro | no disponible | Pública en HF, revisión `b4d99d68` |

## Limitaciones y advertencias

- Alcance estrictamente simulado: el autor declara explícitamente que no es un controlador para un robot real.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no disponibles: al no ser un modelo de lenguaje, no aplica soporte lingüístico.
- Dependencia de cintas para el rating: el rendimiento en los cinco combates de rating proviene de reproducción en bucle abierto, no de la red; si la pose inicial no coincide, esas cintas no se activan.
- En combates de copa el comportamiento es idéntico al de `tug-rating-v48`, por lo que no hay mejora en ese campo frente a la versión anterior.
- Repositorio vacío en tamaño (0,0 GB) y sin descargas ni valoraciones: la disponibilidad efectiva de los pesos no está verificada por métricas de uso.
- Trazabilidad compleja: 37 modelos base declarados con relación de merge, lo que dificulta auditar las fuentes de cada componente sin consultar las model cards de origen.
- Cambios en pesos acotados (máximo 0,088, típico 0,01): la ganancia sobre el punto de partida depende del campo de la copa y no está cuantificada en benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Ancestro de capas ocultas: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14 (revisión `b4d99d68`)
- Cinta semilla 1: https://huggingface.co/jrubiosainz/microduck-tug-r156-cc53cce3 (revisión `7a320383`)
- Cinta semilla 2: https://huggingface.co/jrubiosainz/microduck-tug-r106-119bd6f7 (revisión `c2ac8758`)
- Cinta semilla 3: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d (revisión `7791fff0`)
- Cinta semilla 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zf-169007 (revisión `000406c1`)
- Cinta semilla 5: https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158 (revisión `9dbd36d5`)
- Entrada anterior del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v48
- Líder citado en la model card: https://huggingface.co/jrubiosainz/microduck-tug-r157 (remix de búsqueda; sin URL exacta en la información disponible)
