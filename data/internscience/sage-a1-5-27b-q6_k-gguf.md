# InternScience/Sage-A1.5-27B-Q6_K-GGUF

## Resumen

Sage-A1.5-27B es un modelo denso de 27.000 millones de parametros desarrollado por Shanghai AI Laboratory (InternScience), orientado a tareas cientificas que requieren multiples pasos de investigacion, analisis y verificacion. Se construye sobre Qwen3.8-27B y sobre la generacion anterior Sage-A1.5, e incorpora capacidades de orquestacion de subagentes, modo de verificacion y uso de herramientas (tool calling) para conectar el modelo con buscadores, interpretes de codigo y APIs.

La relevancia de este checkpoint concreto radica en que es la cuantizacion Q6_K en formato GGUF del modelo original, publicada por el propio autor (InternScience) y distribuida con licencia Apache 2.0. Esto permite ejecutar un modelo de 27B con capacidades de vision, razonamiento agente y codigo en entornos locales mediante llama.cpp, sin depender de infraestructura en la nube. El repositorio ocupa 23,4 GB y acumula 1.968 descargas en el momento de la consulta.

El modelo esta etiquetado como VLM (vision-language model) y soporta generacion de texto, conversacion, uso de herramientas y tareas agenticas. La informacion disponible no detalla la longitud de contexto, los idiomas soportados ni los datos exactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica si MoE; los metadatos indican modelo denso de 27B) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (GGUF); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion Q6_K); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible describe Sage-A1.5-27B como un modelo denso de 27.000 millones de parametros construido sobre Qwen3.8-27B y sobre Sage-A1.5. El modelo esta disenado para tareas cientificas de horizonte largo: puede dividir una pregunta de investigacion en tareas independientes, delegarlas a subagentes (cada uno con su propia ventana de contexto), y verificar los hallazgos contra la evidencia disponible. Cuando los resultados entran en conflicto, el modelo puede revisar su plan e investigar explicaciones alternativas.

Entre las innovaciones tecnicas destacadas por el autor figuran la orquestacion agentica con subagentes en paralelo, el modo de verificacion (que incita al modelo a revisar su progreso, comprobar la evidencia y revisar su enfoque dentro del mismo turno), el razonamiento agentico para descomponer tareas complejas y adaptar el plan segun llegan nuevos resultados, y el uso de herramientas mediante funciones proporcionadas por el usuario. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento agentico con descomposicion de tareas y adaptacion del plan.
- Orquestacion de subagentes en paralelo, cada uno con su propia ventana de contexto.
- Modo de verificacion: revision del progreso y de la evidencia dentro del mismo turno.
- Uso de herramientas (tool calling / function calling) para conectar con buscadores, interpretes de codigo y APIs.
- Capacidades de vision (etiquetado como VLM), con inferencia de imagenes mediante llama.cpp.
- Capacidades de codigo y tareas de ingenieria (el autor reporta liderazgo en cinco tareas de ingenieria).
- Capacidades cientificas: investigacion, analisis y verificacion en dominios como materiales, matematicas y descubrimiento cientifico abierto.
- Seguimiento de instrucciones con multiples requisitos simultaneos, incluidas restricciones de alcance y formato.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion cientifica automatizada: el modelo puede descomponer una pregunta de investigacion en subtareas, delegarlas a subagentes en paralelo y contrastar los resultados contra la evidencia, lo que resulta adecuado para explorar hipotesis en dominios como ciencia de materiales o matematicas aplicadas.
- Busqueda de horizonte largo con verificacion: su modo de verificacion y su rendimiento en benchmarks como GAIA (93,2) y BrowseComp (85,6) lo hacen apto para tareas de recuperacion de informacion en multiples pasos donde hay que comprobar y corregir el rumbo.
- Generacion y revision de codigo en pipelines: el soporte de tool calling permite integrarlo con interpretes de codigo y APIs para tareas de ingenieria, analisis de resultados y ejecucion de scripts en entornos de CI/CD.
- Asistencia a la investigacion con vision: al ser un VLM, puede analizar figuras, graficos y tablas de articulos cientificos junto con el texto, lo que facilita la extraccion de datos de publicaciones.
- Analisis de datos con herramientas externas: el modelo puede invocar funciones para consultar bases de datos, ejecutar calculos o acceder a APIs, y luego sintetizar los resultados en un informe verificable.
- Despliegue local en entornos con privacidad de datos: al estar en formato GGUF Q6_K, puede ejecutarse con llama.cpp en hardware propio, lo que permite procesar informacion sensible sin enviarla a servicios en la nube.
- Agentes de soporte a la decision con requisitos de formato: su capacidad de seguir instrucciones con multiples restricciones (alcance y formato) lo hace util para generar informes estructurados que cumplen plantillas especificas.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint original Sage-A1.5-27B, no a esta cuantizacion Q6_K. Se comparan seis modelos en 18 benchmarks; la tabla siguiente recoge los datos disponibles en la model card:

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
| ALE-CLI | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| HLE with tools | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Segun el autor, Sage-A1.5-27B lidera entre modelos comparables en 10 de 18 benchmarks, supera a los tres modelos de mayor escala en seis benchmarks y mejora a Qwen3.8-27B en 16 de 18. Las mayores ganancias frente a Qwen3.8-27B se dan en CMT (+64,0), FrontierScience-Research (+33,4) y HLE with tools (+26,2). No se han publicado en la informacion disponible los resultados completos de los 18 benchmarks ni las cifras de los modelos comparables en todas las categorias.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio Q6_K ocupa 23,4 GB, por lo que se necesita al menos ~24 GB de VRAM para cargar los pesos completos en GPU; con offloading parcial a CPU puede ejecutarse con menos VRAM a costa de latencia.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB, justo en el limite para carga completa), RTX A6000 (48 GB) o RTX 3090 (24 GB) con offloading.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 de 24 GB con carga ajustada; en GPUs de 16 GB requerira cuantizaciones menores (no disponibles en este repositorio) u offloading.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF, con inferencia de texto e imagen segun la model card), y servidores compatibles con endpoints GGUF. No se detalla soporte de vLLM, TGI u Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B (Q6_K GGUF) | 27,3B denso | No disponible | GAIA 93,2; BrowseComp 85,6; MatTools 59,1 | Apache 2.0 | Hugging Face, ModelScope |
| Sage-A1.5 | No disponible | No disponible | GAIA 95,2; XBench-DS 92,0 | No disponible | Hugging Face |
| Qwen3.8-27B | 27B (aproximado) | No disponible | GAIA 87,4; BrowseComp 80,3 | No disponible | Hugging Face |
| Kimi-K3 | Mayor escala | No disponible | BrowseComp 91,2 | No disponible | No disponible |
| GLM-5.3 | Mayor escala | No disponible | MatTools 53,2 | No disponible | No disponible |
| GPT-5.6-sol | Mayor escala | No disponible | BrowseComp 90,4; MLE-Lite 77,3 | Propietaria | No disponible |

Sage-A1.5-27B se posiciona como el modelo comparable de referencia en tareas cientificas y agenticas, con ventajas claras sobre Qwen3.8-27B en 16 de 18 benchmarks y competitivo frente a modelos de mayor escala en tareas como MatTools, GAIA e IFBench. La licencia Apache 2.0 y la disponibilidad en GGUF son ventajas practicas frente a los modelos propietarios o de mayor escala.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado sobre Qwen3.8-27B, puede heredar los sesgos de su modelo base.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto; el modo de verificacion y el uso de herramientas mitigan parcialmente este riesgo, pero no lo eliminan.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se puede garantizar un rendimiento multilingue sin datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar los terminos del modelo base Qwen3.8-27B por si imponen condiciones adicionales.
- Caveats para produccion: los benchmarks publicados corresponden al checkpoint original, no a la cuantizacion Q6_K; la cuantizacion puede degradar ligeramente el rendimiento. El tamano de 23,4 GB limita el despliegue en GPUs de consumo sin offloading. No se dispone de datos de latencia ni throughput para planificar capacidad en produccion.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/InternScience/Sage-A1.5-27B-Q6_K-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Sage-A1.5: https://huggingface.co/InternScience/Sage-A1.5
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.28578
- Homepage: https://alpha-innovator.github.io/Sage-A1.5-27B/
- GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B-Q6_K-GGUF
- Prueba gratuita: https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
