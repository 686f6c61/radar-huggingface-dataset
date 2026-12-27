# alinalabaz/microduck-tug-rating-v43

## Resumen
`alinalabaz/microduck-tug-rating-v43` es una política de control para robótica simulada en el entorno competitivo Microduck Arena, concretamente para la prueba Tug of War. El autor es el usuario de Hugging Face `alinalabaz`, y el modelo está pensado exclusivamente para simulación: la propia model card advierte de que no es un controlador para un robot real. La relevancia actual reside en su papel como entrada de una arena colaborativa donde distintos autores publican y encadenan políticas mediante remixes.

Técnicamente es un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida. Su comportamiento se divide en dos modos: cinco "rating bouts" de lazo abierto que reproducen cintas de acciones fijas en función de la pose inicial, y una red neuronal ajustada con aprendizaje por refuerzo que actúa en el resto de combates (incluidos los de copa). La red consta de cuatro capas y es el resultado de siete ejecuciones de ajuste fino en cadena sobre la política de terceros `rumezhak/microduck-tug-cup7-tug14-search-own`.

El dato de rendimiento más destacado es la puntuación media de rating de 169.007031 cm, muy cercana a la de las versiones previas inmediatas (`tug-rating-v42` obtuvo 169.007002 cm) y a la del líder existente en el momento de su publicación. El repositorio tiene un tamaño declarado de 0.0 GB y cuenta con 0 descargas y 0 likes en el momento consultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas en formato ONNX (61 observaciones de entrada, 14 acciones de salida); sin datos sobre el tipo exacto de capas o función de activación |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control por pasos; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (el artefacto publicado es un archivo ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La política se distribuye en un único archivo ONNX que recibe 61 observaciones y emite 14 acciones. El comportamiento del modelo tiene dos vertientes. En primero lugar, las cinco rating bouts son cintas de acciones en lazo abierto: la política detecta el inicio de un rating a partir de la pose inicial (ángulos articulares) y reproduce la cinta correspondiente en función de la acción anterior. En segundo lugar, para el resto de combates, incluidos los de copa, se ejecuta una red de cuatro capas que actúa desde el primer paso. Para los combates de copa no se activa ninguna cinta, ya que la semilla es aleatoria y cada combate parte de una configuración distinta.

El punto de partida de la red de copa es `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` (que aportó las capas ocultas y la escala de observaciones) con la última capa y la media del normalizador reajustadas por `rumezhak`. Sobre este punto de partida, `alinalabaz` realizó siete ejecuciones de ajuste fino por aprendizaje por refuerzo contra el campo de la copa; la diferencia máxima introducida en cualquier peso es de 0.088 (típica de 0.01) y el normalizador de observaciones del punto de partida permanece sin tocar. Las cintas de rating proceden de grabaciones de políticas de `DenRakEiw` y `jrulliosainz`, con una mejora adicional de la búsqueda local del autor entre 0.00000 y 0.00006 cm según la semilla.

## Capacidades
- Control de política para el entorno simulado Microduck Tug of War a partir de 61 observaciones sensoriales y emisión de 14 acciones.
- Reconocimiento de la pose inicial para distinguir un rating bout de un combate ordinario.
- Reproducción en lazo abierto de cinco cintas de acciones grabadas previamente (semillas 1 a 5).
- Ejecución de una red neuronal de cuatro capas como política general para el resto de combates, incluidos los de copa.
- Sin capacidades de lenguaje natural, visión, tool calling, generación de texto ni agentes.
- Exclusivamente para simulación: no está validado ni pensado como controlador de un robot real.

## Casos de uso
- Evaluación comparativa en la Microduck Arena: el modelo está publicado como entrada oficial de la competición Tug of War, de modo que sirve para medir y comparar políticas frente a otras entradas del mismo espacio.
- Reproducción de resultados: las cinco cintas de rating permiten reproducir de forma exacta el comportamiento en las semillas 1 a 5, lo que resulta útil para auditar o replicar puntuaciones.
- Baseline para búsqueda local: el archivo sirve como punto de partida para futuros remixes del autor, ya que la model card documenta las siete ejecuciones de RL que llevaron a esta versión.
- Combates de copa en simulación: la red de cuatro capas actúa en combates con semilla aleatoria, por lo que es adecuada para pruebas generales de generalización de la política frente a oponentes del campo de la copa.
- Estudio de métodos de fusión y remix de políticas: el modelo ilustra un flujo de trabajo de ajuste fino en cadena encabezado por `DenRakEiw`, `rumezhak` y `alinalabaz`, útil como caso práctico de entrenamiento colaborativo de políticas.
- Docencia sobre aprendizaje por refuerzo en robótica simulada: el model card detalla la procedencia de cada cinta, los cambios numéricos de los pesos y las semillas, apto como ejemplo didáctico de trazabilidad experimental.
- Integración en pipelines de simulación con ONNX Runtime: al publicarse en un único archivo ONNX, puede desplegarse en un servidor de inferencia con ONNX Runtime para ejecutar la política en un simulador sin dependencias específicas de frontera de aprendizaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (no hay datos tipo MMLU, HumanEval ni GSM8K por tratarse de una política de control). La métrica principal publicada es la media de rating en la arena:

| Metrica | Valor | Referencia | Notas |
|---|---|---|---|
| Rating (media de 5 bout) | 169.007031 cm | Este modelo | Media publicada en la model card |
| Rating (media de 5 bout) | 169.007002 cm | `alinalabaz/tug-rating-v42` | Versión previa del mismo autor |
| Rating (media de 5 bout) | 169.007020 cm | `jrulliosainz/tug-r65 search remix` | Líder en el momento de construir esta versión |

| Semilla | Valor publicado (cm) | Fuente de la cinta | Mejora del search local (cm) |
|---|---|---|---|
| 1 | 169.05832 | `DenRakEiw/microduck-git-pull-force-v17q-169007` | +0.00000 |
| 2 | 169.12675 | `DenRakEiw/microduck-git-pull-force-v17b-169006` | +0.00000 |
| 3 | 168.82380 | `jrulliosainz/microduck-tug-r27-8ad6477d` | +0.00000 |
| 4 | 169.46833 | `DenRakEiw/microduck-git-pull-force-v17o-169007` | +0.00000 |
| 5 | 168.55795 | `DenRakEiw/microduck-git-pull-force-v17q-169007` | +0.00006 |

En combates de copa, el modelo "juega exactamente igual" que `tug-rating-v42`, ya que la red subyacente es idéntica según la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio declara 0.0 GB y se trata de un archivo ONNX pequeño, pero la model card no proporciona el número exacto de parámetros.
- GPU recomendadas: no especificadas. Al ser un archivo ONNX de inferencia, probablemente puede ejecutarse en CPU; no se publica una lista de GPUs validadas.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dada la naturaleza del artefacto (un único archivo ONNX y un repo de 0.0 GB), pero no es un dato confirmado en la información proporcionada.
- Opciones de despliegue: ONNX Runtime como vía natural por el formato de los pesos; la librería declarada es `microduck`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que en principio no aplican a una política de control.
- Latencia y throughput: no disponibles. No se publican cifras de tiempo por paso ni de pasos por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto / entrada | Rating medio (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v43` | No disponible (repo 0.0 GB) | 61 obs → 14 acciones | 169.007031 | No disponible | Público en HF |
| `alinalabaz/microduck-tug-rating-v42` | No disponible | 61 obs → 14 acciones | 169.007002 | No disponible | Público en HF |
| `jrulliosainz/microduck-tug-r65-search-remix` | No disponible | No disponible | 169.007020 | No disponible | Público en HF |
| `DenRakEiw/microduck-git-pull-force-v17q-169007` | No disponible | No disponible | No disponible (fuente de las semillas 1 y 5 de v43) | No disponible | Público en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | No disponible | No disponible (punto de partida de la red de copa) | No disponible | Público en HF |

La diferencia de rating entre los tres primeros modelos es inferior a 0.0001 cm, por lo que las diferencias prácticas entre ellos son marginales según los datos publicados.

## Limitaciones y advertencias
- Uso exclusivamente en simulación: la model card advierte explícitamente de que "no es un controlador para un robot real"; no debe desplegarse en hardware físico.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso fuera de la arena.
- Idiomas y contexto: no aplica como modelo de lenguaje; no debe evaluarse con benchmarks textuales.
- Riesgo de sobreajuste al campo de la copa: la red fue ajustada específicamente contra el campo de la copa del entorno, por lo que su comportamiento fuera de ese entorno puede degradarse.
- Dependencia del reconocimiento de pose: las cintas de rating se activan si se reconoce la pose inicial y la acción previa coincide, lo que limita la reproducibilidad a las condiciones exactas del entorno.
- Trazabilidad de las cintas: la model card señala una duplicación con la entrada "Tug Norris" de GinDuck del 2026-12-13, que puntúa igual a cinco decimales, y el autor desconoce cuál de las dos políticas se grabó primero.
- Sin datos sobre sesgos, alucinación o robustez fuera de la simulación, por lo que no es posible hacer afirmaciones sobre ellos.

## Enlaces
- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v43
- Espacio de la Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Entrada previa del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v42
- Líder en el momento de construcción: https://huggingface.co/jrulliosainz/microduck-tug-r65-search-remix
- Modelo base de `DenRakEiw`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17q-169007
- Modelo base de `DenRakEiw`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Modelo base de `jrulliosainz`: https://huggingface.co/jrulliosainz/microduck-tug-r27-8ad6477d
- Modelo base de `DenRakEiw`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17o-169007
