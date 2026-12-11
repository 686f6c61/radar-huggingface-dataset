# hf-intelligence-index/qwen2.5-0.5b-invoices-lora

## Resumen

El modelo `qwen2.5-0.5b-invoices-lora` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-0.5B-Instruct` que convierte el texto plano de una factura de proveedor en un objeto JSON con nueve campos contables estructurados (proveedor, numero de factura, fechas, divisa, importes neto, de impuestos y total). Lo publica la organizacion `hf-intelligence-index` como artefacto de demostracion de su flujo de trabajo "ML Intern" y esta pensado exclusivamente para la tarea de extraccion de campos de facturas en ingles.

El modelo base es un transformer decoder-only de 0,5 mil millones de parametros de la familia Qwen2.5, con una ventana de contexto de 32.768 tokens (segun las especificaciones publicas de Qwen2.5). El adaptador anade 70,4 MB de pesos LoRA con rango 32 sobre todas las capas lineales, y se entrena con SFT (TRL `SFTTrainer`) calculando la perdida unicamente sobre la respuesta JSON del asistente.

Su relevancia es acotada pero clara: demuestra que con 475 ejemplos y menos de dos minutos de entrenamiento en una unica GPU A10G se puede saturar una tarea de extraccion estructurada sobre un generador de facturas concreto. Sirve como plantilla reproducible para quien quiera adaptar un modelo pequeno a un esquema propio, no como extractor listo para produccion sobre facturas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base) + 70,4 MB de pesos LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con secuencia de 1024 y ejemplos de hasta 564 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el merge produce pesos del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only denso con atencion causal estandar, RoPE y las capas lineales habituales (q, k, v, o, gate, up, down). El LoRA usa r=32, alpha=32, dropout=0,05 y `target_modules="all-linear"`, es decir, cubre todas las proyecciones lineales del bloque transformer. El entrenamiento se hizo con TRL `SFTTrainer`, `completion_only_loss=True`, AdamW fusionado, learning rate 2e-4 con schedule coseno y 3 % de warmup, 3 epocas (90 pasos de optimizador), batch efectivo de 16 y precision bf16.

Los datos son 500 facturas sinteticas del dataset `hf-intelligence-index/supplier-invoices`, divididas en 475 para entrenamiento y 25 para evaluacion (`train_test_split(test_size=0.05, seed=42)`). La longitud maxima por ejemplo es de 564 tokens (p99 de 539), con secuencia de entrenamiento de 1024 sin truncamiento. El entrenamiento completo consumio 1,9 GiB de pico en una unica A10G-small y duro aproximadamente 101 segundos. La perdida de entrenamiento se estabilizo en torno a 1,6e-4 hacia el paso 90, lo que indica saturacion de la tarea sobre este generador de datos.

## Capacidades

- Extraccion de campos de facturas en texto plano a JSON con exactamente nueve claves: `supplier`, `invoice_number`, `invoice_date`, `due_date`, `po_number`, `currency`, `net_amount`, `tax_amount` y `total_amount`.
- Normalizacion de fechas a ISO `YYYY-MM-DD`, importes como numeros (no cadenas) y divisa como codigo ISO 4217.
- Emision de `po_number` como `null` cuando la factura no tiene referencia de pedido.
- Respuesta en JSON puro, sin prosa ni bloques de codigo, cuando se le pasa la factura como unico mensaje de usuario.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct (no reforzada por el adaptador).
- No soporta tool calling especifico, agentes multi-paso, vision, audio ni modo de razonamiento explicito mas alla de lo que aporta el modelo base.

## Casos de uso

- Prototipado de pipelines de cuentas a pagar: usar el adaptador como extractor inicial sobre facturas sinteticas o de formato controlado para validar el esquema JSON antes de invertir en un modelo mayor o en un OCR especializado. El bajo coste de inferencia (modelo de 0,5B) permite procesar lotes grandes en CPU o en una GPU consumer.
- Generacion de datos de entrenamiento: el adaptador puede etiquetar facturas sinteticas adicionales del mismo generador para ampliar el conjunto de entrenamiento de un extractor posterior, dado que la tarea esta saturada sobre ese dominio.
- Plantilla de fine-tuning para esquemas propios: sirve como referencia reproducible (LoRA r=32, `all-linear`, `completion_only_loss`, 3 epocas, A10G) para quien quiera adaptar Qwen2.5-0.5B-Instruct a un esquema de factura distinto, cambiando solo el dataset.
- Demostracion en notebooks y entornos educativos: el tamano del adaptador (70,4 MB) y del modelo base permite cargarlo en un portatil con GPU modesta y mostrar el ciclo completo de extraccion estructurada con LoRA.
- Extraccion en entornos con recursos muy limitados: al ser un modelo de 0,5B, se puede desplegar en CPU con llama.cpp u Ollama tras convertir el modelo fusionado, para tareas de extraccion de bajo volumen donde la latencia no es critica.
- Evaluacion comparativa de tecnicas de PEFT: sirve como linea base para medir el impacto de distintos rangos LoRA, modulos objetivo o estrategias de enmascarado de perdida sobre una tarea de extraccion estructurada concreta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las 25 facturas reservadas para evaluacion, con decodificacion greedy:

| Metrica | Resultado |
|---|---|
| JSON que parsean correctamente | 25/25 (1,00) |
| Coincidencia exacta de los 9 campos (object exact match) | 25/25 (1,00) |
| Precision media por campo (9 campos) | 1,00 |

Los importes se comparan con tolerancia de ±0,01 y las cadenas de forma insensible a mayusculas y espacios. El autor advierte que el conjunto de evaluacion es pequeno (25 filas) y proviene del mismo generador que el de entrenamiento, por lo que 1,00 significa que el formato se ha aprendido limpiamente, no que el modelo generalice a facturas de otros proveedores. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia del modelo base en bf16: aproximadamente 1 GiB de VRAM para los pesos (0,5B parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- Inferencia en cuantizacion de 4 bits: menos de 1 GB de VRAM, apto para GPUs integradas y CPU.
- GPU recomendadas: A10G, L4, RTX 3060/4060 o superiores para uso comodo; el entrenamiento del adaptador se hizo en una unica A10G-small con 1,9 GiB de pico.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM en bf16, y en CPU con cuantizacion.
- Opciones de despliegue: transformers + PEFT (referencia del autor), vLLM o TGI tras fusionar el adaptador con `merge_and_unload()`, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la model card; el entrenamiento completo duro unos 101 segundos en A10G-small.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-invoices-lora (este) | 0,5B + LoRA 70,4 MB | 32.768 (base) | Extraccion de facturas a JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 | Modelo base sin ajuste | Apache 2.0 | Hugging Face |

La comparacion directa con otros adaptadores de extraccion de facturas no esta disponible en la informacion proporcionada. Frente al modelo base sin ajustar, la diferencia esperada es la adherencia estricta al esquema JSON de nueve campos y la normalizacion de fechas e importes; frente a modelos mayores de la misma familia, la ventaja es el coste de inferencia y la desventaja es la capacidad de generalizacion a formatos no vistos.

## Limitaciones y advertencias

- El adaptador se entreno sobre un unico formato de entrada: la factura como unico mensaje de usuario, sin system prompt ni prefijo de instruccion. Cambiar ese formato degrada la salida.
- El conjunto de evaluacion es de solo 25 filas y proviene del mismo generador sintetico que el de entrenamiento; las metricas de 1,00 no garantizan generalizacion a facturas reales de otros proveedores.
- Se espera degradacion en layouts, idiomas, divisas, convenciones fiscales o estructuras de lineas que el generador no produce. El autor recomienda validar sobre facturas propias antes de integrarlo en produccion.
- Solo soporta ingles segun la model card; no se ha evaluado en castellano ni en otros idiomas.
- Riesgo de alucinacion en campos ausentes: aunque el esquema fija `po_number` a `null` cuando no hay referencia, no hay garantia de que otros campos no se inventen en facturas fuera de distribucion.
- La salida debe parsearse con `try/except`: no hay garantia de que el modelo emita siempre JSON valido fuera del dominio de entrenamiento.
- Licencia Apache 2.0 en el adaptador y en el modelo base, sin restricciones conocidas para uso comercial; aun asi, conviene revisar los terminos del dataset `supplier-invoices` si se redistribuye.
- El modelo base Qwen2.5-0.5B-Instruct puede heredar sesgos de sus datos de preentrenamiento; el adaptador no los corrige y ademas los enfoca a un dominio muy estrecho.
- No dispone de soporte nativo de tool calling, agentes multi-paso ni vision; no debe presentarse como un extractor multimodal (no procesa PDFs ni imagenes, solo texto plano).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/qwen2.5-0.5b-invoices-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-intelligence-index/supplier-invoices
- Panel de metricas Trackio: https://hf-intelligence-index-qwen2-5-0-5b-invoices-lora-trackio.hf.space?project=qwen2.5-0.5b-invoices-lora
- ML Intern (entorno de entrenamiento): https://hf.co/chat?mode=ml-intern
