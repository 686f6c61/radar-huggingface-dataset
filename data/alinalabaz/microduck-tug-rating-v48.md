# alinalabaz/microduck-tug-rating-v48

## Resumen

`alinalabaz/microduck-tug-rating-v48` es una política neuronal exportada a ONNX (un único archivo, 61 observaciones de entrada y 14 acciones de salida) desarrollada por el usuario alinalabaz para la competición Tug of War de Microduck Arena, un entorno de simulación de robótica alojado en Hugging Face Spaces. El modelo resuelve una tarea muy concreta: dado el estado observable de un robot Microduck (ángulos articulares y estado de la observación), emitir las 14 acciones de control que maximizan la distancia de arrastre en un combate de "tirar de la cuerda".

La relevancia de esta versión radica en que es un *remix* de un linaje largo de políticas publicadas por otros autores (principalmente DenRakEiw, jrubiosainz y rumezhak) que ha sido refinado mediante siete rondas de ajuste por refuerzo sobre el campo de la competición ("cup") y búsqueda local sobre cintas de acciones de apertura en bucle abierto. La model card declara una puntuación de *rating* de 169,008635 cm, superior a las de sus antecesores inmediatos (`tug-rating-v47` con 169,007357 cm y el "search remix" de jrubiosainz con 169,007881 cm).

Conviene subrayar que el autor advierte explícitamente de que se trata de un modelo **solo para simulación** y no de un controlador válido para un robot real. El repositorio ocupa 0,0 GB en el momento de la consulta, sin descargas ni *likes* registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de 4 capas (red densa, según la descripción de la model card); no disponible el detalle de activaciones y dimensiones ocultas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 61 observaciones y salida de 14 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La política consume un vector de 61 observaciones (que incluye los ángulos articulares de la pose de inicio) y produce 14 acciones. El comportamiento se divide en dos regímenes: en los cinco combates de *rating* (semillas 1 a 5), la política reconoce la pose de inicio y reproduce una cinta de acciones en bucle abierto indexada por la acción emitida en el paso anterior; en cualquier otro combate (incluidos todos los de la "cup"), actúa la red neuronal ajustada desde el primer paso.

El punto de partida de la red es `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` (capas ocultas y escala de observación) con la última capa y la media del normalizador reajustadas por rumezhak. Sobre ese punto de partida, alinalabaz aplicó siete ejecuciones secuenciales de ajuste fino por refuerzo contra el campo de la "cup"; el cambio máximo en cualquier peso fue de 0,088 (típico: 0,01) y el normalizador de observaciones quedó sin tocar. En paralelo, las cintas de los combates de *rating* se tomaron de publicaciones de otros autores y se mejoraron con búsqueda local, con ganancias de entre 0,00000 y 0,00378 cm. No se documentan en la información disponible el número de tokens, la composición del conjunto de datos ni el uso de RLHF o DPO (conceptos no aplicables a este tipo de política).

## Capacidades

- Control robótico simulado: emisión de 14 acciones a partir de 61 observaciones en el entorno Microduck Arena.
- Reproducción de cintas en bucle abierto para los cinco combates de *rating* predefinidos, reconocidos por la pose de inicio.
- Política general reactiva (red de 4 capas) para combates con semilla aleatoria, es decir, todos los de la "cup".
- Ajuste especializado en la tarea de *Tug of War* (tirar de la cuerda) dentro de la arena de simulación.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, *tool calling* ni capacidades multilingües.
- No dispone de modo de pensamiento (*thinking*) ni etiquetas *think*.

## Casos de uso

- Evaluación comparativa de políticas en Microduck Arena: el modelo puede inscribirse directamente en la *Tug of War* de la arena (Hugging Face Space `pollen-robotics/microduck-arena`) como participante de *rating* o de "cup", aprovechando las cintas de *rating* y la red afinada para semillas arbitrarias.
- Investigación en optimización de políticas por búsqueda local: las cintas en bucle abierto con ganancias documentadas (+0,00378 cm en la semilla 1, +0,00002 cm en la semilla 5) sirven como punto de partida reproducible para probar algoritmos de búsqueda sobre acciones.
- Estudio de ajuste fino por refuerzo encadenado: el linaje de siete ejecuciones con cambios de peso acotados (máximo 0,088) es un caso práctico para analizar deriva de pesos y estabilidad en políticas pequeñas.
- Línea base en simulaciones de robótica de bajo coste: al ser un único archivo ONNX con 61 entradas y 14 salidas, puede ejecutarse en CPU para *rollouts* masivos en experimentos de aprendizaje por refuerzo o de evaluación de entornos.
- Análisis de linajes y *remixes* de modelos: el repositorio documenta la procedencia exacta de cada cinta y de las capas (repositorio, *commit*, ejecución y marca temporal) y puede usarse como ejemplo de trazabilidad de artefactos derivados.
- Integración en *pipelines* de *benchmarking* de agentes simulados: la interfaz ONNX fija permite conectar la política a un bucle Python de evaluación sin dependencias de la librería `microduck` más allá de la carga del grafo.

## Benchmarks y rendimiento

| Metrica | Valor declarado |
|---|---|
| Rating global (modelo) | 169,008635 cm |
| Rating `tug-rating-v47` (propio) | 169,007357 cm |
| Rating `jrubiosainz/microduck-tug-r156 search remix` | 169,007881 cm |
| Cinta semilla 1 | 169,06527 cm (fuente: 169,06149 cm + 0,00378 cm) |
| Cinta semilla 2 | 169,12681 cm (+0,00000 cm) |
| Cinta semilla 3 | 168,82381 cm (+0,00000 cm) |
| Cinta semilla 4 | 169,46930 cm (+0,00000 cm) |
| Cinta semilla 5 | 168,55799 cm (fuente: 168,55797 cm + 0,00002 cm) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no ser aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un único archivo ONNX de 4 capas con 61 entradas y 14 salidas, es previsible que el uso de memoria sea mínimo (inferencia viable en CPU).
- GPU recomendadas: no disponibles; por el tamaño descrito, cualquier GPU (incluidas integradas) o CPU debería ser suficiente.
- Cabe en GPU de consumo: sí, según el tamaño descrito en la model card (archivo ONNX único); no se especifican modelos concretos.
- Opciones de despliegue: carga directa del grafo ONNX (por ejemplo, con `onnxruntime`); la librería declarada es `microduck`, utilizada por el entorno de la arena. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Rating declarado | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v48` (este) | 169,008635 cm | Política ONNX, 61→14 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v47` | 169,007357 cm | Política ONNX | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r156` (search remix) | 169,007881 cm | Política del linaje | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zf-169007` | no disponible como rating; cinta semilla 4 = 169,46930 cm | Política del linaje | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | Punto de partida de la red de la "cup" | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo solo para simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Dependencia de la arena y de las poses de inicio: las cintas de *rating* solo funcionan si se reconoce la pose de inicio; en combates de "cup" (semilla aleatoria) nunca se activan y actúa únicamente la red neuronal.
- Rendimiento muy ajustado: las diferencias de *rating* frente a las versiones anteriores son de milésimas de centímetro (por ejemplo, 169,008635 frente a 169,007881 cm), por lo que la ventaja puede ser sensible al ruido de evaluación.
- Sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplicable (no es un modelo de lenguaje).
- Limitaciones de idioma: no aplicable; la model card está en inglés y el repositorio no declara idiomas.
- Restricciones de licencia para uso comercial: licencia no disponible; no puede asumirse permiso de uso comercial sin confirmar los términos con el autor.
- Trazabilidad y fecha: creado y actualizado el 2026-12-27, con 0 descargas y 0 *likes*; conviene verificar el contenido real del repositorio (0,0 GB en la consulta) antes de integrarlo en producción.
- El linaje incluye decenas de modelos base y *merges*; cambios en las revisiones citadas (por ejemplo, `rumezhak@916771bd`) podrían afectar a la reproducibilidad si se reconstruye desde las fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v48
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de la "cup": https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base citado (revisión `916771bd`): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own/tree/916771bdb7e9273f943ec581f8b6783e2aa2d125
- Repositorios de referencia del linaje:
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zf-169007
  - https://huggingface.co/jrubiosainz/microduck-tug-r156-cc53cce3
  - https://huggingface.co/jrubiosainz/microduck-tug-r106-119bd6f7
  - https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
  - https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
