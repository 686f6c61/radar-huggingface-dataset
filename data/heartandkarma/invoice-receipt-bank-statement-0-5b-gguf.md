# heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF

## Resumen

invoice-receipt-bank-statement-0.5b-GGUF es una familia de cuantizaciones GGUF (Q4_K_M y Q8_0) del modelo heartandkarma/invoice-receipt-bank-statement-0.5b, un ajuste fino mediante LoRA sobre Qwen/Qwen2.5-0.5B-Instruct. Lo desarrolla el usuario heartandkarma y resuelve un problema muy concreto: convertir facturas, recibos y extractos bancarios en texto plano a JSON estricto con importes en centimos enteros, ejecutandose en CPU de portatil sin GPU ni Python ni clave de API.

El modelo base tiene 494.032.768 parametros (0,5B) y hereda la arquitectura transformer decoder-only de la familia Qwen2.5, con una ventana de contexto nativa de 32.768 tokens en el modelo original. La version cuantizada Q4_K_M ocupa 398 MB y la Q8_0 531 MB, lo que lo situa en la categoria de modelos tiny para extraccion documental en el borde.

Su relevancia actual radica en la combinacion de tres factores: licencia Apache-2.0, datos de entrenamiento 100% sinteticos generados en clean-room (sin PII ni datos raspados) y un formato de salida orientado a cuadre contable (los centimos deben sumar exactamente). El autor declara un 100% de coincidencia exacta y de cuadre de centimos sobre un split de validacion de 250 documentos con 12 layouts no vistos en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino LoRA sobre el modelo base |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5; en la practica el autor documenta uso con `-c 4096` en llama-server |
| Tipos de cuantizacion | Q4_K_M (398 MB) y Q8_0 (531 MB) |
| Idiomas soportados | Ingles (declarado en la model card; documentos no ingleses fuera de alcance) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 y alpha 32 durante 2,0 epocas, con un coste de entrenamiento declarado de 728 segundos en una NVIDIA L4. El resultado se fusiono en bf16 y posteriormente se cuantizo a GGUF en dos variantes.

Los datos de entrenamiento proceden del dataset heartandkarma/amber-fin-extract-2k, generado de forma 100% sintetica mediante un generador deterministico publicado. No se usaron documentos reales, PII, datos raspados ni material propietario. El split de evaluacion consta de 250 documentos con 12 layouts que no aparecen en el conjunto de entrenamiento, lo que permite medir generalizacion a formatos nuevos. La innovacion principal no es arquitectonica sino de formato de salida: el modelo emite JSON con importes en centimos enteros, lo que evita errores de redondeo en coma flotante y permite verificar el cuadre contable (subtotal + impuestos + propina = total) de forma exacta.

## Capacidades

- Extraccion de documentos financieros a JSON estricto: facturas comerciales, recibos de venta y extractos bancarios.
- Salida estructurada con esquema definido por el usuario en la propia prompt (doc_type, merchant, date, items con descripcion, cantidad, precio unitario y total de linea, subtotal, impuestos, propina, total y divisa).
- Importes en centimos enteros, lo que facilita el cuadre aritmetico exacto.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-Instruct.
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`) mediante llama-server.
- Ejecucion en CPU sin dependencias de Python, GPU ni servicios externos.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento extendido documentados.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Triage masivo de recibos en aplicaciones de escritorio: el modelo Q4_K_M de 398 MB se integra en una app offline que procesa lotes de recibos en CPU y emite JSON con centimos enteros, sin enviar documentos a la nube.
- Preprocesado en pipelines contables: se usa como primera etapa para convertir facturas y recibos en registros estructurados que luego se cargan en un ERP o en una hoja de calculo, aprovechando el cuadre exacto de centimos.
- Digitalizacion de extractos bancarios en pequenas asesorias: el modelo extrae lineas de movimiento y totales a JSON para conciliacion manual o semiautomatica, con la ventaja de que los datos no salen del equipo.
- Automatizacion en el borde (edge): despliegue en mini-PC, Raspberry Pi o portatiles sin GPU para digitalizar tickets en el punto de venta o en almacen.
- Escalado jerarquico de extraccion: el 0,5B actua como filtro de volumen y los documentos con layouts mas sucios se escalan al modelo hermano de 1,5B (986 MB) que el autor comercializa por separado.
- Prototipado rapido con Ollama: un unico comando (`ollama run hf.co/heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF:Q4_K_M`) permite validar el flujo de extraccion antes de invertir en infraestructura.
- Integracion en agentes via MCP: el autor publica servidores MCP (BankRecon, FreightAudit) que pueden consumir este modelo como extractor local previo a la reconciliacion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de 250 documentos con 12 layouts no vistos. La fila Q4_K_M se re-evaluo sobre los pesos cuantizados con llama-server en una muestra de 24 documentos.

| Modelo | JSON valido | Coincidencia exacta de documento | Cuadre de centimos | F1 de campos |
|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B-Instruct (base, 0,5B) | 98,0% | 2,8% | 4,4% | 0,6653 |
| invoice-receipt-bank-statement-0.5b (bf16 fusionado, 0,5B) | 100,0% | 100,0% | 100,0% | 1,0000 |
| Q4_K_M GGUF (llama-server, muestra de 24 documentos) | 100,0% | 100,0% | 100,0% | 1,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas de tarea especifica declaradas por el autor, no verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el consumo de RAM ronda los 400-600 MB para Q4_K_M y 550-750 MB para Q8_0, incluyendo overhead de llama.cpp.
- GPU recomendadas: no necesarias. En caso de usarse GPU, cualquier tarjeta con 2 GB o mas de VRAM es suficiente.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) y en CPU de portatiles modernos.
- Opciones de despliegue: Ollama (recomendado por el autor), llama.cpp (`llama-cli` y `llama-server` con endpoint compatible con OpenAI), y cualquier runtime que acepte GGUF.
- Latencia y throughput: el autor afirma que es "varias veces mas rapido en CPU" que el modelo hermano de 1,5B, pero no publica cifras concretas de tokens por segundo ni latencia por documento. No disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| invoice-receipt-bank-statement-0.5b-GGUF (este) | 0,5B | 32.768 (base) | Apache-2.0 | GGUF | Extraccion documental financiera a JSON con centimos enteros |
| heartandkarma/amber-fin-extract-1.5b-GGUF | 1,5B | no disponible | Apache-2.0 (segun repo hermano) | GGUF (986 MB) | Misma tarea, mejor en layouts sucios segun el autor |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache-2.0 | safetensors, GGUF | Modelo generalista; sin ajuste para extraccion financiera |
| Document extraction con LLM generalistas (p. ej. Llama 3.2 3B Instruct) | 3B | 128K | Llama Community License | safetensors, GGUF | Extraccion generica; requiere prompting cuidadoso y no garantiza cuadre de centimos |

La ventaja diferencial de este modelo frente a alternativas generalistas es el formato de salida verificado (JSON valido, cuadre exacto de centimos y F1 de campos de 1,0 en el split declarado) con un tamano de 398 MB. Su limitacion frente al 1,5B del mismo autor es la robustez ante layouts muy degradados.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el rendimiento en documentos reales con ruido, arrugas, sellos o escaneos de baja calidad puede degradarse respecto a las metricas declaradas.
- La escritura manual, los sellos, el OCR con digitos corruptos, los extractos de varias paginas y los documentos no ingleses estan explicitamente fuera de alcance.
- Riesgo de alucinacion en campos no presentes en el documento; el autor recomienda verificar siempre el cuadre de centimos antes de contabilizar.
- Solo soporta ingles; no se declaran capacidades multilingues.
- El contexto practico documentado es de 4096 tokens en llama-server, muy por debajo de los 32.768 del modelo base, lo que limita el tamano de documento procesable por pasada.
- Las metricas del 100% provienen del propio autor y de una muestra pequena (24 documentos) para la fila Q4_K_M; no hay evaluacion independiente.
- Aunque la licencia es Apache-2.0, el autor comercializa servicios gestionados (BankRecon, FreightAudit) y modelos hermanos; conviene revisar los terminos de los servidores MCP si se integran en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: madurez y soporte comunitario muy limitados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF
- Modelo base del ajuste (bf16): https://huggingface.co/heartandkarma/invoice-receipt-bank-statement-0.5b
- Modelo hermano de 1,5B: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Servicio gestionado BankRecon: https://bankrecon.amberprotocol.org
- Servicio gestionado FreightAudit: https://freightaudit.amberprotocol.org
- Servidor MCP BankRecon: https://huggingface.co/spaces/heartandkarma/bankrecon-mcp
- Coleccion completa del autor: https://huggingface.co/collections/6b1cdb327c5d0864f8c1ec44
