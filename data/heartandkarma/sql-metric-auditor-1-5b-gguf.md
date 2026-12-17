# heartandkarma/sql-metric-auditor-1.5b-GGUF

## Resumen

sql-metric-auditor-1.5b es un modelo de 1.500 millones de parámetros ajustado con LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, especializado en auditar la corrección de métricas en consultas SQL. Su tarea es recibir el DDL del almacén de datos, la nota de granularidad de la métrica, la pregunta de negocio y una consulta candidata, y devolver un JSON estricto que identifica si la consulta es correcta o contiene un defecto. Se centra en dos fallos que distorsionan paneles de BI en producción: `join_fanout_double_count` (uniones a tablas hijas por debajo de la granularidad del hecho que multiplican filas y agregan de más) y `missing_required_scope_or_window_bug` (ausencia de filtro de inquilino o de ventana temporal).

El modelo se distribuye en formato GGUF para llama.cpp y Ollama, con cuantizaciones Q4_K_M (986 MB) y Q8_0 (1.647 MB), lo que permite ejecutarlo en CPU. El ajuste se realizó durante 3 épocas sobre 1.094 filas sintéticas sin fuga de datos, con 207 pasos de entrenamiento y una pérdida final de 0,1574. Es relevante porque aborda un problema de calidad de datos poco cubierto por modelos generalistas: consultas que se ejecutan sin error pero devuelven cifras incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct, ajuste LoRA) |
| Parametros totales | 1,5B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); pesos fusionados en bf16/f16 como referencia |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors no disponible en este repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros con licencia Apache-2.0, y se ajusta mediante LoRA durante 3 épocas sobre 1.094 filas sintéticas sin fuga de datos (verificado con ids y SHA-256 canónicos en `eval/provenance.json`). El entrenamiento constó de 207 pasos, 4,1 minutos en una NVIDIA A100, con pérdida final de 0,1574. Tras el ajuste, los pesos se fusionaron a bf16 y se cuantizaron a GGUF en Q4_K_M y Q8_0.

La tarea es de clasificación estructurada: el modelo emite JSON válido conforme al esquema `SQLMetricBench v1.0 audit-record schema` (JSON Schema 2020-12), indicando veredicto (pass/fail) y tipo de defecto en tres clases. El autor advierte explícitamente que los datos de entrenamiento son sintéticos y generados por el mismo generador que las filas de evaluación, por lo que las métricas reflejan un "techo de generador sintético" y no precisión en datos reales.

## Capacidades

- Auditoría de corrección de métricas SQL: detecta `join_fanout_double_count` y `missing_required_scope_or_window_bug`.
- Salida en JSON estricto conforme a un esquema publicado (100% de JSON válido según el autor).
- Clasificación de veredicto pass/fail y de tipo de defecto en 3 clases.
- Decisión de actuar o abstenerse (act/abstain) según la información proporcionada.
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Revisión previa de consultas en pipelines de BI: insertar el modelo como paso de validación antes de publicar una consulta en un panel; recibe DDL, nota de granularidad y consulta candidata, y devuelve JSON con veredicto y defecto, evitando que cifras infladas lleguen a producción.
- Control de calidad en analítica de producto: auditar consultas de métricas de negocio (ingresos, usuarios activos) para detectar uniones a tablas hijas por debajo de la granularidad del hecho que duplican filas.
- Verificación de filtros de inquilino y ventana temporal: comprobar que las consultas multi-inquilino incluyen el predicado de alcance y el rango de fechas solicitado antes de ejecutarlas.
- Puerta de CI/CD para modelos de datos: integrar el auditor en un flujo que valide consultas versionadas en un repositorio de analytics engineering, bloqueando fusiones que introduzcan defectos de métrica.
- Asistente de revisión para ingenieros de datos: ofrecer una segunda opinión estructurada sobre consultas propuestas por herramientas de text-to-SQL, con salida JSON fácil de parsear.
- Ejecución local en CPU: desplegar el modelo con llama.cpp u Ollama en estaciones de trabajo sin GPU para auditar consultas de forma privada, gracias a las cuantizaciones Q4_K_M (986 MB) y Q8_0 (1.647 MB).
- Evaluación de modelos text-to-SQL: usar el auditor como juez auxiliar para medir la corrección métrica de consultas generadas por otros sistemas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre SQLMetricBench held-out 200:

| Metrica | Modelo ajustado | Base Qwen2.5-1.5B-Instruct |
|---|---|---|
| Exact verdict accuracy (pass/fail) | 99,0% | 47,0% |
| Verdict macro-F1 | 0,9889 | 0,3652 |
| Defect-type accuracy (3-class) | 99,0% | 0,0% |
| Defect-type macro-F1 | 0,9899 | 0,0000 |
| Falso "pass" en consultas defectuosas | 1,5% | 29,5% |
| JSON válido según esquema | 100,0% | no disponible |

Nota del autor: todas las cifras se miden sobre filas sintéticas producidas por el mismo generador que las filas de entrenamiento, sin ruido OCR ni documentos reales; representan un techo de generador sintético, no precisión en el mundo real. No hay cifra de precisión publicada para este checkpoint concreto más allá de las anteriores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamaño de archivo, Q4_K_M ocupa 986 MB y Q8_0 1.647 MB, por lo que la inferencia cabe en memoria de CPU o en GPU consumer con 2-4 GB de VRAM.
- GPU recomendadas: no disponible; el autor indica ejecución en CPU mediante llama.cpp u Ollama. El entrenamiento se realizó en una NVIDIA A100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM (no confirmado por el autor).
- Opciones de despliegue: llama.cpp, Ollama; endpoints compatibles según etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponible.
- Fidelidad de cuantización: el repo incluye `eval/quant_fidelity.json` con la concordancia Q4_K_M frente a f16 fusionado, ejecutada con llama.cpp real (valores no incluidos en la información disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sql-metric-auditor-1.5b | 1,5B | no disponible | Auditoría de métricas SQL (JSON) | Apache-2.0 | GGUF en HF |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible | Generación de texto general | Apache-2.0 | HF |
| amber-enterprise-auditor-3b-GGUF | 3B (según nombre) | no disponible | Auditoría empresarial | no disponible | GGUF en HF |

El modelo base obtiene 47,0% de exact verdict accuracy frente al 99,0% del ajustado en la misma evaluación declarada por el autor. El modelo de 3B de la misma familia publica cifras de referencia (90,0% exact verdict, macro-F1 88,7) en su propia tarjeta, no en esta.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el entrenamiento es sintético y en inglés.
- Riesgo de alucinación: el autor advierte de un techo de generador sintético; las métricas no garantizan precisión en datos reales y deben re-evaluarse con datos propios desidentificados.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las filas etiquetadas de evaluación (SQLMetricBench) y el grader determinista se venden por separado (59 USD el paquete de 200 filas; 199-249 USD el bundle All-13), por lo que no se puede puntuar el modelo contra definiciones propias sin adquirirlos.
- Caveat de producción: el modelo solo cubre dos tipos de defecto (`join_fanout_double_count` y `missing_required_scope_or_window_bug`); no detecta otras clases de error SQL.
- Advertencia del autor: no hay cifra de precisión publicada para este checkpoint específico; los objetivos de entrenamiento son sintéticos.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/heartandkarma/sql-metric-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Arena de benchmarks: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- MCP: https://amberprotocol.org/mcp
- Tienda: https://amberprotocol.org/store
- Pago SQLMetricBench: https://amberprotocol.org/pay/pack-sql-metric-eval
- API x402: https://x402.amberprotocol.org
- Auditor T3: https://t3.amberprotocol.org
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/sql-metric-correctness-eval-200-sample
