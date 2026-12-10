# dqkirby/byod-rag-assistant

## Resumen

BYOD RAG Assistant es un proyecto final de curso (CSIS 582) desarrollado por Drew Kirby que implementa un asistente de generación aumentada por recuperación (RAG) sobre documentos PDF propios. No se distribuye como un modelo de pesos entrenados, sino como un repositorio que contiene una aplicación Gradio completa, cuadernos de evaluación y la configuración para ejecutar localmente un pipeline RAG con dos modelos de código abierto: `sentence-transformers/all-MiniLM-L6-v2` para embeddings y `Qwen/Qwen3-4B` para generación. El problema que aborda es la respuesta con citas verificables: el sistema responde únicamente a partir de los pasajes recuperados e indica el nombre de fichero y la página de cada dato, y declara explícitamente cuando la respuesta no está en los documentos.

La relevancia del proyecto reside en su enfoque de privacidad y trazabilidad: todo el procesamiento ocurre en local, sin enviar documentos a APIs externas, y el diseño del prompt obliga al modelo a citar cada afirmación. El pipeline extrae texto página a página con `pypdf`, divide cada página en fragmentos de 500 caracteres con 50 de solapamiento, los vectoriza con MiniLM (384 dimensiones normalizadas) y recupera los tres fragmentos más similares por producto escalar. La generación usa Qwen3-4B en modo thinking, con etiquetas think que se eliminan antes de devolver la respuesta.

El repositorio incluye además una evaluación empírica con 10 preguntas sobre dos PDFs de curso (21 páginas, 83 fragmentos) que compara alternativas de embeddings y de modelo generador, lo que aporta datos concretos sobre recuperación, corrección y latencia en una GPU T4. Es, por tanto, una referencia útil para quien quiera montar un RAG local con citas exactas y presupuesto de hardware reducido, más que un modelo nuevo en sí mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline RAG: embeddings con transformer (MiniLM) + generación con transformer decoder (Qwen3-4B) |
| Parametros totales | No disponible como modelo único; el generador Qwen3-4B tiene aproximadamente 4.000 millones de parámetros; el embedder MiniLM aproximadamente 22 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el pipeline; depende de la ventana de Qwen3-4B |
| Tipos de cuantizacion | No disponible (la aplicación carga los modelos en precisión por defecto; no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | No disponible de forma explícita; los modelos subyacentes son multilingües en distinto grado |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene código y cuadernos; los pesos se descargan de los repositorios de MiniLM y Qwen3-4B) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: orquesta dos modelos preentrenados de terceros. La fase de recuperación usa `all-MiniLM-L6-v2`, un transformer encoder de 384 dimensiones que produce embeddings normalizados; la similitud se calcula por producto escalar entre la pregunta y cada fragmento. La fase de generación usa `Qwen/Qwen3-4B`, un transformer decoder de la familia Qwen3, ejecutado con modo thinking activado y con un límite de 2048 tokens nuevos. El prompt del sistema impone reglas estrictas: responder solo con los pasajes etiquetados, tratar las paráfrasis como relevantes, corregir premisas falsas y declarar ausencia de respuesta solo si ningún pasaje es relevante.

La innovación técnica del proyecto está en el formato de citación y en la evaluación iterativa del prompt. Cada fragmento se envuelve con su etiqueta `[filename, page N]` tanto antes como después del texto, lo que corrigió errores de atribución de página cuando una respuesta combinaba pasajes del mismo fichero. La evaluación documentada muestra la progresión: prompt base con aproximadamente 7/10 respuestas correctas, reescritura del system prompt hasta 9/10, y etiquetado bilateral de pasajes hasta 10/10. No se documentan datos de entrenamiento propios, RLHF ni DPO; el ajuste es exclusivamente de ingeniería de prompt y de pipeline.

## Capacidades

- Generación de respuestas extractivas con citas exactas de fichero y página.
- Recuperación semántica sobre índices de documentos PDF de tamaño moderado.
- Detección de preguntas cuya respuesta no está en los documentos, con rechazo explícito en lugar de invención.
- Manejo de preguntas parafraseadas y de preguntas que requieren combinar pasajes de varios ficheros.
- Corrección de premisas falsas cuando el prompt lo indica.
- Ejecución completamente local, sin dependencia de APIs externas.
- Interfaz de chat en Gradio con carga de PDFs y procesado por lotes.
- Modo thinking de Qwen3-4B con eliminación de las etiquetas think antes de mostrar la respuesta.
- No se documenta soporte de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Consulta de documentación interna: un equipo sube manuales y políticas en PDF y pregunta en lenguaje natural; el asistente responde citando fichero y página, lo que permite verificar cada afirmación contra el original.
- Estudio y repaso académico: el conjunto de evaluación del propio proyecto usa PDFs de curso; el sistema responde a preguntas directas y parafraseadas y señala la página exacta para ampliar.
- Auditoría de contratos y normativa: al exigir cita de página, el asistente facilita la revisión humana de cláusulas concretas sin tener que releer el documento completo.
- Asistencia en atención al cliente sobre bases de conocimiento: con documentos de producto en PDF, el asistente responde solo con lo documentado y evita respuestas inventadas sobre funcionalidades no descritas.
- Prototipado rápido de RAG en entornos con privacidad estricta: al ejecutarse en local con modelos abiertos, es adecuado para documentos que no pueden salir de la organización.
- Docencia y formación en RAG: el repositorio incluye cuadernos con el proceso paso a paso y una comparativa de modelos, útil para enseñar recuperación, prompting y evaluación con citas.
- Despliegue en GPU de gama baja: con Qwen3-4B y MiniLM cabe en una T4 gratuita de Colab, lo que permite demos y pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

Los datos disponibles son de la evaluación propia del proyecto (10 preguntas sobre 21 páginas y 83 fragmentos), no benchmarks estándar como MMLU o HumanEval.

| Modelo de embeddings | Aciertos de recuperación (de 8) | Tiempo de indexación |
|---|---|---|
| all-MiniLM-L6-v2 (91 MB) | 7 | 0,81 s |
| BAAI/bge-small-en-v1.5 (133 MB) | 6 | 0,27 s |
| Qwen/Qwen3-Embedding-0.6B (1,19 GB) | 7 | 4,09 s |

| Modelo generador (GPU T4) | Correctas (de 10) | Con cita (de 8) | Segundos de media |
|---|---|---|---|
| Qwen3-4B, thinking on | 10 | 8 | 24,4 |
| Qwen3-4B, thinking off | 9 | 6 | 5,3 |
| Qwen3-1.7B, thinking on | 7 | 4 | 24,1 |
| Qwen3-0.6B, thinking off | 7 | 0 | 1,2 |

| Ejecución | Cambio | Respuestas correctas |
|---|---|---|
| 1 | prompt base | aproximadamente 7/10 |
| 2 | reescritura del system prompt | 9/10 |
| 3 | etiqueta repetida tras cada pasaje | 10/10 |

## Requisitos de hardware

- VRAM estimada: Qwen3-4B en precisión por defecto requiere aproximadamente 8 GB de pesos, por lo que encaja en GPUs de 16 GB; MiniLM añade unos 90 MB.
- GPU recomendadas: NVIDIA T4 (16 GB) es suficiente y es la referencia documentada; A100 y H100 sobran para este tamaño; en RTX 4090 (24 GB) el modelo cabe con holgura.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y similares con 16 GB o más; en GPUs de 8 GB habría que recurrir a cuantización, no documentada en el repositorio.
- CPU: funciona, pero con thinking activado puede tardar varios minutos por respuesta según la model card.
- Opciones de despliegue: la aplicación usa Transformers y Gradio directamente; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en T4, 24,4 s de media por respuesta con thinking y 5,3 s sin thinking; la indexación de 83 fragmentos con MiniLM tarda 0,81 s.
- Almacenamiento: aproximadamente 8 GB para Qwen3-4B más 90 MB para MiniLM en la primera ejecución.

## Comparativa con modelos similares

| Proyecto | Enfoque | Modelo generador | Citas | Licencia | Ejecución local |
|---|---|---|---|---|---|
| BYOD RAG Assistant (este) | RAG con citas sobre PDFs propios | Qwen3-4B | Sí, fichero y página | MIT | Sí |
| RAG clásico con LangChain + Llama | Pipeline genérico recuperación-generación | Llama 3.x 8B | Opcional, según implementación | MIT (código) | Sí |
| Asistentes comerciales sobre documentos | Servicio gestionado | No disponible | Variable | Propietaria | No |

No se dispone de benchmarks estandarizados que permitan comparar este pipeline con alternativas en MMLU, HumanEval o GSM8K; la comparación disponible es la evaluación interna recogida en la sección anterior.

## Limitaciones y advertencias

- No es un modelo entrenado: es una aplicación y un pipeline; su rendimiento depende enteramente de MiniLM y Qwen3-4B.
- La evaluación se limita a 10 preguntas sobre 21 páginas de dos PDFs de curso; la generalización a corpus grandes o dominios técnicos no está demostrada.
- El chunking fijo de 500 caracteres con 50 de solapamiento puede fragmentar tablas, fórmulas o estructuras complejas y degradar la recuperación.
- La recuperación usa solo los tres mejores fragmentos, lo que puede omitir información relevante en documentos extensos o preguntas que requieren múltiples pasajes dispersos.
- El modo thinking multiplica la latencia (24,4 s frente a 5,3 s en T4) y en CPU puede tardar minutos por respuesta.
- Riesgo de alucinación residual: aunque el prompt obliga a citar, el modelo puede atribuir mal una página si los pasajes son ambiguos; el etiquetado bilateral mitiga pero no elimina el problema.
- La aplicación se lanza con `share=True`, lo que crea un enlace público temporal accesible por cualquiera que lo tenga mientras esté activa; para uso privado hay que cambiar a `demo.launch()`.
- No se documentan sesgos específicos ni cobertura de idiomas; el comportamiento multilingüe depende de los modelos subyacentes.
- La licencia MIT del repositorio no exime de cumplir las licencias de los modelos descargados (MiniLM y Qwen3-4B), que deben verificarse por separado.
- No hay soporte documentado de tool calling, agentes ni procesamiento de imágenes o audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dqkirby/byod-rag-assistant
- Modelo de embeddings: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo generador: https://huggingface.co/Qwen/Qwen3-4B
- Alternativa de embeddings evaluada: https://huggingface.co/BAAI/bge-small-en-v1.5
- Alternativa de embeddings evaluada: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
