# constructelligence/Keystone-AEC-35B-GGUF

## Resumen

Keystone-AEC-35B es un modelo de lenguaje de pesos abiertos especializado en arquitectura, ingeniería y construcción (AEC, por sus siglas en inglés), publicado por constructelligence bajo licencia Apache 2.0. Se distribuye en formato GGUF y deriva de Qwen/Qwen3.6-35B-A3B, un modelo MoE de 35B de parámetros totales y aproximadamente 3B activos, con capacidad de procesamiento multimodal imagen-texto. El objetivo del modelo es cubrir tareas de presupuestación, planificación de obra, control de costes, contratos, cálculos civiles y lectura de archivos técnicos (PDF, Excel, IFC y DXF) en entornos locales.

La propuesta diferencial es ejecutar todo en una sola máquina con aproximadamente 20 GB de VRAM o memoria unificada, sin depender de APIs en la nube, y con soporte para tool calling y MCP que permite al modelo escribir código Python para realizar los cálculos en lugar de estimarlos. Se distribuye en cuantizaciones GGUF para llama.cpp y Ollama, y añade un runtime específico ("Keystone runtime") que mejora el acceso a archivos.

El modelo se encuentra en estado de vista previa (v0.1) y su relevancia actual reside en que ofrece una alternativa local y auditable a modelos propietarios para flujos de trabajo AEC que manejan información sensible de proyectos (planos, mediciones, presupuestos y contratos) y requieren trazabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Qwen/Qwen3.6-35B-A3B |
| Parámetros totales | 34.660.610.688 (aproximadamente 34,7B) |
| Parámetros activos | No disponible de forma explícita; el modelo base Qwen3.6-35B-A3B indica aproximadamente 3B activos en su nomenclatura |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de lanzamiento con llama-server usa `-c 32768` |
| Tipos de cuantización | GGUF, con variantes mencionadas en la documentación como IQ4_XS y cuantizaciones generadas con imatrix |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo es una cuantización especializada del modelo base Qwen/Qwen3.6-35B-A3B, que emplea una arquitectura Mixture of Experts con 34,66B de parámetros totales. La variante `-A3B` del nombre base indica que solo se activan aproximadamente 3B de parámetros por token, lo que reduce el coste computacional comparado con un modelo denso de tamaño similar. La model card declara `pipeline_tag: image-text-to-text`, por lo que el modelo conserva la capacidad multimodal de entrada imagen-texto del base, útil para leer planos e imágenes de obra.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de RLHF o DPO. La documentación tampoco detalla si la cuantización se realizó con un proceso imatrix específico (aunque la etiqueta `imatrix` aparece entre las tags del repositorio). La principal innovación técnica declarada es el "Keystone runtime", un entorno de ejecución abierto que facilita el acceso a archivos PDF, Excel, IFC y DXF y que mejora los resultados frente a un bucle de herramientas estándar (95% frente a 81% en el conjunto de 84 tareas expertas declarado por el autor).

## Capacidades

- Generación de texto técnico especializado en construcción, arquitectura e ingeniería (estimación de costes, planificación, control de costes, análisis de retrasos).
- Procesamiento multimodal de imágenes y planos de planta (`image-text-to-text`).
- Lectura y análisis de archivos PDF, Excel, IFC y DXF mediante el runtime Keystone o las herramientas MCP.
- Soporte de tool calling y function calling, con integración MCP (Model Context Protocol) para clientes como Claude Desktop y Cursor.
- Capacidad de generar código Python para ejecutar cálculos de ingeniería (dimensionamiento de vigas, movimiento de tierras, ruta crítica de planificación) en lugar de estimarlos de forma textual.
- Razonamiento multi-paso y uso de agentes para tareas de consultoría técnica sobre documentos.
- Soporte monolingüe en inglés (no se declara soporte multilingüe).
- Capacidad conversacional (etiqueta `conversational`).
- Cálculos estructurales, mecánicos, eléctricos y civiles según la documentación del autor.

## Casos de uso

- **Auditoría de modelos BIM**: el modelo puede recibir un archivo IFC y responder consultas del tipo "¿qué puertas cortafuegos de la planta 2 no tienen clasificación de resistencia al fuego?". El proceso se beneficia del soporte nativo de lectura de IFC y de tool calling para filtrar elementos.
- **Mediciones (quantity takeoff) a partir de planos DXF**: a partir de un DXF, el modelo puede totalizar áreas de habitaciones por capa y nombre de estancia, una tarea repetitiva que el modelo resuelve leyendo atributos del archivo mediante herramientas.
- **Auditoría de presupuestos en Excel**: el modelo puede detectar líneas en las que el producto de cantidad por precio unitario no coincide con el total, lo que permite validar presupuestos antes de su aprobación.
- **Revisión de especificaciones y contratos en PDF**: identificación de cláusulas (por ejemplo, retenciones) y extracción del texto y número de página para citación, aprovechando la capacidad de lectura de PDF y de generación de respuestas con referencias.
- **Planificación y análisis de retrasos**: el modelo puede calcular la ruta crítica y el margen total (float) de actividades a partir de una tabla de programación, escribiendo el código Python que ejecuta el cálculo.
- **Control de costes y certificaciones de pago**: el modelo compara una certificación de subcontratista con el cuadro de precios, aplicando retenciones y validando importes.
- **Asistente técnico local para despachos de ingeniería**: al ejecutarse en local con GGUF (llama.cpp u Ollama), permite usar documentación sensible de proyectos sin enviarla a servicios en la nube, cumpliendo requisitos de confidencialidad.
- **Generación de scripts Python para cálculos de ingeniería civil**: por ejemplo, cálculo de volúmenes de desmonte y terraplén a partir de una malla de cotas puntuales, o dimensionamiento de viguetas de madera con comprobaciones normativas.

## Benchmarks y rendimiento

| Tarea | Conjunto de evaluación | Métrica | Resultado |
|---|---|---|---|
| Tareas expertas de construcción | ConstructBench expert, 84 tareas nuevas, con runtime Keystone | Accuracy (tareas resueltas) | 95,2% (80 de 84) |
| Tareas con archivos PDF, Excel, IFC y DXF | ConstructBench files, 48 tareas nuevas, con runtime Keystone | Accuracy (tareas resueltas) | 93,8% (45 de 48) |

Datos adicionales declarados en la model card (no verificados):

- 81% con un bucle de herramientas estándar (frente al 95% con runtime Keystone) sobre las 84 tareas expertas.
- 80 de 84 frente a 69 de 84 frente a Flywheel, otro modelo abierto de construcción construido sobre la misma base, ambos con el runtime Keystone.
- 78 de 84 (93%) sobre un conjunto antiguo de 84 tareas, frente a 98% de DeepSeek Flash y 100% de Claude Haiku 5.5 en las mismas tareas.
- En tareas de archivo, 45 de 48 en tareas nuevas; 34 de 48 en tareas anteriores antes de la corrección de acceso a archivos del runtime; 7 de 48 para un modelo de 4B en esas mismas tareas.

## Requisitos de hardware

- **VRAM o memoria unificada estimada**: aproximadamente 20 GB según el propio autor, en cuantizaciones de 4 bits (por ejemplo, IQ4_XS). El repositorio completo ocupa 18,6 GB en disco, repartido entre las distintas cuantizaciones GGUF.
- **GPU recomendadas**: no se han publicado GPU específicas probadas por el autor. Por tamaño, una GPU con 24 GB de VRAM (RTX 4090, RTX A5000) o superior (A6000, A100 40/80 GB, H100) permite la ejecución completa con contexto extendido.
- **¿Cabe en GPU de consumo?** Sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) si se emplea una cuantización de 4 bits y un contexto moderado. En tarjetas con menos VRAM requeriría reducir contexto o descargar parcialmente capas a CPU mediante llama.cpp.
- **Memoria unificada**: equipos Apple Silicon con 32 GB o más de memoria unificada podrían ejecutarlo, según la referencia del autor a "unified memory".
- **Opciones de despliegue**: llama.cpp (`llama-server -hf constructelligence/Keystone-AEC-35B-GGUF:IQ4_XS --jinja -c 32768`) y Ollama (`ollama run hf.co/constructelligence/Keystone-AEC-35B-GGUF:IQ4_XS`). Ollama ejecuta el modelo sin el runtime Keystone, por lo que se pierden las mejoras de acceso a archivos.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone-AEC-35B-GGUF | 34,66B (MoE) | No disponible (ejemplo con 32.768) | 80/84 en ConstructBench expert con runtime Keystone | Apache 2.0 | Hugging Face (GGUF) |
| Flywheel | No disponible | No disponible | 69/84 en ConstructBench expert con runtime Keystone | No disponible | Modelo abierto según la model card |
| DeepSeek Flash | No disponible | No disponible | 98% en un conjunto antiguo de 84 tareas | No disponible (cerrado) | Servicio en la nube |
| Claude Haiku 5.5 | No disponible | No disponible | 100% en un conjunto antiguo de 84 tareas | No disponible (cerrado) | Servicio en la nube |

## Limitaciones y advertencias

- **Estado v0.1 preview**: el propio autor califica la versión como vista previa, por lo que pueden existir cambios de comportamiento o de formato entre versiones.
- **Solo inglés**: el modelo declara únicamente el idioma inglés; no hay soporte declarado para castellano ni otros idiomas.
- **Sin verificación independiente**: los resultados de benchmarks están declarados por el autor con el campo `verified: false`.
- **Dependencia del runtime**: los resultados de acceso a archivos (PDF, Excel, IFC, DXF) requieren el runtime Keystone o las herramientas MCP. Con Ollama u otros clientes sin esse soporte, el rendimiento en tareas de archivo puede caer significativamente.
- **Riesgo de alucinación**: aunque el modelo genera código Python para realizar cálculos, en modo conversacional sin herramienta puede producir cifras o citas de normativa incorrectas, especialmente en contextos técnicos con normativas específicas.
- **Limitaciones de ámbito**: el autor declara que la calidad de diseño arquitectónico y el cumplimiento de códigos de construcción no se han probado; solo se han probado tareas de archivo IFC y DXF en arquitectura.
- **Cuestiones de licencia**: Apache 2.0 permite uso comercial, pero el usuario debe revisar si el modelo base Qwen/Qwen3.6-35B-A3B impone condiciones adicionales (no detalladas en la información disponible).
- **Hardware**: la ejecución requiere aproximadamente 20 GB de VRAM o memoria unificada, lo que excluye GPU de consumo con menos de 24 GB si se desea el contexto completo.
- **Multimodalidad**: la model card declara `image-text-to-text`, pero no se documentan los benchmarks de visión ni el formato de imagen soportado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Resultados públicos y transcripciones: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/results/README.md
- Herramientas MCP para archivos: https://github.com/constructelligence-lab/keystone-aec-mcp
- Conjunto de evaluación ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Sitio web del autor: https://constructelligence.co/keystone/?utm_source=huggingface&utm_medium=model_card&utm_campaign=keystone
- Modelo relacionado Keystone AEC 27B: https://huggingface.co/constructelligence/Keystone-AEC-27B-GGUF
- Documentación del runtime Keystone: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/blob/main/runtime/README.md
- Imagen social del modelo: https://huggingface.co/constructelligence/Keystone-AEC-35B-GGUF/resolve/main/assets/social.png
