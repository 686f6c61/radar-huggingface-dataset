# ggufvault/OvisOCR2-i1-GGUF

## Resumen
OvisOCR2-i1-GGUF es la version cuantizada en formato GGUF del modelo ATH-MaaS/OvisOCR2, publicada por el usuario ggufvault. Se trata de un modelo multimodal imagen-texto especializado en OCR y analisis de documentos (extraccion de texto, tablas, formulas y grounding de coordenadas), orientado a su despliegue local en entornos como llama.cpp, Ollama o LM Studio.

El modelo base deriva de la linea Qwen3.5-0.8B y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, con unos 752 millones de parametros en los pesos completos del Hub (853M segun la model card). Esta cuantizacion emplea un perfil iMatrix con cuantizacion IQ4_XS y un archivo `mmproj` independiente para el componente de vision, pensado para preservar la calidad en tareas de OCR con un modelo pequeno.

Es relevante porque demuestra la tendencia de modelos VLM sub-1B enfocados a documentos: OCR, conversion a Markdown, analisis de graficos y grounding visual, todo ejecutable en hardware de consumo con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal imagen-texto) |
| Parametros totales | 752.393.024 (852M segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); variantes Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (multimodal con archivo mmproj) |
| Modelo base | ATH-MaaS/OvisOCR2 |
| Tamano del repo | 0.6 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready) |

## Arquitectura y entrenamiento
El modelo base es un VLM de arquitectura transformer bajo la clase `Qwen3_5ForConditionalGeneration`, derivado de Qwen3.5-0.8B. Combina un codificador de vision con un LLM de ~0.8B parametros y soporta entrada de imagenes y video mediante tokens especiales `vision_start`, `image_pad` y `vision_end`. El template de chat admite vision, tool calling y funcionamiento en modo conversacional.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion realizada por ggufvault utiliza un perfil iMatrix con corpus de calibracion `vlm_multimodal`, que combina sondas de OCR/GUI/graficos con Bartowski v5 y OpenHermes-2.5, con el objetivo de preservar la precision en OCR, analisis de graficos y grounding de coordenadas.

## Capacidades
- Generacion de texto a partir de imagenes y captura multimodal image-text-to-text.
- OCR de documentos con salida en Markdown, extraccion de tablas y transcripcion de formulas.
- Analisis de graficos y grounding de coordenadas en imagenes.
- Soporte Conversational multi-turno con plantilla ChatML de Qwen.
- Tool calling / function calling con el formato `<tool_call>` especificado en la plantilla.
- Modo "thinking-ready", compatible con etiquetas think de Qwen.
- Procesamiento de imagenes y video en mensajes (segun el template de chat).
- Ejecucion local via llama.cpp con archivo mmproj para el componente de vision.

## Casos de uso
- Digitalizacion de documentos en local: convertir facturas, contratos o tickets a Markdown estructurado en un portatil sin conexion, aprovechando el tamano reducido (~0.6 GB) y el soporte OCR nativo del modelo.
- Extraccion de tablas de PDFs escaneados: el modelo puede devolver tablas en Markdown para su insercion en pipelines ETL o bases de datos, gracias a su capacidad especifica de tablas y layout.
- Procesamiento de articulos cientificos: transcripcion de formulas y texto de papers en PDF a formato LaTeX/Markdown, util para repositorios academicos o RAG documental.
- Automatizacion de atencion al cliente con adjuntos: integracion en un asistente que interprete imagenes enviadas por usuarios (capturas, recibos) y ejecute tool calls para consultar sistemas internos.
- Anotacion de graficos y diagramas en entornos de analisis: extraccion de datos de graficos y grounding de coordenadas para herramientas de visualizacion o QA visual.
- Despliegue en dispositivos con recursos limitados: encaja en portatiles, mini-PC o Raspberry Pi de gama alta mediante llama.cpp/Ollama, util para escenarios de privacidad donde los datos no pueden salir del dispositivo.
- Integracion como microservicio en pipelines de CI o backend: el archivo GGUF puede servirse con llama.cpp o vLLM para procesar lotes de imagenes en tareas de document parsing.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para IQ4_XS: aproximadamente 0.5-0.8 GB para el modelo de lenguaje mas el archivo mmproj del codificador de vision; en total cabe holgadamente en menos de 2 GB de memoria.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 (sobradamente); tambien A100/H100 si se sirve en produccion con vLLM.
- Compatible con GPU de consumo de gama baja y con CPUs modernas (AVX2/AVX-512) y Apple Silicon (Metal) mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles; con un modelo <1B en IQ4_XS se espera inferencia interactiva en portatiles, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OvisOCR2-i1-GGUF (este) | ~752M | no disponible | OCR y parsing documental multimodal | Apache 2.0 | Hugging Face (ggufvault) |
| OvisOCR2 base (ATH-MaaS) | ~853M | no disponible | OCR multimodal sin cuantizar | Apache 2.0 | Hugging Face (ATH-MaaS) |
| OvisOCR2-GGUF (ggufvault) | ~853M | no disponible | Cuantizacion estandar K-quant | Apache 2.0 | Hugging Face (ggufvault) |
| Qwen3.5-0.8B | 0.8B | no disponible | LLM base sin vision | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias
- Al ser una cuantizacion IQ4_XS, puede degradarse ligeramente la precision en OCR de formulas, caracteres raros o layouts complejos frente al modelo base en FP16/BF16.
- El repositorio lleva 0 descargas y 0 likes en el momento de redactar; no hay validaciones comunitarias ni benchmark publicados.
- La informacion de idiomas no esta disponible; aunque el base Qwen suele ser multilingue, conviene validar el rendimiento OCR en castellano.
- La longitud de contexto no consta; para documentos extensos puede ser necesario fragmentar.
- El riesgo de alucinacion en OCR (invencion de texto no presente en la imagen) debe mitigarse con validacion posterior y prompts restrictivos.
- Aunque la licencia es Apache 2.0, el componente de vision y posibles datos de entrenamiento del modelo base no se detallan, por lo que en produccion conviene revisar la ficha del modelo base ATH-MaaS/OvisOCR2.
- La model card menciona el uso de plantillas de pensamiento de Qwen (etiquetas think); en produccion conviene decidir si desactivar el modo thinking para reducir latencia.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/OvisOCR2-i1-GGUF
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR2
- Cuantizaciones K-quant estandar: https://huggingface.co/ggufvault/OvisOCR2-GGUF
- Modelo de referencia Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
