# InternScience/Sage-A1.5-27B-Q4_K_M-GGUF

## Resumen

Sage-A1.5-27B es un modelo denso de 27.000 millones de parámetros desarrollado por Shanghai AI Laboratory (InternScience) orientado a tareas científicas que requieren múltiples pasos de investigación, análisis y verificación. Construido sobre Qwen3.8-27B y la generación previa Sage-A1.5, el modelo puede descomponer una pregunta de investigación en tareas independientes, delegarlas a subagentes y contrastar los hallazgos con la evidencia disponible, revisando su plan cuando aparecen resultados contradictorios.

La ficha que nos ocupa corresponde a la cuantización Q4_K_M en formato GGUF del checkpoint original, publicada por el propio autor. El repositorio ocupa 17,7 GB y está pensado para inferencia local con llama.cpp, incluyendo entrada de imagen además de texto. La licencia es Apache 2.0 y el modelo está etiquetado como VLM, agéntico, de código y de uso de herramientas.

Su relevancia actual radica en que combina orquestación de subagentes con ventanas de contexto independientes por subagente, un modo de verificación explícito dentro del mismo turno y uso de herramientas (buscadores, intérpretes de código, APIs), todo ello en un tamaño de 27B desplegable en hardware de consumo mediante cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); detalles de capas y atención no disponibles |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (este repositorio); el modelo base está disponible en precisión completa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización Q4_K_M); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,3B parámetros construido a partir de Qwen3.8-27B y de la iteración anterior Sage-A1.5. El autor no publica en la información disponible detalles sobre número de capas, dimensión oculta, mecanismo de atención ni composición del dataset de entrenamiento. Tampoco se indica el número de tokens de entrenamiento ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación.

Las innovaciones destacadas por el autor son de tipo procedimental más que arquitectónico: orquestación agéntica que permite a subagentes investigar preguntas independientes en paralelo, cada uno con su propia ventana de contexto; un modo de verificación que induce al modelo a revisar su progreso y contrastar evidencia dentro del mismo turno; y un modo de razonamiento agéntico para descomponer tareas complejas y adaptar el plan conforme llegan resultados. El modelo también soporta entrada de imagen, aunque la información disponible no detalla el codificador visual empleado.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas científicas.
- Capacidades de visión: el modelo está etiquetado como VLM y la model card documenta inferencia con imágenes mediante llama.cpp.
- Uso de herramientas y function calling: conexión con buscadores, intérpretes de código y APIs a través de funciones definidas por el usuario.
- Orquestación agéntica con subagentes en paralelo, cada uno con contexto independiente.
- Modo de verificación: revisión de progreso, comprobación de evidencia y revisión del plan dentro del mismo turno.
- Razonamiento agéntico: descomposición de tareas y replanificación ante resultados nuevos o contradictorios.
- Seguimiento de instrucciones con múltiples restricciones simultáneas de alcance y formato.
- Capacidades de código y resolución de tareas de ingeniería (etiqueta code y benchmarks DeepSWE, ALE-CLI).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación científica asistida: el modelo descompone una pregunta de investigación en subtareas, las reparte entre subagentes con contexto propio y contrasta los resultados antes de redactar conclusiones, lo que encaja con su diseño para tareas de varios pasos con verificación.
- Revisión de literatura con búsqueda web: conectado a un buscador mediante tool calling, puede ejecutar consultas iterativas, comparar fuentes y detectar contradicciones, apoyándose en su rendimiento en BrowseComp (85,6) y GAIA (93,2).
- Análisis de documentos e imágenes: al ser un VLM, puede extraer información de figuras, tablas o capturas y combinarla con texto para generar informes reproducibles.
- Automatización de tareas de ingeniería: su etiqueta code y sus resultados en DeepSWE y ALE-CLI lo hacen adecuado para pipelines que requieren editar código, ejecutar pruebas mediante intérprete y corregir errores de forma iterativa.
- Asistentes de análisis de datos: con acceso a un intérprete de Python vía function calling, puede cargar datasets, ejecutar análisis estadísticos y validar los resultados antes de presentarlos.
- Agentes de soporte a la decisión con requisitos estrictos de formato: su capacidad de instruction following con múltiples restricciones permite generar respuestas con estructura, alcance y formato fijados por el sistema.
- Despliegue local en estaciones de trabajo: la cuantización Q4_K_M en GGUF permite ejecutar el modelo con llama.cpp en equipos sin GPU de centro de datos, útil para prototipado y entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint original Sage-A1.5-27B, no a esta cuantización Q4_K_M.

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA | 93,2 | 95,2 | 87,4 | 92,2 | 92,2 | 88,3 |
| BrowseComp | 85,6 | 81,7 | 80,3 | 91,2 | 76,2 | 90,4 |
| XBench-DS-2510 | 90,0 | 92,0 | 80,0 | no disponible | no disponible | no disponible |
| MatTools | 59,1 | no disponible | no disponible | no disponible | 53,2 | no disponible |
| MLE-Lite | 77,3 | no disponible | no disponible | no disponible | no disponible | 77,3 |
| IFBench | 73,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Olympiad | 80,0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Research | 43,4 | no disponible | no disponible | no disponible | no disponible | no disponible |
| CMT | 76,0 | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor indica que Sage-A1.5-27B lidera entre modelos comparables en 10 de 18 benchmarks, supera a los tres modelos de mayor escala en seis (MatTools, GAIA, IFBench, FrontierScience-Olympiad, FrontierScience-Research y CMT) y mejora a Qwen3.8-27B en 16 de 18, con las mayores ganancias en CMT (+64,0), FrontierScience-Research (+33,4) y HLE con herramientas (+26,2). La tabla completa de los 18 benchmarks no está incluida en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio Q4_K_M ocupa 17,7 GB, por lo que se necesita aproximadamente esa cifra de memoria más la sobrecarga de la ventana de contexto (KV cache) y del codificador visual.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, una GPU con 24 GB de VRAM (RTX 4090, RTX 3090) debería poder cargar el modelo con contexto moderado; para contextos largos o mayor throughput se requerirían GPUs de centro de datos como A100 o H100.
- Compatibilidad con GPU de consumo: sí, en GPUs de 24 GB o superiores con cuantización Q4_K_M y contexto ajustado; en GPUs de 16 GB requeriría descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (documentado por el autor para texto e imagen), y por formato GGUF es compatible con servidores basados en llama.cpp como Ollama o llama-server; vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B (Q4_K_M) | 27,3B denso | No disponible | GAIA 93,2; BrowseComp 85,6; MatTools 59,1 | Apache 2.0 | Hugging Face, ModelScope |
| Sage-A1.5 | No disponible | No disponible | GAIA 95,2; XBench-DS-2510 92,0 | No disponible | Hugging Face |
| Qwen3.8-27B | 27B (base del modelo) | No disponible | GAIA 87,4; BrowseComp 80,3; XBench-DS-2510 80,0 | No disponible | Hugging Face |
| GLM-5.3 | Mayor escala | No disponible | BrowseComp 76,2; MatTools 53,2 | No disponible | No disponible |
| Kimi-K3 | Mayor escala | No disponible | BrowseComp 91,2; GAIA 92,2 | No disponible | No disponible |

Sage-A1.5-27B mejora a su base Qwen3.8-27B en 16 de 18 benchmarks y compite con modelos de mayor escala en tareas de búsqueda de largo horizonte y ciencia, aunque queda por detrás de Kimi-K3 y GPT-5.6-sol en BrowseComp.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de Qwen3.8-27B y entrenarse con datos web y científicos, es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinación: como todo modelo generativo, puede producir afirmaciones no respaldadas por evidencia; el modo de verificación mitiga pero no elimina este riesgo, por lo que en contextos científicos conviene validar las citas y resultados.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada y los idiomas soportados no están disponibles; no se puede asumir un buen rendimiento fuera del inglés sin evaluación propia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación de avisos; no obstante, el modelo base Qwen3.8-27B puede tener condiciones propias que conviene revisar antes de producción.
- Cuantización: los benchmarks publicados corresponden al checkpoint original; la cuantización Q4_K_M introduce pérdida de precisión y puede degradar tareas sensibles como matemáticas o razonamiento largo.
- Despliegue: el soporte de visión en llama.cpp debe verificarse con la versión concreta utilizada; el rendimiento de tool calling y orquestación de subagentes depende de la implementación del servidor y no está garantizado en todos los runners GGUF.
- Repositorio recién publicado (0 descargas en el momento de la consulta): conviene validar la integridad de los pesos y la reproducibilidad de los resultados antes de adoptarlo en producción.

## Enlaces

- Hugging Face (cuantización Q4_K_M): https://huggingface.co/InternScience/Sage-A1.5-27B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Sage-A1.5: https://huggingface.co/InternScience/Sage-A1.5
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Página del proyecto: https://alpha-innovator.github.io/Sage-A1.5-27B/
- Informe técnico (arXiv): https://arxiv.org/abs/2610.28578
- GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B-Q4_K_M-GGUF
- Prueba gratuita: https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
