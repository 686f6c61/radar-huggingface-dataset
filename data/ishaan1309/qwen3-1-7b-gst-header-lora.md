# Ishaan1309/qwen3-1.7b-gst-header-lora

## Resumen

qwen3-1.7b-gst-header-lora es un adaptador LoRA publicado por Ishaan1309 sobre el modelo base Qwen/Qwen3-1.7B. Su proposito es convertir el texto escaneado de la cabecera de una factura GST india (etiquetas mixtas en hindi e ingles, con errores tipicos de OCR) en un objeto JSON estructurado con seis campos: doc_type, payment_mode, vendor_name, gstin, invoice_date (en formato YYYY-MM-DD) y total_inr. El adaptador se ha entrenado en fp16 sobre una GPU T4 con 1.500 filas sinteticas, en el marco de un ejercicio practico (Digital Darwin home assignment, seccion B).

Se trata de un ajuste fino ligero (PEFT/LoRA) que no modifica la arquitectura del transformer subyacente ni sus pesos originales; solo anade matrices de bajo rango. El repositorio ocupa aproximadamente 0,1 GB y contiene unicamente los pesos del adaptador en safetensors, no el modelo completo. El modelo base Qwen3-1.7B aporta la ventana de contexto y las capacidades multilingues, mientras que el adaptador especializa la salida hacia la extraccion de campos concretos de facturas.

Su relevancia es acotada pero clara: demuestra que un modelo pequeno (1.700 millones de parametros) puede alcanzar extraccion estructurada perfecta en un dominio muy estrecho mediante LoRA y un conjunto de datos sintetico de tamano moderado. Es un ejemplo util de destilacion de tarea sobre un modelo abierto, aunque su alcance queda limitado al formato de cabecera GST descrito y a la distribucion de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-1.7B tiene 1.700 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (entrenado en fp16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | hindi e ingles (etiquetas mixtas en las facturas GST); no se documentan otros |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El ajuste se realiza con PEFT/LoRA, de modo que se congela el modelo base y se entrenan matrices de bajo rango insertadas en las capas. El entrenamiento se ejecuto en fp16 sobre una GPU T4 con 1.500 filas sinteticas generadas para la tarea de extraccion de cabeceras de facturas GST. No se documentan hiperparametros de LoRA (rango, alpha, capas objetivo), numero de epocas, tasa de aprendizaje ni composicion exacta del dataset.

La inferencia debe realizarse con la plantilla de chat de Qwen3, utilizando el SYSTEM_PROMPT definido en common.SYSTEM_PROMPT y desactivando el modo de razonamiento mediante enable_thinking=False (etiquetas think desactivadas). El repositorio incluye un script predict.py que acepta --model-dir, --input y --output para procesar ficheros JSONL. No se describen innovaciones tecnicas adicionales mas alla del propio ajuste LoRA.

## Capacidades

- Extraccion de informacion estructurada: convierte texto de cabecera de factura GST en JSON con los campos doc_type, payment_mode, vendor_name, gstin, invoice_date y total_inr.
- Normalizacion de fechas al formato YYYY-MM-DD.
- Tolerancia a errores de OCR y a etiquetas mixtas en hindi e ingles, segun la descripcion del autor.
- Generacion de JSON valido (100 % en el conjunto evaluado por el autor).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso; de hecho, la inferencia recomendada desactiva el modo de razonamiento.
- Capacidades multilingues limitadas a hindi e ingles en el dominio de facturas.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Automatizacion de cuentas por pagar: el adaptador recibe el texto OCR de la cabecera de una factura GST y devuelve un JSON con proveedor, GSTIN, fecha e importe, listo para volcar en un ERP sin intervencion manual.
- Digitalizacion masiva de facturas: procesamiento por lotes de ficheros JSONL mediante predict.py, adecuado para pipelines nocturnos de conversion de documentos escaneados a registros estructurados.
- Validacion de proveedores: extraccion del GSTIN y del nombre del proveedor para contrastarlos contra un maestro de terceros y detectar facturas fraudulentas o mal emitidas.
- Conciliacion contable: el campo total_inr y la invoice_date normalizada permiten casar facturas con asientos contables y detectar duplicados por fecha e importe.
- Preprocesamiento para RAG financiero: el JSON extraido se indexa en una base documental para consultas posteriores sobre gasto por proveedor o por periodo.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo de 1.700 millones de parametros, puede desplegarse en una sola GPU T4 o en hardware consumer para pruebas de concepto.
- Extraccion en flujos con documentos en hindi e ingles: la mezcla de idiomas en las etiquetas de la cabecera es el escenario nativo del adaptador.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre su conjunto de validacion sintetico:

| Modelo | JSON valido | F1 de campo (macro) | Exact match |
|---|---|---|---|
| Qwen3-1.7B base (zero-shot) | 100,0 % | 0,765 | 10,0 % |
| Qwen3-1.7B + LoRA (este adaptador) | 100,0 % | 1,000 | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la evaluacion del autor sobre datos sinteticos y no deben extrapolarse a facturas reales sin validacion propia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa unos 0,1 GB y se suma al modelo base Qwen3-1.7B. En fp16, el modelo base requiere del orden de 3,4 GB solo para pesos, mas memoria para el contexto y el runtime.
- GPU recomendadas: el autor entreno en una NVIDIA T4, por lo que la inferencia cabe holgadamente en T4, L4, A10, A100 y H100.
- GPU consumer: un modelo de 1.700 millones de parametros en fp16 o int8 cabe en tarjetas con 8 GB o mas de VRAM (RTX 3060, 4060, 4070 y superiores). En cuantizacion de 4 bits podria caber en GPUs de 4-6 GB, aunque no se documentan pesos GGUF del adaptador.
- Opciones de despliegue: el repositorio proporciona predict.py con PEFT; tambien puede servirse con vLLM o TGI cargando el adaptador LoRA sobre el modelo base. No se documentan recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-gst-header-lora | 1.700 M (base) + LoRA | no disponible | LoRA especializado en extraccion GST | no disponible | Hugging Face (adaptador) |
| Qwen/Qwen3-1.7B | 1.700 M | no disponible en esta ficha | Modelo base generalista | no disponible en esta ficha | Hugging Face |
| Alternativas de extraccion de facturas | no disponible | no disponible | Modelos especializados o APIs comerciales | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con otros adaptadores o modelos especializados en extraccion de facturas GST.

## Limitaciones y advertencias

- Entrenado exclusivamente con 1.500 filas sinteticas: el rendimiento perfecto reportado (F1 1,000, exact match 100 %) procede de datos generados de forma sintetica y no garantiza generalizacion a facturas reales con ruido OCR variado.
- Dominio muy estrecho: solo cubre los seis campos de la cabecera GST descritos; no procesa lineas de detalle, impuestos por item ni otros formatos de factura.
- Idiomas limitados a hindi e ingles en el contexto de facturas indias; no se documenta comportamiento en otros idiomas.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar valores de GSTIN, importes o fechas si el texto de entrada es ambiguo o esta muy degradado; se recomienda validacion posterior de campos criticos.
- Licencia no disponible: no se especifica la licencia del adaptador, lo que impide confirmar si el uso comercial esta permitido. Ademas, la licencia final depende de la del modelo base Qwen3-1.7B.
- Sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta, y sin pipeline declarado; no hay evidencia de uso en produccion.
- Requiere seguir el protocolo de inferencia del autor (SYSTEM_PROMPT de common.SYSTEM_PROMPT, plantilla de chat Qwen3 y enable_thinking=False); desviarse de el puede degradar la calidad del JSON.
- No se documentan sesgos especificos, pero el entrenamiento con datos sinteticos puede reflejar los sesgos de la plantilla de generacion utilizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan1309/qwen3-1.7b-gst-header-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados.
