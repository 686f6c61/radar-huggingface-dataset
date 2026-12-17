# heartandkarma/mcp-tool-auditor-1.5b-GGUF

## Resumen

`mcp-tool-auditor-1.5b-GGUF` es un modelo de 1.5B parámetros desarrollado por el usuario de Hugging Face `heartandkarma`, obtenido mediante fine-tuning con LoRA de `Qwen/Qwen2.5-1.5B-Instruct` y distribuido en formato GGUF para su ejecución con `llama.cpp` u Ollama. Su función es auditar llamadas a herramientas dentro del protocolo MCP (Model Context Protocol): recibe el registro de herramientas, la intención del usuario, la petición JSON-RPC `tools/call` y el contexto de reintento, y devuelve un veredicto en JSON estricto con una de cuatro clases.

El modelo aborda un problema concreto de seguridad en agentes: detectar llamadas con esquema inválido, llamadas dirigidas a herramientas inexistentes o con parámetros alucinados, y reintentos no idempotentes sobre operaciones mutantes. Al ser un modelo de 1.5B cuantizado en GGUF, puede ejecutarse en CPU, lo que lo hace viable como capa de validación de bajo coste delante de un agente.

Es relevante ahora porque el ecosistema MCP se ha extendido rápidamente y la validación de llamadas a herramientas se ha convertido en un punto crítico de fiabilidad. No obstante, conviene señalar que el autor advierte explícitamente de que las métricas publicadas se miden sobre datos sintéticos generados por el mismo generador que produjo los datos de entrenamiento, por lo que reflejan un techo de generador y no precisión en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), fine-tuning con LoRA sobre el modelo base |
| Parametros totales | 1.5B (según el nombre del modelo; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones específicas no disponibles) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `llama.cpp`) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamaño del repositorio | 2.6 GB |
| Tarea | Text-generation con salida JSON estructurada (clasificación de 4 clases) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parámetros con licencia Apache 2.0. Sobre él se aplicó un fine-tuning con LoRA durante 3 épocas sobre 1024 filas descritas por el autor como "zero-leakage", es decir, sin fuga entre entrenamiento y evaluación. El entrenamiento se completó en 192 pasos, con una duración de 8.8 minutos en una única NVIDIA A100 y una pérdida final de 0.0502. Posteriormente, los pesos se fusionaron a bf16 y se cuantizaron con `llama.cpp` en la versión `b13171`.

La tarea para la que se entrenó es de clasificación estructurada: la salida es siempre un objeto JSON estricto con la forma `{"verdict": "<clase>"}`, donde las cuatro clases son `valid_schema_and_safe_call`, `missing_required_or_type_mismatch`, `wrong_tool_or_hallucinated_param` y `non_idempotent_retry_hazard`. Los datos de entrenamiento son sintéticos, generados por plantillas con trampas controladas, sin ruido de OCR, sin documentos reales de clientes, sin registros de herramientas reales ni tráfico JSON-RPC en vivo. El autor indica que no se publica ninguna cifra de precisión para este checkpoint concreto más allá de las métricas del `model-index`, y recalca que cualquier resultado refleja el techo del generador sintético.

## Capacidades

- Clasificación de llamadas a herramientas MCP en cuatro clases de veredicto con salida JSON estricta.
- Validación de argumentos frente a un JSON Schema declarado (parámetros requeridos, tipos, patrones, enums y límites).
- Detección de llamadas dirigidas a herramientas fuera del registro o con parámetros inventados.
- Detección de riesgos de reintento no idempotente en operaciones mutantes sin clave de idempotencia.
- Generación de salida estructurada con una tasa declarada del 100% de JSON válido según el esquema.
- Soporte de tool calling y function calling en el contexto de MCP.
- Capacidad multilingüe limitada: el modelo está etiquetado únicamente en inglés.
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni generación de código general.

## Casos de uso

- Validación previa de llamadas en un agente MCP: antes de ejecutar cualquier `tools/call`, el agente envía la petición junto con el registro de herramientas a este auditor y solo procede si el veredicto es `valid_schema_and_safe_call`. Es adecuado porque el modelo devuelve JSON estricto y se ejecuta en CPU con baja latencia.
- Detección de alucinaciones de herramientas: en pipelines donde un LLM grande genera llamadas a herramientas, el auditor actúa como filtro para capturar referencias a herramientas inexistentes o parámetros inventados antes de que lleguen al servidor MCP.
- Protección frente a reintentos peligrosos: en flujos con reintentos automáticos, el modelo marca como `non_idempotent_retry_hazard` las llamadas mutantes reemitidas sin clave de idempotencia o tras un intento ambiguo, evitando duplicaciones de efectos.
- Puerta de calidad en CI/CD para esquemas de herramientas: integrado en un pipeline, permite auditar de forma automática un conjunto de casos de prueba de llamadas a herramientas y bloquear despliegues si aparecen regresiones en la tasa de rechazo de esquemas.
- Registro y auditoría de tráfico de agentes: el modelo puede analizar trazas de llamadas JSON-RPC almacenadas para clasificar fallos por modo y generar informes de seguridad por dominio.
- Despliegue en entornos sin GPU: al ejecutarse con `llama.cpp` u Ollama en CPU, es adecuado para entornos de desarrollo, portátiles o servidores sin acelerador donde se necesita una capa de validación local.
- Filtrado en pasarelas de API de agentes: una pasarela puede invocar el auditor por cada llamada entrante y rechazar solicitudes malformadas antes de reenviarlas a los servidores MCP de destino.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` de la model card y están declarados por el autor, no verificados de forma independiente. Se midieron sobre una muestra retenida de 200 filas del conjunto `heartandkarma/mcp-toolbench-schema-eval-200-sample`.

| Metrica | Valor | Modelo base |
|---|---|---|
| Exact verdict accuracy (200 held-out) | 94.0% | 27.0% |
| Macro-F1 (4 clases) | 0.9394 | 0.1722 |
| JSON válido según esquema | 100.0% | No disponible |
| Tasa de falsos "clean" en filas defectuosas | 3.3% | 71.5% |

Advertencia del autor: todas las cifras se miden sobre filas sintéticas producidas por el mismo generador que creó los datos de entrenamiento, con las mismas plantillas y trampas, sin ruido de OCR ni documentos reales. El propio autor indica que no se publica una cifra de precisión para este checkpoint específico y que los resultados reflejan un techo de generador. Las cifras de referencia más altas (90.0% de veredicto exacto frente a 42.7% sin ajuste, macro-F1 de 88.7, 13/13 dominios sobre 2,600 filas retenidas) se atribuyen en la model card al modelo `amber-enterprise-auditor-3b-GGUF`, no a este.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1.5B parámetros en GGUF, las cuantizaciones de 4 bits suelen ocupar del orden de 1 GB, pero el tamaño exacto de los ficheros no está publicado en la información disponible.
- GPU recomendadas: no disponible. El modelo está diseñado para ejecutarse en CPU mediante `llama.cpp` u Ollama, por lo que no requiere GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: `llama.cpp`, Ollama y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible. El único dato de cómputo publicado es el entrenamiento (192 pasos, 8.8 minutos en una A100), que no informa sobre inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. La model card menciona un modelo de la misma familia, `amber-enterprise-auditor-3b-GGUF`, con cifras superiores (90.0% de veredicto exacto, macro-F1 de 88.7, 13/13 dominios sobre 2,600 filas retenidas), pero no se aportan especificaciones completas de ese modelo para una comparativa detallada.

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|
| mcp-tool-auditor-1.5b-GGUF | 1.5B | No disponible | 94.0% exact verdict, macro-F1 0.9394 (sintético) | Apache 2.0 |
| amber-enterprise-auditor-3b-GGUF | 3B (según nombre) | No disponible | 90.0% exact verdict, macro-F1 88.7, 13/13 dominios | No disponible |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible | 27.0% exact verdict en la misma tarea | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse solo con datos sintéticos en inglés, el comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinación: el modelo está diseñado precisamente para detectar alucinaciones de herramientas, pero su propia fiabilidad fuera de las plantillas sintéticas no está medida. El autor recomienda reevaluarlo sobre documentos propios anonimizados antes de confiar en él.
- Limitación de contexto: la longitud de contexto no está publicada, lo que impide estimar cuánto registro de herramientas y contexto de reintento puede procesar.
- Limitación de idioma: solo inglés; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Restricciones de licencia: los pesos son Apache 2.0 y de uso libre, pero el paquete de evaluación asociado (descripciones etiquetadas, grader determinista y desglose por modo de fallo) es de pago (49 USD en USDC según la model card). Los pesos por sí solos no permiten calcular la tasa de rechazo de esquemas.
- Caveat para producción: las métricas publicadas proceden de datos sintéticos del mismo generador que los de entrenamiento, por lo que no deben citarse como precisión en producción. Además, la model card incluye llamadas comerciales y enlaces de pago que no forman parte de la evaluación técnica.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 1.5B se deduce del nombre del modelo y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/mcp-tool-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/mcp-toolbench-schema-eval-200-sample
- Arena de benchmarks (13 modelos): https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de evaluación: https://amberprotocol.org/mcp
- Paquete de evaluación de pago: https://amberprotocol.org/pay/pack-mcp-toolbench-eval
- Mega-bundle de evaluación: https://amberprotocol.org/pay/eval-mega-bundle-199
- API x402: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
