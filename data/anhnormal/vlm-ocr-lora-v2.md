# AnhNormal/vlm-ocr-lora-v2

## Resumen

vlm-ocr-lora-v2 es un adaptador LoRA publicado por el usuario AnhNormal sobre el modelo base unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit, una versión cuantizada en 4 bits del modelo vision-language Qwen2-VL de 2.000 millones de parámetros. El adaptador está entrenado con supervisión (SFT) mediante las librerías TRL y Unsloth, y se distribuye en formato PEFT con pesos safetensors. Por el nombre del repositorio, su propósito declarado es la extracción de texto en imágenes (OCR), una tarea en la que los modelos VLM pequeños suelen tener margen de mejora mediante ajuste fino.

El modelo hereda del Qwen2-VL-2B-Instruct original la capacidad de procesar imágenes y texto de forma conjunta, con una ventana de contexto de 32.768 tokens (ampliable a 131.072 en el modelo base) y soporte multilingüe. Al tratarse de un adaptador de bajo rango, no modifica los pesos del modelo base: se carga como complemento sobre él, lo que reduce el tamaño del artefacto (unos 0,1 GB) pero obliga a descargar el modelo base para su uso.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador especializado en OCR de bajo coste computacional que puede ejecutarse en GPUs de consumo; por otro lado, advierte de que la model card del autor es una plantilla sin rellenar, de modo que casi todos los detalles de entrenamiento, datos, licencia e idiomas no están disponibles públicamente. Cualquier evaluación rigurosa debe realizarse empíricamente sobre el propio adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen2-VL) con adaptador LoRA (PEFT) |
| Parametros totales | 2.000 millones (modelo base Qwen2-VL-2B); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2-VL-2B-Instruct (hasta 131.072 con configuracion extendida); no confirmado para el adaptador |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible (el modelo base Qwen2-VL soporta multiples idiomas, incluido espanol, pero el adaptador no lo declara) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base en formato Transformers |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2-VL-2B-Instruct, es un transformer multimodal que combina un codificador visual con un decoder de lenguaje. Procesa imágenes mediante un mecanismo de atención visual dinámica que permite resoluciones variables y utiliza tokens visuales integrados en la secuencia de texto. El adaptador LoRA añade matrices de bajo rango en las capas del transformer, ajustando el comportamiento del modelo hacia la tarea de OCR sin reentrenar los pesos originales.

El entrenamiento del adaptador se realizó con SFT (supervised fine-tuning) usando TRL y Unsloth, según las etiquetas del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el régimen de precisión (fp16, bf16, etc.), la duración del entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La model card no proporciona hiperparámetros ni detalles del procedimiento, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Extraccion de texto en imagenes (OCR): capacidad principal inferida del nombre del repositorio y del pipeline de ajuste fino.
- Generacion de texto y conversacion multimodal: heredada del modelo base Qwen2-VL-2B-Instruct.
- Comprension de imagenes: el modelo base puede describir, responder preguntas y razonar sobre contenido visual.
- Soporte de tool calling y function calling: no confirmado para el adaptador; el modelo base Qwen2-VL lo soporta parcialmente.
- Razonamiento multi-paso y uso como agente: no confirmado para el adaptador.
- Capacidades multilingues: no declaradas para el adaptador; el modelo base soporta varios idiomas.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Digitalizacion de documentos escaneados: el adaptador puede extraer texto de facturas, formularios y PDFs renderizados como imagen, aprovechando el ajuste especifico en OCR sobre un modelo VLM de 2B parametros que cabe en GPUs de consumo.
- Procesamiento de tickets y recibos en movil o edge: al requerir solo 2B parametros en 4 bits, puede desplegarse en dispositivos con VRAM limitada para leer importes, fechas y lineas de detalle.
- Extraccion de texto en capturas de pantalla para accesibilidad: integrado en herramientas que convierten imagenes de interfaz en texto legible por lectores de pantalla.
- Preprocesado en pipelines de RAG documental: el adaptador puede actuar como primer paso para convertir imagenes de documentos en texto que luego se indexa en un sistema de recuperacion.
- Automatizacion de archivo administrativo: lectura de formularios y documentos oficiales escaneados para poblar bases de datos, con revision humana posterior.
- Prototipado rapido de soluciones OCR sin infraestructura dedicada: al ser un adaptador pequeno (0,1 GB) sobre un modelo base accesible, permite experimentar en estaciones de trabajo con una unica GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye metricas de evaluacion, y el repositorio no referencia ningun conjunto de pruebas. Cualquier cifra de rendimiento debe obtenerse mediante evaluacion propia sobre el adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits requiere aproximadamente 2-3 GB de VRAM; con el adaptador LoRA cargado, el consumo adicional es minimo (menos de 0,5 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor volumen.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas de VRAM, incluidas GTX 1660, RTX 3050 y superiores.
- Opciones de despliegue: Transformers con PEFT, vLLM (soporte de adaptadores LoRA), llama.cpp (si se convierte el modelo base a GGUF y se fusiona el adaptador), Ollama (mediante fusion previa), TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la resolucion de las imagenes de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vlm-ocr-lora-v2 (este) | 2B (base) + LoRA | 32.768 (base) | OCR especializado | No disponible | Hugging Face, 0 descargas |
| Qwen2-VL-2B-Instruct (base) | 2B | 32.768 | VLM generalista | Apache 2.0 (segun el modelo original) | Hugging Face, ampliamente usado |
| PaddleOCR / Tesseract | No aplica (no neuronal generativo) | No aplica | OCR clasico | Apache 2.0 / Apache 2.0 | Amplia adopcion en produccion |
| Donut (OCR-free) | ~200M | Limitado | OCR documento | MIT | Hugging Face |

La comparativa con Tesseract y PaddleOCR es relevante porque, para OCR puro, los sistemas clasicos suelen ofrecer mayor precision y menor coste que un VLM pequeño. El valor del adaptador reside en su capacidad de combinar OCR con comprension semantica del contenido visual.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay informacion sobre datos de entrenamiento, licencia, idiomas ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede garantizar el uso comercial del adaptador sin consultar al autor o al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente con documentos de baja calidad o ruidosos.
- El adaptador depende del modelo base en 4 bits de Unsloth; cambios en la version del modelo base pueden afectar a la compatibilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base en tareas de OCR.
- Capacidades multilingues no declaradas: el rendimiento en espanol u otros idiomas distintos del ingles no esta verificado.
- Repositorio con 0 descargas y 0 likes: no hay comunidad ni validacion externa del adaptador.
- Para produccion, se recomienda fusionar el adaptador con el modelo base y validar con un conjunto de pruebas propio antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnhNormal/vlm-ocr-lora-v2
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2-VL: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Paper de Qwen2-VL: https://arxiv.org/abs/2409.12191
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de TRL: https://huggingface.co/docs/trl
- Unsloth: https://github.com/unslothai/unsloth
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
