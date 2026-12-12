# heartandkarma/amber-fin-extract-1.5b-GGUF

## Resumen

amber-fin-extract-1.5b es un ajuste fino supervisado de Qwen2.5-1.5B-Instruct orientado a una única tarea: convertir documentos financieros con ruido de OCR (extractos bancarios, confirmaciones de tarifas de transporte, facturas de transportista y recibos) en un objeto JSON estricto con importes expresados en céntimos enteros. Lo publica el usuario heartandkarma bajo licencia Apache-2.0 y esta ficha concreta contiene los pesos cuantizados en formato GGUF, listos para Ollama y llama.cpp.

El modelo resuelve un problema muy acotado y medible: la extracción estructurada determinista, donde la salida debe validar contra un esquema JSON y los importes deben cuadrar al céntimo (tie-out). Con 1.543.714.304 parámetros (1,5B), la arquitectura es la de Qwen2.5 (transformer decoder-only denso), heredada íntegramente del modelo base y especializada mediante ajuste fino sobre un dataset sintético propio de 2.000 ejemplos (heartandkarma/amber-fin-extract-2k).

Es relevante por su perfil de despliegue: el artefacto Q4_K_M ocupa 986 MB y el Q8_0 unos 1.647 MB, de modo que la inferencia cabe en hardware modesto y en CPU, con temperatura 0 como configuración recomendada. El autor declara resultados perfectos sobre 24 documentos reservados evaluados con el propio fichero cuantizado, si bien se trata de una evaluación pequeña y autopublicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en el ejemplo de llama-server de la model card; contexto nativo de Qwen2.5-1.5B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (986,0 MB) y Q8_0 (1.646,6 MB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido con convert_hf_to_gguf.py y llama-quantize); pesos originales en safetensors en el repo del modelo base ajustado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar y RoPE, y no introduce cambios arquitectónicos: el trabajo se concentra en el ajuste fino supervisado sobre heartandkarma/amber-fin-extract-2k, un dataset de 2.000 ejemplos generado íntegramente de forma sintética en entorno limpio (clean-room), sin documentos de clientes ni datos propietarios según declara el autor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

La innovación relevante no es arquitectónica sino de contrato de salida: el modelo emite un único objeto JSON estricto con importes en céntimos enteros, lo que elimina la ambigüedad de redondeo en coma flotante y permite reconciliación contable exacta. La conversión a GGUF se realizó con el flujo estándar de llama.cpp (convert_hf_to_gguf.py seguido de llama-quantize), y el autor recomienda decodificación greedy (temperatura 0) y un máximo de 768 tokens de generación.

## Capacidades

- Extracción estructurada de documentos financieros a JSON estricto con importes en céntimos enteros.
- Procesamiento de extractos bancarios con ruido de OCR para producir asientos contables reconciliados al céntimo.
- Extracción de facturas de transportista, confirmaciones de tarifas de flete y recibos, incluyendo recargos (accessorials) y recargos por combustible.
- Generación determinista: con temperatura 0 y decodificación greedy produce salidas reproducibles, requisito habitual en pipelines contables.
- Conversacional en formato chat (tag conversational en Hugging Face), lo que permite invocarlo mediante plantillas de chat de Ollama y llama.cpp.
- Compatible con endpoints (tag endpoints_compatible) para su despliegue como servicio HTTP.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Razonamiento multi-paso y capacidades de agente: no documentadas; el uso previsto es extracción en un solo paso dentro de un agente externo (el autor publica integraciones MCP).
- Capacidades multilingües: limitadas al inglés según la model card.
- Visión y audio: no disponibles; el modelo es solo texto y asume que el OCR se realiza en una etapa previa.

## Casos de uso

- Conciliación bancaria automatizada: el modelo recibe el texto OCR de un extracto y devuelve un JSON con movimientos e importes en céntimos, lo que permite cuadrar saldos al céntimo sin post-procesado de redondeo; encaja en el flujo BankRecon que el propio autor comercializa.
- Auditoría de facturas de transporte: extracción de líneas de factura de transportista, recargos de combustible y cargos accesorios para generar informes de fugas de coste (freight audit), un caso en el que la exactitud del céntimo es crítica para reclamar diferencias.
- Contabilización de recibos y facturas en un ERP: el JSON de salida se mapea directamente a asientos contables, con validación de esquema previa a la inserción en base de datos.
- Procesamiento por lotes en CPU: con 986 MB en Q4_K_M, se puede ejecutar en servidores sin GPU para digitalizar archivos históricos de documentos financieros a bajo coste por página.
- Validación y control de calidad documental: comparar la suma de líneas extraídas con el total del documento (cents tie-out) para marcar automáticamente documentos sospechosos o mal digitalizados.
- Integración en agentes mediante MCP: el autor publica un servidor BankRecon MCP y una demo FreightAudit, de modo que un agente orquestador puede delegar la extracción a este modelo y continuar el razonamiento con los datos estructurados.
- Preprocesado para pipelines de datos: normalizar documentos heterogéneos a un esquema JSON único antes de alimentar modelos analíticos o almacenes de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos ejecutando el propio fichero Q4_K_M con llama-server sobre 24 documentos reservados, decodificación greedy y sin muestreo:

| Metrica | Q4_K_M GGUF |
|---|---|
| JSON valido | 100,0% |
| Coincidencia exacta de documento | 100,0% |
| Cuadre al centimo (cents tie-out) | 100,0% |
| F1 de campos | 1,0000 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de extracción alternativos. La evaluación disponible es pequeña (24 documentos), autopublicada y específica del dominio, por lo que debe interpretarse como indicio de calidad en la tarea, no como garantía generalizable.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con Q4_K_M y 1,7-2,2 GB con Q8_0, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en centros de datos, A100 o H100 quedan sobredimensionadas para este tamaño y solo se justifican por agregación de muchas instancias.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU discreta moderna e incluso en iGPU con memoria unificada suficiente.
- Despliegue: Ollama (ollama run hf.co/heartandkarma/amber-fin-extract-1.5b-GGUF:Q4_K_M), llama.cpp (llama-cli o llama-server con -c 4096 y puerto configurable). vLLM y TGI no están documentados para este artefacto GGUF en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; por el tamaño (1,5B) y la generación acotada a 768 tokens, se espera latencia de décimas de segundo a pocos segundos por documento en GPU y de segundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amber-fin-extract-1.5b (esta ficha) | 1,5B | 4.096 en el ejemplo de despliegue | Extracción financiera a JSON con céntimos enteros | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | Contexto nativo de Qwen2.5-1.5B: no disponible en la informacion proporcionada | Asistente generalista | Apache-2.0 | Safetensors y múltiples cuantizaciones de la comunidad |
| Alternativas especializadas en extracción de documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra su modelo base: Qwen2.5-1.5B-Instruct es un asistente generalista que puede extraer JSON con instrucciones, pero no está especializado en el esquema ni en el cuadre al céntimo; el ajuste fino sacrifica amplitud de capacidades a cambio de fiabilidad en el contrato de salida. No se dispone de datos de benchmarks comparativos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: está entrenado para extracción de documentos financieros en inglés; su rendimiento fuera de ese esquema no está evaluado y probablemente sea deficiente.
- Idioma: solo inglés según la model card; no se debe esperar buen comportamiento con documentos en castellano u otros idiomas.
- Evaluación limitada: los resultados del 100% provienen de 24 documentos reservados y de una evaluación autopublicada, sin validación independiente; el sobreajuste al dataset sintético es un riesgo real.
- Datos sintéticos: al entrenarse solo con datos sintéticos clean-room, puede no generalizar a la variabilidad real de OCR, plantillas de bancos o formatos de facturas no representados.
- Riesgo de alucinación: como cualquier modelo generativo, puede inventar campos o importes si la entrada es ambigua o está muy degradada; el cuadre al céntimo debe validarse siempre con comprobaciones deterministas posteriores.
- Sesgos: no documentados en la información disponible; al ser un modelo de extracción, el riesgo principal es de cobertura (formatos no vistos) más que de sesgo social.
- Licencia: Apache-2.0 permite uso comercial, pero el autor comercializa servicios propios (BankRecon, FreightAudit) que no forman parte de la licencia del modelo.
- Uso en producción: requiere fijar temperatura 0, validar el JSON contra esquema y verificar la suma de importes; no se documentan garantías de servicio ni SLA.
- Sin soporte documentado de tool calling ni de agentes multi-paso: la orquestación debe residir en un sistema externo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b-GGUF
- Modelo original (safetensors y benchmarks completos): https://huggingface.co/heartandkarma/amber-fin-extract-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Servicio BankRecon: https://bankrecon.amberprotocol.org
- Servicio FreightAudit: https://freightaudit.amberprotocol.org
- Demo BankRecon MCP: https://huggingface.co/spaces/heartandkarma/bankrecon-mcp
- Demo FreightAudit: https://huggingface.co/spaces/heartandkarma/freightaudit-demo
