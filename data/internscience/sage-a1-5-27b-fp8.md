# InternScience/Sage-A1.5-27B-FP8

## Resumen

Sage-A1.5-27B-FP8 es el checkpoint cuantizado en FP8 de Sage-A1.5-27B, un modelo denso de 27.000 millones de parametros desarrollado por Shanghai AI Laboratory (InternScience) para tareas cientificas que exigen multiples pasos de investigacion, analisis y verificacion. El modelo parte de Qwen3.8-27B y de la generacion anterior Sage-A1.5, y anade capacidades de orquestacion agentica: divide una pregunta de investigacion en subtareas independientes, las delega en subagentes con su propia ventana de contexto y contrasta los hallazgos con la evidencia disponible.

La relevancia de esta publicacion es doble. Por un lado, introduce un modo de verificacion que obliga al modelo a revisar su progreso, comprobar evidencias y replantear su enfoque dentro del mismo turno. Por otro, se distribuye en FP8 mediante `compressed-tensors`, lo que reduce el peso del repositorio a 36,8 GB y permite servirlo con SGLang o vLLM en hardware de menor capacidad que el checkpoint original en BF16.

El modelo es multimodal (image-text-to-text), soporta tool calling y esta orientado a flujos agenticos de codigo, busqueda y descubrimiento cientifico. Su licencia Apache 2.0 facilita el uso comercial sin restricciones de atribucion mas alla de las habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (checkpoint publicado); el modelo base esta disponible en precision completa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

Sage-A1.5-27B es un transformer denso de 27.000 millones de parametros con capacidades de vision, construido sobre Qwen3.8-27B y la generacion previa Sage-A1.5. El checkpoint publicado aqui es una cuantizacion FP8 del modelo base, generada con `compressed-tensors`, que mantiene la arquitectura y el comportamiento del original reduciendo el espacio de almacenamiento y los requisitos de memoria en inferencia.

El entrenamiento se orienta a razonamiento agentico: el modelo aprende a descomponer problemas complejos en pasos, adaptar el plan conforme llegan resultados nuevos y utilizar herramientas externas (buscadores, interpretes de codigo, APIs) mediante funciones definidas por el usuario. Destaca el modo de verificacion, que fuerza una revision interna del progreso y de la evidencia antes de cerrar el turno, y la orquestacion de subagentes, que permite investigar preguntas independientes en paralelo con ventanas de contexto separadas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas cientificas.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Tool calling y function calling para conectar con motores de busqueda, interpretes de codigo y APIs.
- Orquestacion agentica con delegacion en subagentes y ventanas de contexto independientes por subagente.
- Modo de verificacion: revision del progreso, comprobacion de evidencias y replanteamiento del plan dentro del mismo turno.
- Razonamiento agentico con adaptacion del plan ante resultados contradictorios.
- Generacion y depuracion de codigo en tareas de ingenieria.
- Seguimiento de instrucciones complejas con multiples restricciones de formato y alcance.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion cientifica automatizada: el modelo descompone una pregunta de investigacion en subtareas, delega cada una en un subagente con su propio contexto y contrasta los resultados antes de sintetizar una conclusion verificable.
- Revision bibliografica asistida: combinando tool calling con buscadores academicos y el modo de verificacion, el modelo puede localizar articulos, extraer hallazgos y comprobar que las afirmaciones estan respaldadas por las fuentes citadas.
- Descubrimiento de materiales y quimica computacional: la model card reporta resultados lideres en MatTools (59,1 puntos), lo que lo hace adecuado para flujos que combinan conocimiento de dominio con herramientas de calculo.
- Analisis de datos cientificos con vision: al aceptar entradas imagen-texto, puede procesar figuras, graficos y tablas de articulos junto con texto para extraer conclusiones y generar resumenes estructurados.
- Agentes de navegacion web de largo horizonte: los resultados en GAIA (93,2) y BrowseComp (85,6) indican que el modelo puede gestionar tareas de busqueda de multiples pasos con verificacion intermedia.
- Generacion de codigo en pipelines de ingenieria: con tool calling y soporte de razonamiento agentico, puede integrarse en flujos de CI/CD para depuracion, generacion de pruebas o analisis de errores en repositorios.
- Asistentes de investigacion con requisitos estrictos de formato: su desempeno en IFBench (73,5) lo hace util para tareas donde la respuesta debe cumplir restricciones simultaneas de alcance, estructura y formato.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint original Sage-A1.5-27B, no al FP8. Se comparan seis modelos en 18 benchmarks agrupados en seis categorias; la model card solo detalla una parte de la tabla en la informacion disponible.

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA (busqueda largo horizonte) | 93,2 | 95,2 | 87,4 | 92,2 | 92,2 | 88,3 |
| BrowseComp | 85,6 | 81,7 | 80,3 | 91,2 | 76,2 | 90,4 |
| XBench-DS-2510 | 90,0 | 92,0 | 80,0 | 85,0 | 84,0 | no disponible en la informacion |
| MatTools | 59,1 | no disponible | no disponible | no disponible | 53,2 | no disponible |
| MLE-Lite | 77,3 | no disponible | no disponible | no disponible | no disponible | 77,3 |
| HLE con herramientas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| AA-LCR | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| ALE-CLI | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| IFBench | 73,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Olympiad | 80,0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Research | 43,4 | no disponible | no disponible | no disponible | no disponible | no disponible |
| CMT | 76,0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| DeepSWE | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Segun la model card, Sage-A1.5-27B lidera entre modelos comparables en 10 de los 18 benchmarks y supera a Qwen3.8-27B en 16 de 18, con ganancias destacadas en CMT (+64,0), FrontierScience-Research (+33,4), HLE con herramientas (+26,2), MatTools (+24,2) y FrontierScience-Olympiad (+21,0). Tambien iguala en primera posicion con GPT-5.6-sol en MLE-Lite (77,3).

## Requisitos de hardware

- El repositorio pesa 36,8 GB; el checkpoint FP8 requiere aproximadamente esa cantidad de memoria de GPU para carga completa en inferencia.
- Para servir el checkpoint en una sola GPU se necesita al menos 48 GB de VRAM en una configuracion comoda; una A100 80GB, H100 80GB o L40S 48GB son opciones realistas.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) sin tecnicas adicionales de offload, porque el propio peso del checkpoint lo impide.
- Opciones de despliegue oficiales: SGLang y vLLM, ambos compatibles con `compressed-tensors` y FP8.
- El modelo base en precision completa requiere aproximadamente el doble de memoria, por lo que el FP8 es la opcion practica para servidores de una GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Sage-A1.5-27B-FP8 | 27B (denso, FP8) | No disponible | Apache 2.0 | Hugging Face, ModelScope | Lider en 10/18 benchmarks entre modelos comparables; MatTools 59,1; MLE-Lite 77,3 |
| Sage-A1.5 (generacion previa) | No disponible | No disponible | No disponible | Hugging Face | GAIA 95,2; XBench-DS-2510 92,0 |
| Qwen3.8-27B | 27B | No disponible | No disponible | Hugging Face | Superado por Sage-A1.5-27B en 16/18 benchmarks |
| GLM-5.3 | Modelo de mayor escala | No disponible | No disponible | No disponible en la informacion | MatTools 53,2; GAIA 92,2 |
| Kimi-K3 | Modelo de mayor escala | No disponible | No disponible | No disponible en la informacion | BrowseComp 91,2 |
| GPT-5.6-sol | Modelo de mayor escala | No disponible | Propietaria | API | BrowseComp 90,4; MLE-Lite 77,3 |

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al checkpoint original Sage-A1.5-27B, no al FP8; la cuantizacion puede degradar ligeramente el rendimiento.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar despliegues de largo horizonte.
- Los idiomas soportados no estan declarados; no se puede asumir un soporte multilingue amplio sin evaluacion previa.
- La model card no detalla datos de entrenamiento, composicion del dataset ni tecnicas de alineacion, por lo que no es posible evaluar riesgos de sesgo con informacion oficial.
- Riesgo de alucinacion inherente a los modelos de razonamiento agentico, mitigado parcialmente por el modo de verificacion, pero no eliminado.
- El uso de subagentes en paralelo puede incrementar el coste computacional por consulta al multiplicar las llamadas al modelo.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen3.8-27B tiene condiciones propias que conviene revisar antes de redistribuir.
- El checkpoint FP8 requiere hardware con soporte de FP8 nativo para mantener el rendimiento esperado; en GPUs sin ese soporte la inferencia puede ser mas lenta o requerir de-cuantizacion.
- Solo se registran 108 descargas y 1 like en el momento de la consulta, lo que indica una trazabilidad limitada de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/InternScience/Sage-A1.5-27B-FP8
- Modelo base en Hugging Face: https://huggingface.co/InternScience/Sage-A1.5-27B
- Modelo predecesor: https://huggingface.co/InternScience/Sage-A1.5
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.28578
- Pagina del proyecto: https://alpha-innovator.github.io/Sage-A1.5-27B/
- Repositorio GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B-FP8
- Prueba gratuita (token plan): https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
