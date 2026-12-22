# InternScience/Sage-A1.5-27B-F16-GGUF

## Resumen

Sage-A1.5-27B es un modelo denso de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por Shanghai AI Laboratory (InternScience) para tareas científicas que requieren múltiples pasos de investigación, análisis y verificación. Está construido sobre Qwen3.8-27B y la generación anterior Sage-A1.5, y se orienta a flujos agénticos: descompone una pregunta de investigación en tareas independientes, las delega a subagentes con ventanas de contexto propias y contrasta los hallazgos contra la evidencia disponible.

La ficha que nos ocupa corresponde a la conversión a GGUF en precisión F16 del checkpoint original Sage-A1.5-27B, publicada por el mismo autor. El modelo combina capacidades de visión (vlm), razonamiento agéntico, uso de herramientas y generación de código, con licencia Apache 2.0. Su relevancia actual radica en que ofrece un rendimiento competitivo frente a modelos de mayor escala en benchmarks de búsqueda de largo horizonte, investigación científica y tareas de ingeniería, con un formato de pesos que permite despliegue local mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), según el modelo base Sage-A1.5-27B; detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (esta conversión GGUF); otras cuantizaciones no disponibles en esta ficha |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión F16); tamaño del repositorio 55,6 GB |

## Arquitectura y entrenamiento

Sage-A1.5-27B es un modelo denso de 27,3 mil millones de parámetros construido sobre Qwen3.8-27B y Sage-A1.5. La model card no detalla la arquitectura interna (número de capas, dimensiones de atención, tipo de atención) ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron etapas de RLHF o DPO. Tampoco se indica la longitud de contexto soportada.

Las innovaciones destacadas en la documentación son de tipo procedimental y agéntico más que arquitectónico: orquestación agéntica con subagentes en paralelo con ventanas de contexto independientes, un modo de verificación que hace que el modelo revise su progreso y contraste la evidencia dentro del mismo turno, razonamiento agéntico para descomponer tareas y adaptar el plan, y uso de herramientas mediante funciones proporcionadas por el usuario (buscadores, intérpretes de código, APIs). La conversión GGUF en F16 se ha generado para inferencia de texto e imagen con llama.cpp.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a investigación científica.
- Capacidades de visión (modelo etiquetado como vlm) para procesar imágenes junto con texto.
- Uso de herramientas y function calling: conexión a motores de búsqueda, intérpretes de código y APIs.
- Orquestación agéntica: división de una pregunta en subtareas delegables a subagentes en paralelo, cada uno con su propio contexto.
- Modo de verificación: revisión del progreso, comprobación de evidencia y revisión del plan dentro del mismo turno.
- Razonamiento agéntico: descomposición de tareas complejas y adaptación del plan ante nuevos resultados.
- Generación de código y tareas de ingeniería (etiqueta code y resultados en DeepSWE, ALE-CLI y MLE-Lite).
- Seguimiento de instrucciones con múltiples requisitos simultáneos, incluidas restricciones de alcance y formato (IFBench).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Investigación científica automatizada: el modelo descompone una pregunta de investigación en subtareas, las reparte entre subagentes con contexto propio y contrasta los resultados antes de responder, lo que encaja con su diseño para tareas de varios pasos y con sus resultados en FrontierScience-Research y CMT.
- Búsqueda de largo horizonte con herramientas: integrándolo con un motor de búsqueda vía function calling, puede encadenar consultas, leer resultados y refinar la búsqueda, un escenario respaldado por sus puntuaciones en GAIA (93,2) y BrowseComp (85,6).
- Asistente de ingeniería de software en pipelines: con soporte de tool calling y etiqueta code, puede generar parches, ejecutar pruebas mediante un intérprete de código y verificar el resultado antes de proponer cambios, coherente con sus resultados en DeepSWE y ALE-CLI.
- Análisis de documentos científicos con imágenes: al ser un VLM, puede extraer información de figuras, gráficas y tablas de artículos junto con el texto, útil en revisión de literatura y extracción de datos experimentales.
- Automatización de tareas de laboratorio computacional: para tareas tipo MLE-Lite (77,3, empatado en primera posición según la model card), puede plantear hipótesis, escribir y ejecutar código de análisis y validar los resultados.
- Agentes de atención técnica especializada: el modo de verificación permite que, antes de responder, el modelo contraste la información disponible, lo que reduce respuestas sin respaldo en consultas técnicas de varios turnos.
- Evaluación y control de calidad de respuestas: el seguimiento de instrucciones con restricciones de formato (IFBench 73,5) lo hace adecuado para generar salidas estructuradas verificables en flujos automatizados.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint original Sage-A1.5-27B, no a esta conversión GGUF. La model card compara seis modelos en 18 benchmarks; se muestran a continuación los datos disponibles en la información proporcionada.

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA | 93,2 | 95,2 | 87,4 | 92,2 | 92,2 | 88,3 |
| BrowseComp | 85,6 | 81,7 | 80,3 | 91,2 | 76,2 | 90,4 |
| XBench-DS-2510 | 90,0 | 92,0 | 80,0 | 85,0 | 84,0 | 90,0 |
| MatTools | 59,1 | no disponible | no disponible | no disponible | 53,2 (5,9 por debajo) | no disponible |
| MLE-Lite | 77,3 | no disponible | no disponible | no disponible | no disponible | 77,3 (empate) |
| IFBench | 73,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Olympiad | 80,0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Research | 43,4 | no disponible | no disponible | no disponible | no disponible | no disponible |
| CMT | 76,0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Según la model card, Sage-A1.5-27B queda primero entre modelos comparables en 10 de 18 benchmarks, supera a los tres modelos de mayor escala en seis benchmarks (MatTools, GAIA, IFBench, FrontierScience-Olympiad, FrontierScience-Research y CMT) y mejora a Qwen3.8-27B en 16 de 18, con las mayores ganancias en CMT (+64,0), FrontierScience-Research (+33,4) y HLE con herramientas (+26,2). El resto de puntuaciones de los 18 benchmarks no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en F16, los pesos ocupan aproximadamente 54,6 GB (27,32 B × 2 bytes), por lo que se necesita del orden de 56-60 GB de VRAM sumando caché KV y overhead; el repositorio completo ocupa 55,6 GB.
- GPU recomendadas: para F16, GPU de centro de datos con 80 GB (A100 80 GB, H100 80 GB) o varias GPU con tensor parallelism; no cabe en GPU de consumo en F16.
- GPU de consumo: no es viable en F16 en tarjetas de 24 GB (RTX 4090, RTX 3090). Esta ficha solo documenta la variante F16; no se dispone de cuantizaciones de menor precisión en la información proporcionada.
- Opciones de despliegue: llama.cpp (soportado explícitamente por esta conversión GGUF, con inferencia de texto e imagen); otros motores como vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B (esta ficha, GGUF F16) | 27,3 B denso | No disponible | GAIA 93,2; BrowseComp 85,6; MatTools 59,1; MLE-Lite 77,3 | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Sage-A1.5 | No disponible | No disponible | GAIA 95,2; XBench-DS-2510 92,0; BrowseComp 81,7 | No disponible | Hugging Face (InternScience/Sage-A1.5) |
| Qwen3.8-27B | 27 B (según nombre) | No disponible | GAIA 87,4; BrowseComp 80,3; XBench-DS-2510 80,0 | No disponible | Hugging Face (Qwen/Qwen3.8-27B) |
| Kimi-K3 | Mayor escala (tamaño no disponible) | No disponible | BrowseComp 91,2; GAIA 92,2; XBench-DS-2510 85,0 | No disponible | No disponible |
| GLM-5.3 | Mayor escala (tamaño no disponible) | No disponible | GAIA 92,2; MatTools 53,2; BrowseComp 76,2 | No disponible | No disponible |
| GPT-5.6-sol | Mayor escala (tamaño no disponible) | No disponible | BrowseComp 90,4; MLE-Lite 77,3; XBench-DS-2510 90,0 | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; el modo de verificación está diseñado para contrastar evidencia, pero no elimina el riesgo.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento fuera del inglés.
- Longitud de contexto: no disponible, lo que impide planificar despliegues que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base Qwen3.8-27B si se redistribuye.
- Los benchmarks publicados corresponden al checkpoint original Sage-A1.5-27B, no a esta conversión GGUF F16; la cuantización puede introducir diferencias menores de rendimiento.
- El tamaño en F16 (unos 55,6 GB) exige hardware de centro de datos o múltiples GPU; no es desplegable en GPU de consumo sin cuantizaciones adicionales que no se documentan aquí.
- La información sobre arquitectura interna, datos de entrenamiento y proceso de alineación no está disponible, lo que limita la evaluación de riesgos en producción.
- El repositorio tiene 6.733 descargas y 0 likes en el momento de la consulta; la adopción comunitaria es todavía limitada.

## Enlaces

- Hugging Face (esta conversión GGUF): https://huggingface.co/InternScience/Sage-A1.5-27B-F16-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Generación anterior: https://huggingface.co/InternScience/Sage-A1.5
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Informe técnico (arXiv): https://arxiv.org/abs/2610.28578
- Página del proyecto: https://alpha-innovator.github.io/Sage-A1.5-27B/
- GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B-F16-GGUF
- Prueba gratuita: https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
