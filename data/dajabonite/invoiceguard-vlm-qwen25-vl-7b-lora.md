# DAJabonite/invoiceguard-vlm-qwen25-vl-7b-lora

## Resumen

InvoiceGuard VLM es un adaptador LoRA (PEFT) sobre el modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado por DAJabonite y orientado a la auditoría automática de facturas financieras degradadas. El adaptador se ha entrenado con QLoRA mediante Unsloth Vision para producir extracción estricta en JSON y eliminar lo que el autor denomina "silent-lie" (inventar cifras cuando el documento está borroso, ocluido o mal escaneado), un fallo crítico en pipelines contables.

El modelo base Qwen2.5-VL-7B-Instruct aporta la arquitectura vision-language de Qwen (transformer con codificador visual y proyector multimodal) y una ventana de contexto nativa de 128 000 tokens, aunque la ficha del adaptador no detalla el contexto efectivo tras el fine-tuning. El adaptador añade LoRA de rango 16 sobre las siete proyecciones lineales (q/k/v/o/gate/up/down) y sobre las capas de visión, con un tamaño de repositorio de 0,8 GB.

Su relevancia actual radica en el nicho concreto: facturación con formatos mixtos (decimales con coma europeos, layouts de IVA filipinos BIR en taglish con 12 %, créditos contables entre paréntesis, sellos de goma, manchas y escaneos inclinados), donde los VLM genéricos tienden a "corregir" aritmética o rellenar celdas ilegibles. El autor reporta métricas de evaluación propias (99,2 % de precisión en detección de silent-lie, 93,3 % de veredicto exacto) y publica un verificador determinista complementario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-language con codificador visual y proyector) |
| Parametros totales | No disponible en la ficha del adaptador (el modelo base Qwen2.5-VL-7B-Instruct tiene ~7 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador (el modelo base soporta 128 000 tokens) |
| Tipos de cuantizacion | QLoRA durante entrenamiento; export público GGUF `Q4_K_M`; merge 16-bit privado |
| Idiomas soportados | Inglés (en) y taglish/tagalo (tl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repo separado |
| Rango LoRA | r=16, lora_alpha=16 |
| Capas objetivo | q/k/v/o/gate/up/down + capas de visión |
| Libreria | peft, transformers (>=4.49.0), qwen-vl-utils |
| Tamano del repo | 0,8 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje de ~7 000 millones de parámetros y un proyector que alinea representaciones imagen-texto. El fine-tuning se realizó con Unsloth Vision QLoRA, con rango LoRA 16 y alpha 16, aplicado a las siete proyecciones lineales del bloque transformer (q, k, v, o, gate, up, down) y a las capas de visión, lo que permite adaptar tanto la comprensión visual como la generación estructurada.

El entrenamiento se realizó sobre el dataset sintético sin PII `DAJabonite/invoiceguard-vlm-dataset`, diseñado para cubrir facturas degradadas con decimales con coma europeos, layouts de IVA filipinos BIR en taglish, créditos contables entre paréntesis, sellos de goma, manchas de café, celdas ocluidas y escaneos con inclinación severa. La model card menciona un barrido de tres ejecuciones con selección por `val_select` sin consultar el conjunto `held_out_eval`, aunque el detalle completo de hiperparámetros, número de tokens de entrenamiento y composición exacta del dataset no está disponible en la información proporcionada. No se documenta RLHF ni DPO; el ajuste se orienta a formato JSON estricto y a reglas de auditoría explícitas en el prompt de sistema.

## Capacidades

- Extracción estructurada de campos de factura en JSON estricto (cabecera, líneas, totales, veredicto y códigos de discrepancia).
- Comprensión visual de documentos degradados: escaneos inclinados, impresión térmica desvanecida, sellos de goma y notas manuscritas.
- Manejo de formatos numéricos internacionales: decimales con coma europeos (1.250,50 EUR), créditos contables entre paréntesis (($120.00)) y layouts de IVA filipinos en taglish.
- Detección de celdas ilegibles u ocluidas con marcado explícito (`unreadable=true`, `unreadable_fields`) en lugar de inventar valores.
- Auditoría aritmética: verificación de qty × unit_price = line_total, suma de líneas frente a subtotal declarado, subtotal × tasa de impuesto frente a impuesto declarado y subtotal + impuesto frente a total.
- Validación de fechas y consistencia de moneda.
- Emisión de códigos de discrepancia y veredicto (`CLEAN`, `NEEDS_HUMAN_REVIEW`, etc.).
- Capacidad conversacional multimodal (image-text-to-text) heredada del modelo base.
- Soporte multilingüe limitado a inglés y taglish/tagalo según la model card.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Auditoría automática de cuentas por pagar: el modelo extrae líneas y totales de facturas escaneadas y emite un veredicto con códigos de discrepancia, permitiendo que un ERP marque solo las facturas defectuosas para revisión humana y libere automáticamente las limpias.
- Procesamiento de facturas europeas con decimales con coma: al transcribir literalmente los números (1.250,50 EUR) sin normalizar silenciosamente, evita errores de magnitud por confusión entre separador decimal y de miles.
- Cumplimiento fiscal filipino (BIR): interpreta layouts de IVA del 12 % en taglish con símbolos PHP/P, útil para despachos contables que procesan facturas locales con terminología mixta inglés-tagalo.
- Detección de fraude documental: la verificación aritmética cruzada (líneas, subtotal, impuesto, total) y la validación de fechas y moneda permiten señalar facturas manipuladas o incoherentes antes del pago.
- Digitalización de archivos históricos degradados: facturas con impresión térmica desvanecida, sellos de goma y manchas se procesan marcando explícitamente las celdas ilegibles en lugar de rellenarlas, lo que preserva la trazabilidad contable.
- Pipeline de revisión con humano en el bucle: integrado con el verificador `src/verifier.py` del repositorio, el modelo actúa como primer filtro y escala a revisión humana solo los casos con `needs_human_review=true`, reduciendo el coste de revisión manual.
- Extracción de datos para conciliación bancaria: los campos estructurados (vendor_name, invoice_number, invoice_date, currency, totales) alimentan directamente sistemas de conciliación sin post-procesado adicional.
- Demo interactiva y validación de proveedores: el Space de ZeroGPU permite probar el modelo con facturas propias antes de integrarlo en producción.

## Benchmarks y rendimiento

La model card reporta métricas de evaluación propias del autor (no benchmarks estándar como MMLU o HumanEval). Se presentan tal como aparecen en la información disponible:

| Metrica | Valor |
|---|---|
| Silent-Lie Precision | 99,2 % |
| Exact Verdict | 93,3 % |
| Silent-Lie Rate | 0,33 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, DocVQA, etc.) en la información disponible. Las métricas anteriores corresponden al pipeline completo con el verificador determinista `verify_invoice_extraction` y no se desglosan por conjunto de evaluación ni por condiciones de degradación.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en bf16 sobre el base de 7B requiere aproximadamente 16-18 GB de VRAM (pesos del base en bf16 más overhead de activaciones y visión). Con cuantización GGUF `Q4_K_M` el consumo baja a aproximadamente 5-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para la versión bf16 con el adaptador; RTX 3090/4080 o GPUs con 8-12 GB para la versión GGUF `Q4_K_M`.
- Cabe en GPU de consumo: sí, en RTX 4090 (bf16 con adaptador) y en GPUs de 8 GB o más con la exportación GGUF `Q4_K_M`.
- Opciones de despliegue: `transformers` + `peft` + `qwen-vl-utils` (flujo documentado en la model card), `llama.cpp` mediante la exportación GGUF con proyector de visión, y el Space de ZeroGPU del autor como demo. No se documenta despliegue con vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InvoiceGuard VLM (adaptador sobre Qwen2.5-VL-7B) | ~7B (base) + LoRA r16 | No disponible en adaptador (base: 128k) | Auditoría de facturas, JSON estricto, anti-silent-lie | Apache 2.0 | HF (adaptador, GGUF, Space) |
| Qwen2.5-VL-7B-Instruct (base) | ~7B | 128 000 tokens | VLM generalista | Apache 2.0 | HF |
| Otros VLM de ~7B para documentos (p. ej. variantes de Qwen2-VL o Llama 3.2 Vision) | ~7-11B | Variable | VLM generalista sin fine-tuning específico de auditoría | Variable | HF |

No se dispone en la información proporcionada de comparativas cuantitativas frente a alternativas especializadas en auditoría de facturas. La ventaja diferencial declarada es el comportamiento anti-silent-lie y el esquema JSON de auditoría, no un rendimiento superior en benchmarks generalistas.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se centra en formatos de EE. UU., UE y Filipinas (BIR, taglish); el rendimiento en otros países, monedas o layouts fiscales no está documentado.
- Riesgo de alucinación: aunque el modelo está entrenado para marcar celdas ilegibles como `unreadable=true`, el autor recomienda encadenar el verificador determinista `verify_invoice_extraction` para alcanzar las métricas reportadas; sin él, la tasa de silent-lie puede ser mayor.
- Limitaciones de idioma: solo inglés y taglish/tagalo según la model card; no se garantiza soporte en castellano ni en otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales documentadas.
- Caveats para producción: el adaptador debe cargarse junto con el modelo base exacto (`Qwen/Qwen2.5-VL-7B-Instruct`); los pesos merged 16-bit son privados y la inferencia pública se realiza vía adaptador o GGUF. Las métricas reportadas provienen de evaluación propia del autor, no de un benchmark independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica un proyecto reciente y sin validación comunitaria amplia.
- La fecha de creación del repositorio (2026-12-30) es posterior a la fecha habitual de publicación de Qwen2.5-VL; conviene verificar la integridad del checkpoint antes de desplegarlo.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/DAJabonite/invoiceguard-vlm-qwen25-vl-7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset sintético: https://huggingface.co/datasets/DAJabonite/invoiceguard-vlm-dataset
- Repositorio de código y verificador: https://github.com/DAJabonite/invoiceguard-vlm
- Demo interactiva (Space ZeroGPU): https://huggingface.co/spaces/angelojabonite/invoiceguard-vlm
- Exportación GGUF: https://huggingface.co/DAJabonite/invoiceguard-vlm-qwen25-vl-7b-gguf
- Pesos merged 16-bit (privado): `DAJabonite/invoiceguard-vlm-qwen25-vl-7b-merged-16bit` (no accesible públicamente)
