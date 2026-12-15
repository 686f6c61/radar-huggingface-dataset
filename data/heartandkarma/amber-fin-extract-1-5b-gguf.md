# heartandkarma/amber-fin-extract-1.5b-GGUF

## Resumen

amber-fin-extract-1.5b-GGUF es la version cuantizada en formato GGUF del modelo heartandkarma/amber-fin-extract-1.5b, un ajuste fino (fine-tune) de Qwen/Qwen2.5-1.5B-Instruct orientado a una tarea muy concreta: convertir documentos financieros con ruido de OCR (extractos bancarios, confirmaciones de tarifas de transporte, facturas de transportistas y recibos) en un unico objeto JSON estricto con importes expresados en centimos enteros (integer-cents). Lo publica el usuario heartandkarma bajo licencia Apache-2.0 y esta pensado para ejecutarse en local con llama.cpp u Ollama.

El modelo parte de la arquitectura transformer de Qwen2.5-1.5B-Instruct, con aproximadamente 1.543 millones de parametros (1.543.714.304 segun los metadatos del Hub), y se distribuye en dos cuantizaciones: Q4_K_M (986,0 MB) y Q8_0 (1646,6 MB). Su relevancia actual radica en que ofrece una alternativa gratuita y ejecutable en CPU o GPU de gama baja para tareas de extraccion estructurada de documentos contables, un nicho donde los modelos generalistas suelen fallar al producir JSON valido o al cuadrar los importes.

El autor acompania el modelo con un dataset sintetico de entrenamiento (heartandkarma/amber-fin-extract-2k), una demo gratuita de conversion CSV a formato IIF de QuickBooks y una arena de benchmarks de 12 modelos GGUF de 1.5B. La model card incluye tambien referencias a productos de pago (packs de evaluacion y APIs) que el propio autor marca como temporalmente no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 4096) |
| Tipos de cuantizacion | Q4_K_M (986,0 MB) y Q8_0 (1646,6 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido con convert_hf_to_gguf.py y llama-quantize) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen2.5-1.5B-Instruct, un transformer denso de aproximadamente 1,5B de parametros. La model card no detalla la arquitectura interna mas alla de indicar el modelo base, pero si especifica el proceso de conversion: los pesos se convirtieron a GGUF mediante el script convert_hf_to_gguf.py de llama.cpp y posteriormente se cuantizaron con llama-quantize a Q4_K_M y Q8_0.

El ajuste fino se realizo sobre el dataset sintetico heartandkarma/amber-fin-extract-2k, compuesto por filas de facturas y confirmaciones de tarifas de transporte. La model card menciona que el modelo se entreno con LoRA (invita a "re-ejecutar el LoRA"), aunque no se especifican hiperparametros, numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. La innovacion tecnica principal es el formato de salida: un unico objeto JSON estricto con importes en centimos enteros, disenado para evitar errores de redondeo en tareas contables y para facilitar el cuadre (tie-out) de saldos.

## Capacidades

- Extraccion estructurada de documentos financieros: convierte extractos bancarios, confirmaciones de tarifas de transporte (rate confirmations), facturas de transportistas y recibos en un objeto JSON estricto.
- Salida en centimos enteros (integer-cents) para evitar errores de coma flotante en calculos contables.
- Tolerancia a ruido de OCR: el modelo esta entrenado para manejar texto procedente de OCR imperfecto.
- Generacion de JSON valido: la model card reporta un 100,0% de JSON valido en la evaluacion del artefacto Q4_K_M.
- Cuadre de importes (cents tie-out): capacidad de verificar que los importes extraidos cuadran entre si.
- Soporte conversacional basico heredado de Qwen2.5-1.5B-Instruct (tag conversational en el Hub).
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking) en la informacion disponible.

## Casos de uso

- Conciliacion bancaria automatizada: el modelo extrae los movimientos de un extracto bancario en JSON con importes en centimos enteros, lo que permite cuadrar el saldo final contra la suma de movimientos sin errores de redondeo. Es adecuado porque su entrenamiento especifico en documentos financieros con ruido de OCR reduce las alucinaciones en campos numericos.
- Auditoria de facturas de transporte (freight audit): a partir de una confirmacion de tarifas y la factura del transportista, el modelo genera dos objetos JSON comparables para detectar discrepancias entre lo pactado y lo facturado. La model card menciona explicitamente el caso de rate confirmations y carrier invoices.
- Conversion de CSV a QuickBooks IIF: el modelo produce el JSON intermedio que alimenta un conversor CSV a IIF (formato de importacion de QuickBooks). La demo gratuita del autor muestra este flujo con filas sinteticas y asientos de doble entrada.
- Procesamiento por lotes en local sin coste de API: al ser un GGUF de 1,5B ejecutable con llama.cpp u Ollama, se puede desplegar en una maquina local para procesar miles de recibos sin depender de servicios en la nube. Adecuado para pymes con requisitos de privacidad de datos financieros.
- Extraccion de datos para ERP o software contable: el JSON estricto con centimos enteros se integra directamente en pipelines de ingesta contable, evitando post-procesado de texto libre y reduciendo errores de parseo.
- Validacion y control de calidad de OCR: el modelo actua como capa de verificacion sobre el texto OCR de un documento, devolviendo un JSON estructurado que permite comprobar si los campos extraidos son coherentes (por ejemplo, que la suma de lineas coincide con el total).
- Prototipado de extractores personalizados: el dataset de entrenamiento publico (amber-fin-extract-2k) y la posibilidad de re-ejecutar el LoRA permiten adaptar el modelo a otros dominios documentales con un coste de computo bajo.

## Benchmarks y rendimiento

La model card reporta resultados medidos sobre el propio artefacto Q4_K_M ejecutado con llama-server sobre 24 documentos reservados (held-out), con decodificacion greedy y sin muestreo:

| Metrica | Q4_K_M GGUF |
|---|---|
| JSON valido | 100,0% |
| Coincidencia exacta de documento | 100,0% |
| Cuadre de centimos (cents tie-out) | 100,0% |
| Field F1 | 1,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor menciona una "12-model GGUF Benchmark Arena" en un Space de Hugging Face donde se comparan 12 auditores de 1,5B (base frente a fine-tuned) fila a fila sobre 200 filas reservadas por modelo, pero no se incluyen los resultados numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M (986 MB de pesos) y 1,7 GB para Q8_0 (1646,6 MB), mas el overhead de la KV cache segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; el modelo es lo bastante pequeno para ejecutarse tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: Ollama (ollama run hf.co/heartandkarma/amber-fin-extract-1.5b-GGUF:Q4_K_M), llama.cpp (llama-cli y llama-server), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El ejemplo de la model card sugiere -n 768 --temp 0 para generacion determinista y -c 4096 para el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| amber-fin-extract-1.5b-GGUF | ~1,5B | No disponible | Apache-2.0 | GGUF | Fine-tune especializado en extraccion financiera con centimos enteros |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (segun documentacion de Qwen) | Apache-2.0 | Safetensors, GGUF | Modelo base generalista; no especializado en extraccion financiera estricta |
| heartandkarma/amber-fin-extract-1.5b | ~1,5B | No disponible | Apache-2.0 | Safetensors | Version sin cuantizar del mismo modelo; misma tarea |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato; el rendimiento relativo frente a Qwen2.5-1.5B-Instruct base no esta cuantificado en la model card mas alla de la mencion a la arena de benchmarks del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada. Al ser un fine-tune sobre datos sinteticos, puede heredar sesgos del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinacion: aunque la evaluacion reporta 100% de JSON valido y coincidencia exacta en 24 documentos, el tamano reducido (1,5B) y el entrenamiento sobre datos sinteticos implican riesgo de generalizacion limitada a documentos reales fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles (language: en). La longitud de contexto no esta documentada; el ejemplo de servidor usa 4096 tokens, lo que puede ser insuficiente para documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion. No obstante, la model card menciona productos de pago del autor (packs de evaluacion, APIs) que no forman parte de la licencia del modelo.
- Caveats para produccion: la model card incluye referencias a productos de pago marcados como "temporalmente no disponibles" y enlaces de afiliado/UTM; el modelo en si es gratuito y Apache-2.0. La evaluacion se realizo sobre solo 24 documentos, una muestra pequena que no garantiza el rendimiento en produccion. El modelo no hace OCR por si mismo: requiere texto ya extraido.
- La model card contiene afirmaciones comerciales y enlaces promocionales que deben tratarse con cautela; los datos de rendimiento son autoinformados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b-GGUF
- Modelo base sin cuantizar: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Benchmark Arena (Space): https://huggingface.co/spaces/heartandkarma/amber-gguf-benchmark-arena
- Servidor MCP de evaluacion: https://amberprotocol.org/mcp
- Demo gratuita CSV a QuickBooks: https://amberprotocol.org/tools/bank-statement-to-quickbooks-free
- Demo FreightAudit: https://freightaudit.amberprotocol.org/
- Tienda del autor (packs de pago): https://amberprotocol.org/store
- API x402: https://x402.amberprotocol.org
- Terminal 3 DID Auditor: https://t3.amberprotocol.org
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
