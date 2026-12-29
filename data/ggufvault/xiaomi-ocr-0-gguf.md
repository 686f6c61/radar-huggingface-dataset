# ggufvault/Xiaomi-OCR-0-GGUF

## Resumen
Xiaomi-OCR-0 es un modelo vision-language especializado en OCR y comprension de documentos, desarrollado por el equipo xiaomi-research. Resuelve la extraccion de texto y estructura a partir de imagenes de documentos: parseo de paginas, visual question answering y extraccion de informacion clave. Los pesos originales estan en `xiaomi-research/Xiaomi-OCR-0` y esta ficha describe la cuantizacion GGUF publicada por el usuario ggufvault.

El modelo parte de la arquitectura `Qwen3_5ForConditionalGeneration` y de la linea upstream `Qwen/Qwen3.5-0.8B-Base`, con un total declarado de 873M parametros (772.845.888 en los metadatos de pesos del Hub). Es relevante ahora por su relacion rendimiento/tamano en OmniDocBench v1.6 (96,83 con 0,8B), por encima de alternativas tambien sub-1B como OvisOCR2 o PaddleOCR-VL-1.6.

Esta publicacion GGUF (`Q5_K_M` y `Q4_K_M` con `mmproj`) permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan o Open WebUI, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformers, multimodal image-text-to-text) |
| Parametros totales | 873M segun model card (772.845.888 segun metadatos de pesos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estatico Q5_K_M y Q4_K_M (con fichero `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); modelo base en safetensors/transformers |

Datos adicionales del repositorio: tamano del repo 2,1 GB, pipeline `image-text-to-text`, plantilla de chat ChatML embebida en `tokenizer.chat_template` (7.755 caracteres, copiada del modelo base), tokens de parada `<|im_end|>` y `<|im_start|>`, y etiquetas think en la plantilla (formato "Thinking-Ready"). El repositorio tiene 0 descargas y 0 likes en la fecha de consulta.

## Arquitectura y entrenamiento
Se trata de un modelo multimodal generativo construido sobre `Qwen3_5ForConditionalGeneration`, con codificador visual y `mmproj` para proyectar tokens de imagen al espacio de texto, mas un transformer de lenguaje de ~0,8B parametros derivado de `Qwen/Qwen3.5-0.8B-Base`. La plantilla Jinja2 demuestra soporte de imagenes (`<|vision_start|><|image_pad|><|vision_end|>`) y de video (`<|vision_start|><|video_pad|><|vision_end|>`), ademas de bloques de herramientas para function calling.

El dataset declarado es `custom-ocr-centric-corpus`, descrito como un corpus centrado en OCR. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del pipeline multimodal estandar y el formato de plantilla con soporte de razonamiento.

## Capacidades
- OCR y parseo de documentos: extraccion de texto a partir de imagenes de paginas.
- Comprension de documentos: interpretacion de layout y estructura documental (las graficas de la model card evaluan "OCR-oriented VQA" y "Real5-OmniDocBench").
- Visual question answering sobre imagenes y documentos.
- Extraccion de informacion clave (key information extraction) en formularios, recibos o facturas.
- Entrada multimodal image-text-to-text, con soporte de marcadores de imagen y de video en la plantilla de chat.
- Tool calling y function calling: el formato de prompt incluye bloque `# Tools` con `<tools>...</tools>` y salida `<tool_call>`.
- Plantilla ChatML compatible con modos de razonamiento (etiquetas think).
- Capacidad conversacional multi-turno mediante bloques `im_start`/`im_end`.

## Casos de uso
- Digitalizacion de archivo historico o administrativo: procesar lotes de escaneos con llama.cpp y volcar el texto extraido a una base de datos, aprovechando que el modelo cabe en 2,1 GB de repo y puede correr en CPU.
- Extraccion de datos de facturas y albaranes: convertir imagenes de documentos en JSON estructurado con campos clave (importe, fecha, NIF) mediante prompt de key information extraction.
- Automatizacion de entrada de documentos en un ERP: pipeline que recibe PDF/imagen, llama al modelo con `mmproj` y valida los campos extraidos antes de insertarlos.
- Asistente de consulta sobre documentos: VQA sobre capturas de manuales o informes para responder preguntas concretas del contenido.
- Accesibilidad y lectura asistida: transcribir imagenes de libros o apuntes a texto plano en una aplicacion de escritorio empaquetada con Ollama o LM Studio.
- Verificacion de calidad en pipelines de digitalizacion: ejecutar el modelo sobre la salida de un OCR clasico para detectar errores o extraer la estructura que el OCR no cubre.
- Integracion en flujos agenticos ligeros: usar el tool calling del formato ChatML para encadenar la extraccion documental con herramientas posteriores (busqueda, validacion).

## Benchmarks y rendimiento
Figuras de referencia del modelo base (0,8B) copiadas de `xiaomi-research/Xiaomi-OCR-0`, antes de cuantizar:

| Modelo | Tamano | OmniDocBench v1.6 | Real5 | Wild |
|---|---:|---:|---:|---:|
| Xiaomi-OCR-0 | 0.8B | 96,83 | 95,24 | 87,94 |
| TeleOCR | 1.2B | 96,87 | no disponible | 88,53 |
| OvisOCR2 | 0.8B | 96,58 | 92,29 | 87,91 |
| PaddleOCR-VL-1.6 | 0.9B | 96,33 | 93,19 | 87,36 |
| MinerU2.5-Pro | 1.2B | 95,75 | 88,94 | 87,33 |
| GLM-OCR | 0.9B | 95,22 | 90,32 | 85,08 |

No se han publicado resultados de benchmarks especificos para esta cuantizacion GGUF (`Q5_K_M`/`Q4_K_M`) en la informacion disponible; en un modelo de 0,8B con cuantizacion Q4_K_M es esperable alguna perdida frente a los pesos fp16, pero no hay mediciones publicadas.

## Requisitos de hardware
- VRAM estimada: el repositorio GGUF completo ocupa 2,1 GB, por lo que la inferencia con Q4_K_M o Q5_K_M cabe holgadamente en GPUs consumer de 4-8 GB, ademas de en CPU.
- GPU recomendadas: cualquier GPU con >=8 GB (RTX 3060, RTX 4060, RTX 4090) para cargar el modelo y `mmproj` sin compresion adicional; tambien funciona en integradas modernas con suficiente RAM.
- Capacidad en consumer GPU: si, tanto en portatiles como en sobremesa; la huella despliega entorno a los 1-2 GB dependiendo de la cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas listadas en la model card), ademas de `transformers` si se usa el checkpoint base.
- Latencia y throughput: no disponible; no se han publicado numeros.
- Nota: al ser un modelo multimodal, el rendimiento esta dominado por el preprocesado de imagenes y la generacion de tokens de texto; para documentos largos conviene limitar resolucion de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OmniDocBench v1.6 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Xiaomi-OCR-0 (GGUF, esta ficha) | 0.8B | no disponible | 96,83 | apache-2.0 | GGUF local (Ollama, llama.cpp) |
| TeleOCR | 1.2B | no disponible | 96,87 | no disponible | no disponible |
| OvisOCR2 | 0.8B | no disponible | 96,58 | no disponible | no disponible |
| PaddleOCR-VL-1.6 | 0.9B | no disponible | 96,33 | no disponible | no disponible |

La ventaja de Xiaomi-OCR-0 frente a TeleOCR es el menor tamano (0,8B vs 1,2B) y el mejor resultado en Real5 (95,24) y Wild (87,94) dentro de su categoria, aunque TeleOCR le supera ligeramente en OmniDocBench v1.6 (96,87 vs 96,83). Frente a OvisOCR2 y PaddleOCR-VL-1.6, el modelo queda por delante en las tres metricas del benchmark.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un corpus centrado en OCR, puede degradar en tareas generativas generales o en idiomas poco representados.
- Riesgo de alucinacion: como modelo generativo puede inventar texto o campos si la imagen es de baja calidad o el documento esta danado; conviene validar la salida en extraccion estructurada.
- Ausencia de datos de idiomas: la ficha no declara que idiomas soporta; no se debe asumir castellano u otros idiomas sin probar.
- Longitud de contexto no disponible: no se debe asumir un contexto largo para documentos extensos; hay que trocear las paginas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `xiaomi-research/Xiaomi-OCR-0` y de la linea `Qwen3.5-0.8B-Base` por si imponen condiciones adicionales.
- Cuantizacion: los datos de benchmark son del modelo base sin cuantizar; la calidad con Q4_K_M puede ser inferior. Se recomienda evaluar en una muestra interna antes de produccion.
- Repositorio recien creado con 0 descargas: no hay validacion de la comunidad ni pruebas de estabilidad publicadas.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/Xiaomi-OCR-0-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagenes de benchmark del modelo base (en la model card): `assets/omni-parameters.png`, `assets/vqa-parameters.png`, `assets/real5-parameters.png`
