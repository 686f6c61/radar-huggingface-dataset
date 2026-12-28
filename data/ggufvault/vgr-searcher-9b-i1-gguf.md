# ggufvault/VGR-Searcher-9B-i1-GGUF

## Resumen

VGR-Searcher-9B-i1-GGUF es una version cuantizada en formato GGUF del modelo VGR-Searcher-9B, desarrollado originalmente por LongCat (Meituan) y cuantizado por el usuario ggufvault. Se trata de un modelo multimodal de 9,41 mil millones de parametros construido sobre la arquitectura Qwen3_5ForConditionalGeneration, orientado a tareas de generacion de texto conversacional, busqueda de informacion y procesamiento de imagen y texto.

La version i1-GGUF emplea cuantizacion no lineal del tipo IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0, calibrada mediante el corpus bartowski_v6, que combina datos de chat multiturno, llamada a herramientas, razonamiento matematico y codigo. El resultado es un conjunto de pesos de 6,1 GB que puede ejecutarse en portatiles y estaciones de trabajo con GPUs de consumo mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI.

El modelo es relevante ahora porque combina un tamano manejable (9,41B) con capacidades de busqueda, llamada a herramientas y vision, todo bajo licencia Apache 2.0, lo que facilita su despliegue local y su integracion en flujos de trabajo de desarrollo sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9,41B (8.953.803.264 parametros en metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (cuantizacion no lineal iMatrix con Q8_0 en embeddings y tensores de salida) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base VGR-Searcher-9B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal disenado para procesar entradas de texto e imagen y generar respuestas conversacionales. La version cuantizada mantiene la plantilla de chat ChatML con soporte para modo thinking y llamada a herramientas, e incluye tokens especiales `<|vision_start|>`, `<|vision_end|>`, `<|image_pad|>` y `<|video_pad|>` para el procesamiento de imagenes y video.

La cuantizacion se realizo con llama.cpp mediante el metodo IQ4_XS, una cuantizacion no lineal de 4 bits con escalado por tensor. El proceso de calibracion utilizo el corpus bartowski_v6, una mezcla estratificada de datos de chat multiturno (OpenHermes-2.5), matematicas de cadena de pensamiento (GSM8K) e instrucciones de codigo Python (python_code_instructions_18k_alpaca). La cuantizacion protege los tensores de embeddings y salida en Q8_0 para preservar la precision en las capas mas sensibles. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset o metodos de alineacion como RLHF o DPO).

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML.
- Razonamiento y modo thinking (compatible con etiquetas think).
- Llamada a funciones y herramientas (tool calling) mediante el formato `<tool_call>`.
- Procesamiento multimodal de imagen y video (tags image-text-to-text).
- Busqueda de informacion y respuesta a consultas complejas (segun el nombre del modelo).
- Generacion de codigo, respaldada por datos de calibracion de instrucciones Python.
- Razonamiento matematico de cadena de pensamiento, respaldado por datos de GSM8K.
- Compatibilidad con endpoints y despliegue local en Ollama, llama.cpp, LM Studio y Open WebUI.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multiturno con plantilla ChatML y modo thinking, ejecutandose en portatiles con GPU de consumo gracias a su cuantizacion IQ4_XS de 6,1 GB.
- Agente de busqueda aumentada: integrado en un pipeline de RAG, el modelo puede llamar a herramientas de busqueda web o bases de datos mediante tool calling y sintetizar respuestas con razonamiento multi-paso.
- Automatizacion de atencion al cliente: despliegue en Ollama o LM Studio para gestionar consultas de usuarios con contexto conversacional y capacidad de escalar a herramientas internas.
- Generacion de codigo asistida: integracion en editores o pipelines CI/CD como asistente de codigo con formato de llamada a herramientas para ejecutar comandos o consultar documentacion.
- Analisis de documentos con imagenes: el modelo puede procesar capturas de pantalla, diagramas o imagenes junto con texto para extraer informacion o responder preguntas sobre ellas.
- Prototipado de aplicaciones de IA offline: entorno de desarrollo sin conexion a internet para probar agentes conversacionales con vision y tool calling antes de escalar a modelos mayores.
- Educacion y tutoria matematica: generacion de explicaciones paso a paso con modo thinking para problemas de matematicas, respaldado por datos de calibracion de GSM8K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion IQ4_XS (tamano del repo 6,1 GB), mas overhead de contexto KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4 o superiores. Una GPU con 8 GB de VRAM es suficiente para el modelo cuantizado con contexto moderado.
- Cabe en GPU de consumo: si, en cualquier GPU con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4070, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGR-Searcher-9B-i1-GGUF | 9,41B | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face |
| VGR-Searcher-9B (base) | 9,41B | No disponible | No disponible | Apache 2.0 | Safetensors en Hugging Face |
| VGR-Searcher-9B-GGUF (K-Quants) | 9,41B | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-7B-Instruct (referencia de la misma familia arquitectonica) | 7,6B | 128K | Ampliamente documentado | Apache 2.0 | Multiples formatos |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; los modelos de lenguaje pueden reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo thinking y el tool calling pueden mitigarlo pero no eliminarlo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones de copyleft, pero se debe conservar el aviso de licencia.
- Caveats para produccion: la cuantizacion IQ4_XS introduce perdida de precision respecto al modelo original en safetensors; para tareas de alta precision conviene validar el impacto en el caso de uso concreto. La plantilla de chat incluye tokens de vision que pueden no estar soportados en todos los runtimes GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/VGR-Searcher-9B-i1-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B
- Variante SFT del modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Version con K-Quants estandar: https://huggingface.co/ggufvault/VGR-Searcher-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
