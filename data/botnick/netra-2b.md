# botnick/Netra-2B

## Resumen

Netra-2B es un modelo de visión-lenguaje especializado en OCR y comprensión de documentos, desarrollado por el usuario botnick y publicado en Hugging Face. Se trata de un fine-tuning de typhoon-ai/typhoon-ocr1.5-2b, un modelo de la familia Qwen3-VL orientado a la extracción de texto e información estructurada en documentos, con especial énfasis en el idioma tailandés y en el dominio contable y financiero. Con 2.127.532.032 parámetros, se posiciona como una alternativa ligera frente a modelos de OCR multimodal de mayor tamaño.

El modelo resuelve el problema de la digitalización y comprensión de documentos en contextos donde el tailandés es predominante: recibos, facturas, tablas financieras y manuscritos. A diferencia de los OCR tradicionales, Netra-2B combina reconocimiento de texto con razonamiento conversacional, lo que permite formular preguntas sobre el contenido de una imagen y obtener respuestas estructuradas, incluyendo key information extraction (KIE).

Su relevancia actual radica en la escasez de modelos abiertos con soporte sólido de tailandés en tareas documentales, un mercado con alta demanda en contabilidad, banca y administración pública en Tailandia. La licencia Apache 2.0 y su tamaño reducido lo hacen desplegable en infraestructura modesta, aunque el acceso está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, vision-lenguaje) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Netra-2B parte de la arquitectura Qwen3-VL, un transformer multimodal que procesa imágenes y texto de forma conjunta mediante un codificador visual y un decodificador de lenguaje. El modelo base, typhoon-ocr1.5-2b, es un fine-tuning de Typhoon (SCB 10X) orientado a OCR, y Netra-2B lo especializa adicionalmente en documentos contables y financieros tailandeses mediante un segundo fine-tuning.

El entrenamiento se apoya en un conjunto de datasets declarados en la model card: DuckerMaster/Thai-Synth-Receipts (recibos sintéticos tailandeses), iapp/thai_handwriting_dataset (manuscritos), SmartWhatt/thai_doc_parsing (parseo de documentos), naver-clova-ix/cord-v2 (recibos), mathieu1256/FATURA2-invoices (facturas), bsmock/FinTabNet.c (tablas financieras), apoidea/pubtabnet-html (tablas), ahmedheakl/docatlas_instruct (instrucciones documentales) y Theivaprakasham/wildreceipt (recibos en escenarios reales). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card referencia varios artículos (arxiv:2601.14722, 2311.11856, 2303.00716, 1911.10683, 2605.12623, 2103.14470, 2511.04479) que probablemente documentan los datasets y métodos empleados.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) en imágenes de documentos, con soporte específico para tailandés e inglés.
- Comprensión de documentos (document understanding): interpretación de la estructura de facturas, recibos y formularios.
- Extracción de información clave (KIE): identificación de campos como importes, fechas, nombres de proveedores y partidas contables.
- Parseo de tablas financieras y conversión a formatos estructurados (HTML, JSON).
- Reconocimiento de texto manuscrito en tailandés.
- Conversación multimodal multi-turno: permite preguntar sobre el contenido de una imagen y refinar la consulta.
- Generación de texto descriptivo a partir de imágenes.
- Capacidad de razonamiento sobre el contenido extraído (por ejemplo, totalización de importes o validación de datos contables).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas en contabilidad: el modelo extrae campos estructurados (NIF, base imponible, IVA, total) de facturas tailandesas y las convierte en registros listos para un ERP, gracias a su entrenamiento específico en FATURA2-invoices y recibos sintéticos.
- Procesamiento de recibos de gastos: en aplicaciones de gestión de gastos corporativos, Netra-2B puede leer recibos fotografiados con el móvil y devolver los importes y conceptos en JSON, reduciendo la introducción manual de datos.
- Automatización de la declaración de impuestos: para despachos contables en Tailandia, el modelo puede procesar lotes de documentos fiscales y responder preguntas sobre partidas concretas mediante conversación multi-turno.
- Extracción de tablas de informes financieros: con el entrenamiento en FinTabNet.c y PubTabNet, puede convertir tablas de balances y cuentas de resultados en HTML o CSV para su análisis posterior.
- Lectura de manuscritos en formularios: en administración pública o banca, permite transcribir formularios rellenados a mano en tailandés, un caso frecuente que los OCR convencionales no resuelven bien.
- Asistente documental conversacional: integrado en un chatbot interno, el usuario puede subir una imagen de un documento y preguntar "¿cuál es el total de esta factura?" o "¿qué fecha de vencimiento tiene?", obteniendo respuestas basadas en la imagen.
- Verificación de documentos en onboarding: en procesos KYC o de alta de proveedores, el modelo puede comprobar que los datos de un documento coinciden con los introducidos en un formulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 4,3 GB solo para los pesos, más el overhead del codificador visual y las activaciones, lo que sitúa el consumo real en torno a 6-8 GB según la longitud de contexto y la resolución de imagen.
- Cuantización a 8 bits: alrededor de 2,2 GB de pesos; a 4 bits, en torno a 1,1-1,5 GB, aunque no se han publicado versiones GGUF oficiales.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) puede ejecutar el modelo en fp16 con imágenes de resolución moderada; para lotes grandes o imágenes de alta resolución se recomienda RTX 4090 (24 GB), A100 (40/80 GB) o H100.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles de Hugging Face; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Netra-2B | 2,13 B | No disponible | th, en | Apache 2.0 | Fine-tuning de Typhoon OCR 1.5-2B, especializado en contabilidad tailandesa; acceso restringido |
| typhoon-ai/typhoon-ocr1.5-2b | 2 B (aprox.) | No disponible | th, en | No disponible en esta ficha | Modelo base; OCR generalista tailandés |
| Qwen2.5-VL-3B | 3 B (aprox.) | 32 K (aprox.) | Multilingüe | Apache 2.0 | Referencia generalista multimodal; menor especialización en documentos tailandeses |
| Donut (base) | ~200 M | No disponible | en | MIT | OCR documental clásico, sin capacidades conversacionales |

La comparación con Qwen2.5-VL-3B y Donut se ofrece como referencia de categoría; los datos de contexto y parámetros de los modelos alternativos deben verificarse en sus respectivas fichas, ya que no se han contrastado en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo, lo que puede complicar despliegues automatizados.
- Especialización estrecha: está optimizado para documentos tailandeses contables y financieros; su rendimiento en otros dominios o idiomas (por ejemplo, documentos en español) no está documentado y probablemente sea limitado.
- Riesgo de alucinación en campos numéricos: como todo modelo generativo, puede inventar importes o fechas si la imagen es de baja calidad; se recomienda validación posterior en producción.
- Sesgos de dominio: el entrenamiento con datasets sintéticos (Thai-Synth-Receipts) puede introducir un sesgo hacia formatos de recibo artificiales que no reflejen la variabilidad real.
- Limitaciones de contexto e imagen: no se ha publicado la longitud de contexto ni la resolución máxima de imagen soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un fine-tuning de Typhoon OCR conviene revisar las condiciones del modelo base y de los datasets empleados (algunos como CORD-v2 o DocAtlas pueden tener licencias propias).
- Madurez: con solo 8 descargas y 0 likes en el momento de la consulta, es un modelo muy reciente y sin validación comunitaria; no se recomienda para producción crítica sin evaluación propia.
- Idiomas: solo tailandés e inglés; no hay soporte declarado de castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botnick/Netra-2B
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr1.5-2b
- Dataset Thai-Synth-Receipts: https://huggingface.co/datasets/DuckerMaster/Thai-Synth-Receipts
- Dataset Thai Handwriting: https://huggingface.co/datasets/iapp/thai_handwriting_dataset
- Dataset Thai Doc Parsing: https://huggingface.co/datasets/SmartWhatt/thai_doc_parsing
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Dataset FATURA2-invoices: https://huggingface.co/datasets/mathieu1256/FATURA2-invoices
- Dataset FinTabNet.c: https://huggingface.co/datasets/bsmock/FinTabNet.c
- Dataset PubTabNet-html: https://huggingface.co/datasets/apoidea/pubtabnet-html
- Dataset DocAtlas Instruct: https://huggingface.co/datasets/ahmedheakl/docatlas_instruct
- Dataset WildReceipt: https://huggingface.co/datasets/Theivaprakasham/wildreceipt
- Paper arxiv:2601.14722: https://arxiv.org/abs/2601.14722
- Paper arxiv:2311.11856: https://arxiv.org/abs/2311.11856
- Paper arxiv:2303.00716: https://arxiv.org/abs/2303.00716
- Paper arxiv:1911.10683: https://arxiv.org/abs/1911.10683
- Paper arxiv:2605.12623: https://arxiv.org/abs/2605.12623
- Paper arxiv:2103.14470: https://arxiv.org/abs/2103.14470
- Paper arxiv:2511.04479: https://arxiv.org/abs/2511.04479
