# ahmedkhubaib7/lafz-v2

## Resumen

Lafz v2 es un modelo de lenguaje pequeno (aproximadamente 853 millones de parametros) especializado en urdu y roman urdu, desarrollado por ahmedkhubaib7. Parte del checkpoint base Qwen3.5-0.8B-Base y se ha afinado en dos fases: un preentrenamiento continuado con 40,2 millones de tokens de texto en urdu e ingles y un ajuste por instrucciones con 61.001 ejemplos. El objetivo es ofrecer un asistente ligero y desplegable en hardware de consumo que maneje con soltura el urdu, un idioma con escasa representacion en los modelos abiertos generalistas.

El modelo resuelve un problema practico: la mayoria de los LLM abiertos pequenos rinden de forma deficiente en urdu, tanto en generacion como en comprension lectora. Lafz v2 mejora de forma sustancial las metricas en urdu respecto a su base (UrduMMLU pasa del 24,5 % al 35,6 %, y Belebele en escritura urdu del 25,1 % al 49,9 %), manteniendo un perfil de recursos muy bajo. Se distribuye con licencia Apache 2.0 y todos los datos de entrenamiento son abiertos.

Su relevancia actual radica en que demuestra que con un presupuesto de computo muy reducido (unas 8 horas en una unica GPU RTX 5060 Ti de 16 GB) es posible especializar un modelo de menos de mil millones de parametros en un idioma de bajos recursos, con mejoras medibles y reproducibles, y con scripts de entrenamiento y evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, con torre de vision congelada) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16/fp32; no se documentan GGUF u otras) |
| Idiomas soportados | urdu (ur) y ingles (en); entrenado tambien con roman urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,6 GB; ramas `reading` y `fp32` en float32) |

## Arquitectura y entrenamiento

Lafz v2 conserva la arquitectura de Qwen3.5-0.8B-Base, incluida la torre de vision, que se mantuvo congelada y sin cambios; por eso debe cargarse con `AutoModelForImageTextToText`. El entrenamiento consta de dos fases de ajuste completo:

1. **Lectura en urdu (continued pretraining):** 40,2 millones de tokens en 613 pasos de 32 x 2.048 tokens, con tasa de aprendizaje 3e-5 y decaimiento coseno. La composicion es de 30 millones de tokens en urdu (Wikipedia de urdu, FineWeb-2 en urdu sin duplicados de Wikipedia y literatura de Wikisource en urdu) y 10 millones de tokens de Wikipedia en ingles para preservar el ingles. La perdida de entrenamiento bajo de 2,65 a aproximadamente 2,2.
2. **Instrucciones:** 61.001 ejemplos, dos pasadas, tasa de aprendizaje 2e-5 y calculo de perdida solo en los turnos del asistente. Las fuentes incluyen Traversaal Urdu Instruct, UQA (comprension lectora, incluidas preguntas sin respuesta), hechos de Wikidata verificados contra su pasaje de Wikipedia (preguntas cerradas, con pasaje, negativas "no esta en el texto" y seguimientos de dos turnos), resumenes XL-Sum en urdu, versos atribuidos de Wikisource en urdu, filas en urdu escritas por humanos del dataset Aya, SmolTalk en ingles y respuestas breves de identidad. La perdida de desarrollo paso de 1,32 a 1,04.

El entrenamiento completo se realizo en una RTX 5060 Ti de 16 GB en unas 8 horas, con autocast en bf16, pesos maestros en fp32, AdamW de 8 bits, checkpointing de gradientes y perdida de entropia cruzada por bloques. El formato de prompt es ChatML sin turno de sistema.

## Capacidades

- Generacion de texto conversacional en urdu e ingles con formato ChatML.
- Comprension lectora y respuesta a preguntas sobre pasajes (incluye deteccion de preguntas sin respuesta en el texto).
- Resumen de textos en urdu (entrenado con XL-Sum).
- Recitado y atribucion de versos de Wikisource en urdu.
- Respuesta a preguntas factuales cerradas sobre entidades de Wikidata, aunque con fiabilidad limitada.
- Seguimiento de conversaciones de dos turnos en el conjunto de instrucciones.
- Comprension de roman urdu (mejora leve sobre el azar).
- Hereda la torre de vision de Qwen3.5, aunque congelada y sin entrenamiento especifico documentado.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- **Asistente conversacional en urdu para bajo presupuesto de computo:** el modelo cabe en GPUs de consumo y responde en urdu con formato ChatML, adecuado para chatbots ligeros en movil o edge.
- **Comprension lectora sobre documentos en urdu:** su entrenamiento con UQA le permite responder preguntas sobre un pasaje y detectar cuando la respuesta no esta en el texto, util para sistemas de consulta documental.
- **Resumen automatico de articulos en urdu:** afinado con XL-Sum, puede generar resumenes de noticias o articulos para agregadores de contenido.
- **Punto de partida para ajuste adicional:** las ramas `reading` y `fp32` del repositorio permiten continuar el entrenamiento o adaptar la fase de instrucciones a dominios concretos.
- **Evaluacion y docencia de preentrenamiento continuo:** los scripts y logs publicados en el repositorio sirven como referencia reproducible para especializar modelos pequenos en idiomas de bajos recursos.
- **Aplicaciones de lectura asistida en roman urdu:** aunque su rendimiento en roman urdu es modesto (30 % en Belebele), puede usarse como clasificador o generador preliminar con validacion humana.
- **Integracion en demos y prototipos:** el autor publica un demo que consulta primero Wikipedia y muestra la fuente, patron reutilizable para reducir alucinaciones en preguntas factuales.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismas pruebas para todos los modelos, `v2/evaluate.py`):

| Prueba | Lafz v1 | Qwen3.5-0.8B-Base | Tras lectura en urdu | Lafz v2 |
|---|---:|---:|---:|---:|
| Bits por caracter en urdu (600 documentos, menor es mejor) | 2,027 | 1,617 | 1,270 | 1,364 |
| Bits por caracter en ingles | 0,945 | 0,849 | 0,836 | 0,906 |
| UrduMMLU (2.000 preguntas, azar 25 %) | 23,7 % | 24,5 % | 23,7 % | 35,6 % |
| Belebele, escritura urdu (900 preguntas, azar 25 %) | 22,2 % | 25,1 % | 23,6 % | 49,9 % |
| Belebele, roman urdu (900 preguntas) | 28,4 % | 24,6 % | 22,9 % | 30,0 % |
| Hechos de Wikidata no vistos (847 preguntas, sin recuperacion) | 12,4 % | 10,9 % | 19,8 % | 25,4 % |

La metrica de bits por caracter se usa en lugar de perplejidad porque los modelos tienen tokenizadores distintos. Las preguntas de opcion multiple se puntuan segun la letra de respuesta con mayor probabilidad tras un prompt con formato de chat.

## Requisitos de hardware

- **VRAM estimada:** alrededor de 1,7 GB en bf16 para los pesos, mas memoria para contexto y cache KV; el entrenamiento completo se hizo en 16 GB.
- **GPU recomendadas:** cualquier GPU con 2 GB o mas de VRAM en bf16; para entrenamiento, una RTX 5060 Ti de 16 GB fue suficiente en 8 horas.
- **GPU de consumo:** si cabe en GPUs de consumo recientes (RTX 3060 12 GB, RTX 4060, RTX 4090, RTX 5060 Ti). El autor indica que en CPU se use float32.
- **Opciones de despliegue:** transformers (libreria oficial del modelo), con `flash-linear-attention` instalado en GPU para acelerar varias veces. No se documentan GGUF, vLLM, Ollama ni TGI.
- **Latencia y throughput:** no disponibles de forma numerica; solo se indica la mejora de velocidad con `flash-linear-attention`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lafz v2 | 852,9 M | no disponible | UrduMMLU 35,6 %; Belebele urdu 49,9 % | Apache 2.0 | Hugging Face (ahmedkhubaib7/lafz-v2) |
| Qwen3.5-0.8B-Base | ~0,8 B | no disponible | UrduMMLU 24,5 %; Belebele urdu 25,1 % | Apache 2.0 | Hugging Face |
| Lafz v1 | ~0,5 B (Qwen2.5-0.5B) | no disponible | UrduMMLU 23,7 %; Belebele urdu 22,2 % | no disponible en la informacion | Repositorio del autor |

## Limitaciones y advertencias

- **Alucinaciones factuales:** el autor documenta errores como dar 1930 como ano de nacimiento de Jinnah (fue 1876) y atribuir el himno nacional a Iqbal en lugar de Hafeez Jalandhari. Conviene verificar cualquier dato importante.
- **Poesia original en urdu debil:** el modelo recita versos de Wikisource pero genera poesia original de baja calidad.
- **Roman urdu limitado:** su rendimiento en Belebele con roman urdu (30,0 %) esta solo ligeramente por encima del azar.
- **Sin entrenamiento de seguridad:** no hay ajuste de seguridad mas alla del contenido de los datos de instrucciones.
- **Licencias de datos:** los pesos son Apache 2.0, pero los datos de entrenamiento conservan sus licencias (Wikipedia y Wikisource CC BY-SA, XL-Sum CC BY-NC-SA), lo que debe revisarse en usos comerciales. La lista completa esta en `v2/SOURCES.md`.
- **Formato de prompt estricto:** el modelo fue entrenado con ChatML sin turno de sistema; desviarse puede degradar el rendimiento.
- **Torre de vision congelada:** aunque carga como modelo de imagen-texto, no se ha entrenado para tareas visuales especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedkhubaib7/lafz-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio de codigo y datos: https://github.com/HaseebUllahButt/lafz (rama `grounding-and-v2`)
- Datasets citados: wikimedia/wikipedia, HuggingFaceFW/fineweb-2, qmmughal/urdu-open-literature, large-traversaal/urdu-instruct, uqa/UQA, CohereLabs/aya_dataset, csebuetnlp/xlsum, HuggingFaceTB/smol-smoltalk.
