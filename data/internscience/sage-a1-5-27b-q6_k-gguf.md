# InternScience/Sage-A1.5-27B-Q6_K-GGUF

## Resumen

Sage-A1.5-27B es un modelo denso de 27.000 millones de parametros desarrollado por Shanghai AI Laboratory (InternScience) para tareas cientificas que requieren multiples pasos de investigacion, analisis y verificacion. Se construye sobre Qwen3.8-27B y la generacion anterior Sage-A1.5, e incorpora capacidades de orquestacion agentica: el modelo puede dividir una pregunta de investigacion en tareas independientes, delegarlas a subagentes con su propia ventana de contexto y contrastar los hallazgos con la evidencia disponible, revisando el plan cuando aparecen resultados contradictorios.

La ficha corresponde a la cuantizacion Q6_K en formato GGUF del checkpoint original, publicada por el propio autor para facilitar la inferencia local con llama.cpp. El modelo combina modo de verificacion, razonamiento agentico, uso de herramientas (buscadores, interpretes de codigo y APIs) y capacidades de vision, lo que lo situa en la categoria de modelos VLM orientados a agentes cientificos. Su relevancia actual radica en que, segun la model card, supera a Qwen3.8-27B en 16 de 18 benchmarks y lidera entre modelos comparables en 10 de 18, con mejoras muy marcadas en investigacion cientifica (CMT +64,0 puntos; FrontierScience-Research +33,4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), con capacidades de vision (VLM) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (GGUF); el repositorio base ofrece el checkpoint sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion Q6_K); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card describe Sage-A1.5-27B como un modelo denso de 27.000 millones de parametros construido sobre Qwen3.8-27B y Sage-A1.5. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacada es de tipo agentico y de inferencia: orquestacion de subagentes con ventanas de contexto independientes para investigar preguntas en paralelo, y un modo de verificacion que incita al modelo a revisar su progreso, comprobar la evidencia y corregir el enfoque dentro del mismo turno. El modelo tambien integra vision, lo que permite procesar imagenes junto con texto.

Esta ficha documenta la cuantizacion Q6_K en GGUF del checkpoint original, realizada por el propio autor (quantized_by: InternScience). Los resultados de benchmarks publicados corresponden al checkpoint Sage-A1.5-27B sin cuantizar, no a esta version Q6_K.

## Capacidades

- Generacion de texto, razonamiento agentico y descomposicion de tareas complejas en pasos.
- Orquestacion de subagentes: delegacion de preguntas independientes en paralelo, cada una con su propia ventana de contexto.
- Modo de verificacion: revision del progreso, comprobacion de evidencia y revision del plan dentro del mismo turno.
- Uso de herramientas (tool calling / function calling): conexion con motores de busqueda, interpretes de codigo y APIs mediante funciones proporcionadas por el usuario.
- Capacidades de vision (VLM): procesamiento de imagenes junto con texto.
- Razonamiento cientifico de multiples pasos y descubrimiento cientifico abierto con uso de herramientas.
- Seguimiento de instrucciones con multiples requisitos simultaneos, incluidas restricciones de alcance y formato.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion cientifica automatizada: el modelo divide una pregunta de investigacion en subtareas, las reparte entre subagentes con contexto propio y contrasta los resultados con la evidencia; es adecuado por su orquestacion agentica y su rendimiento en benchmarks como FrontierScience-Research (43,4) y CMT (76,0).
- Revision de literatura con busqueda web: mediante tool calling se conecta a motores de busqueda y APIs para localizar fuentes y sintetizar hallazgos; su puntuacion en BrowseComp (85,6) y GAIA (93,2) respalda este escenario.
- Analisis de datos y experimentos con interprete de codigo: el modelo puede invocar un interprete de codigo como herramienta para ejecutar analisis y validar resultados; su rendimiento en MLE-Lite (77,3) y las cinco tareas de ingenieria donde lidera lo hacen adecuado para pipelines de analisis reproducibles.
- Asistencia a desarrolladores con tareas de ingenieria: el soporte de tool use y sus resultados en DeepSWE (+18,9 frente a Qwen3.8-27B) permiten integrarlo en flujos de trabajo de codigo con verificacion de resultados.
- Analisis de documentos e imagenes cientificas: al ser un VLM, puede procesar figuras, graficos y tablas junto con texto, util en revision de articulos y extraccion de datos de publicaciones.
- Despliegue local con llama.cpp: la cuantizacion Q6_K en GGUF permite ejecutar el modelo en hardware propio sin depender de APIs externas, con soporte de inferencia de texto e imagen segun la model card.
- Flujos de investigacion con verificacion: el modo de verificacion permite revisar y corregir el plan dentro del mismo turno, adecuado para tareas donde los resultados intermedios pueden ser contradictorios.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint Sage-A1.5-27B original (no a la cuantizacion Q6_K). La model card reporta 18 benchmarks en seis categorias; se muestran los datos disponibles en la informacion proporcionada:

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA | 93,2 | 95,2 | 87,4 | 92,2 | 92,2 | 88,3 |
| BrowseComp | 85,6 | 81,7 | 80,3 | 91,2 | 76,2 | 90,4 |
| XBench-DS-2510 | 90,0 | 92,0 | 80,0 | 85,0 | no disponible | no disponible |
| MatTools | 59,1 | no disponible | no disponible | no disponible | 53,2 (5,9 por debajo) | no disponible |
| MLE-Lite | 77,3 | no disponible | no disponible | no disponible | no disponible | 77,3 (empate) |
| IFBench | 73,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Olympiad | 80,0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Research | 43,4 | no disponible | no disponible | no disponible | no disponible | no disponible |
| CMT | 76,0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen de la model card: Sage-A1.5-27B queda primero entre modelos comparables en 10 de 18 benchmarks, supera a los tres modelos de mayor escala en seis benchmarks (MatTools, GAIA, IFBench, FrontierScience-Olympiad, FrontierScience-Research y CMT) y supera a Qwen3.8-27B en 16 de 18, con las mayores ganancias en CMT (+64,0), FrontierScience-Research (+33,4) y HLE con herramientas (+26,2). El resto de puntuaciones de los 18 benchmarks no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q6_K ocupa 23,4 GB, por lo que se necesita aproximadamente esa cantidad de memoria mas el margen para el contexto y la cache KV; no se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del archivo, una GPU con 24 GB o mas de VRAM (por ejemplo, RTX 4090) es el minimo razonable para cargar el Q6_K completo, y GPUs de datacenter como A100 o H100 ofrecerian margen adicional.
- Encaje en GPU de consumo: el archivo de 23,4 GB encaja teoricamente en GPUs de 24 GB, aunque el margen para contexto y cache KV es muy ajustado; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp (soportado explicitamente por la model card para inferencia de texto e imagen); el tag endpoints_compatible sugiere compatibilidad con endpoints estandar. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B (Q6_K GGUF) | 27,3 mil millones (denso) | No disponible | GAIA 93,2; BrowseComp 85,6; MatTools 59,1 | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Qwen3.8-27B | 27 mil millones (segun nombre) | No disponible | Inferior en 16 de 18 benchmarks segun la model card | No disponible | Hugging Face |
| Sage-A1.5 | No disponible | No disponible | GAIA 95,2; BrowseComp 81,7; XBench-DS-2510 92,0 | No disponible | Hugging Face |
| Kimi-K3 | Mayor escala (segun la model card) | No disponible | BrowseComp 91,2; GAIA 92,2 | No disponible | No disponible |
| GLM-5.3 | Mayor escala (segun la model card) | No disponible | GAIA 92,2; MatTools 53,2 | No disponible | No disponible |
| GPT-5.6-sol | Mayor escala (segun la model card) | No disponible | BrowseComp 90,4; MLE-Lite 77,3 | Propietaria | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se cuantifica; en tareas cientificas y de busqueda conviene validar las afirmaciones contra las fuentes, aunque el modelo incorpora un modo de verificacion para mitigarlo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se puede evaluar su idoneidad para conversaciones de contexto muy largo ni para idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base Qwen3.8-27B tiene su propia licencia que no se detalla en la informacion disponible y conviene revisarla.
- Caveat de cuantizacion: los benchmarks publicados corresponden al checkpoint original sin cuantizar; la version Q6_K puede degradar ligeramente el rendimiento, especialmente en tareas de razonamiento y vision.
- Caveat de despliegue: la model card documenta el uso con llama.cpp para texto e imagen; no hay informacion sobre soporte en otros motores de inferencia.
- Madurez del repositorio: el modelo se publico el 22 de diciembre de 2026 y el repositorio GGUF registra 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/InternScience/Sage-A1.5-27B-Q6_K-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Sage-A1.5 (generacion anterior): https://huggingface.co/InternScience/Sage-A1.5
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Pagina del proyecto: https://alpha-innovator.github.io/Sage-A1.5-27B/
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.28578
- GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B-Q6_K-GGUF
- Prueba gratuita (Intern AI): https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
