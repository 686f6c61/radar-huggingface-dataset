# Afanasy07/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un modelo especializado en compresión de contexto para agentes de programación, desarrollado por el usuario Afanasy07 sobre el modelo base ibm-granite/granite-4.0-h-micro de IBM. Su función concreta es tomar la sesión completa de un agente de código (hasta 120.000 tokens) y condensarla en un resumen estructurado de nueve encabezados fijos, que el agente utiliza como punto de partida para continuar el trabajo sin perder información crítica.

El modelo mantiene sin cambios la arquitectura del base: un transformer híbrido de tipo GraniteMoeHybrid con 3.191.396.096 parámetros en precisión bf16 y formato safetensors. El ajuste se realizó mediante supervisión fina con LoRA (rango 64, alpha 128) sobre las proyecciones de atención, las proyecciones de entrada de Mamba y las proyecciones MLP, en tres etapas, con posterior fusión en los pesos base.

Es relevante porque aborda un problema práctico de los agentes autónomos: la gestión del contexto en sesiones largas de depuración y desarrollo. En lugar de truncar o descartar información, el modelo produce un resumen compacto (típicamente 150-500 tokens) que preserva rutas de ficheros, nombres de funciones y tipos de error de forma literal, lo que permite mantener la coherencia del agente a lo largo de sesiones extensas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (transformer híbrido con atención y capas Mamba) |
| Parámetros totales | 3.191.396.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de sesión de entrada (según el nombre del modelo y la model card) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f088947be3aae039f4ad52837dfde), un diseño híbrido que combina capas de atención con capas Mamba. No se modifican la configuración, los nombres de tensores, las formas ni el recuento de parámetros del modelo original. El ajuste se aplicó mediante LoRA de rango 64 y alpha 128 sobre las proyecciones de atención, las proyecciones de entrada de Mamba y las proyecciones MLP, en tres etapas, y los adaptadores se fusionaron posteriormente en los pesos base.

Los datos de entrenamiento proceden del split de entrenamiento del dataset público microtensor-io/ctx-compress-3b-120k, ponderado hacia sesiones largas. La model card indica que cada objetivo de entrenamiento fue verificado contra su sesión correspondiente: cada ruta, nombre de fichero, error y llamada que aparece en el resumen existe realmente en la sesión, y el resumen enumera todos los hechos etiquetados. La salida es Markdown plano con nueve encabezados fijos en orden, de 150 a 500 tokens típicamente. Se recomienda decodificación greedy y la generación se detiene en el token de fin de texto.

## Capacidades

- Compresión de contexto: condensa sesiones de agente de hasta 120.000 tokens en un resumen estructurado de nueve encabezados.
- Preservación literal de rutas de ficheros, nombres de funciones y tipos de error tal como aparecen en la sesión.
- Resumen estructurado con secciones fijas: petición principal e intención, conceptos técnicos clave, ficheros y secciones de código, errores y correcciones, resolución de problemas, todos los mensajes del usuario, tareas pendientes, trabajo actual y siguiente paso.
- Generación de texto en inglés orientada a tareas de programación y conversacionales.
- Formato de prompt específico con etiquetas de rol de Granite y etiquetas session para el contenido de la sesión.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Compactación de sesiones de agentes de código: el modelo recibe la sesión completa de un agente de programación (hasta 120.000 tokens) y devuelve un resumen de 150-500 tokens con los nueve encabezados, permitiendo al agente continuar el trabajo sin exceder la ventana de contexto.
- Continuidad en depuración de larga duración: al preservar tipos de error y nombres de funciones literalmente, el resumen permite retomar una sesión de depuración tras una interrupción sin perder el hilo de los fallos encontrados y sus correcciones.
- Traspaso entre agentes o entre sesiones: el resumen estructurado sirve como estado serializado que un segundo agente o una nueva instancia puede consumir para continuar la tarea con el contexto mínimo necesario.
- Gestión de memoria en pipelines de CI/CD con agentes: integrado en un pipeline, el modelo puede compactar la traza de una sesión de agente que ha modificado varios ficheros, generando un registro conciso de cambios, errores y tareas pendientes para revisión posterior.
- Reducción de costes de inferencia en agentes autónomos: al sustituir el histórico completo por un resumen compacto, se reduce el número de tokens enviados al modelo principal en cada turno, disminuyendo el coste y la latencia de las llamadas subsiguientes.
- Auditoría de sesiones de desarrollo: el resumen con encabezados fijos (ficheros tocados, errores, mensajes del usuario, siguiente paso) puede emplearse como registro estructurado y legible de lo ocurrido en una sesión de agente, útil para revisión humana o para alimentar sistemas de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 3.191.396.096 parámetros en bf16, los pesos ocupan aproximadamente 6,4 GB; en cuantización de 8 bits rondaría los 3,2 GB y en 4 bits unos 1,6 GB, aunque estas estimaciones no están confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, el modelo en bf16 podría ejecutarse en GPU con al menos 8-10 GB de VRAM, pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? Probablemente sí en bf16 en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), y con cuantización en tarjetas de 4-6 GB, si bien no hay confirmación del autor.
- Opciones de despliegue: la model card menciona compatibilidad con transformers y endpoints_compatible. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3.191.396.096 | hasta 120.000 tokens de sesión | Apache-2.0 | Hugging Face | Especializado en compactación de sesiones de agente de código |
| ibm-granite/granite-4.0-h-micro (base) | no disponible en la información | no disponible | Apache-2.0 | Hugging Face | Modelo base sin ajuste de compactación |
| Otras alternativas de compresión de contexto | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado para inglés; su uso en castellano u otros idiomas no está soportado ni documentado.
- Está especializado exclusivamente en la tarea de compactación de sesiones de agente de código; no es un modelo de propósito general y su rendimiento en otras tareas no está documentado.
- El formato de prompt es específico: requiere la plantilla de chat de Granite con etiquetas de rol y el contenido de la sesión dentro de etiquetas session; un uso fuera de este formato puede degradar la calidad del resumen.
- La salida está restringida a nueve encabezados fijos en Markdown; no se adapta a otros formatos de resumen.
- No se documentan sesgos conocidos, pero al derivar de un modelo base puede heredar los sesgos de este.
- Riesgo de alucinación: aunque la model card afirma que los objetivos de entrenamiento fueron verificados contra sus sesiones, no se aportan métricas de fidelidad en producción ni evaluaciones independientes.
- No hay datos de benchmarks ni de rendimiento en producción, lo que dificulta evaluar su calidad frente a alternativas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Afanasy07/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
