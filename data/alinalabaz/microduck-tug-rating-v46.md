# alinalabaz/microduck-tug-rating-v46

## Resumen

`microduck-tug-rating-v46` es una política de control para robótica simulada publicada por el usuario `alinalabaz` en Hugging Face, pensada exclusivamente como entrada para la competición Tug of War de la Microduck Arena (un espacio de Hugging Face mantenido por Pollen Robotics). No es un modelo de lenguaje ni un controlador para un robot real: la propia model card advierte que es "simulation only" y que no debe usarse en hardware físico.

Técnicamente es un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida. El comportamiento es híbrido: para los cinco combates de rating ("rating bouts") la política reconoce la pose inicial por los ángulos articulares y reproduce una tape de acciones en lazo abierto; para cualquier otro combate (incluidos todos los de copa) ejecuta una red neuronal afinada mediante refuerzo, con la forma de `rumezhak/microduck-tug-cup7-tug14-search-own`.

El interés de esta versión concreta radica en que es un remix puro de un modelo de rating: su red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v45` del mismo autor (rating de 169,007329 cm frente a 169,007223 cm de v45), y las cinco tapes de rating provienen de los combates publicados por `jrubiosainz` (r121, r106, r134, r135 y r79), con ganancias de búsqueda local de entre 0,00000 y 0,00002 cm. Es, por tanto, un experimento de agregación de tapes y consolidación de líderes de la liga, no una mejora arquitectónica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de cuatro capas (capas ocultas y escala de observación heredadas de `DenRakEiw/microduck-songkran-duck-tug14`, última capa y media del normalizador reajustadas por `rumezhak`); política de control con detección de inicio de rating y reproducción de tapes en lazo abierto |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 61 observaciones, salida de 14 acciones por paso) |
| Tipos de cuantización | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La política tiene dos modos de operación acoplados en el mismo archivo ONNX. En los cinco combates de rating, la entrada corresponde a un combate conocido: la política detecta el arranque a partir de los ángulos articulares de la pose inicial y reproduce la tape correspondiente, indexándose por la acción emitida en el paso anterior. En cualquier otro combate, y en particular en todos los de copa (que parten de una semilla aleatoria secreta, por lo que ninguna tape llega a dispararse), actúa la red neuronal de cuatro capas desde el primer paso.

El entrenamiento de la cohorte de copa parte de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`: rumezhak conservó las capas ocultas y la escala de observación de DenRakEiw y reajustó la última capa y la media del normalizador. Sobre ese punto de partida, `alinalabaz` aplicó siete ejecuciones consecutivas de ajuste fino por refuerzo contra el campo de copa; la versión v46 es la séptima (las redes de `tug-rating-v7` a `tug-rating-v19` corresponden a la primera). El ajuste movió las cuatro capas ligeramente, con un cambio máximo en cualquier peso de 0,088 y un cambio típico de 0,01, y el normalizador de observaciones quedó intacto.

En cuanto a las tapes de rating, todas provienen de combates publicados por `jrubiosainz` el 26 y 27 de diciembre de 2026 (r121, r106, r134, r135 y r79), y sobre ellas se aplicó búsqueda local propia con ganancias marginales (0,00000 cm en las semillas 1, 2 y 3; +0,00001 cm en la 4; +0,00002 cm en la 5). La model card cita un resultado de 169,007329 cm de rating, frente a 169,007223 cm de `tug-rating-v45` y 169,007328 cm de `tug-r135 search remix` de `jrubiosainz`, que era el líder en el momento de construir esta versión.

## Capacidades

- Control de políticas en simulación para el entorno de Tug of War de la Microduck Arena, con salida continua de 14 acciones a partir de 61 observaciones.
- Reconocimiento de la pose inicial de combate por ángulos articulares y reproducción determinista de tapes en lazo abierto para los cinco combates de rating.
- Ejecución de política neuronal entrenada por refuerzo (fine-tuning iterativo con RL) para el resto de combates, incluidos los de copa con semilla aleatoria.
- Detección y uso de la acción previa como clave de indexado de la tape (memoria de un paso).
- Capacidad de remezclado: combina checkpoints de distintos autores mediante fusión/merge y conserva el normalizador original para mantener compatibilidad de observaciones.
- Capacidad de búsqueda local (local search) sobre tapes para mejorar la métrica de rating marginalmente.
- Soporte de ejecución vía el paquete `microduck` (library_name declarada) y ONNX como formato de inferencia.
- No dispone de generación de texto, razonamiento, visión, audio, tool calling ni capacidades multilingües; no es un LLM.

## Casos de uso

- Competición en la Microduck Arena: el modelo se envía como entry al espacio Tug of War de Pollen Robotics y compite directamente en los combates de rating y de copa; su utilidad es la posición en el ranking (rating cercano a 169,0073 cm).
- Combates de copa con semilla secreta: como la red subyacente es la de `tug-rating-v45`, el comportamiento en copa es idéntico al de esa versión, lo que permite reproducir la misma política en un entorno con semilla no pública.
- Validación de políticas por lotes de rating: sirve como línea base para comparar la ganancia de nuevos remixes; la diferencia es de 1·10⁻⁴ cm por paso de búsqueda local, lo que exige registrar con precisión de seis decimales para distinguir mejoras.
- Pruebas de fusión entre checkpoints de distintos autores (merge de `DenRakEiw`, `jrubiosainz`, `rumezhak` y `alinalabaz`): el modelo documenta exactamente qué aporta cada autor por capa, útil para reproducir y auditar pipelines de merging.
- Reproducción de reentrenamiento: sirve como referencia de la séptima ejecución de RL sobre el mismo punto de partida, documentando el cambio máximo de peso (0,088) y típico (0,01) para estudiar estabilidad del fine-tuning.
- Benchmarking de infraestructura de simulación: la inferencia es un único ONNX pequeño, por lo que se puede usar para medir latencia de paso y throughput del bucle simulado sin carga de modelo.
- Docencia y análisis de sistemas multi-agente: el caso ilustra un proceso de mejora competitiva distribuida (tapes publicadas, búsqueda local, remezcla de checkpoints) sobre una misma métrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a una política de control. Los únicos datos numéricos son las distancias de rating por combate y la métrica agregada:

| Combate / modelo | Distancia (cm) | Fuente de la tape |
|---|---|---|
| Rating seed 1 | 169,05878 | `jrubiosainz/microduck-tug-r121-e6a4763f@8ae7ee9a` (run 01MATHC3ESCYQX54HN17T3) |
| Rating seed 2 | 169,12681 | `jrubiosainz/microduck-tug-r106-119bd6f7@c2ac8758` (run 01MATEYWFJXVEXM71RSDPW) |
| Rating seed 3 | 168,82381 | `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0` (run 01MATQZVKZ804MCSENGPG0) |
| Rating seed 4 | 169,46925 | `jrubiosainz/microduck-tug-r135-ff85dec2@5678ad5a` (run 01MATRN7RPBH18QCXBDAGS) |
| Rating seed 5 | 168,55799 | `jrubiosainz/microduck-tug-r79-c0ff0158@9dbd36d5` (run 01MAT6780A6Q13F4W8AX61) |
| `alinalabaz/microduck-tug-rating-v46` (agregado) | 169,007329 | — |
| `alinalabaz/microduck-tug-rating-v45` | 169,007223 | — |
| `jrubiosainz/microduck-tug-r135 search remix` (líder previo) | 169,007328 | — |

## Requisitos de hardware

- VRAM estimada: el modelo es un único archivo ONNX y el repositorio ocupa 0,0 GB, por lo que cabe holgadamente en cualquier GPU convencional y probablemente en CPU; no se proporciona el tamaño exacto del archivo ni el número de parámetros.
- GPU recomendadas: cualquiera capaz de ejecutar ONNX Runtime; no se especifica hardware de referencia. No requiere aceleradores de datacenter (A100, H100) ni VRAM alta.
- GPU de consumo: cabe con margen amplio en tarjetas de gama baja (GTX/RTX, e incluso integradas), aunque el dato no está documentado.
- Opciones de despliegue: ONNX Runtime a través de la librería `microduck`; el pipeline declarado es `robotics`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo / artefacto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v46` | ONNX único, 61 obs → 14 acciones | 169,007329 | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v45` | ONNX único, red idéntica a v46 | 169,007223 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r135-ff85dec2` (search remix) | ONNX único | 169,007328 (líder al construir v46) | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own@916771bd` | Checkpoint de partida de la red de copa | no disponible | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14@b4d99d68` | Origen de capas ocultas y escala de observación | no disponible | no disponible | Hugging Face |

No se dispone de información sobre modelos comparables fuera del conjunto de la Microduck Arena.

## Limitaciones y advertencias

- Solo simulación: la model card declara explícitamente que no es un controlador para un robot real y que solo debe usarse en la Microduck Arena. Usarlo en hardware físico puede ser peligroso.
- Ganancia marginal: el agregado apenas supera a `tug-rating-v45` y a `tug-r135` en el sexto decimal (1·10⁻⁶ cm frente a v45; 1·10⁻⁶ cm frente a r135); gran parte de la mejora es ruido numérico y la red de copa es idéntica a la de v45.
- Dependencia de tapes ajenas: los cinco combates de rating se evalúan reproduciendo tapes de `jrubiosainz`; el rendimiento no proviene de una política mejor, sino de la selección de tapes.
- En combate de copa no hay tapes (semilla secreta) y el comportamiento colapsa al de la red de v45, con la capacidad real de la política heredada.
- No aplican benchmarks generales de LLM ni métricas de razonamiento; no debe usarse fuera de la tarea de control específica.
- Licencia no declarada: sin licencia explícita no hay permiso claro para uso comercial ni para redistribución; conviene consultar al autor antes de reutilizar pesos o tapes.
- Sin información sobre sesgos, alucinación o idioma: son categorías no aplicables a este tipo de artefacto; los riesgos relevantes son de seguridad física y de sobreajuste al campo de la arena.
- Dependencias frágiles: la reproducibilidad depende de fijar revisiones concretas (`@916771bd`, `@8ae7ee9a`, `@c2ac8758`, `@7791fff0`, `@5678ad5a`, `@9dbd36d5`) y del normalizador de observaciones original; alterarlo invalida la política.
- Repositorio con 0 descargas y 0 likes y fecha de creación posterior a la última actualización en menos de un minuto: es un artefacto de competición recién publicada, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v46
- Microduck Arena (Tug of War): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Tape de rating seed 1: https://huggingface.co/jrubiosainz/microduck-tug-r121-e6a4763f
- Tape de rating seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r106-119bd6f7
- Tape de rating seed 3: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Tape de rating seed 4: https://huggingface.co/jrubiosainz/microduck-tug-r135-ff85dec2
- Tape de rating seed 5: https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158
