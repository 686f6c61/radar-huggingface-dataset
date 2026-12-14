# ashwinhegde19/qwen3.5-4b-sob-extract-v1

## Resumen

qwen3.5-4b-sob-extract-v1 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por ashwinhegde19, especializado en extracción de información estructurada. El modelo recibe un contexto largo, una pregunta y un JSON Schema, y devuelve un objeto JSON que sigue estrictamente ese esquema, con valores extraídos únicamente del contexto proporcionado. Está entrenado y evaluado sobre el Structured Output Benchmark (SOB) de InterfazeAI.

La arquitectura subyacente es un transformer decoder-only híbrido con Gated DeltaNet, de aproximadamente 4.2B parámetros en bf16, heredando la ventana de contexto de 262K tokens del modelo base. El ajuste se realizó con SFT sobre adaptadores LoRA de rango 64, posteriormente fusionados en los pesos base. El modo de razonamiento (thinking) está desactivado por defecto en la plantilla de chat.

Su relevancia radica en que aborda un problema concreto de producción: convertir documentos, transcripciones u OCR en JSON conforme a esquema con alta fiabilidad estructural. En la prueba oficial de SOB (5.000 registros) obtiene una precisión de valor de 0,855 ponderada por dificultad y una tasa de JSON válido de 0,998, lo que lo hace adecuado para pipelines de extracción donde el fallo de formato es costoso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal híbrido (Gated DeltaNet), solo texto |
| Parámetros totales | ~4,2B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K tokens (heredada del base); entrenamiento con ejemplos de hasta ~32K tokens |
| Tipos de cuantización | No disponible (pesos publicados en bf16; no se documentan otras cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado en bf16); adaptador LoRA en `lora_adapter/checkpoint-1226/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un LM causal decoder-only con arquitectura híbrida Gated DeltaNet, de unos 4,2B parámetros en bf16 y contexto nativo de 262K tokens. Sobre esa base se aplicó un ajuste supervisado (SFT) con LoRA de rango 64, cuyos pesos se fusionaron posteriormente en el modelo base para producir un checkpoint bf16 listo para servir con vLLM o Transformers.

Todos los datos de entrenamiento provienen del dataset interfaze-ai/sob (Structured Output Benchmark). El formato de prompt es fijo: un system prompt que impone reglas estrictas (solo JSON, sin markdown, sin texto adicional, campos requeridos obligatorios, `null` cuando el contexto no contiene la respuesta), seguido del contexto, la pregunta y el esquema. Los ejemplos de entrenamiento alcanzan hasta ~32K tokens. El autor documenta una corrección del 8 de diciembre de 2026: 13 de los 5.000 registros de test y 35 de los 500 de validación aparecían también en entrenamiento por solapamiento entre splits de SOB; sin ellos, la precisión de valor en test es 0,854 en lugar de 0,855. No se documenta uso de RLHF ni DPO.

## Capacidades

- Extracción de valores desde texto largo (documentos, salida de OCR, transcripciones) hacia JSON conforme a un JSON Schema proporcionado por el llamante.
- Generación de JSON estrictamente válido: 0,998 de tasa de paso JSON y 0,998 de seguridad de tipos en la prueba oficial de SOB.
- Cobertura de estructura y recall de rutas del esquema del 0,991, es decir, respeta las claves definidas y rellena los campos requeridos.
- Fidelidad al contexto del 0,901: las respuestas se extraen del contexto y se devuelve `null` cuando el dato no está presente.
- Manejo de contexto largo: ventana de 262K tokens, con entrenamiento sobre ejemplos de hasta ~32K tokens.
- Modo thinking desactivado por defecto (`enable_thinking=false` en la plantilla de chat salvo que se active explícitamente).
- No está ajustado para chat abierto, razonamiento general ni generación de código.

## Casos de uso

- Extracción de campos de contratos y facturas: se envía el texto completo del documento junto con un esquema de campos (partes, fechas, importes, condiciones) y el modelo devuelve JSON listo para persistir, aprovechando su contexto de 262K tokens para documentos extensos.
- Procesamiento de salida de OCR: se alimenta el texto reconocido de digitalizaciones y se obtiene JSON estructurado conforme a esquema, con `null` en los campos que el OCR no haya capturado, lo que evita valores inventados en el pipeline.
- Enriquecimiento de transcripciones: a partir de transcripciones de llamadas o reuniones, extraer entidades, acuerdos y acciones en un esquema fijo para su carga en CRM o sistemas de tickets.
- Normalización de datos hacia bases de datos relacionales: usar el modelo como paso de conversión de texto libre a registros JSON con tipos seguros (0,998 de type safety), reduciendo errores de validación aguas abajo.
- Pipelines de ingesta documental por lotes: servir el modelo con vLLM detrás de una API compatible con OpenAI y procesar volúmenes altos con temperatura 0 para extracción determinista.
- Extracción condicionada por esquema variable: como el esquema se pasa en el prompt, un mismo despliegue puede servir distintos dominios (financiero, legal, logístico) sin reentrenar, cambiando únicamente el JSON Schema de la petición.
- Auditoría de fidelidad: en flujos donde es crítico que los datos provengan del documento, la métrica de fidelidad de 0,901 y la política de `null` permiten construir verificaciones de que cada valor extraído aparece en el contexto.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre SOB (Structured Output Benchmark), split de test de texto con 5.000 registros, ejecutados con el runner oficial de InterfazeAI/sob y `evaluate.py` (commit da785a8). Todas las métricas están ponderadas por dificultad y no verificadas de forma independiente.

| Métrica | Valor |
|---|---|
| Overall (solo texto, ponderado) | 0,899 |
| Precisión de valor (ponderada) | 0,855 |
| Fidelidad (ponderada) | 0,901 |
| Tasa de paso JSON (ponderada) | 0,998 |
| Recall de rutas (ponderado) | 0,991 |
| Cobertura de estructura (ponderada) | 0,991 |
| Seguridad de tipos (ponderada) | 0,998 |
| Tasa de respuesta perfecta (ponderada) | 0,561 |

Corrección del autor (8 de diciembre de 2026): tras eliminar 13 registros de test con solapamiento con entrenamiento, la precisión de valor en test queda en 0,854. La comparación en validación se realizó sobre 465 registros limpios de los 500 originales. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- El modelo se publica en bf16 con ~4,2B parámetros; el repositorio ocupa 10,0 GB. La VRAM de inferencia debe calcularse a partir del tamaño real de los pesos, no del recuento de parámetros sin verificar.
- En bf16, los pesos de un modelo de ~4,2B rondan los 8-9 GB; con overhead de KV cache para contextos largos, se recomienda al menos 16-24 GB de VRAM para ventanas moderadas y GPUs de 40-80 GB (A100, H100) para explotar contextos de decenas de miles de tokens.
- Cabe en GPUs de consumo como RTX 4090 (24 GB) en bf16 para contextos moderados; para contextos muy largos conviene cuantización o GPUs con más memoria.
- Despliegue recomendado: vLLM versión 0.34 o superior con Transformers 5.x, por ejemplo `vllm serve ashwinhegde19/qwen3.5-4b-sob-extract-v1 --max-model-len 65536`. El autor advierte de problemas con versiones anteriores.
- La API es compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integración con clientes existentes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados comparativos con otros modelos en la información proporcionada. La model card no incluye comparaciones frente a alternativas de extracción estructurada, y los benchmarks publicados corresponden únicamente a este modelo sobre SOB.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento en SOB |
|---|---|---|---|---|---|
| qwen3.5-4b-sob-extract-v1 | ~4,2B | 262K | Apache-2.0 | Hugging Face | 0,855 precisión de valor; 0,998 JSON pass |
| Qwen/Qwen3.5-4B (base) | ~4,2B | 262K | Apache-2.0 | Hugging Face | No disponible |
| Alternativas de extracción estructurada | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado.
- No es un modelo de chat general: no está ajustado para conversación abierta, razonamiento ni generación de código; usarlo fuera del formato SOB (system prompt fijo, contexto, pregunta y esquema) puede degradar gravemente los resultados.
- Dependencia del formato de prompt: el rendimiento reportado se obtuvo con el system prompt y la estructura exactos de SOB; desviarse de ese formato no garantiza las métricas publicadas.
- Riesgo de alucinación: aunque la fidelidad es alta (0,901) y se instruye devolver `null` ante datos ausentes, un 9,9% de los casos no alcanza fidelidad plena; la tasa de respuesta perfecta es solo 0,561, por lo que conviene validar la salida contra el esquema y el contexto en producción.
- Solapamiento en la evaluación: el autor corrige que 13 registros de test y 35 de validación estaban también en entrenamiento; las cifras corregidas son ligeramente inferiores (0,854 de precisión de valor en test).
- Métricas no verificadas: todos los resultados del model-index están marcados como `verified: false` y proceden del propio autor.
- Compatibilidad de versiones: requiere vLLM 0.34 o superior y Transformers 5.x; versiones anteriores pueden fallar.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El recuento de parámetros del Hub está sin verificar; no debe usarse para dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/qwen3.5-4b-sob-extract-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Repositorio de entrenamiento y evaluación: https://github.com/Ashwinhegde19/qwen3.5-4b-sob-extract
- Runner y evaluación oficiales de SOB: https://github.com/InterfazeAI/sob
