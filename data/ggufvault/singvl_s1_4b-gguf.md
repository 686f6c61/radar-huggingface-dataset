# ggufvault/SingVL_S1_4B-GGUF

## Resumen

SingVL_S1_4B-GGUF es la version cuantizada en formato GGUF del modelo multimodal SingVL_S1_4B, desarrollado originalmente por el laboratorio inclusionAI y convertida por el usuario ggufvault mediante llama.cpp. El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, con 4.205.751.296 parametros de pesos completos segun los metadatos del Hub (la model card indica 4,54B), y esta orientado a tareas de image-text-to-text con soporte de vision mediante proyector multimodal (mmproj) y plantilla de chat de tipo ChatML.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal conversacional de tamano medio (4B) de forma local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con cuantizaciones estaticas K-Quant que van de Q8_0 a Q4_K_M. Ademas, la model card situa el modelo como un "decision-model" con "typed-decisions": una familia orientada a generar decisiones tipadas y salidas estructuradas, no solo texto libre, lo que lo hace potencialmente util en pipelines de agentes y sistemas de automatizacion.

El repositorio ocupa 10,1 GB e incluye los archivos GGUF junto con la plantilla Jinja2 embebida en el tokenizer. La licencia es "other", por lo que las condiciones exactas de uso comercial dependen del modelo base y no estan detalladas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, vision + texto) |
| Parametros totales | 4.205.751.296 segun metadatos del Hub (4,54B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en el repo ggufvault/SingVL_S1_4B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Modelo base | inclusionAI/SingVL_S1_4B |
| Runtime | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Tamano del repositorio | 10,1 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con --jinja |
| Tokens de parada | \<|im_end|>, \<|im_start|> |

## Arquitectura y entrenamiento

El modelo emplea la clase Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal que procesa texto e imagenes (y videos, segun la plantilla Jinja2 embebida, que contempla marcadores vision_start, image_pad, video_pad y vision_end). El conector visual es un mmproj, lo que confirma la presencia de un proyector multimodal separado que transforma los tokens visuales antes de inyectarlos en el modelo de lenguaje. La plantilla de chat admite contenido estructurado con bloques de texto, imagen, imagen_url y video, y prohibe imagenes o videos en mensajes de sistema.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de RLHF o DPO en el modelo base. La model card del repositorio GGUF tampoco detalla el preprocesado del modelo original; unicamente describe el corpus de calibracion utilizado para las cuantizaciones: bartowski_v6, un mix hibrido de chat, tool calling, codigo y chain-of-thought compuesto por calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Es importante senalar que este corpus afecta unicamente a la calibracion de los cuants, no al entrenamiento del modelo.

Como innovacion practica, la carpeta incluye una plantilla Jinja2 completa que define el formato de invocacion de herramientas (bloque tools con JSON y llamadas en tool_call), lo que facilita el despliegue en runtimes compatibles con plantillas Jinja2 como llama.cpp con --jinja.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (image-text-to-text) mediante proyector multimodal.
- Soporte de video segun los marcadores de la plantilla de chat embebida (video_pad, video_start/end).
- Soporte de tool calling y function calling con formato estructurado en tool_call y JSON de argumentos.
- Modo de razonamiento: la plantilla se etiqueta como "Thinking-Ready", con etiquetas think disponibles.
- Capacidades de "decision-model" y "typed-decisions" segun los tags del repositorio (generacion de decisiones tipadas).
- Razonamiento matematico y de cadena de pensamiento heredado del modelo base Qwen, reforzado en la calibracion con gsm8k.
- Generacion de codigo, con calibracion apoyada en python_code_instructions_18k_alpaca.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente multimodal: gestion de conversaciones multi-turno con adjuntos de imagen (capturas, fotos de producto), usando la plantilla ChatML y el soporte image-text-to-text. El tamano de 4B permite ejecucion local en entornos con GPU consumer.
- Clasificacion y enrutado con decisiones tipadas: el tag "typed-decisions" sugiere uso para generar salidas estructuradas que alimenten sistemas de automatizacion (enrutado de tickets, extraccion de campos de formularios escaneados).
- Asistentes documentales con vision: analisis de capturas, diagramas y paginas escaneadas para generar resumenes o extraer datos en un pipeline de RAG multimodal, ejecutado en Ollama o LM Studio.
- Integracion en agentes con tool calling: el formato tool_call y la plantilla Jinja2 permiten conectar el modelo a funciones externas (consultas a bases de datos, APIs, busqueda) en flujos multi-paso, aunque los benchmarks reales de fiabilidad de tool calling no estan disponibles.
- Prototipado de aplicaciones de codigo asistido: la calibracion con instrucciones de codigo Python facilita pruebas de generacion de snippets, aunque no sustituye a modelos especializados de mayor tamano.
- Despliegue en entornos con privacidad de datos: al ejecutarse en local con llama.cpp u Ollama, el modelo permite procesar imagenes y texto sin salida a la nube, adecuado para entornos regulados.
- Educacion y demos de razonamiento visual: el formato thinking-ready permite mostrar cadenas de razonamiento en interfaces de chat compatibles, con cuantizaciones Q4_K_M para portatiles y Q8_0 para mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona el uso de gsm8k y OpenHermes-2.5 en el corpus de calibracion, pero no reporta metricas de evaluacion del modelo ni de las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (calculos aproximados sobre 4,2-4,5B de parametros):
  - Q8_0: aproximadamente 4,5-5,0 GB de pesos mas overhead de contexto y mmproj.
  - Q6_K: aproximadamente 3,5-4,0 GB.
  - Q5_K_M: aproximadamente 3,0-3,5 GB.
  - Q4_K_M: aproximadamente 2,5-3,0 GB.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090.
  - Profesional: A100 40/80 GB y H100 son validas pero sobredimensionadas para 4B; utiles solo en despliegues con alta concurrencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas para Q4_K_M, y en 8-12 GB para todas las cuantizaciones con margen para contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien servidores compatibles con GGUF (por ejemplo, llama-cpp-python). El repo es compatible con endpoints segun el tag endpoints_compatible.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| SingVL_S1_4B-GGUF | 4,2-4,54B | no disponible | Si (imagen y video) | other | GGUF | Hugging Face (ggufvault) |
| SmolVLM-500M / SmolVLM-2.2B (Hugging Face) | 0,5B / 2,2B | no disponible en esta ficha | Si | Apache 2.0 (segun distribution oficial) | safetensors y GGUF | Hugging Face |
| Qwen2-VL-2B / 7B | 2B / 7B | 32K en versiones publicas | Si | Apache 2.0 (segun version publica) | safetensors y GGUF | Hugging Face |

Nota: los datos de contexto, licencia y disponibilidad de los modelos alternativos son aproximados y proceden de conocimiento general; no estaban en la informacion proporcionada para esta ficha y deben verificarse antes de usarse en produccion. La comparacion de rendimiento no es posible porque no hay benchmarks publicados de SingVL_S1_4B-GGUF.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni de las cuantizaciones.
- Riesgo de alucinacion: inherente a modelos generativos de 4B, especialmente en tareas con imagenes y en instrucciones de decision tipada sin verificado externo; no hay evaluacion publicada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada y los idiomas soportados no estan disponibles. La plantilla ChatML prohibe imagenes y videos en mensajes de sistema.
- Licencia: "other"; las condiciones exactas de uso comercial no se detallan en la informacion disponible y dependen de inclusionAI/SingVL_S1_4B. Debe revisarse antes de uso en produccion.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y no presenta evaluaciones independientes; las cuantizaciones K-Quant son aproximadas y pueden degradar la calidad respecto al modelo base, especialmente en Q4_K_M.
- La cuantizacion afecta a la fiabilidad del tool calling y del formato estructurado; conviene validar la tasa de llamadas correctas antes de desplegar en agentes.
- No se documenta el tratamiento de imagenes en el mmproj ni el formato exacto de entrada visual en esta ficha; hay que consultar el repositorio base.
- La model card cita 4,54B de parametros mientras los metadatos del Hub indican 4.205.751.296; existe una discrepancia menor no aclarada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SingVL_S1_4B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_4B
- Repositorio de iQuants: https://huggingface.co/ggufvault/SingVL_S1_4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Logo y activos de marca citados: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Datasets de calibracion referenciados en la model card: teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (disponibles en Hugging Face)
