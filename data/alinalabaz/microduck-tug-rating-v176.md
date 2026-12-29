# alinalabaz/microduck-tug-rating-v176

## Resumen

`alinalabaz/microduck-tug-rating-v176` es una política de control entrenada para la competición Tug of War de la Microduck Arena, un entorno de simulación de robótica publicado en Hugging Face Spaces por Pollen Robotics. El autor, `alinalabaz`, no distribuye un controlador para un robot físico: se trata explícitamente de un artefacto de simulación, empaquetado en formato ONNX y asociado a la librería `microduck` con pipeline `robotics`. La ficha se actualiza con un refresco diario de clasificación (rating refresh) del 28 de diciembre de 2026.

Técnicamente el modelo no es un LLM, sino una política neuronal pequeña obtenida por combinación de pesos (merge) de cientos de repositorios previos de la cadena de experimentos `microduck-tug` y `microduck-songkran-duck-tug14`, seguida de ajuste fino con aprendizaje por refuerzo. El resultado declarado son 169,724084 cm de distancia en las bouts de rating, ligeramente por encima de la variante anterior `tug-rating-v175` (169,723966 cm) y del líder previo `tug-r1143 search remix` de `jrubiosainz` (169,724077 cm), diferencias del orden de 10⁻⁴ cm que indican una optimización muy fina sobre el campo de evaluación.

Su relevancia es la de un caso de estudio de búsqueda evolutiva y refinamiento iterativo de políticas en robótica simulada: el peso de la model card recae en la trazabilidad de linaje (más de 100 entradas `base_model`), no en capacidades generales de lenguaje o visión, que no están presentes en el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal para simulacion robotica (detalles de capas no disponibles); formato de despliegue ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria / pipeline | `microduck` / `robotics` |
| Tamano del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Relación con modelos base | `merge` sobre >100 repositorios de la cadena `microduck-tug` y `microduck-songkran-duck-tug14` |

## Arquitectura y entrenamiento

La model card no describe la topología de la red (capas, activaciones, dimensión de observaciones o acciones). Lo que sí documenta es el procedimiento de construcción: una política que en las bouts de competición "cup" fue ajustada con aprendizaje por refuerzo en siete ejecuciones consecutivas contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, la cual a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por `rumezhak`.

Para las bouts de clasificación (rating, semilla 4), la versión v176 parte de `jrubiosainz/tug-r1143 search remix` y aplica la red de `tug-rating-v175` "respuesta por respuesta", de modo que en una bout de copa este archivo se comporta exactamente igual que v175. Los cinco bouts de rating provienen de bouts publicados por `jrubiosainz` y fueron mejorados sucesivamente por la búsqueda local de `alinalabaz` y la de `DenRakEiw`, partiendo unos de las cintas publicadas de los otros. La ganancia declarada de la búsqueda de este autor sobre la fuente está en el rango de 0,00000 a 0,0005 cm. No hay datos de número de tokens (no aplica), composición de dataset ni uso de RLHF/DPO.

## Capacidades

- Control de política de agente en el entorno simulado Tug of War de la Microduck Arena (bouts de copa y bouts de clasificación).
- Generación de acciones en bucle cerrado a partir de observaciones del simulador, empaquetada para ejecución en ONNX.
- Refinamiento por búsqueda local sobre trayectorias ("tapes") publicadas por otros participantes.
- Merge de pesos y reajuste de la última capa para especializar una política base.
- No soporta tool calling, function calling, agentes multietapa en el sentido de LLM, generación de texto, código, matemáticas, visión, audio ni capacidades multilingües: la model card no declara ninguna.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: cargar el modelo en el Space oficial para disputar bouts de Tug of War y obtener una medida de rendimiento en centímetros comparable con el resto de entradas del ranking.
- Investigación sobre búsqueda evolutiva de políticas: usar la cadena de `base_model` (más de 100 repositorios) como registro reproducible de cómo mutaciones y merges sucesivos producen mejoras de 10⁻⁴ cm en cada paso.
- Reproducción de experimentos de RL en simulación: el modelo sirve como punto de partida o de comparación para quien reproduzca los siete pases de ajuste por refuerzo contra el campo `cup7`.
- Estudio de técnicas de model merging en robótica simulada: el archivo es un ejemplo documentado de merge con relación `base_model_relation: merge` sobre pesos procedentes de varios autores.
- Baseline para pipelines de evaluación automatizada: al exponeeterse en ONNX y con librería `microduck`, puede integrarse en un harness de CI que ejecute bouts de forma periódica y detecte regresiones de rating.
- Docencia sobre trazabilidad y reproducibilidad en modelos abiertos: la model card detalla fuente por bout, ganancia de la búsqueda y comparación con las entradas vecinas (v175, r1143), lo que permite explicar cómo se documenta un artefacto derivado.

## Benchmarks y rendimiento

| Entrada | Rating declarado (cm) | Notas |
|---|---|---|
| `alinalabaz/microduck-tug-rating-v176` | 169,724084 | Red subyacente idéntica a v175, respuesta por respuesta |
| `alinalabaz/microduck-tug-rating-v175` | 169,723966 | Entrada anterior del mismo autor |
| `jrubiosainz/tug-r1143 search remix` | 169,724077 | Líder en el momento de construir v176 |
| Ganancia de búsqueda local de v176 | 0,00000 – 0,0005 | Rango declarado sobre las fuentes |

No se han publicado resultados de benchmarks en la información disponible para métricas estándar (MMLU, HumanEval, GSM8K u otras): el único dato de rendimiento es el rating en centímetros de la Microduck Arena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio declara 0,0 GB en metadatos de Hugging Face y la política se distribuye en ONNX, pero la model card no indica tamaño de fichero ni de parámetros.
- GPU recomendadas: no disponible. Al ser una política de simulación pequeña y en ONNX, en principio puede ejecutarse en CPU, pero no hay datos confirmados en la información proporcionada.
- Cabe en GPU de consumo: no disponible explícitamente; no se especifica hardware mínimo.
- Opciones de despliegue: ONNX Runtime para el fichero ONNX, y el entorno `microduck` / Microduck Arena para la evaluación oficial. No se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Relación | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v176` | Política simulada ONNX | 169,724084 | Merge + RL de cadena microduck | no disponible |
| `alinalabaz/microduck-tug-rating-v175` | Política simulada ONNX | 169,723966 | Base de la red de v176 | no disponible |
| `jrubiosainz/tug-r1143 search remix` | Política simulada ONNX | 169,724077 | Fuente de los bouts de rating de v176 | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política simulada | no disponible en la información | Punto de partida del RL de copa | no disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política simulada | no disponible en la información | Base de la cadena songkran | no disponible |

## Limitaciones y advertencias

- La propia model card advierte que es "simulation only" y que no es un controlador para un robot real: no debe desplegarse en hardware físico.
- Las diferencias de rendimiento frente a las entradas vecinas son del orden de 10⁻⁴ cm (169,724084 frente a 169,724077 y 169,723966), lo que está dentro del ruido esperable de una evaluación por bouts y no implica superioridad robusta.
- La red subyacente es idéntica a la de `tug-rating-v175` respuesta por respuesta: en bouts de copa v176 se comporta exactamente igual que v175, por lo que el archivo no aporta capacidad nueva en ese escenario.
- Licencia no declarada: no hay información para determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso fuera de la arena.
- No hay información sobre sesgos, alucinación ni idiomas porque el modelo no procesa lenguaje ni percepción general; cualquier expectativa de capacidades de LLM es improcedente.
- La lista de `base_model` está truncada a 100 entradas por límite del Hub; el linaje completo solo es reconstruible siguiendo las tarjetas de las entradas anteriores, lo que dificulta la auditoría completa.
- El repositorio tiene 0 descargas y 0 likes en los metadatos consultados, por lo que no existe validación independiente del rating declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v176
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base directa de la competición de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base songkran duck tug14: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Líder previo citado en la model card: https://huggingface.co/jrubiosainz/microduck-tug-r1143-3cf3b41f
- Entrada anterior del mismo autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v175
