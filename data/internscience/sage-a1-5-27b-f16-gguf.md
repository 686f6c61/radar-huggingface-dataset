# InternScience/Sage-A1.5-27B-F16-GGUF

## Resumen

Sage-A1.5-27B es un modelo denso de 27.320.697.856 parámetros desarrollado por Shanghai AI Laboratory (InternScience) para tareas científicas que requieren múltiples pasos de investigación, análisis y verificación. Se construye sobre Qwen3.8-27B y sobre la generación previa Sage-A1.5, y añade orquestación de subagentes, modo de verificación y uso de herramientas.

Este repositorio concreto contiene la conversión a GGUF en precisión F16 del checkpoint original Sage-A1.5-27B, no un modelo nuevo. La conversión permite ejecutar el modelo con llama.cpp en hardware donde no es viable cargar los pesos originales, manteniendo la naturaleza de modelo de lenguaje con capacidades de visión (vlm) y de agente.

La relevancia actual reside en su orientación a flujos agénticos de investigación científica: el modelo puede dividir una pregunta en tareas independientes, delegarlas a subagentes con ventanas de contexto propias y contrastar hallazgos contra la evidencia disponible, revisando el plan cuando aparecen conflictos. Con licencia Apache 2.0 y 65.620 descargas registradas, es una opción abierta para pipelines de análisis científico y uso de herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16 (este repositorio); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16); el checkpoint original en safetensors está en el repositorio base |

## Arquitectura y entrenamiento

Sage-A1.5-27B es un transformer denso de 27.320.697.856 parámetros derivado de Qwen3.8-27B y de Sage-A1.5. La ficha del autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos figuran en el informe técnico (arXiv:2610.28578), no en la model card de esta conversión GGUF.

Las innovaciones destacadas por el autor son de tipo agéntico más que arquitectónico: orquestación de subagentes que investigan preguntas independientes en paralelo, cada uno con su propia ventana de contexto; modo de verificación, que instruye al modelo a revisar su progreso, comprobar la evidencia y revisar el enfoque dentro del mismo turno; razonamiento agéntico para descomponer tareas y adaptar el plan conforme llegan resultados; y uso de herramientas mediante funciones proporcionadas por el usuario (buscadores, intérpretes de código, APIs). Esta conversión F16 se genera con llama.cpp y conserva las capacidades de texto e imagen del checkpoint original.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso orientado a tareas científicas.
- Capacidades de visión (etiquetas vlm y vision), con inferencia de imagen documentada para llama.cpp.
- Uso de herramientas y function calling: conexión a motores de búsqueda, intérpretes de código y APIs externas.
- Orquestación de subagentes en paralelo, cada uno con contexto independiente.
- Modo de verificación: revisión de progreso, comprobación de evidencia y revisión del plan en el mismo turno.
- Investigación de largo horizonte (long-horizon search) y navegación web agéntica.
- Razonamiento agéntico con descomposición de tareas y replanificación.
- Seguimiento de instrucciones con múltiples requisitos simultáneos, incluidas restricciones de alcance y formato.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación científica automatizada: el modelo descompone una pregunta de investigación en subtareas, las reparte entre subagentes con contexto propio y contrasta los resultados contra la evidencia; encaja en revisiones de literatura y síntesis de hallazgos donde hace falta trazabilidad.
- Descubrimiento científico abierto: combinando conocimiento de dominio con herramientas de búsqueda y ejecución de código, el modelo explora preguntas de investigación y produce análisis que el investigador puede inspeccionar y ampliar.
- Automatización de búsqueda web de largo horizonte: con métricas como BrowseComp de 85,6 y GAIA de 93,2, es adecuado para tareas de recopilación de información en varios saltos donde se requiere verificar fuentes.
- Ingeniería y análisis de datos: los cinco benchmarks de ingeniería del informe sitúan al modelo líder entre comparables; puede usarse con un intérprete de código como herramienta para exploración de datos, cálculo numérico y depuración de scripts.
- Resolución de problemas de machine learning (MLE-Lite): con 77,3 puntos, empatado en primera posición con GPT-5.6-sol según el autor, es útil en pipelines que requieren plantear hipótesis, entrenar modelos ligeros y validar resultados.
- Asistentes con function calling en producción: su soporte de tool use permite integrarlo en flujos donde el modelo debe invocar APIs internas, consultar bases de datos o lanzar comandos, con verificación intermedia del resultado.
- Evaluación de materiales y tareas de dominio (MatTools): con 59,1 puntos, 5,9 por delante de GLM-5.3 según el autor, es aplicable a consultas técnicas de ciencia de materiales con herramientas específicas.
- Agentes CLI y automatización de terminal (ALE-CLI): puede operar tareas de línea de comandos dentro de un bucle agéntico con comprobación de resultados.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint original Sage-A1.5-27B, no a esta conversión GGUF. El autor compara seis modelos en 18 benchmarks agrupados en seis categorías; se muestran los datos disponibles en la información proporcionada.

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA | 93,2 | 95,2 | 87,4 | 92,2 | 92,2 | 88,3 |
| BrowseComp | 85,6 | 81,7 | 80,3 | 91,2 | 76,2 | 90,4 |
| XBench-DS-2510 | 90,0 | 92,0 | 80,0 | 85,0 | 84,0 | 90,0 |
| MatTools | 59,1 | no disponible | no disponible | no disponible | 53,2 (inferido de "5,9 por detrás") | no disponible |
| MLE-Lite | 77,3 | no disponible | no disponible | no disponible | no disponible | 77,3 |
| IFBench | 73,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Olympiad | 80,0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Research | 43,4 | no disponible | no disponible | no disponible | no disponible | no disponible |
| CMT | 76,0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| HLE con herramientas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| ALE-CLI | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| DeepSWE | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen de posiciones según el autor: primero entre modelos comparables en 10 de 18 benchmarks; supera a los tres modelos de mayor escala en seis benchmarks (MatTools, GAIA, IFBench, FrontierScience-Olympiad, FrontierScience-Research y CMT); y mejora a Qwen3.8-27B en 16 de 18, con las mayores ganancias en CMT (+64,0), FrontierScience-Research (+33,4) y HLE con herramientas (+26,2). El resto de puntuaciones de los 18 benchmarks no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.320.697.856 parámetros en F16 (2 bytes por parámetro), los pesos ocupan aproximadamente 54,6 GB, coherente con un repositorio de 55,6 GB; hay que añadir la caché KV y el overhead de llama.cpp.
- GPU recomendadas para F16: no cabe en GPUs de consumo doméstico de 24 GB; requiere configuraciones como A100 80 GB, H100 80 GB, H200 o varias GPUs de 48-80 GB.
- GPU de consumo: solo será viable con cuantizaciones inferiores a F16 (por ejemplo, 4 u 8 bits) generadas por el usuario, dado que este repositorio solo publica F16; no se dispone de datos de calidad o rendimiento de esas cuantizaciones.
- Opciones de despliegue: llama.cpp (soportado de forma explícita, con ejemplos de inferencia de texto e imagen); Ollama y otros runners compatibles con GGUF de forma indirecta. vLLM y TGI no están indicados en la información disponible para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B (este GGUF F16) | 27,3B densos | No disponible | GAIA 93,2; BrowseComp 85,6; MatTools 59,1; MLE-Lite 77,3 | Apache 2.0 | GGUF F16 en Hugging Face y ModelScope; checkpoint original en Hugging Face |
| Sage-A1.5 | No disponible | No disponible | GAIA 95,2; XBench-DS-2510 92,0; BrowseComp 81,7 | No disponible | Hugging Face |
| Qwen3.8-27B | 27B (según nombre) | No disponible | GAIA 87,4; BrowseComp 80,3; XBench-DS-2510 80,0 | No disponible | Hugging Face |
| Kimi-K3 | Mayor escala (según el autor) | No disponible | BrowseComp 91,2; GAIA 92,2 | No disponible | No disponible |
| GLM-5.3 | Mayor escala (según el autor) | No disponible | GAIA 92,2; BrowseComp 76,2 | No disponible | No disponible |
| GPT-5.6-sol | Mayor escala (según el autor) | No disponible | BrowseComp 90,4; GAIA 88,3; MLE-Lite 77,3 | Propietaria (inferido) | No disponible como pesos abiertos |

Frente a Sage-A1.5, el modelo nuevo pierde en GAIA (93,2 frente a 95,2) y XBench-DS-2510 (90,0 frente a 92,0) pero gana en BrowseComp (85,6 frente a 81,7). Frente a Qwen3.8-27B, del que deriva, mejora en 16 de 18 benchmarks según el autor. Frente a los modelos de mayor escala, gana en seis benchmarks pero queda por detrás en BrowseComp frente a Kimi-K3 (91,2) y GPT-5.6-sol (90,4).

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al checkpoint original Sage-A1.5-27B; la conversión GGUF F16 puede presentar diferencias numéricas no cuantificadas por el autor.
- La model card no especifica la longitud de contexto soportada; no debe asumirse una ventana concreta para planificar despliegues.
- No se declaran los idiomas soportados; el comportamiento multilingüe no está verificado en la información disponible.
- El modelo está orientado a tareas científicas y agénticas; su rendimiento en conversación general no está documentado.
- Riesgo de alucinación: no hay datos publicados sobre tasas de error o calibración; en flujos de investigación con herramientas conviene mantener verificación humana de las fuentes.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; no obstante, el modelo deriva de Qwen3.8-27B, cuyos términos no se detallan en esta ficha y conviene revisar antes de producción.
- El repositorio solo ofrece F16: el despliegue en GPUs de consumo exige cuantizar por cuenta propia, sin garantías publicadas de fidelidad.
- Requiere aproximadamente 55 GB de almacenamiento y VRAM de gama profesional para ejecutarse en F16.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/InternScience/Sage-A1.5-27B-F16-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Sage-A1.5: https://huggingface.co/InternScience/Sage-A1.5
- Qwen3.8-27B (modelo del que deriva): https://huggingface.co/Qwen/Qwen3.8-27B
- Informe técnico (arXiv): https://arxiv.org/abs/2610.28578
- Página del proyecto: https://alpha-innovator.github.io/Sage-A1.5-27B/
- GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B-F16-GGUF
- Prueba gratuita: https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
