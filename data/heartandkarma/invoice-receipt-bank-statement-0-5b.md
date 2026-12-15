# heartandkarma/invoice-receipt-bank-statement-0.5b

## Resumen

`invoice-receipt-bank-statement-0.5b` es un modelo de extracción de información estructurada desarrollado por `heartandkarma`, afinado a partir de `Qwen/Qwen2.5-0.5B-Instruct`. Su tarea es convertir texto OCR ruidoso procedente de facturas, recibos y extractos bancarios en un único objeto JSON estricto con importes expresados en céntimos enteros, sin prosa ni cadenas decimales.

Con solo 494 millones de parámetros, está diseñado para ejecutarse en CPU de portátil o en dispositivos edge, y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin obligación de atribución. El autor publica además variantes cuantizadas GGUF (`Q4_K_M` de 398 MB y `Q8_0` de 531 MB) y una versión ejecutable con Ollama.

Su relevancia actual radica en el nicho concreto que cubre: extracción contable determinista con aritmética que cuadra al céntimo, entrenada sobre un conjunto 100 % sintético y "clean-room" sin PII real, lo que reduce riesgos de privacidad en flujos de cuentas a pagar y contabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), afinado con LoRA sobre `Qwen/Qwen2.5-0.5B-Instruct` |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (repo principal), GGUF `Q4_K_M` (398 MB) y `Q8_0` (531 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only denso de 0,5B parámetros, y se afina mediante LoRA con rango 16 y α=32 durante 2,0 épocas, en 728 segundos sobre una NVIDIA L4. Los pesos resultantes se fusionan en bf16.

El conjunto de entrenamiento es `heartandkarma/amber-fin-extract-2k`, de elaboración propia, 100 % sintético y "clean-room", sin PII real. La evaluación held-out comprende 250 documentos con 12 layouts que no aparecen en el entrenamiento (tablas, cabeceras y ruido), lo que según el autor descarta memorización de cadenas del conjunto de entrenamiento.

La innovación técnica principal es la representación de importes en céntimos enteros (`*_cents`) en lugar de cadenas decimales, lo que evita errores de redondeo y permite que la aritmética de subtotales, impuestos y totales cuadre exactamente.

## Capacidades

- Extracción de documentos a JSON estricto para cuatro familias: `bank_statement`, `carrier_invoice`, `freight_rate_confirmation` y `commercial_receipt`.
- Salida determinista sin prosa: el esquema se incluye en el prompt y el modelo devuelve únicamente el objeto JSON.
- Importes en céntimos enteros con débitos negativos en extractos bancarios.
- Extracción de líneas de detalle (`items`, `line_items`, `transactions`, `accessorials`) con descripción, cantidad e importes.
- Procesamiento de texto OCR ruidoso procedente de tablas, cabeceras y layouts variados.
- Soporte de plantilla de chat (formato de mensajes system/user) heredado de Qwen2.5-Instruct.
- Ejecución en CPU y edge gracias a las variantes GGUF y a Ollama.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- **Automatización de cuentas a pagar**: el modelo convierte el OCR de facturas de transporte (`carrier_invoice`) en JSON con `invoice_number`, `line_items` y `total_cents`, listo para volcar en un ERP o en QuickBooks sin intervención manual.
- **Procesamiento de recibos en punto de venta o gasto corporativo**: a partir de la foto OCR de un recibo (`commercial_receipt`), extrae comercio, fecha, líneas, subtotal, impuesto, propina y total en céntimos, con aritmética verificable al céntimo.
- **Conciliación bancaria**: sobre extractos (`bank_statement`), extrae `opening_balance_cents`, `closing_balance_cents`, transacciones con débitos negativos y totales de débito/crédito, facilitando el cuadre automático.
- **Extracción de tarifas de transporte**: para confirmaciones de tarifa (`freight_rate_confirmation`), obtiene origen, destino, fecha de recogida, `linehaul_cents`, recargo de combustible y accesorios.
- **Pipelines de bookkeeping en edge**: al caber en 398 MB en `Q4_K_M`, puede desplegarse en un portátil o dispositivo sin GPU para preprocesar documentos localmente antes de enviarlos a un sistema central, reduciendo exposición de datos.
- **Generación de datos estructurados para CI**: el modelo puede integrarse en pruebas automatizadas que validen que un OCR concreto produce un JSON con el esquema esperado y los céntimos correctos.
- **Asistente contable conversacional**: al conservar la plantilla de chat de Qwen2.5-Instruct, admite turnos con instrucciones de esquema y documentos sucesivos en una misma sesión.

## Benchmarks y rendimiento

Evaluación held-out sobre 250 documentos con 12 layouts no vistos en entrenamiento:

| Modelo | JSON válido | Coincidencia exacta de documento | Cuadre en céntimos | Field F1 |
|---|---|---|---|---|
| `Qwen/Qwen2.5-0.5B-Instruct` (base, 0.5B) | 98,0 % | 2,8 % | 4,4 % | 0,6653 |
| `invoice-receipt-bank-statement-0.5b` (bf16 fusionado, 0.5B) | 100,0 % | 100,0 % | 100,0 % | 1,0000 |
| `Q4_K_M` GGUF (vía `llama-server`, muestra de 24 documentos) | 100,0 % | 100,0 % | 100,0 % | 1,0000 |

El autor advierte que estos resultados no constituyen una garantía sobre faxes reales ni documentos fuera de la distribución sintética de entrenamiento.

## Requisitos de hardware

- **VRAM estimada**: el modelo en bf16 ocupa aproximadamente 1 GB de pesos; en `Q8_0`, 531 MB; en `Q4_K_M`, 398 MB. Con overhead de contexto y KV cache, la inferencia cabe holgadamente en menos de 2 GB en bf16.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; el autor entrenó en NVIDIA L4. También funciona en CPU.
- **Consumer GPU**: sí, cabe en cualquier GPU con 2 GB o más de VRAM, e incluso en CPU de portátil.
- **Opciones de despliegue**: `transformers` (bf16), `llama.cpp` / `llama-server` (GGUF), Ollama (`ollama run hf.co/heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF:Q4_K_M`), y text-generation-inference por compatibilidad de pipeline.
- **Latencia y throughput**: no disponibles de forma explícita; el autor indica 728 s de entrenamiento en L4, pero no publica métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en extracción (held-out del autor) | Licencia |
|---|---|---|---|---|
| `Qwen/Qwen2.5-0.5B-Instruct` (base) | 0,5B | No disponible | JSON válido 98,0 %, exact match 2,8 %, F1 0,6653 | Apache-2.0 |
| `invoice-receipt-bank-statement-0.5b` | 0,494B | No disponible | JSON válido 100 %, exact match 100 %, F1 1,0000 | Apache-2.0 |
| Otros modelos de extracción documental de tamaño similar | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con alternativas de la misma categoría (extracción estructurada de documentos financieros en modelos de menos de 1B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Idioma**: solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- **Distribución de entrenamiento**: el conjunto es 100 % sintético; el autor advierte explícitamente que los resultados no son una afirmación sobre faxes reales ni documentos con ruido fuera de distribución.
- **Riesgo de alucinación**: aunque el modelo está orientado a JSON estricto, no hay garantía formal de que en documentos atípicos no invente campos o importes; conviene validar el esquema y el cuadre aritmético en producción.
- **Contexto**: la longitud de contexto no está publicada; los documentos muy largos (extractos bancarios extensos) podrían truncarse.
- **Sesgos**: al ser datos sintéticos, puede no reflejar la variabilidad real de formatos, monedas o convenciones contables de distintos países.
- **Licencia**: Apache-2.0 permite uso comercial sin atribución, pero el modelo base Qwen2.5-0.5B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- **Caveat de producción**: el rendimiento del `Q4_K_M` se midió sobre una muestra de solo 24 documentos, no sobre los 250 del conjunto completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/invoice-receipt-bank-statement-0.5b
- Variante GGUF: https://huggingface.co/heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Conjunto de datos: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Benchmark Arena (Space): https://huggingface.co/spaces/heartandkarma/amber-gguf-benchmark-arena
- Servidor MCP de evaluación: https://amberprotocol.org/mcp
- Tienda del autor (bundle de evaluación): https://amberprotocol.org/store
