# CrowtherLabs/atom-proton-1.0

## Resumen

Atom Proton 1.0 es un modelo de lenguaje y visión de 27.781 millones de parámetros desarrollado por CrowtherLabs, construido como un ajuste propietario del modelo base Qwen/Qwen3.8-27B-FP8. Se trata de un modelo nativo de visión-lenguaje que procesa texto e imágenes, razona antes de responder y está orientado a tareas de empresa: extracción de estructura de documentos, redacción y revisión de textos profesionales y razonamiento de flujos de trabajo complejos. La información disponible corresponde a la versión 1.0 del repositorio, aunque la model card describe la versión 1.2 como la publicación actual.

El modelo se presenta como la variante empresarial de la familia Atom: mientras Neutron se encarga de localizar y clasificar material, Proton lo lee y opera sobre él. Emplea la librería transformers y se carga mediante `AutoModelForImageTextToText`, con pesos en safetensors y un tamaño de repositorio de 55,6 GB.

La relevancia actual del modelo reside en su enfoque en tareas de horizonte largo y en su evaluación sobre BrowseComp-Plus, un benchmark de búsqueda agéntica con recuperación, donde el checkpoint 1.0 registró una precisión del 96,51 % en la ejecución más reciente. La licencia Apache 2.0 facilita su adopción comercial, aunque el entrenamiento posterior sea propietario y la documentación pública sea limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de visión; atención intercalada de dos tipos a lo largo de 64 capas (detalle completo no disponible) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (checkpoint base), bfloat16 en carga; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B-FP8 y conserva su arquitectura de transformer con torre de visión integrada, lo que permite el procesamiento conjunto de texto e imagen en una única pila. La model card indica que la arquitectura intercala dos tipos de atención a lo largo de sus 64 capas, un patrón habitual en modelos recientes para reducir el coste computacional del contexto largo, aunque no se detalla la proporción ni el tipo exacto de cada atención.

El entrenamiento consiste en un post-entrenamiento propietario sobre tareas de horizonte largo, con un adaptador que se ha fusionado en el modelo base para producir este checkpoint autónomo. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la intercalación de atenciones mencionada.

## Capacidades

- Generación de texto y razonamiento previo a la respuesta, con un registro de escritura orientado a publicaciones profesionales.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text), incluyendo lectura de documentos.
- Extracción de estructura a partir de documentos, según la descripción del autor.
- Redacción y revisión de textos profesionales.
- Razonamiento agéntico multi-paso con llamadas a herramientas de búsqueda y recuperación de documentos, evidenciado en la evaluación sobre BrowseComp-Plus (media de 7,71 llamadas de búsqueda y 2,57 llamadas de obtención de documento por consulta).
- Capacidad de calibración de confianza en las respuestas, medida en el benchmark con un error de calibración del 4,47 %.
- Soporte multilingüe limitado al inglés según la etiqueta de idioma del repositorio.
- No se documenta soporte explícito de function calling genérico, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Extracción de estructura de documentos: el modelo puede recibir imágenes de páginas o PDF y devolver campos estructurados, aprovechando su torre de visión y su entrenamiento en tareas de empresa para digitalizar facturas, contratos o informes.
- Redacción y revisión de textos profesionales: adecuado para generar borradores y corregir estilo en el registro de publicaciones corporativas, gracias a su post-entrenamiento específico en ese registro.
- Búsqueda agéntica con recuperación: puede orquestar llamadas a un recuperador y a un reranker en varios pasos, como demuestra su uso con AgentIR-4B y Kev-4B en BrowseComp-Plus, para responder preguntas que requieren consultar múltiples fuentes.
- Asistentes de investigación documental: con una media de 7,71 búsquedas por consulta, encaja en flujos donde el modelo debe localizar, leer y sintetizar información dispersa en un corpus grande.
- Automatización de flujos de trabajo empresariales de horizonte largo: su entrenamiento en tareas de largo alcance lo hace apto para pipelines que encadenan lectura de documentos, razonamiento y generación de entregables.
- Análisis de imágenes con contexto textual: al ser un modelo nativo de visión-lenguaje, puede describir, clasificar o extraer información de imágenes acompañadas de instrucciones textuales.
- Verificación y calibración de respuestas: su capacidad de estimar confianza (error de calibración del 4,47 %) permite construir sistemas que marquen respuestas de baja certeza para revisión humana.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a BrowseComp-Plus, evaluados con el checkpoint Atom-Proton-1.0-27B-FP8.

| Ejecución | Recuperador | Precisión (%) | Recall (%) | Llamadas de búsqueda | Error de calibración (%) | Fecha |
|---|---|---|---|---|---|---|
| Última | AgentIR-4B (top-50; top-300 en 26 consultas) + reranker Kev-4B (top-10) | 96,51 | 84,43 | 7,71 | 4,47 | 2026-10-02 |
| Anterior | Atom-Neutron-1.0 (Qwen3-Embed-0.6B post-entrenado) | 95,3 | 67,48 | 12,61 | 6,89 | 2026-09-16 |

El juez empleado en la última ejecución fue Qwen3-32B, siguiendo la configuración oficial de BrowseComp-Plus. Los resultados se han enviado al leaderboard oficial y están pendientes de publicación. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- Los pesos ocupan aproximadamente 55 GB en bfloat16, por lo que se recomienda un acelerador de 80 GB de VRAM para inferencia sin cuantización.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares con al menos 80 GB de memoria para carga completa en bfloat16.
- Para GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) es necesario aplicar una `quantization_config`; no se documentan recetas de cuantización específicas para este checkpoint.
- El modelo base está en FP8, lo que puede reducir los requisitos si se sirve en ese formato, aunque la carga documentada usa bfloat16.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `device_map="auto"`; también es posible servir solo el decodificador de texto con `AutoModelForCausalLM` descartando la torre de visión.
- No se documentan latencia ni throughput estimados, ni compatibilidad verificada con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atom Proton 1.0 | 27,78 B | No disponible | Apache 2.0 | Hugging Face (64 descargas) | Post-entrenamiento propietario sobre Qwen3.8-27B-FP8; precisión 96,51 % en BrowseComp-Plus |
| Qwen3.8-27B-FP8 (base) | 27 B (aproximado) | No disponible | No disponible en la información | Hugging Face | Modelo base del que deriva Proton; sin evaluación publicada en esta ficha |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés, lo que limita su uso en entornos en castellano u otros idiomas sin evaluación adicional.
- No se documentan sesgos conocidos, pero al derivar de un modelo base de Qwen y de un post-entrenamiento propietario, hereda los sesgos del corpus original y del proceso de ajuste, que no se detalla.
- Riesgo de alucinación inherente a los modelos generativos; el error de calibración del 4,47 % en BrowseComp-Plus indica que una parte de las respuestas puede presentarse con confianza excesiva.
- La longitud de contexto no está publicada, lo que impide planificar despliegues con documentos muy extensos sin pruebas previas.
- Aunque la licencia es Apache 2.0, el entrenamiento posterior es propietario y la model card no aclara si existen restricciones adicionales sobre los datos de ajuste o sobre el uso del adaptador fusionado.
- La documentación pública es escasa: no hay datos de tokens de entrenamiento, composición del dataset ni resultados en benchmarks estándar como MMLU o HumanEval, lo que dificulta una evaluación independiente.
- El repositorio tiene 64 descargas y ningún like, por lo que la validación por parte de la comunidad es prácticamente inexistente.
- La model card del repositorio describe la versión 1.2 mientras que el identificador y los parámetros corresponden a la 1.0; conviene verificar qué checkpoint se está sirviendo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CrowtherLabs/atom-proton-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Benchmark BrowseComp-Plus: https://huggingface.co/spaces/Tevatron/BrowseComp-Plus
