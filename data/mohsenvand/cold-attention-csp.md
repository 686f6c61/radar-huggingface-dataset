# mohsenvand/cold-attention-csp

## Resumen

Cold attention es un bloque neuronal de pequeño tamaño (135.929 parámetros) desarrollado por el investigador mohsenvand, diseñado específicamente para resolver problemas de satisfacibilidad booleana 2-SAT y de dos coloreados (two-colouring) sobre grafos. No es un modelo de lenguaje generalista: es un componente arquitectónico experimental que implementa el mecanismo de "cold attention" descrito en el paper *Attention at Absolute Zero* (arXiv:2611.11937), orientado a razonamiento algorítmico con generalización de longitud.

El bloque procesa cada par ordenado de ítems (u, v) mediante 128 números y, en cada iteración, formula dos preguntas aprendidas de sí/no sobre cada ítem intermedio k; un ítem que supera ambas pruebas actúa como testigo para (u, v). La salida se limita a bits (comparación de recuentos de testigos o igualdad) y el estado se reconstruye desde la entrada en cada bucle. Las posiciones de los ítems se ocultan deliberadamente (todas reciben 0), de modo que la respuesta es invariante al orden.

Su relevancia radica en que demuestra generalización de longitud extrema: entrenado con instancias de hasta 16 variables (2-SAT) o 32 (dos coloreados), mantiene precisión cercana al 100% en instancias de hasta 500 variables. Se publica con tres semillas por problema, junto con dos ejecuciones fallidas registradas explícitamente (un colapso en two-colouring y un fallo de ajuste en paridad con posiciones dadas), lo que lo convierte en un artefacto de investigación reproducible más que en un modelo desplegable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bloque de cold attention con preguntas binarias aprendidas por par e ítem intermedio; estado reconstruido desde la entrada en cada bucle |
| Parámetros totales | 135.929 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; procesa instancias de hasta 500 variables (1001 ítems en 2-SAT, 501 en two-colouring) en evaluación |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería jax) |

## Arquitectura y entrenamiento

El bloque implementa la configuración "cold" de la capa descrita en el paper. Cada par ordenado de ítems (u, v) porta 128 números; en cada bucle se realizan dos consultas binarias aprendidas sobre cada ítem intermedio k, y un ítem que satisface ambas es un testigo para (u, v). El bloque transmite únicamente bits (qué recuento de testigos es mayor o si son iguales, y si algún testigo supera ambas pruebas), y el estado se reconstruye desde la entrada y esos bits en cada iteración. Las posiciones de los ítems se enmascaran a 0, garantizando invariancia al orden. La respuesta se lee en el par del ítem global (salida `unsat`, almacenada en el ítem `s`; -1 en el resto).

En 2-SAT se usan 2n ítems literales más uno global; A(a, b) = 1 cuando el literal a implica b, y adj empareja cada literal con su negación. La insatisfacibilidad ocurre exactamente cuando un literal y su negación se implican mutuamente. En two-colouring se usan n ítems de variable más uno global; A relaciona variables que deben compartir color y adj las que deben diferir. El entrenamiento de 2-SAT cubre de 2 a 16 variables con 30.000 actualizaciones de batch 32, bucles por lote de ceil(log2 n) + 1 más una extracción de 0 a 1, optimizador AdamW (lr 0.0003, 2.000 pasos de warm-up, decaimiento coseno hasta el 1%, weight decay 0.01) y lectura mediante media de 16 snapshots desde la actualización 15.000, uno cada 1.000. El de two-colouring cubre de 3 a 32 variables con el mismo esquema, salvo bucles de ceil(log2 n) + 3 más una extracción de 0 a 3. La mitad de las entradas de cada tamaño son aleatorias (balanceadas a mitad insatisfacibles) y la otra mitad son parejas gemelas: una instancia insatisfacible con contradicción plantada y una gemela satisfacible que difiere en una restricción y mantiene idénticos los recuentos de cada par de entrada.

## Capacidades

- Decisión de satisfacibilidad en 2-SAT: determina si una instancia de 2-SAT es insatisfacible.
- Decisión de dos coloreados: determina si un grafo es bi-coloreable (insatisfacible en el sentido del problema).
- Generalización de longitud: entrenado con hasta 16 variables (2-SAT) o 32 (two-colouring), evalúa correctamente hasta 500 variables.
- Invariancia a permutación: al enmascarar las posiciones a 0, la respuesta no depende del orden de los ítems.
- Discriminación de instancias gemelas: distingue una instancia insatisfacible con contradicción plantada de su gemela satisfacible con idénticos recuentos de pares.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso general, multilingüismo, visión ni audio.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Verificación de fórmulas 2-SAT en pipelines de resolución: el bloque puede actuar como filtro rápido de insatisfacibilidad sobre instancias de hasta 500 variables, integrándose en un solver clásico para descartar casos trivialmente insatisfacibles antes de aplicar el algoritmo completo.
- Investigación en generalización de longitud: sirve como banco de pruebas reproducible para estudiar cómo mecanismos de atención sin posiciones generalizan fuera de la distribución de entrenamiento.
- Estudio de mecanismos de atención con estado reconstruido: útil para analizar arquitecturas que transmiten solo bits entre iteraciones en lugar de estados continuos completos.
- Detección de no bi-coloreabilidad en grafos de restricciones: aplicable a la comprobación de consistencia en problemas de asignación con restricciones de desigualdad, como planificación de horarios con pares incompatibles.
- Reproducción de resultados del paper: los tres seeds por problema y las dos ejecuciones fallidas registradas permiten replicar las tablas de resultados y estudiar los modos de fallo (colapso a una respuesta única, falta de ajuste en paridad).
- Docencia y divulgación sobre razonamiento algorítmico: ejemplo compacto (135.929 parámetros) de cómo una arquitectura mínima puede resolver problemas de decisión con garantías de invariancia, adecuado para demostraciones y análisis de ablación.

## Benchmarks y rendimiento

Porcentaje de entradas respondidas correctamente, media ponderada por pesos, cada entrada leída tras ceil(log2 n) + 7 bucles para n ítems.

| Problema | Split (variables, ítems) | Seed 0 | Seed 1 | Seed 2 | Media |
|---|---|---:|---:|---:|---:|
| 2-SAT | val (24, 49; 256 entradas) | 100,00 | 100,00 | 100,00 | 100,00 |
| 2-SAT | test (64, 129; 256 entradas) | 100,00 | 100,00 | 100,00 | 100,00 |
| 2-SAT | n256 (256, 513; 128 entradas) | 100,00 | 100,00 | 100,00 | 100,00 |
| 2-SAT | n500 (500, 1001; 128 entradas) | 100,00 | 99,22 | 100,00 | 99,74 |
| Two-colouring | val (48, 49; 256 entradas) | 100,00 | 100,00 | 100,00 | 100,00 |
| Two-colouring | test (64, 65; 256 entradas) | 100,00 | 100,00 | 100,00 | 100,00 |
| Two-colouring | n256 (256, 257; 128 entradas) | 100,00 | 100,00 | 100,00 | 100,00 |
| Two-colouring | n500 (500, 501; 128 entradas) | 100,00 | 100,00 | 100,00 | 100,00 |

Ejecuciones fallidas registradas:

| Ejecución | val | test | n256 | n500 | Notas |
|---|---:|---:|---:|---:|---|
| cold_first_registered/two_sat/seed0 | 99,61 | 77,34 | 69,53 | 55,47 | lr 0.001, bucles ceil(log2 n) + 3 + 0-3; no generaliza a 64 variables |
| cold_first_registered/two_colouring/seed0 | 50,00 | 50,00 | 50,00 | 50,00 | colapsó a "insatisfacible" en toda entrada |
| cold_positions_given/parity/seed0 | 50,00 | 50,00 | — | — | responde "satisfacible" siempre; fit 45,83 (96 instancias de entrenamiento, 54% insatisfacibles); n8 50,00, n12 50,00, cube 50,00, petersen 50,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 135.929 parámetros, los pesos en fp32 ocupan aproximadamente 0,5 MB, por lo que cualquier GPU con al menos 1 GB es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada para el bloque.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: JAX (librería nativa del modelo); no se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI, y no son aplicables al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. El coste computacional escala con el número de bucles (ceil(log2 n) + 7) y con el número de pares de ítems, que crece cuadráticamente con el número de ítems.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Se trata de un artefacto de investigación específico para 2-SAT y two-colouring, sin equivalentes públicos identificados con la misma arquitectura y configuración de entrenamiento. Los solvers clásicos de 2-SAT (algoritmo de implicación basado en SCC, complejidad lineal) y de bi-coloreabilidad (BFS/DFS) resuelven estos problemas de forma exacta y determinista, pero no son modelos neuronales y no permiten el estudio de generalización de longitud que motivan este bloque.

## Limitaciones y advertencias

- Ámbito muy restringido: solo resuelve 2-SAT y two-colouring; no es un modelo de propósito general ni un modelo de lenguaje.
- Ejecuciones fallidas documentadas: el primer entrenamiento registrado de two-colouring colapsó a una única respuesta y el de paridad con posiciones dadas no ajustó ni sus propias instancias de entrenamiento, lo que evidencia sensibilidad a hiperparámetros y configuración.
- El primer entrenamiento registrado de 2-SAT no generaliza más allá de 64 variables (77,34% en test, 55,47% en n500), frente a los seeds adoptados que alcanzan el 100%.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de respuestas incorrectas silenciosas: el modelo emite una decisión binaria sin indicación de confianza.
- Invariancia al orden lograda enmascarando posiciones a 0; la variante con posiciones dadas falló en paridad, lo que sugiere que la configuración es frágil fuera del régimen previsto.
- Sin soporte multilingüe, de visión, audio ni tool calling; no apto para tareas de generación de texto.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo carece de garantías de rendimiento fuera de los problemas y tamaños evaluados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamaño de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles o ser de tamaño despreciable.
- No se han publicado datos de sesgos, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/mohsenvand/cold-attention-csp
- Paper: https://arxiv.org/abs/2611.11937
- Código: https://github.com/NeoVand/cold-attention
- Generadores CSP: https://github.com/NeoVand/cold-attention/tree/main/csp
