# goldtigergoldtiger92/mt_slm_ctx_compress-3b-120k

## Resumen

`mt_slm_ctx_compress-3b-120k` es un modelo especializado publicado por el usuario de Hugging Face goldtigergoldtiger92 para el arena `ctx_compress-3b-120k` de Microtensor. Se trata de un derivado de `ibm-granite/granite-4.0-h-micro` que ha sido podado estructuralmente hasta 1.996.019.456 parámetros (por debajo de los 3B que sugiere su nombre comercial) y posteriormente afinado de forma completa. Su tarea concreta es leer la sesión completa de un agente de programación, de hasta 120.000 tokens representados canónicamente dentro de etiquetas `session`, y producir un resumen de compactación estructurado en nueve secciones que respete un presupuesto de tokens.

El modelo hereda la arquitectura híbrida GraniteMoE del modelo base de IBM, aunque el autor no detalla en la model card cuántos parámetros permanecen activos tras la poda ni cómo afecta esta al enrutamiento del MoE. La poda se aplicó sobre la MLP compartida (de 8192 a 3328 unidades), mientras que la atención de la capa 5 se mantiene intacta como mecanismo de procedencia. El resultado es un checkpoint de aproximadamente 4,0 GB en safetensors, orientado a ejecución en entornos con recursos limitados.

La relevancia de este modelo es acotada pero específica: cubre un nicho creciente, la compactación de contexto en agentes de código de larga duración, donde el coste de tokens y la degradación de la ventana de contexto son problemas operativos reales. No obstante, se distribuye bajo una licencia propia (`microtensor-submission`) vinculada a los términos de Microtensor, lo que limita su uso comercial directo sin revisión legal. El número de descargas (20) y la ausencia de likes indican que es un artefacto de competición o experimento, no un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoE híbrida (heredada de granite-4.0-h-micro), con MLP compartida podada de 8192 a 3328 |
| Parametros totales | 1.996.019.456 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens de entrada (sesión de agente); salida limitada a 3.072 tokens nuevos |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (licencia `other`, enlazada a los términos de Microtensor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-h-micro`, un transformer híbrido con mezcla de expertos de IBM. Sobre esa base, el autor aplica una poda estructural que reduce la MLP compartida de 8192 a 3328 unidades, dejando el checkpoint final en 1.996.019.456 parámetros. La atención de la capa 5 se preserva sin cambios explícitamente como marcador de procedencia. La model card no especifica el número de capas, la dimensión oculta restante, el número de expertos ni los parámetros activos por token tras la poda, por lo que estos datos deben considerarse no disponibles.

El entrenamiento consistió en un afinado completo (full fine-tuning) sobre la plantilla de prompt del arena, con decodificación greedy, un máximo de 3.072 tokens nuevos y parada en `<|end_of_text|>`. El autor documenta la secuencia de revisiones (stage5 → stage7 → round1 → round2) y remite a `training/recipe.json`, `training/data/sources.json` y `training/runs/*/metrics.jsonl` para los detalles de datos y métricas. No se indica el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se mencionan innovaciones como decodificación especulativa o atención lineal más allá de lo que aporte la arquitectura base de Granite.

## Capacidades

- Compactación de sesiones de agente: lee una sesión de hasta 120.000 tokens en renderizado canónico dentro de etiquetas `session` y genera un resumen de compactación con nueve encabezados predefinidos.
- Respeto de presupuesto de tokens: la generación está acotada a 3.072 tokens nuevos y termina en `<|end_of_text|>`, lo que encaja con pipelines que necesitan resúmenes acotados.
- Procesamiento de contexto largo: la ventana de 120.000 tokens permite cubrir sesiones de programación extensas sin truncar el historial.
- Generación de texto estructurado: el formato de nueve encabezados implica capacidad de seguir plantillas de salida rígidas.
- Razonamiento sobre trazas de código y herramientas: al operar sobre sesiones de agentes de código, el modelo debe interpretar llamadas a herramientas, resultados y errores, aunque no se documenta soporte nativo de tool calling.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Compactación de contexto en agentes de código de larga duración: el modelo recibe la sesión completa (hasta 120.000 tokens) y devuelve un resumen de nueve secciones que el orquestador puede insertar como memoria comprimida en la siguiente iteración, reduciendo el coste por token y evitando el desbordamiento de la ventana.
- Memoria persistente entre sesiones de un asistente de programación: al cerrar una sesión, el resumen generado puede almacenarse como estado inicial de la siguiente, preservando decisiones de diseño, errores conocidos y tareas pendientes.
- Reducción de costes en pipelines de CI/CD con agentes: integrar el modelo como paso previo a la llamada a un LLM mayor permite enviar solo el resumen compactado, disminuyendo el gasto en tokens de entrada en flujos de revisión de código automatizada.
- Auditoría y trazabilidad de sesiones de agentes: el formato de nueve encabezados facilita extraer de forma consistente qué se hizo, qué falló y qué quedó pendiente, lo que simplifica la revisión posterior por parte de ingenieros.
- Entrenamiento de modelos de compactación: al ser un checkpoint afinado sobre un arena concreta, sirve como referencia o baseline para experimentos de destilación y poda en tareas de resumen de contexto.
- Despliegue en entornos con VRAM limitada: con menos de 2.000 millones de parámetros y 4,0 GB en safetensors, puede ejecutarse en GPUs de consumo para tareas de resumen por lotes, siempre que se valide la calidad del resumen en el dominio propio.
- Generación de resúmenes técnicos estructurados en documentación interna: el esquema de nueve encabezados puede reutilizarse para actas de incidentes o post-mortems de sesiones de depuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `training/runs/*/metrics.jsonl` para métricas de entrenamiento, pero no se incluyen valores de MMLU, HumanEval, GSM8K ni de evaluaciones específicas del arena `ctx_compress-3b-120k`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4 GB solo para pesos, más overhead de activaciones y caché KV para contextos de hasta 120.000 tokens, que puede elevar el consumo muy por encima de los 8-12 GB según la implementación.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1-1,5 GB, aunque no se distribuyen pesos cuantizados oficialmente y habría que generarlos.
- GPU recomendadas: para contexto completo de 120.000 tokens se recomienda A100 40/80 GB o H100; para contextos reducidos o resúmenes por fragmentos, una RTX 4090 (24 GB) es suficiente.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y, con cuantización, en GPUs de 8-12 GB, siempre que se limite la longitud de contexto efectiva.
- Opciones de despliegue: transformers con safetensors; vLLM y TGI si la arquitectura GraniteMoE podada es compatible con sus kernels; llama.cpp u Ollama requerirían conversión a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles. La decodificación greedy y el límite de 3.072 tokens nuevos acotan la latencia de salida, pero el coste dominante será el prefill de hasta 120.000 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mt_slm_ctx_compress-3b-120k` | 1.996.019.456 | 120.000 tokens de entrada | Compactación de sesiones de agente | `microtensor-submission` | Hugging Face, 20 descargas |
| `ibm-granite/granite-4.0-h-micro` (base) | no disponible en la información | no disponible | Propósito general | licencia de IBM (no detallada aquí) | Hugging Face, ampliamente disponible |
| Alternativas específicas de compactación de contexto | no disponible | no disponible | Compactación de contexto | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está afinado para el arena `ctx_compress-3b-120k` y su plantilla de prompt; fuera de ese formato de sesión y de los nueve encabezados, el rendimiento puede degradarse de forma significativa.
- Licencia restrictiva: `microtensor-submission` remite a los términos de Microtensor; es imprescindible revisar las condiciones antes de cualquier uso comercial o redistribución.
- Idiomas no declarados: no hay información sobre el soporte multilingüe, por lo que no debe asumirse un buen comportamiento en castellano u otros idiomas sin evaluación previa.
- Riesgo de alucinación en resúmenes: al comprimir sesiones largas, el modelo puede omitir pasos, inventar resultados de herramientas o atribuir acciones incorrectas; conviene validar los resúmenes en flujos críticos.
- Contexto de 120.000 tokens con coste de prefill elevado: la ventana es amplia, pero procesar entradas de ese tamaño incrementa la latencia y la memoria necesaria, especialmente sin kernels optimizados.
- Sin parámetros activos documentados: al ser un MoE podado, no se conoce el coste computacional real por token ni si la poda afectó al equilibrio de expertos.
- Artefacto de competición: con 20 descargas, 0 likes y sin pipeline declarado, no hay evidencia de validación independiente ni de robustez en producción.
- Cuantizaciones no publicadas: no se ofrecen versiones GGUF, AWQ o GPTQ, lo que obliga a generarlas y validarlas por cuenta propia.
- Fecha de creación futura en los metadatos (2026-12-02): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goldtigergoldtiger92/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
