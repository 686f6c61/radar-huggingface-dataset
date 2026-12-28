# ggufvault/LensVLM-9B-i1-GGUF

## Resumen

LensVLM-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo vision-language apple/LensVLM-9B, publicada por el usuario ggufvault el 15 de diciembre de 2026. Se trata de una cuantizacion iMatrix (perfil i1-GGUF) orientada a ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, e incluye los ficheros mmproj necesarios para el procesamiento visual.

El modelo base tiene 8.953.803.264 parametros segun los metadatos del Hub (la model card indica 9,41B), emplea la arquitectura Qwen3_5ForConditionalGeneration (etiqueta qwen3_5) y deriva de la linea Qwen/Qwen3.5-9B. Su pipeline es image-text-to-text, con soporte de imagenes y videos, contexto largo y compresion de texto visual segun las etiquetas de la model card.

La relevancia de esta publicacion radica en que permite desplegar localmente un VLM de ~9B con cuantizacion de 4 bits (IQ4_NL, IQ4_XS) en hardware de consumo, usando plantilla ChatML con soporte de tool calling y modo thinking-ready.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (derivada de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub); 9,41B segun la model card |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (etiqueta long-context sin cifra) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo ggufvault/LensVLM-9B-GGUF |
| Idiomas soportados | No disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |
| Tamano del repositorio | 12,3 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con --jinja |
| Tokens de parada | \<|im_end|\>, \<|im_start|\> |
| Metodo de cuantizacion | iMatrix ponderado con proteccion de tensores (sota_protect) |

## Arquitectura y entrenamiento

El modelo base es un vision-language model construido sobre la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes (y videos, segun la plantilla Jinja2, que incluye tokens \<|vision_start|\>, \<|image_pad|\>, \<|video_pad|\> y \<|vision_end|\>). Los pesos cuantizados corresponden al modelo apple/LensVLM-9B y heredan su linaje de Qwen/Qwen3.5-9B. La model card menciona etiquetas de long-context y visual-text-compression, aunque no detalla el mecanismo concreto.

El proceso de cuantizacion de ggufvault se realizo con llama.cpp en perfil i1-GGUF usando iMatrix y un corpus de calibracion hibrido llamado bartowski_v6 (GGUFVault v6: chat, tool calling, codigo y chain-of-thought). La composicion del corpus incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parametros --chunks 40 y --chunk 512 (aproximadamente 20.480 tokens de calibracion). No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, datos, RLHF/DPO).

## Capacidades

- Generacion de texto e interaccion conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (pipeline image-text-to-text) con ficheros mmproj.
- Soporte de entrada de video segun la plantilla Jinja2 (tokens vision_start/video_pad/vision_end).
- Tool calling y function calling mediante bloques \<tool_call\> con formato JSON o formato \<function=\>/\<parameter=\>.
- Modo thinking-ready (la plantilla de chat se declara "Thinking-Ready"; la activacion depende del prompt del usuario).
- Procesamiento de contexto largo (etiqueta long-context; longitud exacta no disponible).
- Capacidad de razonamiento y matematicas inferida de la inclusion de gsm8k en la calibracion, aunque no se documentan resultados.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de incidencias junto con texto y responder en conversaciones multi-turno, facilitando soporte tecnico con evidencia visual.
- Extraccion de informacion de documentos escaneados: procesar facturas, tickets o formularios en imagen y devolver campos estructurados en JSON, integrable en pipelines de digitalizacion.
- Asistencia en accesibilidad: describir imagenes y generar alt-text o resumenes de contenido visual para lectores de pantalla y publicacion web.
- Agente con tool calling local: usando el formato de funciones de la plantilla ChatML, el modelo puede invocar APIs o scripts en flujos automatizados, con el modo thinking para tareas de varios pasos.
- Analisis de imagenes medicas o industriales no criticas: clasificacion y anotacion preliminar de fotos de producto o de equipos, con revision humana posterior dado el riesgo de alucinacion.
- Revision de codigo con capturas de terminal o IDE: el modelo combina vision y capacidad de codigo (calibrado con instrucciones de Python) para diagnosticar errores a partir de capturas.
- Prototipado local sin nube: despliegue en portatil o equipo de sobremesa con Ollama o LM Studio para experimentar con un VLM sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo detalla el corpus y los parametros de calibracion, sin metricas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4 (aproximadamente 4-4,5 bits por peso), los ~9B de parametros ocupan en torno a 5-6 GB para los pesos, mas el mmproj y el overhead de contexto KV, situando el total realista en 7-10 GB segun longitud de contexto y resolucion de imagen.
- GPU recomendadas: RTX 3090/4090 (24 GB) para contexto largo y varias imagenes; RTX 4070/4080 (12-16 GB) para uso normal; A100/H100 solo necesarias para despliegue concurrente o contexto extremo.
- Cabe en GPU de consumo: si, en cualquier GPU con 8-12 GB o mas, y parcialmente en 6-8 GB con contextos reducidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y runtimes compatibles con GGUF; requiere fichero mmproj para las capacidades de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LensVLM-9B-i1-GGUF (este) | 8,95B (metadatos) | No disponible (long-context) | Si (imagen y video) | apple-amlr | GGUF en Hugging Face |
| apple/LensVLM-9B | ~9,4B | No disponible | Si | apple-amlr | Pesos originales en Hugging Face |
| Qwen3.5-9B | 9B | No disponible | No (solo texto, segun la informacion) | No disponible | Hugging Face |
| ggufvault/LensVLM-9B-GGUF (K-Quants) | ~9,4B | No disponible | Si | apple-amlr | GGUF en Hugging Face |

## Limitaciones y advertencias

- Licencia apple-amlr: no es una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial o redistribucion.
- La cuantizacion a IQ4 puede degradar la calidad en tareas visuales finas (OCR de texto pequeno, detalles de imagen) respecto a los pesos originales.
- Riesgo de alucinacion en descripciones visuales y en tool calling: se recomienda validar las salidas antes de ejecutar acciones.
- No se documentan idiomas soportados; el rendimiento en castellano no esta verificado.
- La longitud de contexto no se especifica numericamente, por lo que el consumo de VRAM con contexto largo debe medirse empiricamente.
- El modelo base no incluye informacion sobre sesgos conocidos en la model card disponible.
- Requiere los ficheros mmproj para procesar imagenes; sin ellos el despliegue funciona solo como modelo de texto.
- Los metadatos del Hub indican 8,95B parametros mientras la model card indica 9,41B; conviene verificar el conteo exacto con la herramienta de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/LensVLM-9B-i1-GGUF
- Modelo base: https://huggingface.co/apple/LensVLM-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio K-Quants del mismo autor: https://huggingface.co/ggufvault/LensVLM-9B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
