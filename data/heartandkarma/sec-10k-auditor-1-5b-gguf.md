# heartandkarma/sec-10k-auditor-1.5b-GGUF

## Resumen

sec-10k-auditor-1.5b es un modelo de 1.500 millones de parámetros derivado de Qwen/Qwen2.5-1.5B-Instruct mediante ajuste fino con LoRA durante 3 épocas sobre 1.010 filas sintéticas sin fuga de datos. Lo publica el usuario heartandkarma y su propósito es auditar extracciones numéricas de extractos de informes financieros SEC (formularios 10-K y 10-Q): recibe un fragmento del documento, un número candidato extraído y una pregunta de auditoría, y devuelve una clasificación en JSON estricto entre cuatro veredictos (exact_grounded, unit_scale_error, unsupported_hallucination y footnote_qualification_omitted).

Su relevancia radica en que aborda un problema concreto de alucinación numérica en pipelines financieros con un modelo pequeño que se ejecuta íntegramente en CPU mediante llama.cpp u Ollama, con dos cuantizaciones publicadas (Q4_K_M y Q8_0). El autor declara una precisión de veredicto exacto del 82,5% y un macro-F1 de 0,8281 sobre 200 filas reservadas, si bien advierte explícitamente que todos los datos de evaluación son sintéticos y proceden del mismo generador que los datos de entrenamiento, por lo que las cifras reflejan un techo de generador sintético y no precisión en documentos reales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct, ajuste fino LoRA) |
| Parámetros totales | 1,5 B (según el nombre del modelo; el recuento de parámetros de la tarjeta no está verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación se realizó con 4.096 tokens de contexto; el ejemplo de llama.cpp usa -c 4096) |
| Tipos de cuantización | Q4_K_M y Q8_0 (formato GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se fusionó a bf16 antes de cuantizar |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5B parámetros con licencia Apache-2.0. Sobre él se aplicó un ajuste fino con LoRA durante 3 épocas sobre 1.010 filas sintéticas con prueba de cero fuga (ids y SHA-256 canónicos incluidos en el repositorio), en 192 pasos de entrenamiento que consumieron 5,0 minutos en una NVIDIA A100, con una pérdida final de 0,1343. Posteriormente, los pesos se fusionaron a bf16 y se cuantizaron a GGUF en dos variantes.

La tarea de entrenamiento es de clasificación estructurada: dado un extracto sintético de 10-K/10-Q, una extracción numérica candidata y una pregunta de auditoría, el modelo debe emitir un veredicto entre cuatro clases en JSON estricto, con una tasa de JSON válido según esquema del 100,0% en el conjunto reservado. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de auditoría numérica en cuatro clases: exact_grounded, unit_scale_error, unsupported_hallucination y footnote_qualification_omitted.
- Salida en JSON estricto conforme al esquema FilingAuditBench v1.0 (JSON Schema 2020-12), con tasa declarada del 100,0% de validez en el conjunto de evaluación.
- Detección de errores de escala de unidades (por ejemplo, miles frente a millones) y de cualificaciones de nota al pie omitidas.
- Detección de números no respaldados por el texto fuente (alucinación numérica).
- Generación de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct.
- Ejecución en CPU mediante llama.cpp y Ollama, sin necesidad de GPU.
- Capacidad multilingüe: únicamente inglés, según la tarjeta del modelo.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Auditoría de pipelines de extracción financiera: antes de publicar cifras extraídas de formularios SEC en un sistema contable, el modelo clasifica cada número candidato y marca los que presentan error de escala o carecen de respaldo textual, lo que permite filtrar automáticamente las extracciones dudosas.
- Validación de reconciliaciones bancarias: el modelo puede revisar pares de importes y detectar discrepancias de escala (por ejemplo, céntimos frente a euros) en extractos sintéticos o preprocesados, tal como muestra el preset de reconciliación de extractos bancarios de la demo pública.
- Control de facturación en facturas y recibos: la demo incluye presets de sobrefacturación en facturas y de brecha de impuestos en recibos, escenarios en los que el modelo señala importes no respaldados por el documento.
- Verificación de límites en formularios de seguros: el preset ACORD 25 del espacio de demostración ilustra la detección de límites de cobertura insuficientes o mal extraídos, un caso típico de auditoría documental estructurada.
- Filtro previo en procesos de revisión humana: al ejecutarse en CPU con la cuantización Q4_K_M (986 MB), el modelo puede desplegarse en servidores sin GPU para preclasificar extracciones y reducir el volumen de revisión manual.
- Integración en pipelines de CI/CD de calidad de datos: el modelo puede actuar como puerta de validación sobre conjuntos de extracciones financieras antes de su carga en almacenes de datos, dado que devuelve JSON estricto y determinista con temperatura 0.
- Prototipado de asistentes de cumplimiento normativo: como clasificador de veredictos en inglés, sirve para construir demos y pruebas de concepto de auditoría documental sin coste de infraestructura GPU.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) sobre el conjunto FilingAuditBench held-out de 200 filas son los siguientes:

| Métrica | sec-10k-auditor-1.5b (3 épocas) | Base Qwen2.5-1.5B-Instruct | 1 época |
|---|---|---|---|
| Precisión de veredicto exacto | 82,5% | 27,5% | 47,5% |
| Macro-F1 (4 clases) | 0,8281 | 0,1807 | 0,4426 |
| JSON válido según esquema | 100,0% | No disponible | No disponible |

El autor advierte que estas cifras se midieron sobre filas sintéticas generadas por el mismo generador que produjo los datos de entrenamiento, sin ruido de OCR, sin páginas escaneadas y sin documentos reales de clientes ni informes SEC reales. Por tanto, la puntuación refleja el aprendizaje de la tarea, el esquema y los patrones de trampa, no la precisión en el mundo real; recomienda reevaluar con datos propios desidentificados antes de citar cualquier número a un cliente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo está diseñado para ejecutarse en CPU y no se publican requisitos de VRAM.
- Tamaño de los archivos: Q4_K_M ocupa 986 MB y Q8_0 ocupa 1.647 MB, lo que permite ejecución en equipos de consumo sin GPU dedicada.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA A100, pero la inferencia está orientada a CPU con llama.cpp u Ollama.
- Cabida en GPU de consumo: no disponible; por el tamaño de los GGUF (menos de 1 GB en Q4_K_M) es plausible en cualquier GPU de consumo, pero no se documenta.
- Opciones de despliegue: llama.cpp (llama-cli con -c 4096 -n 200 --temp 0), Ollama (el ecosistema de la familia Amber incluye comandos ollama run hf.co/...), y el repositorio indica compatibilidad con endpoints (endpoints_compatible).
- Latencia y throughput estimados: no disponibles; solo se documenta el tiempo de entrenamiento (5,0 minutos en una A100 para 192 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sec-10k-auditor-1.5b-GGUF | 1,5 B | No disponible (evaluado a 4.096) | 82,5% precisión exacta, macro-F1 0,8281 en 200 filas sintéticas | Apache-2.0 | Hugging Face, GGUF para llama.cpp/Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5 B | No disponible en esta ficha | 27,5% precisión exacta, macro-F1 0,1807 en la misma tarea | Apache-2.0 | Hugging Face |
| amber-enterprise-auditor-3b-GGUF (mismo autor) | 3 B | Evaluado a 4.096 | 90,0% precisión exacta frente a 42,7% del base Qwen2.5-3B en 2.600 filas, macro-F1 88,7, 13/13 dominios | Apache-2.0 | Hugging Face, GGUF Q4_K_M de 1,93 GB |

La comparativa con otros auditores financieros de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Techo de generador sintético: todas las métricas proceden de filas sintéticas del mismo generador que los datos de entrenamiento; no hay evaluación con informes SEC reales, documentos escaneados ni ruido de OCR.
- El propio autor indica que se trata de un clasificador de veredictos, no de una herramienta de redacción ni de extracción.
- Riesgo de alucinación: el modelo está entrenado para detectar alucinaciones numéricas, pero al ser un modelo de 1,5B puede producir veredictos incorrectos fuera de la distribución de entrenamiento; se recomienda reevaluar con datos propios desidentificados.
- Idioma: solo inglés; no se documenta soporte de castellano ni de otros idiomas.
- Contexto: la longitud máxima de contexto no está documentada en la tarjeta; la evaluación se realizó a 4.096 tokens y el ejemplo de llama.cpp usa -c 4096.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El recuento de parámetros de la tarjeta no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El autor recomienda no citar las cifras a clientes sin una reevaluación previa sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/sec-10k-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Demo en vivo (Amber Finance Auditor Live): https://huggingface.co/spaces/heartandkarma/amber-finance-auditor-live
- Modelo hermano de 3B: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF
- Arena de benchmarks de 13 modelos: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de evaluación: https://amberprotocol.org/mcp
- Paquete de evaluación completo: https://amberprotocol.org/store
- API de pago por petición: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
- Conjunto de datos de evaluación: https://huggingface.co/datasets/heartandkarma/sec-10k-extraction-eval-200-sample
