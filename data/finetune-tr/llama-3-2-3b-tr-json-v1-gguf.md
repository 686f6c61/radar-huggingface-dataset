# finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF

## Resumen

Llama-3.2-3B-TR-JSON-v1 es un ajuste fino (QLoRA) del modelo meta-llama/Llama-3.2-3B-Instruct orientado a la extraccion de datos estructurados en turco: a partir de texto libre (mensajes de WhatsApp/Instagram, facturas, reclamaciones de clientes, anuncios inmobiliarios, CV, resumenes de reuniones o contratos) genera objetos JSON validos y fieles a un esquema. Lo desarrolla finetune-tr y se distribuye en formato GGUF, lo que permite ejecutarlo localmente con Ollama o llama.cpp.

La propuesta concreta del modelo es resolver un problema muy habitual en pipelines de automatizacion documental en turco: convertir texto no estructurado en JSON parseable sin alucinar campos. Para ello se entreno con un 38% de campos ausentes para que devuelva `null` en lugar de inventar valores. Con 3.212.749.888 parametros y una ventana de contexto heredada del modelo base (128.000 tokens), el modelo cabe en GPU de consumo y su tamano de repositorio es de 5.4 GB en cuantizaciones GGUF.

Es relevante porque demuestra que un ajuste fino pequeno y muy especifico sobre un modelo de 3B puede superar ampliamente al modelo base en una tarea acotada: segun la model card, pasa de un 0% de JSON valido a un 100% y de un 60.4% a un 97.9% de puntuacion general en su propio benchmark TR-JSON-Bench v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino QLoRA sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF (el ejemplo de la model card usa Q4_K_M); no se detallan el resto de variantes publicadas |
| Idiomas soportados | Turco (tr) |
| Licencia | Llama 3.2 Community License (llama3.2) |
| Formato de pesos | GGUF y safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` (en la version cuantizada a 4 bits de Unsloth, `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`) y se ajusta mediante QLoRA con rango 16, `lora_alpha=32`, aplicado a 7 proyecciones lineales y con enmascaramiento de perdida solo sobre la respuesta (*response-only loss masking*). La arquitectura subyacente es un transformer decoder-only denso de aproximadamente 3.2 mil millones de parametros, con la tokenizacion y la plantilla de chat de Llama 3.2.

El conjunto de datos de entrenamiento consta de 2.400 filas de entrenamiento, 200 de validacion y 80 de test no vistas, cubriendo 8 dominios documentales en turco (mensajes de pedido, facturas y gastos, triaje de soporte al cliente, anuncios inmobiliarios, CV, solicitudes de reunion, fichas de producto y resumenes de contrato). Aproximadamente el 38% de los campos de entrenamiento estan ausentes, de modo que el modelo aprende a emitir `null` en lugar de rellenar huecos. No se menciona el uso de RLHF, DPO ni una fase adicional de alineamiento mas alla del propio Instruct base.

## Capacidades

- Generacion de JSON valido y conforme a un esquema a partir de texto libre en turco, sin markdown ni texto adicional cuando se le indica en el prompt de sistema.
- Extraccion de entidades y campos concretos en 8 dominios documentales: pedidos de WhatsApp/Instagram (`musteri_adi`, `telefono`, `sehir`, `urun`, `adet`, `toplam_tutar`, `odeme_tipi`, `acil`, `not`), facturas y gastos (`satici`, `vkn`, `fatura_no`, `tarih`, `kdv_orani`, `ara_toplam`, `genel_toplam`), triaje de soporte (`kategori`, `duygu`, `oncelik`, `siparis_no`, `iade_talebi`, `ozet`), anuncios inmobiliarios, CV, solicitudes de reunion, fichas de producto y resumenes de contrato.
- Cumplimiento estricto de `null` para campos no presentes en el texto, orientado a reducir alucinaciones.
- Conversacion multi-turno mediante plantilla de chat de Llama 3.2 (pipeline `text-generation`, tag `conversational`).
- Capacidades heredadas del modelo base de 3B (razonamiento basico, generacion de texto general, codigo), aunque el ajuste fino no las refuerza.
- No se documentan tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- **Automatizacion de pedidos por WhatsApp e Instagram:** el modelo convierte un mensaje de cliente en un JSON con nombre, telefono, ciudad, producto, cantidad, importe y metodo de pago, listo para insertar en el ERP o en un sistema de gestion de pedidos sin intervencion humana.
- **Digitalizacion de facturas y recibos de gasto:** a partir del texto OCR de una factura turca extrae proveedor, VKN (numero de identificacion fiscal), numero de factura, fecha, tipo de IVA y totales, alimentando un flujo contable.
- **Triaje de incidencias de atencion al cliente:** clasifica reclamaciones en categoria, sentimiento, prioridad y peticion de devolucion, y produce un resumen; util como primer filtro antes de enrutar tickets a agentes humanos.
- **Normalizacion de anuncios inmobiliarios:** extrae campos estructurados de descripciones de portales inmobiliarios para construir un catalogo consultable y comparable.
- **Procesamiento de CV y solicitudes de reunion:** resume y estructura candidatos o peticiones de reunion en JSON para un ATS o un calendario, manteniendo `null` en los campos no presentes en el texto.
- **Resumen estructurado de contratos:** genera un objeto JSON con las clausulas y campos clave de un contrato en turco, apto para revisiones documentales o busquedas posteriores.
- **Pipeline de extraccion en produccion con Ollama:** al estar en GGUF, puede desplegarse en una maquina local o en un contenedor con `ollama run hf.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF:Q4_K_M` para procesar lotes de documentos sin depender de un proveedor externo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre TR-JSON-Bench v1.0 (80 filas de test no vistas), comparando el modelo base con el ajuste fino:

| Metrica (TR-JSON-Bench v1.0, 80 test) | Base | Fine-Tuned v1 | Diferencia |
|---|---:|---:|---:|
| Puntuacion general | 60.4% | 97.9% | +37.5 |
| Validez JSON estricta | 0.0% | 100.0% | +100.0 |
| Coincidencia completa de esquema | 72.5% | 100.0% | +27.5 |
| Precision por campo | 64.8% | 94.7% | +29.9 |
| Acierto en campos ausentes (`null`) | 98.9% | 100.0% | +1.1 |

Desglose por dominio (10 test por dominio):

| Dominio | Base | Fine-Tuned | Diferencia |
|---|---:|---:|---:|
| `emlak_ilani` | 67.6% | 98.2% | +30.6 |
| `fatura_gider` | 62.2% | 99.1% | +36.9 |
| `musteri_destek` | 28.0% | 86.0% | +58.0 |
| `ozgecmis_cv` | 45.1% | 100.0% | +54.9 |
| `sozlesme_ozeti` | 67.4% | 100.0% | +32.6 |
| `toplanti_talebi` | 73.1% | 100.0% | +26.9 |
| `urun_ozelligi` | 68.0% | 100.0% | +32.0 |
| `whatsapp_siparis` | 71.3% | 99.6% | +28.3 |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; todas las cifras anteriores provienen del benchmark propio del autor y de conjuntos de test de 80 filas, por lo que deben tratarse con cautela.

## Requisitos de hardware

- **VRAM estimada:** en GGUF Q4_K_M, alrededor de 2 a 2.5 GB de pesos mas overhead de contexto; en fp16, aproximadamente 6.4 GB solo de pesos.
- **GPU recomendadas:** cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) puede ejecutar la version Q4_K_M con holgura; para fp16 se recomienda una GPU de 16 GB o mas (RTX 4080/4090, A10, L4). En A100/H100 el modelo queda sobredimensionado en memoria y solo tiene sentido para servir muchas peticiones en paralelo.
- **Cabe en GPU consumer:** si, en cuantizaciones Q4_K_M y similares con 6-8 GB de VRAM; en fp16 tambien es viable en GPUs de 16 GB.
- **Opciones de despliegue:** Ollama (ejemplo oficial con `hf.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF:Q4_K_M`), llama.cpp y cualquier runtime compatible con GGUF; tambien `transformers` con el repositorio en safetensors, y servidores tipo vLLM o TGI si se despliega la version sin cuantizar.
- **Latencia y throughput:** no disponible en la informacion proporcionada. Con 3.2B parametros en Q4_K_M sobre una GPU consumer se espera una generacion interactiva, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-TR-JSON-v1 | 3.21B | No disponible (base Llama 3.2) | Extraccion JSON en turco | Llama 3.2 Community | GGUF y safetensors en Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3.21B | No disponible en la informacion | Chat generalista multilingue | Llama 3.2 Community | Hugging Face |
| Otros ajustes finos de extraccion JSON sobre modelos de 3B | No disponible | No disponible | Extraccion estructurada | Variable | No disponible |

La comparativa mas directa es con el propio modelo base: el ajuste fino no cambia el tamano ni la licencia, pero segun los datos del autor mejora la validez JSON del 0% al 100% y la puntuacion general del 60.4% al 97.9% en TR-JSON-Bench v1.0. No se dispone de datos de modelos comparables de extraccion JSON en turco en la informacion proporcionada.

## Limitaciones y advertencias

- **Idioma:** el ajuste esta orientado exclusivamente al turco (tag `tr`); el rendimiento fuera de ese idioma no esta documentado y probablemente degrade hacia el comportamiento del modelo base.
- **Sobreajuste al esquema:** el entrenamiento se hizo con 8 dominios concretos y 2.400 filas; la generalizacion a esquemas o dominios nuevos no esta evaluada y puede requerir prompting cuidadoso o reentrenamiento.
- **Benchmark propio y muestra pequena:** todas las metricas provienen de TR-JSON-Bench v1.0 con 80 filas de test y 10 por dominio, generado por el propio autor; no hay evaluacion independiente.
- **Riesgo de alucinacion:** aunque el modelo se entreno para devolver `null`, sigue siendo un LLM de 3B y puede inventar valores en textos ambiguos o muy largos; conviene validar el JSON contra el esquema en produccion.
- **Contexto:** no se detalla la longitud de contexto efectiva tras el ajuste; si se procesan documentos largos hay que verificar que la ventana heredada del modelo base sea suficiente.
- **Licencia:** sujeta a la Llama 3.2 Community License, con las obligaciones de atribucion ("Built with Llama") y las restricciones de uso comercial que establece dicha licencia; revisar antes de desplegar en producto.
- **Madurez:** el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; es un proyecto reciente sin validacion de la comunidad.
- **Formato de salida:** el comportamiento esperado es JSON puro sin markdown, pero no hay garantia formal de que siempre lo cumpla fuera de los dominios entrenados; se recomienda parseo defensivo y reintentos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1-GGUF
- Repositorio Hugging Face (transformers): https://huggingface.co/finetune-tr/Llama-3.2-3B-TR-JSON-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Version cuantizada de Unsloth usada en entrenamiento: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Herramienta de entrenamiento finetune-fit: https://github.com/fuatsinecek/finetune-fit
- Sitio del autor: https://finetune.tr
