# jalesfeva/gpt-oss-20b-invoice-id-lora

## Resumen

`jalesfeva/gpt-oss-20b-invoice-id-lora` es un adaptador LoRA de tipo attention-only publicado por el usuario jalesfeva sobre el checkpoint base `openai/gpt-oss-20b` (revisión `6cee5e81`). No es un modelo completo, sino un ajuste fino supervisado (SFT) de rango 32 y alpha 64 aplicado exclusivamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, dejando congelados los pesos de los expertos del modelo MoE subyacente. El adaptador resuelve una tarea muy concreta: la reconciliación de facturas en rupias indonesias, emitiendo un JSON estricto con cuatro claves (`invoice_id`, `terbayar_rp`, `sisa_rp`, `status`) a partir de una factura y una lista de movimientos bancarios.

El interés del artefacto es doble. Por un lado, demuestra que un ajuste de tan solo 48 pasos sobre un modelo de 20 mil millones de parámetros puede elevar el exact match estricto del 0,675 al 0,875 en un conjunto retenido de 40 facturas no vistas, y del 0,240 al 0,760 en un conjunto de estrés centrado en la abstención. Por otro, ilustra un patrón de uso habitual en producción: adaptar un modelo generalista a un esquema de salida estructurado y a una política de abstención muy específica, en lugar de reentrenar el modelo completo.

El adaptador se entrenó en el marco de la competición White Circle Halo (pista `ft-gpt-oss`) usando el script de SFT de Halo sobre una única GPU B200. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial del adaptador siempre que se respeten las condiciones del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA attention-only sobre transformer MoE (base `openai/gpt-oss-20b`) |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base tiene 20B según su denominación) |
| Parámetros activos | no disponible para el adaptador; el modelo base es MoE, pero el número de parámetros activos no se indica en la información proporcionada |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantización | el checkpoint base es MXFP4; el adaptador se carga con `Mxfp4Config(dequantize=True)` y `dtype="bfloat16"` |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado únicamente a las cuatro proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del modelo `openai/gpt-oss-20b`. Los pesos de los expertos del MoE subyacente permanecen congelados durante el entrenamiento, de modo que el ajuste modifica exclusivamente el mecanismo de atención y no la capacidad de los expertos. El entrenamiento se realizó con el script de SFT de Halo sobre una GPU B200 durante 48 pasos, con el conjunto de datos `jalesfeva/halo-invoice-reconciliation-data`, compuesto por 37 filas sintéticas de entrenamiento.

La tarea se formula como generación estructurada con abstención explícita. El modelo debe emitir JSON desnudo, sin vallas de código, con exactamente cuatro claves. Cuando un pago exitoso podría corresponder a la factura objetivo pero su referencia no lo demuestra, la única respuesta correcta es `{"invoice_id": <target>, "terbayar_rp": null, "sisa_rp": null, "status": "tidak_cukup_bukti"}`. La evaluación se hizo con decodificación greedy, `reasoning effort` en nivel `low`, un máximo de 1.024 tokens nuevos y la plantilla Harmony con la fecha del sistema congelada en 2026-12-02. Solo se lee el canal `final` de la salida Harmony; el adaptador fue entrenado para responder sin canal `analysis` y sin vallas Markdown.

## Capacidades

- Generación de JSON estructurado con cuatro claves fijas (`invoice_id`, `terbayar_rp`, `sisa_rp`, `status`) a partir de una factura y una lista de mutaciones bancarias.
- Abstención selectiva: emite `tidak_cukup_bukti` cuando la evidencia de pago es ambigua, en lugar de inventar un saldo.
- Razonamiento de reconciliación: identifica pagos que probablemente pertenecen a la factura objetivo y descarta transferencias no atribuibles.
- Manejo de casos límite: reembolsos, identificadores de transacción duplicados y reversiones bancarias (aunque con fallos documentados en estos escenarios).
- Operación en un único turno por prompt: una factura por invocación, sin conversación multi-turno.
- Dominio monetario restringido a rupias indonesias; no soporta multi-divisa.
- No realiza parsing de PDF: la entrada debe ser texto ya extraído.
- Capacidad multilingüe limitada al indonesio para esta tarea.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Conciliación automática de facturas en un ERP: el adaptador recibe la factura y el extracto de movimientos y devuelve el JSON con el importe pagado, el saldo pendiente y el estado, listo para insertarse en la base de datos sin post-procesado.
- Validación de pagos en un flujo de cuentas por cobrar: se invoca por cada factura pendiente contra el lote diario de transferencias, y el campo `status` permite enrutar automáticamente los casos ambiguos a revisión humana.
- Detección de pagos no atribuibles: cuando una transferencia coincide en importe pero no en referencia, el adaptador devuelve `tidak_cukup_bukti`, evitando que el sistema marque como pagada una factura sin prueba suficiente.
- Generación de informes de auditoría: el JSON de salida se agrega en un pipeline para producir un listado de facturas conciliadas, pendientes y con evidencia insuficiente, con trazabilidad por `invoice_id`.
- Integración en un servicio de extracción documental: se combina con un OCR previo que extrae el texto de la factura y del extracto; el adaptador actúa como etapa de razonamiento y estructuración sobre ese texto.
- Pruebas de regresión de políticas de abstención: el conjunto de estrés de 25 casos sirve como base para validar que una nueva versión del adaptador no degrade la selectividad de la abstención antes de desplegarla.
- Prototipado rápido en la competición Halo: sirve como referencia reproducible para otros participantes que quieran comparar estrategias de SFT sobre `gpt-oss-20b` con exact match estricto.

## Benchmarks y rendimiento

Resultados publicados por el autor con exact match estricto sobre las cuatro claves, sin reparación del texto generado y decodificación greedy:

| Conjunto | Modelo base | Con este adaptador |
|---|---|---|
| Retenido, 40 facturas no vistas | 27/40 = 0,675 | 35/40 = 0,875 |
| Desarrollo, 8 ítems (conjunto de ajuste) | 6/8 = 0,750 | 8/8 = 1,000 |
| Estrés, 25 casos difíciles solo-abstención | 6/25 = 0,240 | 19/25 = 0,760 |

El conjunto de 40 ítems se escribió después de finalizar el entrenamiento y no comparte texto de prompt ni identificadores de factura con las filas de entrenamiento, por lo que 0,875 es la cifra de generalización. El conjunto de 8 ítems se reporta porque fue el usado para elegir el número de pasos, no como evidencia independiente. En el conjunto de estrés, todos los fallos del adaptador son fallos de abstención (respuesta con saldo donde la evidencia es ambigua), concentrados en reembolsos, identificadores de transacción duplicados, reversiones bancarias y referencias que parecen resolubles. Cinco controles respondibles con redacción casi idéntica se responden 5/5, lo que indica que la abstención es selectiva y no indiscriminada.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB; el coste real está en el modelo base `openai/gpt-oss-20b` en MXFP4.
- El checkpoint base se decodifica mediante la ruta nativa de `transformers` con `Mxfp4Config(dequantize=True)` y `dtype="bfloat16"`, lo que implica cargar los pesos deatenidos en bfloat16 en memoria.
- GPU recomendadas: el autor entrenó en una B200; para inferencia se necesita una GPU con suficiente memoria para el modelo base de 20B en bfloat16 tras la dequantización (no se especifica la VRAM exacta en la información disponible).
- No se documenta si cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Opciones de despliegue: `transformers` + `peft` según el ejemplo del autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jalesfeva/gpt-oss-20b-invoice-id-lora` | LoRA sobre base de 20B | no disponible | Reconciliación de facturas en indonesio, JSON estricto | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` (base) | 20B (MoE) | no disponible | Propósito general | no disponible en la información | Hugging Face |
| Otros adaptadores LoRA de la competición Halo | no disponible | no disponible | Tareas de la pista `ft-gpt-oss` | no disponible | no disponible |

La comparación con alternativas de la misma categoría (adaptadores LoRA para salida estructurada en indonesio) no está disponible en la información proporcionada. Frente al modelo base, la mejora medida es de +0,200 en el conjunto retenido y +0,520 en el conjunto de estrés de abstención.

## Limitaciones y advertencias

- Todas las filas de entrenamiento (37) y de ambos conjuntos de evaluación (8 de ajuste y 40 retenidos) son sintéticas y escritas por el propio autor; 0,875 mide generalización sobre la distribución de ese generador, no comprensión de facturas del mundo real.
- La abstención es el comportamiento más débil: 4 de 11 casos retenidos de abstención y 6 de 25 casos de estrés responden con un saldo cuando la evidencia es ambigua.
- El entrenamiento no es reproducible bit a bit; una repetición del comando de reproducción obtuvo 34/40 = 0,850 en el mismo conjunto retenido.
- La tarea es estrecha: solo rupias, una factura por prompt, sin multi-divisa y sin parsing de PDF.
- Solo se adaptan las proyecciones de atención; los pesos de los expertos están congelados, lo que limita la adaptación a conocimiento específico del dominio.
- El idioma soportado es únicamente indonesio; no se documenta rendimiento en otros idiomas.
- Riesgo de alucinación en importes y en identificadores de factura cuando la referencia bancaria es ambigua.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial debe verificar también las condiciones del modelo base `openai/gpt-oss-20b`.
- La fecha del sistema se congeló en 2026-12-02 durante el entrenamiento y la evaluación; no se documenta el comportamiento con otras fechas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jalesfeva/gpt-oss-20b-invoice-id-lora
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/jalesfeva/halo-invoice-reconciliation-data
- Writeup completo con desglose de fallos por ítem: https://huggingface.co/spaces/jalesfeva/invoice-reconciliation
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de Halo (script de SFT): https://github.com/whitecircle/halo
- Competición White Circle Halo: https://whitecircle.com/halo/competition/
