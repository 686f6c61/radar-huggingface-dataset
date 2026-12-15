# heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF

## Resumen

`invoice-receipt-bank-statement-0.5b-GGUF` es la version cuantizada en formato GGUF de un modelo de 0,5B parametros afinado por el usuario `heartandkarma` a partir de `Qwen/Qwen2.5-0.5B-Instruct`. Su proposito es convertir facturas, recibos y extractos bancarios en texto plano a JSON estricto con importes en centimos enteros, disenado para ejecutarse en CPU de portatil sin GPU, sin Python y sin clave de API. El modelo se distribuye en dos cuantizaciones, `Q4_K_M` (398 MB) y `Q8_0` (531 MB), y es compatible con Ollama y `llama.cpp`.

El modelo resuelve un problema muy concreto: la extraccion estructurada de documentos financieros con aritmetica verificable. El autor publica una evaluacion sobre un split held-out de 250 documentos con 12 layouts no vistos en entrenamiento, donde reporta 100 % de JSON valido, 100 % de coincidencia exacta de documento y 100 % de cuadre en centimos, frente a 98,0 % / 2,8 % / 4,4 % del modelo base Qwen2.5-0.5B-Instruct. La relevancia actual reside en que demuestra que un modelo de menos de 500 millones de parametros, con LoRA r=16 y 2,0 epocas de entrenamiento, puede igualar a modelos mucho mayores en una tarea de extraccion acotada y desplegarse en hardware marginal.

La ficha corresponde a la version GGUF; el autor mantiene tambien una version en bf16 fusionado y una variante de 1,5B para layouts mas complejos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de `llama-server` usa `-c 4096`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (398 MB) y `Q8_0` (531 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base bf16) |

Datos adicionales del Hub: tamano del repositorio 1,9 GB, 1.759 descargas, 1 like, creado el 2026-12-12 y actualizado el 2026-12-15. Pipeline: `text-generation`. Etiquetas relevantes: `gguf`, `ollama`, `llama.cpp`, `structured-output`, `edge`, `cpu`, `tiny`, `clean-room`.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only denso de 0,5B parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 y alpha 32 durante 2,0 epocas, con un coste de entrenamiento reportado de 728 segundos en una NVIDIA L4. El dataset de entrenamiento es `heartandkarma/amber-fin-extract-2k`, un corpus sintetico de filas de facturas, recibos y extractos bancarios con su JSON de referencia en centimos enteros; el autor indica que tanto las filas como el generador son abiertos bajo Apache-2.0.

La innovacion tecnica no esta en la arquitectura sino en el contrato de salida: el modelo se entrena para emitir JSON estricto con importes en centimos enteros (`unit_price_cents`, `line_total_cents`, `subtotal_cents`, `tax_cents`, `tip_cents`, `total_cents`) y para que la aritmetica cuadre (`qty x price`, items a subtotal a total, saldo inicial mas movimientos a saldo final). El autor etiqueta el proceso como "clean-room" y publica el split held-out de 250 documentos con 12 layouts que nunca aparecen en entrenamiento. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Extraccion de documentos financieros a JSON estricto: facturas comerciales, recibos de venta y extractos bancarios.
- Salida en JSON con importes en centimos enteros y campos tipados (`doc_type`, `merchant`, `date`, `items`, `subtotal_cents`, `tax_cents`, `tip_cents`, `total_cents`, `currency`).
- Cuadre aritmetico verificable: el modelo reproduce la coherencia entre cantidades, precios unitarios, subtotales y totales.
- Generacion de texto conversacional (hereda la naturaleza instruct del modelo base y la etiqueta `conversational`).
- Compatibilidad con `llama-server` para exponer un endpoint OpenAI-compatible `/v1/chat/completions`.
- Ejecucion en CPU sin GPU, sin Python y sin clave de API.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Triage de alto volumen en contabilidad: procesar lotes de recibos y facturas en una CPU de portatil con `Q4_K_M` (398 MB), extrayendo JSON en centimos y escalando a la variante de 1,5B solo los layouts mas sucios. El coste por documento es practicamente nulo al no requerir GPU.
- Aplicaciones de escritorio offline: integrar el GGUF en una app local de gestion de gastos que funcione sin conexion, ya que el modelo no necesita API key ni servicio externo y cabe en 398 MB de disco.
- Conciliacion bancaria automatizada: convertir extractos en texto a JSON con saldo inicial, movimientos y saldo final, y verificar el cuadre (`opening + movements -> closing`) antes de volcar al libro mayor.
- Auditoria de gastos en pipelines de CI: usar `llama-server` con el endpoint OpenAI-compatible para insertar la extraccion como paso de un pipeline que valide el JSON y marque valores que no aparecen en el texto fuente.
- Procesamiento de documentos de transporte: el autor menciona rate confirmations y carrier invoices como entradas validas, utiles para kits de auditoria de brokers de carga.
- Prototipado y evaluacion de contratos de datos: al ser Apache-2.0 y con dataset y generador abiertos, sirve para probar esquemas JSON propios y medir exactitud de campos antes de invertir en un modelo mayor.
- Filtrado previo en sistemas de gestion documental: clasificar y extraer primero con el 0,5B y derivar a revision humana o a un modelo mayor los documentos con campos faltantes o descuadres.

## Benchmarks y rendimiento

El autor publica resultados sobre un split held-out de 250 documentos con 12 layouts no vistos en entrenamiento. La fila de `Q4_K_M` corresponde a una muestra de 24 documentos puntuada via `llama-server`.

| Modelo | JSON valido | Coincidencia exacta de documento | Cuadre en centimos | Field F1 |
|---|---|---|---|---|
| `Qwen/Qwen2.5-0.5B-Instruct` (base, 0.5B) | 98,0 % | 2,8 % | 4,4 % | 0,6653 |
| `invoice-receipt-bank-statement-0.5b` (bf16 fusionado, 0.5B) | 100,0 % | 100,0 % | 100,0 % | 1,0000 |
| `Q4_K_M` GGUF (via `llama-server`, muestra de 24 docs) | 100,0 % | 100,0 % | 100,0 % | 1,0000 |

El autor indica ademas que `llama-cli` emitio JSON parseable en el documento de comprobacion (`True`). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. En CPU, el `Q4_K_M` ocupa 398 MB en disco y el `Q8_0` 531 MB; el consumo de RAM en inferencia es del orden de las centenas de megabytes, sin cifra oficial publicada.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU. El entrenamiento LoRA se realizo en una NVIDIA L4.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en portatiles sin GPU dedicada; el autor lo describe como apto para "laptop CPU, edge boxes".
- Opciones de despliegue: Ollama (`ollama run hf.co/heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF:Q4_K_M`), `llama.cpp` (`llama-cli` y `llama-server` con endpoint OpenAI-compatible), y la demo publica en Hugging Face Spaces sobre CPU gratuita.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor afirma que el 0,5B `Q4_K_M` es "varias veces mas rapido en CPU" que la variante de 1,5B (986 MB), sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en extraccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `invoice-receipt-bank-statement-0.5b-GGUF` (este) | 0,5B | no disponible (ejemplo con `-c 4096`) | 100 % JSON valido, 100 % coincidencia exacta, 100 % cuadre (split held-out de 250 docs) | Apache-2.0 | GGUF en HF, Ollama, `llama.cpp` |
| `Qwen/Qwen2.5-0.5B-Instruct` (base) | 0,5B | no disponible | 98,0 % JSON valido, 2,8 % coincidencia exacta, 4,4 % cuadre, F1 0,6653 | Apache-2.0 | safetensors y GGUF en HF |
| `amber-fin-extract-1.5b-GGUF` (misma familia) | 1,5B | no disponible | no disponible en esta ficha; el autor indica que gana en los layouts mas sucios | Apache-2.0 (segun la model card) | GGUF de 986 MB en HF |

## Limitaciones y advertencias

- El modelo solo soporta ingles (`en`); documentos en otros idiomas no estan cubiertos.
- El dominio esta deliberadamente acotado a facturas, recibos y extractos bancarios; fuera de ese contrato de salida el rendimiento no esta evaluado.
- La evaluacion del `Q4_K_M` se realizo sobre una muestra de 24 documentos, no sobre los 250 del split completo; el 100 % reportado en esa fila tiene, por tanto, menor base estadistica que la del bf16.
- El modelo base es de 0,5B, por lo que la capacidad de razonamiento general y de generalizacion a layouts muy atipicos es limitada; el propio autor recomienda escalar los casos dificiles al 1,5B.
- Riesgo de alucinacion en campos ausentes: aunque la demo del autor marca valores que no aparecen en el texto fuente, en produccion conviene validar siempre el JSON contra el documento original.
- La model card incluye enlaces a productos de pago (packs de evaluacion, API de pago por peticion, terminal de auditoria) y el autor aclara que los listados estan pendientes y no se cobra; el modelo, los cuantizados y la demo son gratuitos.
- No se documentan sesgos especificos ni restricciones de uso comercial adicionales a la licencia Apache-2.0.
- No hay datos publicados de latencia ni throughput, por lo que las estimaciones de rendimiento en produccion deben medirse en el hardware objetivo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF
- Modelo bf16 fusionado: https://huggingface.co/heartandkarma/invoice-receipt-bank-statement-0.5b
- Variante de 1,5B en GGUF: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Demo interactiva: https://huggingface.co/spaces/heartandkarma/invoice-receipt-bank-statement-0.5b-demo
- Arena de benchmarks GGUF: https://huggingface.co/spaces/heartandkarma/amber-gguf-benchmark-arena
- Servidor MCP de evaluacion: https://amberprotocol.org/mcp
- Tienda del autor: https://amberprotocol.org/store
- API de pago por peticion: https://x402.amberprotocol.org
- Terminal de auditoria DID: https://t3.amberprotocol.org
- BankRecon: https://bankrecon.amberprotocol.org
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
