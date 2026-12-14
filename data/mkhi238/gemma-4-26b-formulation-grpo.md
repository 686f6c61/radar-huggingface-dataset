# mkhi238/gemma-4-26b-formulation-grpo

## Resumen

Gemma-4-26B-A4B-it Formulation es un ajuste fino del modelo base google/gemma-4-26B-A4B-it, desarrollado por el usuario mkhi238 para la competición White Circle Halo (pista ft-gemma). El modelo está especializado en la formulación automática de problemas de optimización: dado un enunciado de investigación operativa en lenguaje natural, genera un modelo matemático (variables, objetivo y restricciones) y el código ejecutable correspondiente, bien en MILP mediante scipy.optimize.milp (HiGHS) o en programación por restricciones mediante ortools.sat.python.cp_model (CP-SAT).

El entrenamiento se realizó en dos etapas: un SFT completo sobre 12.113 filas (9.871 sintéticas verificadas por reglas y 2.242 de OptMATH-Train limpiadas) y un GRPO offline sobre 377 grupos con recompensa mixta, puntuados con HiGHS y CP-SAT en un sandbox con lista blanca de AST. El checkpoint publicado corresponde al paso 45 del GRPO.

La relevancia del modelo radica en su enfoque cross-paradigm: no solo formula el problema, sino que elige entre MILP y CP según convenga, manteniendo una traza de razonamiento en su canal nativo de pensamiento y produciendo código directamente ejecutable. Su licencia Apache 2.0 y su base Gemma lo hacen apto para investigación y despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, mezcla de expertos segun el sufijo A4B del modelo base) |
| Parametros totales | 25.805.936.206 (~25,8 mil millones) |
| Parametros activos | no disponible (el modelo base es A4B, pero no se detalla el numero activo en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer de la familia Gemma 4 con nomenclatura A4B que sugiere una arquitectura de mezcla de expertos con un subconjunto de parametros activos por token (el detalle exacto de parametros activos no se especifica en la informacion disponible). Sobre esta base se aplicó un ajuste fino supervisado completo (etapa 1, paso 80) con 12.113 filas de entrenamiento: 9.871 problemas sintéticos de MILP y CP verificados por reglas (incluyendo 1.445 pares MILP+CP), más 2.242 filas limpias de OptMATH-Train. Todas las filas incluían contenido de razonamiento del asistente y se garantizó cero solapamiento con los benchmarks (Jaccard de palabras inferior a 0,45).

La etapa 2 consistió en un GRPO offline (paso 45, checkpoint publicado) con kl_beta=0,10 sobre 377 grupos de recompensa mixta, generados a partir de 600 prompts estratificados no vistos de OptMATH-Train (200 enteros puros, 200 LP continuos, 200 mixtos, todos con paradigma "any"). Las recompensas se calcularon ejecutando las soluciones con HiGHS y CP-SAT en un sandbox con lista blanca de AST y bubblewrap: 2.809 exactas (1,0), 987 óptimas pero incorrectas (0,1), 997 fallos (0,0) y 7 timeouts. El entrenamiento se ejecutó con el framework Halo (whitehalo==1.3.0) sobre 8 GPUs H200 en HuggingFace Jobs, con evaluación final en Modal H200.

## Capacidades

- Formulación automática de problemas de optimización en MILP y programación por restricciones (CP).
- Generación de código ejecutable con scipy.optimize.milp (HiGHS) y ortools.sat.python.cp_model (CP-SAT).
- Traza de razonamiento en el canal nativo de pensamiento del modelo (etiquetas think).
- Selección de paradigma: el modelo decide entre MILP y CP mediante etiquetas PARADIGM en la salida.
- Salida estructurada en Markdown con secciones de variables, objetivo y restricciones.
- Razonamiento multi-paso orientado a problemas de investigación operativa.
- Soporte de problemas con números en línea dentro del enunciado.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Formulación automática de problemas de planificación de producción: el modelo recibe un enunciado con demandas, capacidades y costes, y devuelve un modelo MILP listo para resolver con HiGHS, reduciendo el tiempo de modelado manual.
- Asistencia en investigación operativa docente: genera formulaciones explicadas con variables, objetivo y restricciones, útil como herramienta de apoyo en cursos de optimización.
- Generación de código para pipelines de optimización: produce funciones solve(question) ejecutables que pueden integrarse en scripts de resolución automática de problemas logísticos.
- Selección de paradigma en problemas mixtos: para problemas con componentes enteros y continuos, el modelo elige entre MILP y CP según la estructura, lo que ayuda a decidir la herramienta de resolución adecuada.
- Prototipado rápido en consultoría de optimización: permite convertir descripciones de clientes en modelos matemáticos ejecutables para validar viabilidad antes de un desarrollo formal.
- Evaluación comparativa de formulaciones: al generar tanto el modelo como el código, facilita la comparación entre enfoques MILP y CP sobre el mismo problema para analizar rendimiento.
- Automatización de tareas de benchmarking en optimización: puede generar formulaciones para conjuntos de problemas y medir su tasa de resolución con solvers estándar.

## Benchmarks y rendimiento

Resultados sobre 1.383 problemas públicos de MILP con CoT greedy:

| Benchmark | Gemma Base | Gemma SFT | Gemma Offline GRPO | GRPO vs Base |
|---|---:|---:|---:|---:|
| IndustryOR (99) | 54,5% (54/99) | 48,5% (48/99) | 48,5% (48/99) | -6,0 pp |
| Mamo-Complex (210) | 71,4% (150/210) | 71,9% (151/210) | 73,8% (155/210) | +2,4 pp (+1,9 vs SFT) |
| OptMATH-Bench (128) | 32,8% (42/128) | 49,2% (63/128) | 48,8% (62/127, 1u) | +16,0 pp |
| 3-Hard Weighted Avg (437) | 56,3% (246/437) | 60,0% (262/437) | 60,8% (265/436, 1u) | +4,5 pp (+0,8 vs SFT) |
| 3-Hard Unweighted Avg | 52,9% | 56,5% | 57,0% | +4,1 pp (+0,5 vs SFT) |
| LogiOR (76) | 36,0% (27/75, 1u) | 43,4% (33/76) | 40,0% (30/75, 1u) | +4,0 pp |
| Mamo-EasyLP (642) | 88,6% (569/642) | 78,7% (505/642) | 82,6% (530/642) | -6,0 pp (+3,9 vs SFT) |
| NL4Opt (228) | 92,1% (210/228) | 85,5% (195/228) | 87,3% (199/228) | -4,8 pp (+1,8 vs SFT) |
| All-6 Weighted Avg (1.383) | 76,1% (1.052/1.382) | 71,9% (995/1.383) | 74,1% (1.024/1.381, 2u) | -2,0 pp (+2,2 vs SFT) |
| All-6 Unweighted Avg | 62,6% | 62,9% | 63,5% | +0,9 pp (+0,6 vs SFT) |

En prompts de elección abierta (paradigma "any"), el modelo GRPO alcanza un 61,7% en 3-Hard Weighted Avg (53,5% en OptMATH-Bench, 50,5% en IndustryOR, 85,4% en Mamo-EasyLP, 74,7% en All-6 Weighted Avg), resolviendo 3 problemas de benchmark de forma nativa con CP-SAT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 25,8 mil millones de parametros en precisión completa (fp16) se requieren aproximadamente 52 GB solo para pesos, más overhead de activaciones y KV cache.
- El entrenamiento se realizó sobre 8 GPUs H200, lo que indica que el ajuste fino completo requiere hardware de centro de datos.
- GPU recomendadas para inferencia: H100, H200 o A100 de 80 GB para precisión completa o fp16; no se confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo safetensors de la familia Gemma, es compatible con frameworks estándar como vLLM o TGI, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it Formulation (este) | ~25,8 B | no disponible | Formulación MILP/CP con GRPO | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | ~25,8 B | no disponible | Modelo generalista | Apache 2.0 (según base) | Hugging Face |
| OptMATH-Train (datos) | no aplica | no aplica | Dataset de problemas de optimización | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (formulación de optimización) en la información proporcionada, por lo que la comparativa se limita al modelo base y al conjunto de datos de entrenamiento.

## Limitaciones y advertencias

- La evaluación pública en la imagen estándar de Halo cubre MILP mediante scipy.optimize.milp (HiGHS); la evaluación pública de CP (dcp_bench_open) requiere Docker y no se puntúa dentro de la imagen estándar.
- El entrenamiento sintético cubre 18 familias estructuradas (15 enteros, 3 LP continuos); el rendimiento ante fraseo industrial fuera de distribución depende del lote traducido de OptMATH-Train y de los rollouts de GRPO.
- No se han ejecutado benchmarks de regresión de capacidades generales fuera de la formulación de optimización, por lo que se desconoce si el ajuste degrada otras habilidades del modelo base.
- El idioma soportado es únicamente inglés, lo que limita su uso en entornos en castellano sin traducción previa.
- Riesgo de alucinación en la formulación: un modelo matemáticamente plausible puede ser incorrecto; los benchmarks muestran un 987 de 4.800 rollouts con solución óptima pero incorrecta (recompensa 0,1), lo que evidencia este riesgo.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Gemma conviene verificar las condiciones de la licencia del modelo base de Google.
- El checkpoint publicado corresponde al paso 45 del GRPO; no se documenta estabilidad ni comportamiento en pasos posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkhi238/gemma-4-26b-formulation-grpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Framework Halo: https://github.com/whitecircle/halo
- Competición White Circle Halo: no disponible (no se proporciona URL directa)
- Trabajo de entrenamiento GRPO en HuggingFace Jobs: https://huggingface.co/mkhi238/6b1f0b3883f78225c4a33063
