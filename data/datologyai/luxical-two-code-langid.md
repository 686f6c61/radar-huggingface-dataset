# DatologyAI/luxical-two-code-langid

## Resumen

Luxical-Two Code Language Classifier es un modelo de clasificación de lenguaje de programación desarrollado por DatologyAI, obtenido mediante fine-tuning conjunto del modelo base `DatologyAI/luxical-two` con una cabeza MLP de dos capas ReLU (256 -> 384 -> 384 -> 101). Su tarea es identificar el lenguaje de programación de fragmentos de código fuente y texto técnico, distinguiendo entre 100 lenguajes más una clase catch-all `others`.

El modelo está pensado para ejecutarse en CPU de forma rápida y ligera, lo que lo hace adecuado para pipelines de curación de datos, filtrado de datasets de código y enrutamiento de archivos en herramientas de análisis estático. Con 518 millones de parámetros totales y un repositorio de 2,1 GB en formato safetensors, se distribuye bajo licencia Apache 2.0 y requiere la librería `luxical>=2.0.0` junto con `trust_remote_code=True` para su uso con `transformers`.

Su relevancia actual radica en que la identificación fiable de lenguajes en corpus masivos de código es un paso previo habitual en la construcción de datasets de entrenamiento para modelos de código, y este clasificador cubre 100 lenguajes con una arquitectura compacta y desplegable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `DatologyAI/luxical-two`) con cabeza MLP de 2 capas ReLU (256 -> 384 -> 384 -> 101) |
| Parametros totales | 518.068.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo clasifica lenguajes de programación, no idiomas naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone `DatologyAI/luxical-two` y añade una cabeza de clasificación MLP de dos capas ReLU con dimensiones 256 -> 384 -> 384 -> 101, lo que produce 101 clases de salida: 100 lenguajes de programación más la clase `others`. El pipeline declarado es `text-classification` y la tarea específica es identificación de lenguaje de programación en código fuente y texto técnico.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card indica que el fine-tuning se realizó de forma conjunta (jointly fine-tuned) sobre el modelo base, y que el modelo está optimizado para inferencia en CPU. Se requiere la librería `luxical>=2.0.0` y `trust_remote_code=True`, con soporte actual únicamente para CPython 3.11–3.13 en macOS y Linux.

## Capacidades

- Clasificación de fragmentos de código fuente en 100 lenguajes de programación más la clase `others`.
- Predicción de etiqueta y probabilidad de alto nivel mediante el método `predict`.
- Predicción top-k configurable mediante `predict(..., top_k=k)`.
- Acceso a logits crudos mediante la salida estándar `SequenceClassifierOutput`.
- Procesamiento de lotes de muestras de código en una sola llamada.
- Clasificación de texto técnico además de código fuente.
- Ejecución en CPU sin necesidad de GPU.
- Cobertura amplia de lenguajes: desde Python, Rust, Go, JavaScript, TypeScript, C, C++, C#, Java, Kotlin, Swift, Ruby, PHP, hasta lenguajes de configuración y marcado como YAML, TOML, JSON, XML, HTML, CSS, Dockerfile, Makefile, HCL, Nix, SQL, T-SQL, GraphQL (no listado explícitamente), Solidity, Verilog, VHDL, Assembly, entre otros.
- No se mencionan capacidades de generación de texto, razonamiento, tool calling ni agentes; es un modelo exclusivamente de clasificación.

## Casos de uso

- Curación de datasets de código para entrenamiento de LLMs: el clasificador permite etiquetar y filtrar millones de archivos de código por lenguaje antes de construir corpus de preentrenamiento, evitando mezclar lenguajes no deseados o detectar desequilibrios de cobertura.
- Enrutamiento de archivos en herramientas de análisis estático: en un linter o analizador multi-lenguaje, el modelo identifica el lenguaje de cada fragmento para seleccionar el parser y las reglas adecuadas, funcionando en CPU sin coste de GPU.
- Detección de código en repositorios mixtos: al indexar un repositorio con archivos sin extensión o con extensiones ambiguas, el modelo asigna un lenguaje probable a cada fragmento, facilitando la búsqueda y el etiquetado.
- Filtrado de datos en pipelines de CI/CD: antes de ejecutar pruebas o análisis de seguridad, el modelo puede clasificar los cambios y dirigirlos al conjunto de herramientas correspondiente según el lenguaje detectado.
- Análisis de código en entornos con recursos limitados: al ser CPU-friendly, puede desplegarse en portátiles, contenedores pequeños o funciones serverless donde no hay GPU disponible.
- Clasificación de documentación técnica y snippets en foros: el modelo distingue entre código real y texto técnico, y asigna lenguaje a fragmentos extraídos de issues, wikis o preguntas de Stack Overflow.
- Construcción de índices de búsqueda por lenguaje: en un motor de búsqueda de código, el clasificador permite filtrar resultados por lenguaje de programación de forma previa a la búsqueda semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 518 millones de parámetros en fp32, el peso bruto ronda los 2,1 GB, coherente con el tamaño del repositorio; en fp16 sería aproximadamente 1 GB, pero no se confirma cuantización disponible.
- GPU recomendadas: no disponible. El modelo está diseñado explícitamente para ejecución en CPU.
- Cabe en consumer GPU: previsiblemente sí por tamaño (518 M de parámetros), aunque no se documenta soporte de cuantización ni requisitos específicos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la librería `luxical>=2.0.0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card lo describe como "fast CPU-friendly", sin cifras concretas.
- Requisitos de entorno: CPython 3.11–3.13 en macOS o Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DatologyAI/luxical-two-code-langid | 518 M | no disponible | Clasificación de lenguaje de programación (100 + others) | Apache 2.0 | Hugging Face |
| DatologyAI/luxical-two | no disponible | no disponible | Modelo base del que deriva el clasificador | no disponible | Hugging Face |
| Alternativas de clasificación de lenguaje | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría con datos verificables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un modelo de clasificación, el riesgo se manifiesta como clasificaciones erróneas en fragmentos ambiguos, muy cortos o con sintaxis compartida entre lenguajes (por ejemplo, C y C++).
- Limitaciones de contexto: no se especifica la longitud máxima de entrada; fragmentos muy largos podrían truncarse.
- Limitaciones de idioma: el modelo clasifica lenguajes de programación, no idiomas naturales; los campos de idiomas naturales aparecen como "no disponibles".
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar los términos completos antes de producción.
- Caveats de producción: requiere `luxical>=2.0.0` y `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; solo está soportado en CPython 3.11–3.13 sobre macOS y Linux. La clase `others` actúa como catch-all y puede absorber lenguajes no cubiertos, lo que conviene monitorizar.
- El modelo tiene muy pocas descargas (50) y likes (1) en el momento de la consulta, lo que sugiere un uso limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/DatologyAI/luxical-two-code-langid
- Modelo base: https://huggingface.co/DatologyAI/luxical-two
- Technical report (arXiv): https://arxiv.org/abs/2612.17639
- Blog post: https://www.datologyai.com/blog/luxical-two
- Repositorio GitHub: https://github.com/datologyai/luxical
