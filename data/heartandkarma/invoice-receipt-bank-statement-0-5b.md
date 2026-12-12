# heartandkarma/invoice-receipt-bank-statement-0.5b

## Resumen

invoice-receipt-bank-statement-0.5b es un modelo de extracción de datos estructurados desarrollado por heartandkarma, un ajuste fino del modelo base Qwen2.5-0.5B-Instruct. Su función es convertir texto OCR ruidoso procedente de facturas, recibos y extractos bancarios en un único objeto JSON con importes expresados en céntimos enteros, sin prosa adicional y sin partidas omitidas. El modelo resuelve el problema clásico de la contabilidad automatizada: la conversión fiable de documentos financieros heterogéneos a datos estructurados que cuadren al céntimo.

Con 494 millones de parámetros, el modelo está pensado para ejecutarse en CPU de portátil o dispositivos de borde, lo que lo sitúa en una categoría distinta a los modelos de extracción de mayor tamaño. Se distribuye bajo licencia Apache-2.0, con pesos en bf16 (LoRA fusionada) y versiones GGUF Q4_K_M y Q8_0 para inferencia en CPU. Su relevancia actual radica en que ofrece una alternativa ligera y de bajo coste para pipelines de contabilidad y cuentas por pagar donde el despliegue en la nube no es viable.

El modelo se entrenó exclusivamente con datos sintéticos generados en un entorno clean-room (sin PII real), lo que elimina riesgos de privacidad en el conjunto de entrenamiento. Soporta cuatro familias de documentos con esquemas JSON predefinidos y fue evaluado en 250 documentos con layouts no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q4_K_M, Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parámetros. Sobre esta base se aplicó un ajuste fino mediante LoRA con rango r=16 y alpha=32, durante 2.0 épocas, con un coste de entrenamiento de 728 segundos en una NVIDIA L4. Los pesos resultantes se fusionaron en bf16 para su distribución. No se especifica en la información disponible si hubo fases adicionales de RLHF o DPO más allá del ajuste supervisado.

El conjunto de entrenamiento es heartandkarma/amber-fin-extract-2k, compuesto íntegramente por datos sintéticos generados en un entorno clean-room, sin PII real. El modelo fue entrenado para satisfacer invariantes aritméticos concretos: la suma de transacciones más el saldo inicial debe igualar el saldo final, la suma de cantidad por precio unitario debe igualar el subtotal, y subtotal más impuestos más propina debe igualar el total. Estas invariantes se verifican antes de publicar la salida. La evaluación se realizó sobre 250 documentos con 12 layouts que no aparecen en el entrenamiento, lo que descarta la memorización de cadenas del conjunto de entrenamiento.

## Capacidades

- Extracción de documentos financieros a JSON estricto: facturas de transporte (carrier_invoice), recibos comerciales (commercial_receipt), extractos bancarios (bank_statement) y confirmaciones de tarifas de flete (freight_rate_confirmation).
- Salida determinista con importes en céntimos enteros, sin cadenas decimales ni prosa.
- Cumplimiento de invariantes aritméticas verificables (cuadre de totales, subtotales y saldos).
- Generación de JSON válido en el 100% de los casos según el benchmark del autor.
- Soporte de conversación multi-turno mediante plantilla de chat (apply_chat_template), heredado del modelo base.
- Capacidad de ejecución en CPU y dispositivos de borde gracias a su tamaño reducido y a las cuantizaciones GGUF.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Automatización de cuentas por pagar: el modelo procesa facturas de transporte y confirmaciones de tarifas de flete, extrayendo números de factura, transportista, referencias de carga y desglose de importes en céntimos, lo que permite alimentar directamente sistemas contables como QuickBooks sin intervención manual.
- Conciliación bancaria: a partir del texto OCR de extractos bancarios, el modelo genera un JSON con saldo inicial, saldo final, lista de transacciones con importes negativos para débitos y totales de débito y crédito, facilitando la verificación de que la suma cuadra con el saldo final.
- Digitalización de recibos en el punto de venta: al ejecutarse en CPU de portátil o dispositivos de borde (Q4_K_M de 398 MB), permite extraer partidas, impuestos y propinas de recibos comerciales en entornos sin conectividad o con requisitos de privacidad estrictos.
- Procesamiento por lotes de documentos históricos: la ventana de contexto no está documentada, pero el modelo está diseñado para entradas de texto OCR de documentos individuales, lo que lo hace adecuado para pipelines que procesan grandes volúmenes de facturas archivadas.
- Integración en flujos de contabilidad automatizada: la salida JSON con céntimos enteros elimina errores de redondeo en la agregación de totales, y las invariantes aritméticas permiten validar automáticamente cada extracción antes de registrarla.
- Despliegue en entornos con recursos limitados: mediante Ollama o llama.cpp con GGUF Q4_K_M (398 MB), el modelo puede ejecutarse en Raspberry Pi o portátiles sin GPU, cubriendo casos de uso de extracción documental en campo o en sucursales.
- Generación de datos sintéticos de entrenamiento: dado que el modelo fue entrenado con datos sintéticos, puede servir como referencia para generar pares documento-JSON en la construcción de nuevos conjuntos de datos financieros.

## Benchmarks y rendimiento

Evaluación sobre 250 documentos con layouts no vistos en entrenamiento (held-out, layout-disjoint):

| Modelo | JSON válido | Coincidencia exacta de documento | Cuadre al céntimo | F1 de campos |
|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B-Instruct (base, 0.5B) | 98,0% | 2,8% | 4,4% | 0,6653 |
| invoice-receipt-bank-statement-0.5b (bf16 fusionado, 0.5B) | 100,0% | 100,0% | 100,0% | 1,0000 |
| Q4_K_M GGUF (evaluado con llama-server, muestra de 24 documentos) | 100,0% | 100,0% | 100,0% | 1,0000 |

Tamaños de las cuantizaciones: Q4_K_M 398 MB, Q8_0 531 MB. El autor advierte que los 250 documentos de evaluación utilizan layouts de tabla, cabecera y ruido que no aparecen en el entrenamiento, por lo que no se trata de memorización del conjunto de entrenamiento, pero tampoco es una afirmación sobre faxes reales.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1 GB para los pesos (494 millones de parámetros a 2 bytes por parámetro), más memoria para el contexto y las activaciones.
- GPU recomendadas: NVIDIA L4 (utilizada para el entrenamiento), así como cualquier GPU con al menos 2 GB de VRAM para bf16. Para las versiones GGUF, no se requiere GPU.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU de portátil.
- Opciones de despliegue: transformers (bf16), llama.cpp, Ollama (comando `ollama run hf.co/heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF:Q4_K_M`), llama-server, text-generation-inference (el tag indica compatibilidad con endpoints).
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la versión 0.5B está pensada para velocidad en CPU de portátil y dispositivos de borde, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| invoice-receipt-bank-statement-0.5b | 494 M | No disponible | Apache-2.0 | Hugging Face (safetensors + GGUF) | Especializado en extracción financiera, JSON con céntimos enteros |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | No disponible | Apache-2.0 | Hugging Face | Modelo base generalista; F1 de campos de 0,6653 en la tarea de extracción |
| amber-fin-extract-1.5b (mismo autor) | 1.500 M (aprox.) | No disponible | No disponible | Hugging Face (GGUF) | Versión mayor del mismo autor; Q4_K_M de ~986 MB, pensado para portátil o GPU pequeña |

No se dispone de información sobre otros modelos comparables de extracción documental en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha evaluado su rendimiento en otros idiomas.
- La evaluación se realizó exclusivamente sobre datos sintéticos con layouts controlados; el autor advierte explícitamente que no es una afirmación sobre faxes o documentos reales con ruido extremo.
- Riesgo de alucinación en documentos con OCR muy degradado o layouts atípicos: aunque las invariantes aritméticas permiten detectar incoherencias, el modelo podría generar valores plausibles pero incorrectos.
- La longitud de contexto no está documentada, lo que limita la planificación de pipelines con documentos extensos.
- El modelo está especializado en cuatro familias de documentos concretas; no es un modelo generalista y su rendimiento fuera de esos esquemas no está garantizado.
- Aunque la licencia Apache-2.0 permite uso comercial sin atribución, el autor no ofrece garantías sobre la exactitud en producción; se recomienda validar las invariantes aritméticas antes de registrar cualquier extracción.
- No se menciona soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran interacción con herramientas externas.
- El conjunto de entrenamiento es 100% sintético, lo que elimina riesgos de PII pero puede introducir un sesgo hacia los layouts sintéticos utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/invoice-receipt-bank-statement-0.5b
- Versión GGUF: https://huggingface.co/heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Versión 1.5B del mismo autor: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b-GGUF
