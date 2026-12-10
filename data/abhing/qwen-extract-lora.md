# abhing/qwen-extract-lora

## Resumen

qwen-extract-lora es un adaptador LoRA desarrollado por el usuario abhing sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros con 262K tokens de contexto nativo. El adaptador está entrenado específicamente para extraer JSON conforme a un esquema a partir de documentos largos (4K–32K tokens) repletos de valores señuelo, devolviendo `null` cuando un campo no está presente en lugar de copiar un valor similar cercano.

El problema que resuelve es concreto: los modelos generalistas, incluso con contexto largo, tienden a alucinar valores cuando el documento contiene distracciones léxicamente parecidas a la respuesta esperada. Este adaptador mejora la precisión de valor del 52,5% al 98,9% en el conjunto de test del autor, y mantiene el 96,9% en entradas de 64K tokens nunca vistas durante el entrenamiento.

Es relevante ahora porque demuestra que un ajuste fino ligero (LoRA r=16) sobre un modelo de 4B puede superar a modelos frontera sin ajuste en tareas de extracción estructurada: según la model card, Claude Sonnet 5.5 sin fine-tuning obtiene un 92,7% en el mismo test. No obstante, los resultados son en distribución y comparten plantillas sintéticas entre train y test, por lo que la generalización a documentos reales es incierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262K tokens nativos en el base; entrenado en 4K–32K, evaluado hasta 64K |
| Tipos de cuantizacion | no disponible (el adaptador se sirvió en bf16; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso en modo no-thinking con 262K tokens de contexto nativo. El ajuste es un LoRA SFT realizado con Unsloth y el `Trainer` de Hugging Face, con rango 16, alpha 32 y dropout 0, aplicado a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se usó learning rate 2e-4 con schedule coseno y 3% de warmup, dos épocas, batch 1 con acumulación de gradiente 8, longitud máxima de secuencia de 32.768 tokens, precisión bf16 y gradient checkpointing. La pérdida se calcula solo sobre los tokens de respuesta (los del prompt se enmascaran con -100).

Los datos de entrenamiento son 680 registros del split de train del dataset abhing/long-context-extraction-mini, tomados de los buckets de 4K–32K; el bucket de 64K no se vio nunca durante el entrenamiento. El prompt del sistema y el formato del mensaje de usuario se copiaron literalmente del formato SOB y se renderizaron con la plantilla de chat de Qwen; el objetivo es el JSON compacto de ground truth. El checkpoint se eligió sobre 40 registros reservados del propio train (las épocas 1 y 2 puntuaron 100% frente al 54,2% del base) y se conservó la época 2; el test no se usó para seleccionar. Todo el entrenamiento se ejecutó en una única A100 de 80 GB.

## Capacidades

- Extracción de información estructurada: genera JSON conforme a un esquema a partir de documentos largos (4K–64K tokens).
- Manejo correcto de valores ausentes: devuelve `null` en lugar de copiar señuelos (precisión de null del 99,3% y recall del 97,2% en test).
- Salida JSON válida garantizada en el conjunto evaluado (100% de pass rate frente al 84% del base).
- Robustez ante distractores: tasa de señuelo del 71,4% entre las respuestas incorrectas no nulas, frente al 48,6% del base.
- Extracción estable en cualquier posición del documento: precisión del 97,8%–100% por tramos de posición.
- Generación de texto general heredada del base Qwen3-4B-Instruct-2507.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling y razonamiento multi-paso: no documentados para este adaptador.

## Casos de uso

- Extracción de campos en contratos: dado un contrato de hasta 32K tokens, el adaptador devuelve un JSON con partes, fechas, importes y cláusulas según esquema, con precisión del 99,5% en la plantilla de contrato del test.
- Procesamiento de facturas: extracción de líneas, totales y datos fiscales en pipelines de contabilidad, con precisión del 97,5% en la plantilla de factura y salida JSON siempre válida.
- Triaje de reclamaciones médicas: extracción de códigos, importes y diagnósticos de expedientes largos, con precisión del 99,2% en la plantilla medical_claim.
- Análisis de hilos de correo: resumen estructurado de decisiones, responsables y fechas a partir de conversaciones multi-mensaje, con precisión del 99,4% en email_thread.
- Parseo de logs de servidor: extracción de campos operativos (códigos de error, timestamps, identificadores) de logs extensos, donde el base solo alcanza el 13,2% y el adaptador el 99,0%.
- Enriquecimiento de documentos largos en batch: con salida JSON determinista (temperatura 0) y hasta 2.048 tokens de salida, apto para pipelines ETL que necesitan esquemas estrictos.
- Normalización de datos con campos opcionales: gracias al manejo de `null`, útil cuando el esquema incluye campos que pueden no aparecer en el documento.

## Benchmarks y rendimiento

Resultados del autor sobre 100 registros reservados, con ajustes alineados a SOB, servidos con vLLM 0.35 en bf16 sobre una A100 80 GB, temperatura 0, máximo 2.048 tokens de salida y `response_format: json_object`.

| Modelo | n | JSON pass | Value acc | SOB strict EM | Null precision | Null recall | Decoy rate | Latencia media (s) | Latencia p50 (s) | Errores |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B-Instruct-2507 + LoRA | 100 | 100,0% | 98,9% | 98,9% | 99,3% | 97,2% | 71,4% | 30,6 | 28,1 | 0 |
| Qwen3-4B-Instruct-2507 (base) | 100 | 84,0% | 52,5% | 52,5% | 56,8% | 54,9% | 48,6% | 29,7 | 26,6 | 0 |

Precisión de valor por longitud de contexto:

| Modelo | 4K | 8K | 16K | 32K | 64K | Global |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-4B-Instruct-2507 + LoRA | 100,0% | 98,4% | 100,0% | 99,4% | 96,9% | 98,9% |
| Qwen3-4B-Instruct-2507 (base) | 58,0% | 52,9% | 49,9% | 55,3% | 46,3% | 52,5% |

Precisión de valor por tipo de documento:

| Modelo | contract | email_thread | invoice | medical_claim | server_log |
|---|---:|---:|---:|---:|---:|
| Qwen3-4B-Instruct-2507 + LoRA | 99,5% | 99,4% | 97,5% | 99,2% | 99,0% |
| Qwen3-4B-Instruct-2507 (base) | 66,6% | 53,4% | 64,0% | 65,3% | 13,2% |

Precisión en campos presentes según posición del dato en el documento:

| Modelo | 0–20% | 20–40% | 40–60% | 60–80% | 80–100% |
|---|---:|---:|---:|---:|---:|
| Qwen3-4B-Instruct-2507 + LoRA | 97,8% | 100,0% | 100,0% | 100,0% | 99,3% |
| Qwen3-4B-Instruct-2507 (base) | 38,4% | 48,1% | 60,6% | 47,3% | 54,1% |

Comparación externa citada en la model card: Claude Sonnet 5.5 sin fine-tuning obtiene un 92,7% en el mismo conjunto de test. Las latencias corresponden a 8 peticiones concurrentes, no a peticiones individuales.

## Requisitos de hardware

- VRAM estimada: el adaptador se sirvió en bf16 sobre una A100 de 80 GB, pero un modelo de 4B en bf16 ocupa aproximadamente 8 GB de pesos; con cuantización de 4 bits cabría en GPUs de 8–12 GB, aunque no hay datos publicados de rendimiento con cuantización para este adaptador.
- GPU recomendadas: A100 80 GB (configuración usada por el autor); H100 para mayor throughput; RTX 4090 (24 GB) suficiente para bf16 con contexto largo.
- GPU de consumo: sí, el base de 4B cabe en RTX 3090, RTX 4090, RTX 4080 y GPUs de 12 GB o más en bf16; en 8 GB requeriría cuantización.
- Despliegue: vLLM 0.35 con soporte de `response_format: json_object` (configuración validada por el autor); también PEFT + Transformers; llama.cpp y Ollama no están documentados para este adaptador.
- Latencia: media de 30,6 s y p50 de 28,1 s por petición con 8 peticiones concurrentes en A100 80 GB; no hay datos de throughput ni de latencia en single-request.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Value acc (test del autor) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| qwen-extract-lora (este) | 4B + LoRA r16 | 262K nativo, entrenado 4K–32K | 98,9% | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | 262K | 52,5% | apache-2.0 | Hugging Face |
| Claude Sonnet 5.5 (sin fine-tuning) | no disponible | no disponible | 92,7% | propietaria | API |

La comparativa se limita a estos tres porque son los que aparecen en la model card; no se dispone de datos de otros adaptadores de extracción estructurada comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son en distribución: train y test comparten las mismas cinco plantillas sintéticas de documento, por lo que las cifras reflejan que el modelo aprendió este formato concreto, señuelos incluidos. En documentos reales cabe esperar mejoras menores.
- El adaptador exige usar exactamente el mismo prompt de sistema y formato de mensaje de usuario con los que se entrenó; desviarse del formato puede degradar la salida.
- Solo soporta inglés según la model card.
- Riesgo de alucinación residual: aunque el recall de null es del 97,2%, un 2,8% de campos ausentes podrían devolverse con un valor no nulo.
- La licencia apache-2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3-4B-Instruct-2507.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- No hay datos publicados sobre comportamiento con cuantización, tool calling ni cargas de producción distintas de la configuración vLLM descrita.
- La latencia reportada (30,6 s de media) corresponde a 8 peticiones concurrentes con entradas de hasta 64K tokens; en documentos más cortos será menor, pero no se proporcionan cifras desagregadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhing/qwen-extract-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/abhing/long-context-extraction-mini
- Resultados de Claude Sonnet 5.5: https://huggingface.co/datasets/abhing/long-context-extraction-mini (dataset card)
