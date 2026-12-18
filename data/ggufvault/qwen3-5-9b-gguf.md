# ggufvault/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario ggufvault. Se trata de un modelo de 9,65 mil millones de parametros con arquitectura Qwen3_5ForConditionalGeneration, capaz de procesar entradas de texto e imagen (pipeline image-text-to-text) y preparado para despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp sobre un corpus de calibracion hibrido que combina chat multi-turno, tool calling, codigo y razonamiento matematico (bartowski_v6, ~20.480 tokens de calibracion). Esto permite ejecutar un modelo multimodal de casi 10B en hardware de consumo, manteniendo la plantilla de chat ChatML con soporte de vision y function calling embebida en cada fichero GGUF.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y el repositorio incluye pesos en formato GGUF junto con ficheros mmproj para el codificador visual. El repositorio ocupa 32,8 GB e incluye todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-9B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagen mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`). La plantilla Jinja2 embebida en el GGUF gestiona la insercion de imagenes y videos en los mensajes, con conteo de imagenes y soporte para identificadores de vision.

Esta version GGUF ha sido cuantizada por ggufvault mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). La plantilla de chat ChatML (Qwen / Thinking-Ready) va embebida en cada GGUF con 7.756 caracteres, copiada del modelo original, e incluye tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Procesamiento de imagenes (image-text-to-text) mediante ficheros mmproj y tokens de vision.
- Procesamiento de video segun la plantilla de chat embebida (tokens `<|video_pad|>`).
- Tool calling y function calling con formato `<tool_call>` y bloque `<tools>` en el prompt de sistema.
- Modo thinking (razonamiento extendido) segun la plantilla ChatML "Thinking-Ready".
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).
- Razonamiento matematico (corpus de calibracion incluye GSM8K).
- Capacidades multilingues: no disponibles en los metadatos del repositorio.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y responder en conversaciones multi-turno, aprovechando el soporte de vision y la plantilla ChatML con historial.
- Asistentes locales con tool calling: integrado en Ollama o LM Studio, el modelo puede invocar funciones externas (consultas a bases de datos, APIs) mediante el formato `<tool_call>` embebido en la plantilla.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando el codificador visual (mmproj) con generacion de texto estructurado.
- Generacion de codigo en entornos sin conexion: la cuantizacion Q4_K_M permite ejecutar el modelo en portatiles con GPU consumer para autocompletado y explicacion de codigo en Python y otros lenguajes.
- Razonamiento matematico asistido: el modo thinking y el entrenamiento con GSM8K lo hacen adecuado para resolver problemas paso a paso en entornos educativos o de analisis.
- Prototipado de agentes multi-paso: con function calling y contexto conversacional, sirve para construir agentes que encadenan llamadas a herramientas en local antes de desplegar en infraestructura mayor.
- Clasificacion y descripcion de imagenes en pipelines de datos: procesamiento por lotes de imagenes con descripciones textuales usando llama.cpp en servidores sin GPU dedicada (Q4_K_M o Q5_K_M).

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks copiada del modelo base Qwen/Qwen3.5-9B (qwen3.5_small_size_score.png), pero los valores numericos no estan disponibles en formato texto en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,65B parametros, solo pesos, sin KV cache):
  - Q8_0: ~10,3 GB
  - Q6_K: ~7,9 GB
  - Q5_K_M: ~6,9 GB
  - Q4_K_M: ~5,8 GB
- GPU recomendadas: A100, H100 o RTX 4090 para Q8_0 con contexto largo; RTX 4080/4070 Ti o superiores para Q6_K y Q5_K_M.
- Cabe en GPU consumer: Q4_K_M (~5,8 GB) cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070; Q5_K_M y Q6_K caben en RTX 4070 Ti Super o RTX 4080 (16 GB); Q8_0 requiere 12-16 GB segun contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card). Los ficheros mmproj permiten cargar el codificador visual en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GGUF (este) | 9,65B | no disponible | Si (imagen/video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (original) | 9,65B | no disponible | Si | Apache 2.0 | Safetensors en Hugging Face |
| ggufvault/Qwen3.5-9B-i1-GGUF | 9,65B | no disponible | Si | Apache 2.0 | GGUF iQuant en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal entre las tres es el formato de pesos: el modelo original en safetensors (requiere transformers y mayor VRAM), esta version con K-Quants estaticos (Q8_0 a Q4_K_M) y la version i1 con iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan tasas especificas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en los metadatos; la plantilla ChatML esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M pueden degradar tareas de razonamiento matematico y tool calling respecto al modelo original; se recomienda Q6_K o Q8_0 para agentes en produccion. El corpus de calibracion (~20.480 tokens) es relativamente pequeño para un modelo multimodal, lo que puede afectar la calidad en dominios no representados (vision, idiomas no ingleses).
- Los ficheros mmproj deben cargarse junto al GGUF para habilitar vision; sin ellos el modelo solo procesa texto.
- El repositorio ocupa 32,8 GB por incluir todas las cuantizaciones; descargar solo la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio iQuant separado: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
