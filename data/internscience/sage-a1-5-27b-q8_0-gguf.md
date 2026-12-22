# InternScience/Sage-A1.5-27B-Q8_0-GGUF

## Resumen

Sage-A1.5-27B-Q8_0-GGUF es la cuantizacion en formato GGUF con precision Q8_0 del modelo Sage-A1.5-27B, un modelo denso de 27.320.697.856 parametros (~27,3 B) desarrollado por Shanghai AI Laboratory (InternScience) para tareas cientificas que exigen multiples pasos de investigacion, analisis y verificacion. Se construye sobre Qwen3.8-27B y la generacion anterior Sage-A1.5, e incorpora capacidades de vision, uso de herramientas (tool use) y orquestacion de subagentes.

El modelo destaca por su enfoque agentico: puede descomponer una pregunta de investigacion en tareas independientes, delegarlas a subagentes con ventanas de contexto propias y contrastar sus hallazgos con la evidencia disponible, revisando el plan cuando aparecen resultados contradictorios. En la evaluacion publicada por el autor ocupa el primer puesto entre modelos comparables en 10 de 18 benchmarks y supera a Qwen3.8-27B en 16 de 18, con mejoras especialmente marcadas en investigacion cientifica (CMT +64,0 puntos; FrontierScience-Research +33,4; HLE con herramientas +26,2).

Esta ficha se centra en el repositorio GGUF Q8_0, pensado para despliegue local con llama.cpp, Ollama o LM Studio. Los resultados de benchmarks publicados corresponden al checkpoint original Sage-A1.5-27B, no a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE); basado en Qwen3.8-27B |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (este repositorio); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf); repo de 30,0 GB |
| Modelo base | InternScience/Sage-A1.5-27B |
| Cuantizado por | InternScience |
| Modalidades | Texto e imagen (etiquetas vlm y vision) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Sage-A1.5-27B es un modelo denso de 27,3 B de parametros construido sobre Qwen3.8-27B y sobre la generacion previa Sage-A1.5. La model card no detalla el numero de capas, dimensiones de atencion ni la longitud de contexto nativa, por lo que esos datos deben considerarse no disponibles. Las etiquetas del repositorio indican que el modelo combina procesamiento de texto e imagen (vlm, vision) con capacidades agenticas, de codigo y de uso de herramientas.

No se han publicado en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las innovaciones tecnicas destacadas por el autor son de tipo procedimental mas que arquitectonico: la orquestacion agentica (subagentes en paralelo con contextos independientes), el modo de verificacion (revision del progreso y de la evidencia dentro del mismo turno) y el razonamiento agentico para descomponer tareas y adaptar el plan. El repositorio objeto de esta ficha es una cuantizacion Q8_0 del checkpoint original, generada con llama.cpp.

## Capacidades

- Generacion de texto conversacional y de razonamiento multi-paso.
- Razonamiento cientifico: analisis de problemas de investigacion, verificacion de evidencia y revision de hipotesis alternativas.
- Capacidades de vision: entrada de imagenes, segun las etiquetas vlm y vision del repositorio.
- Uso de herramientas (tool calling / function calling): conexion a buscadores, interpretes de codigo y APIs mediante funciones proporcionadas por el usuario.
- Orquestacion agentica: division de una tarea en subtareas independientes, delegacion a subagentes con ventana de contexto propia y contraste de resultados.
- Modo de verificacion: revision del progreso, comprobacion de evidencia y revision del enfoque dentro del mismo turno.
- Razonamiento agentico: descomposicion de tareas complejas y adaptacion del plan a medida que llegan resultados.
- Generacion y depuracion de codigo, con enfasis en tareas de ingenieria (los cinco benchmarks de ingenieria evaluados).
- Seguimiento de instrucciones con multiples restricciones simultaneas de alcance y formato (IFBench 73,5).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Revision de literatura cientifica asistida: el modelo puede descomponer una pregunta de investigacion en subtareas (busqueda, lectura, contraste), delegarlas a subagentes y verificar los hallazgos contra la evidencia antes de redactar una sintesis, gracias a su modo de verificacion y a la orquestacion agentica.
- Analisis de articulos con figuras y tablas: al aceptar entradas de imagen, permite extraer datos de graficas, tablas y figuras de PDFs cientificos y combinarlos con texto para generar resumenes estructurados.
- Agentes de busqueda en profundidad (deep research): con tool calling sobre buscadores y APIs, el modelo encadena consultas, evalua resultados y produce informes con trazabilidad de fuentes; los resultados publicados en BrowseComp (85,6) y GAIA (93,2) respaldan este escenario.
- Automatizacion de tareas de ingenieria y codigo: puede integrarse en pipelines de CI/CD o en asistentes de desarrollo para generar, revisar y depurar codigo, con soporte de llamadas a herramientas para ejecutar pruebas o consultar documentacion.
- Analisis de datos reproducibles: conectado a un interprete de codigo via function calling, el modelo puede escribir y ejecutar scripts de analisis, inspeccionar resultados y corregir errores, un flujo util en entornos de cuadernos y laboratorios.
- Evaluacion de hipotesis y control de calidad cientifico: el modo de verificacion permite usarlo como revisor que contrasta afirmaciones con evidencia disponible y senala contradicciones antes de publicar o entregar un informe.
- Asistentes de investigacion en local: la cuantizacion Q8_0 en GGUF permite ejecutar el modelo en infraestructura propia con llama.cpp u Ollama, util cuando los datos cientificos no pueden salir de la organizacion.
- Seguimiento de instrucciones complejas: su rendimiento en IFBench (73,5) lo hace adecuado para generar salidas con restricciones estrictas de formato y alcance, como informes con secciones obligatorias o extraccion estructurada.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint original Sage-A1.5-27B (no a la cuantizacion Q8_0). La model card muestra una comparativa de seis modelos en 18 benchmarks; a continuacion se recogen los datos disponibles en la informacion proporcionada.

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA | 93,2 | 95,2 | 87,4 | 92,2 | 92,2 | 88,3 |
| BrowseComp | 85,6 | 81,7 | 80,3 | 91,2 | 76,2 | 90,4 |
| XBench-DS-2510 | 90,0 | 92,0 | 80,0 | 85,0 | no disponible | no disponible |
| MatTools | 59,1 | no disponible | no disponible | no disponible | 53,2 (inferido de "+5,9 frente a GLM-5.3") | no disponible |
| MLE-Lite | 77,3 | no disponible | no disponible | no disponible | no disponible | 77,3 |
| IFBench | 73,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Olympiad | 80,0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Research | 43,4 | no disponible | no disponible | no disponible | no disponible | no disponible |
| CMT | 76,0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen de resultados declarados por el autor:

- Primer puesto entre modelos comparables en 10 de 18 benchmarks, incluidos los cinco benchmarks de ingenieria, BrowseComp, AA-LCR, HLE con herramientas, ALE-CLI y MatTools.
- Supera a los tres modelos de mayor escala en seis benchmarks: MatTools, GAIA (93,2), IFBench (73,5), FrontierScience-Olympiad (80,0), FrontierScience-Research (43,4) y CMT (76,0).
- Mejora sobre Qwen3.8-27B en 16 de 18 benchmarks; las mayores ganancias son CMT (+64,0), FrontierScience-Research (+33,4), HLE con herramientas (+26,2), MatTools (+24,2), FrontierScience-Olympiad (+21,0), DeepSWE (+18,9), MLE-Lite (+11,4) y ALE-CLI (+10,2).

El resto de resultados de los 18 benchmarks no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio Q8_0 ocupa 30,0 GB, por lo que se necesita al menos ~30-32 GB de VRAM para cargar los pesos completos en GPU; con capas parcialmente descargadas a CPU puede ejecutarse con menos VRAM a costa de latencia.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB o dos RTX 4090 (24 GB cada una) para repartir los pesos; una unica RTX 4090 no permite cargar el Q8_0 completo en VRAM.
- GPU de consumo: cabe en consumer GPU de gama alta solo mediante reparto entre varias tarjetas o descarga parcial a CPU/RAM del sistema (se recomienda al menos 32 GB de RAM para el modelo completo en CPU).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; la model card indica que el repositorio es compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota practica: para equipos con menos de 32 GB de VRAM o RAM, conviene usar cuantizaciones GGUF de menor precision del modelo base (no incluidas en este repositorio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B (Q8_0 GGUF) | 27,3 B densos | No disponible | GAIA 93,2; BrowseComp 85,6; MatTools 59,1; CMT 76,0 | Apache 2.0 | Hugging Face, ModelScope, AtomGit |
| Sage-A1.5 | No disponible | No disponible | GAIA 95,2; BrowseComp 81,7; XBench-DS-2510 92,0 | No disponible | Hugging Face (InternScience) |
| Qwen3.8-27B | ~27 B (modelo base) | No disponible | GAIA 87,4; BrowseComp 80,3; XBench-DS-2510 80,0 | No disponible | Hugging Face (Qwen) |
| Kimi-K3 | Mayor escala (tamano no disponible) | No disponible | BrowseComp 91,2; GAIA 92,2; XBench-DS-2510 85,0 | No disponible | No disponible |
| GLM-5.3 | Mayor escala (tamano no disponible) | No disponible | GAIA 92,2; BrowseComp 76,2; MatTools ~53,2 | No disponible | No disponible |
| GPT-5.6-sol | Mayor escala (tamano no disponible) | No disponible | BrowseComp 90,4; GAIA 88,3; MLE-Lite 77,3 | Propietaria | API |

Sage-A1.5-27B se posiciona como el mejor modelo de su categoria (tamano comparable) en 10 de 18 benchmarks y compite con modelos de mayor escala en tareas cientificas y agenticas, a un coste de parametros mucho menor que Kimi-K3, GLM-5.3 o GPT-5.6-sol.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.8-27B y entrenarse sobre datos cientificos, es razonable esperar sesgos de dominio, pero no hay documentacion al respecto.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar afirmaciones no respaldadas; el modo de verificacion y el uso de herramientas mitigan el problema, pero no lo eliminan. En contextos cientificos conviene exigir citas y comprobacion de fuentes.
- Contexto: la longitud de contexto nativa no esta documentada en la informacion disponible, lo que impide planificar tareas de contexto largo con garantias.
- Idiomas: no se especifican los idiomas soportados; no hay garantia documentada de calidad en castellano.
- Cuantizacion: los benchmarks publicados corresponden al checkpoint original, no al Q8_0; la cuantizacion puede introducir degradaciones menores, especialmente en tareas de razonamiento y codigo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base Qwen3.8-27B por si imponen obligaciones adicionales.
- Despliegue: el tamano de 30,0 GB del Q8_0 exige hardware de gama alta (A100/H100 o multi-GPU); en equipos de consumo sera necesario usar cuantizaciones menores o descarga parcial a CPU.
- Madurez del ecosistema: el repositorio tiene 57 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio GGUF Q8_0: https://huggingface.co/InternScience/Sage-A1.5-27B-Q8_0-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Generacion anterior: https://huggingface.co/InternScience/Sage-A1.5
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Pagina del proyecto: https://alpha-innovator.github.io/Sage-A1.5-27B/
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.28578
- Repositorio GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B-Q8_0-GGUF
- Prueba gratuita (Intern AI Discovery): https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
- Espejo en AtomGit: http://go/v1/AYgmIHLTVnQiayp1BAFFfCR3VAlfz-NCCVzYdPCQg_ZBz0TsttjlAlafrzumz_6FV2BGcbp1w1WKt4pqCB8XFBUNDt5PrVJMRIQSenUGcownn9N2qR2JlJHJJqR8FGkAcGihIIWsZEDr_NcmVK2M109fI8VWG2vFHbS5RjB-Pobn0ed-UN5ZnducmeoPAfBgbY5AWhJ-ne4eHKnbGRBnK8xhVAba-HjSR6QK
