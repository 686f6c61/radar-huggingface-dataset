# alinalabaz/microduck-tug-rating-v53

## Resumen

`microduck-tug-rating-v53` es una política de control entrenada para la categoría Tug of War de la Microduck Arena de Pollen Robotics, un entorno de simulación en el que un micro-robot cuadrúpedo debe tirar de un objeto compitiendo contra otros agentes. El modelo lo publica el usuario de Hugging Face `alinalabaz` y se distribuye como un único fichero ONNX que mapea 61 observaciones a 14 acciones. No es un controlador pensado para un robot físico: la propia model card indica explícitamente que su uso es solo de simulación.

Técnicamente es un híbrido entre una red neuronal de cuatro capas afinada por refuerzo y cinco "cintas" de acciones en lazo abierto, una por cada asalto de rating. La política reconoce el inicio de un asalto de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente; en cualquier otro asalto (incluidos todos los de copa, que arrancan desde una semilla aleatoria) actúa la red afinada desde el primer paso. La red subyacente proviene de `tug-rating-v52` sin cambios en los pesos, de modo que en asalto de copa se comporta exactamente igual que aquel.

Su relevancia es acotada pero clara en el ecosistema de la arena: es la séptima ronda de ajuste de una política cuya ascendencia combina aportaciones de `DenRakEiw`, `rumezhak` y `jrubiosainz`, y su rating de 169,009677 cm la sitúa unas milésimas de centímetro por encima de las entradas publicadas que cita (`tug-rating-v52` con 169,009616 cm y el remix de búsqueda de `jrubiosainz` con 169,009650 cm). El tamaño del repositorio es de 0,0 GB, coherente con una red minúscula en formato ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (MLP sobre observaciones y acciones) con capa de normalización de observaciones, combinada con cinco cintas de acciones en lazo abierto para los asaltos de rating; formato de ejecución ONNX |
| Parámetros totales | No disponible (el repositorio ocupa 0,0 GB y el número de parámetros no se publica) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica en el sentido de ventana de texto: la entrada es un vector de 61 observaciones por paso y la salida es un vector de 14 acciones |
| Tipos de cuantización | No disponible (distribución en ONNX; no se documentan cuantizaciones alternativas) |
| Idiomas soportados | No aplica (modelo de control robótico, sin capacidades de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único) y cintas de acciones serializadas para los cinco asaltos de rating |

## Arquitectura y entrenamiento

La política tiene dos modos de funcionamiento bien diferenciados. Para los cinco asaltos de rating, el agente detecta el inicio del episodio a partir de la pose inicial (ángulos articulares de las juntas) y reproduce una cinta de acciones grabada previamente, indexada por la acción emitida en el paso anterior. Para cualquier otro asalto, incluidos todos los de copa, ejecuta una red de cuatro capas que recibe las 61 observaciones (con un normalizador que no se ha modificado durante el ajuste) y produce las 14 acciones. Ese normalizador y el escalado de observaciones provienen de la canalización de `DenRakEiw/microduck-songkran-duck-tug14`, y la capa final y la media del normalizador fueron reajustadas por `rumezhak` en `tug-cup7-tug14-search-own@916771bd`.

El entrenamiento de la red se realizó en siete ejecuciones sucesivas de ajuste por refuerzo contra el campo de copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. El ajuste movió las cuatro capas de forma moderada (ningún peso en más de 0,09) y no tocó el normalizador de observaciones. Las cinco cintas de rating proceden, respectivamente, de `DenRakEiw/microduck-git-pull-force-v17zh-169009@b6329752` (semillas 1 y 4), `jrubiosainz/microduck-tug-r175-c9612b45@1854e6bc` (semilla 2), `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0` (semilla 3) y `jrubiosainz/microduck-tug-r79-c0ff0158@9dbd36d5` (semilla 5); sobre ellas se aplicó una búsqueda local propia con ganancias de entre 0,00000 y 0,00089 cm. No se documenta composición del dataset, número de tokens ni etapas de RLHF o DPO, algo esperable al no tratarse de un modelo de lenguaje.

## Capacidades

- Control de un micro-robot cuadrúpedo en la tarea de Tug of War del simulador Microduck Arena, con entrada de 61 observaciones y salida de 14 acciones.
- Modo de reconocimiento de arranque: identifica los asaltos de rating por la pose inicial y reproduce la cinta correspondiente en lazo abierto, indexándola por la acción previa.
- Modo reactivo: la red de cuatro capas actúa en cada paso desde el inicio del episodio en asaltos no reconocidos, incluidos todos los de copa.
- Generalización a asaltos de copa con semilla aleatoria secreta, donde ninguna cinta llega a activarse.
- Ejecución en formato ONNX, sin dependencias de un framework de lenguaje.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Competición en la Microduck Arena (Tug of War de rating): el modelo se presenta como entrada para los asaltos de rating, donde reconoce la pose inicial y replica las cintas optimizadas, logrando el rating publicado de 169,009677 cm.
- Competición en la Microduck Arena (Tug of War de copa): en asaltos con semilla aleatoria secreta, donde las cintas no pueden dispararse, la red afinada decide desde el primer paso con la misma respuesta que `tug-rating-v52`.
- Punto de partida para búsqueda local posterior: sus cintas y su red sirven como semilla para quien quiera aplicar búsqueda local o ajuste por refuerzo y publicar una entrada derivada con mejor rating.
- Estudio de escalado de arena: al ser la séptima iteración de una cadena de remezclas documentada (de `grep-force-v17zh` y `tug-r175` hasta aquí), permite analizar cuánto rinde cada ronda de ajuste en milésimas de centímetro.
- Integración en pipelines de evaluación automatizada: el formato ONNX y el mapeo fijo 61 observaciones a 14 acciones permiten cargarlo en un bucle de evaluación determinista sin dependencias de entrenamiento.
- Reproducción de resultados de referencia: las cinco cintas están trazadas a revisiones concretas con identificadores de ejecución y marcas de tiempo, de modo que se pueden verificar los números informados frente a las entradas originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son los ratings de Tug of War de la arena, en centímetros:

| Asalto de rating | Rating (cm) | Fuente de la cinta | Ganancia por búsqueda local (cm) |
|---|---|---|---|
| Semilla 1 | 169,07032 | `DenRakEiw/microduck-git-pull-force-v17zh-169009@b6329752` (169,06943 cm) | +0,00089 |
| Semilla 2 | 169,12692 | `jrubiosainz/microduck-tug-r175-c9612b45@1854e6bc` (169,12692 cm) | +0,00000 |
| Semilla 3 | 168,82381 | `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0` (168,82381 cm) | +0,00000 |
| Semilla 4 | 169,46933 | `DenRakEiw/microduck-git-pull-force-v17zh-169009@b6329752` (169,46933 cm) | +0,00000 |
| Semilla 5 | 168,55801 | `jrubiosainz/microduck-tug-r79-c0ff0158@9dbd36d5` (168,55797 cm) | +0,00004 |

Rating global informado: 169,009677 cm, frente a 169,009616 cm de `tug-rating-v52` y 169,009650 cm de `jrubiosainz/microduck-tug-r175` cuando se construyó la entrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita, si bien una red de cuatro capas con 61 entradas y 14 salidas en ONNX ocupa del orden de kilobytes, muy por debajo de los 0,0 GB que reporta el repositorio.
- GPU recomendadas: no disponible (la model card no especifica hardware; el tamaño es compatible con CPU).
- GPU de consumo: cabe en cualquier GPU de consumo e incluso en CPU, dado el tamaño del fichero ONNX.
- Opciones de despliegue: runtime de ONNX; la librería declarada es `microduck`, y el pipeline es `robotics`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de lenguaje.
- Latencia y throughput: no disponibles. El tipo de entrada (61 observaciones) sugiere inferencia por paso en bucle de control, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Rating (cm) | Papel en la cadena | Notas |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v53` (este) | 169,009677 | Política de rating con red de `tug-rating-v52` y cintas remezcladas | Séptima ronda de ajuste de su red base |
| `alinalabaz/microduck-tug-rating-v52` | 169,009616 | Red base de este modelo | En asalto de copa, este modelo responde igual que v52 |
| `jrubiosainz/microduck-tug-r175` (remix de búsqueda) | 169,009650 | Líder al construir esta entrada | Fuente de la cinta de la semilla 2 |
| `rumezhak/microduck-tug-cup7-tug14-search-own@916771bd` | No disponible | Punto de partida de la red de este modelo | Forma las capas y el escalado de observaciones |

## Limitaciones y advertencias

- Uso restringido a simulación: la model card afirma explícitamente que no es un controlador para un robot real.
- Licencia y condiciones de uso comercial no disponibles: no se puede asumir uso comercial sin consultar al autor.
- El comportamiento en asalto de copa es exactamente el de `tug-rating-v52`, no hay mejora de red en esta entrada; las mejoras se concentran en las cintas de rating.
- Al entrenarse específicamente contra el campo de copa de la Microduck Arena, el rendimiento fuera de ese entorno de evaluación es desconocido.
- El reconocimiento de inicio de asalto depende de la pose inicial (ángulos articulares); un cambio en la definición de poses podría impedir la activación de las cintas.
- Las ganancias de la búsqueda local son minúsculas (hasta 0,0009 cm) y la significación práctica está por determinar; no se publica incertidumbre ni número de repeticiones.
- Riesgos de sesgo y de alucinación no aplicables por tratarse de un agente de control; sesgos del dataset de entrenamiento no disponibles.
- No se documentan parámetros totales, cuantizaciones ni medidas de latencia, lo que limita la evaluación cuantitativa del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v53
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de las capas ocultas y el escalado de observaciones: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Repositorio de `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Repositorio de `DenRakEiw/microduck-git-pull-force-v17zh-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zh-169009
- Repositorio de `jrubiosainz/microduck-tug-r175-c9612b45`: https://huggingface.co/jrubiosainz/microduck-tug-r175-c9612b45
