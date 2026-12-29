# ggufvault/caption_grounding_2B-GGUF

## Resumen

`ggufvault/caption_grounding_2B-GGUF` es la version cuantizada en formato GGUF del modelo `ostris/caption_grounding_2B`, un modelo multimodal de 2,27 miles de millones de parametros orientado a captioning de imagenes y grounding (deteccion y localizacion de objetos descritos en texto). Lo publica el usuario ggufvault, que se limita a convertir los pesos originales a cuantizaciones estaticas K-Quant mediante llama.cpp, sin reentrenamiento ni modificacion del modelo base.

El modelo hereda la arquitectura `Qwen3_5ForConditionalGeneration` de la linea `Qwen/Qwen3.5-2B`, incluyendo un proyector de vision (`mmproj`) que permite procesar imagenes y texto de forma conjunta con una plantilla de chat ChatML compatible con modo thinking. Su relevancia practica ahora es que permite desplegar localmente un modelo de vision-lenguaje pequeno en Ollama, llama.cpp, LM Studio, Jan o Open WebUI en hardware de consumo, con cuantizaciones Q4_K_M, Q5_K_M y Q6_K, y con licencia Apache 2.0.

El repositorio ocupa 5,1 GB, acumula 823 descargas en el momento de la consulta y fue creado el 20 de diciembre de 2026. No dispone de likes ni de datos de benchmarking publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision mmproj) |
| Parametros totales | 2,27 B segun la model card (1.942.653.248 parametros de pesos completos en metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision mmproj |

## Arquitectura y entrenamiento

El modelo se basa en `Qwen3_5ForConditionalGeneration`, una arquitectura transformer multimodal disenada para tareas image-text-to-text. Incluye un componente de vision que se enlaza con el modelo de lenguaje a traves de un proyector (`mmproj`), y utiliza una plantilla Jinja2 con marcadores especificos para imagenes y videos (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). La plantilla habilita el tratamiento de contenido multimodal en mensajes de usuario y soporta llamadas a herramientas con el formato `<tool_call>`.

No se dispone de informacion sobre el procedimiento de entrenamiento del modelo base `ostris/caption_grounding_2B` (numero de tokens, composicion del dataset, uso de RLHF o DPO) mas alla de su linea de ascendencia hacia `Qwen/Qwen3.5-2B`. El proceso de cuantizacion de ggufvault utiliza un corpus de calibracion hibrido (`bartowski_v6`) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientado a chat multi-turno, llamadas a funciones, matematicas con chain-of-thought y codigo. La cuantizacion se realiza de forma estatica con llama.cpp.

## Capacidades

- Generacion de descripciones de imagen (captioning) en espanol o ingles segun el prompt, con foco en tareas de grounding.
- Deteccion de objetos y grounding espacial a partir de descripciones textuales (la model card incluye las etiquetas `grounding`, `object-detection` y `captioning`).
- Procesamiento multimodal image-text-to-text con soporte de multiples imagenes y videos en la plantilla de chat.
- Conversacion multi-turno con plantilla ChatML y etiquetas think para modos de razonamiento extendido.
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con parametros estructurados.
- Compatibilidad con endpoints que esperan el formato estandar de transformers y con runtimes GGUF.
- Capacidad de integracion en agentes con llamadas a herramientas secuenciales (el formato de chat template lo permite explicitamente).

## Casos de uso

- Etiquetado automatico de imagenes en pipelines de datos: el modelo puede generar descripciones estructuradas y localizar objetos citados en el texto, lo que permite anotar bases de datos de vision por computador sin supervision humana directa.
- Auditoria de contenido visual en moderacion: combinando captioning y grounding se puede verificar si una imagen contiene objetos descritos en una politica (por ejemplo, armas, senales de trafico, marcas) y registrar las coordenadas asociadas.
- Accesibilidad web y de documentos: generacion de texto alternativo (alt text) y descripciones de figuras para articulos o informes, ejecutado en local con Ollama o llama.cpp para evitar enviar imagenes a servicios externos.
- Asistentes de vision en dispositivos de consumo: el modelo cabe en cuantizacion Q4_K_M en GPU consumer y permite a un asistente local responder preguntas sobre fotos capturadas por el usuario o por una camara conectada.
- Busqueda semantica sobre archivos de imagenes: el modelo puede generar captions y grounding que luego se indexan para recuperacion; el prompt de chat con imagenes multiples permite procesar lotes de imagenes en una misma sesion.
- Automatizacion de inventario y retail: grounding de productos descritos en texto ("botellas verdes en la estanteria superior") para contar y localizar articulos en fotos de tienda, con integracion en flujos de verificacion.
- Generacion de datos sinteticos multimodales: uso del modelo como generador de pares imagen-texto y cajas de grounding en la construccion de datasets para modelos de deteccion mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repositorio GGUF ni los metadatos del Hub incluyen metricas como MMLU, HumanEval, GSM8K o metricas especificas de vision (CIDEr, SPICE, mAP). Tampoco existe una comparativa publicada frente a otros modelos GGUF de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada segun cuantizacion y 2,27 B en un modelo con proyector de vision de tamano no disponible en la informacion):
  - Q8_0: ~2,4-2,8 GB de pesos, mas el proyector de vision (tamano no disponible).
  - Q6_K: ~1,8-2,2 GB de pesos.
  - Q5_K_M: ~1,6-1,9 GB de pesos.
  - Q4_K_M: ~1,3-1,6 GB de pesos.
- GPU recomendadas: NVIDIA RTX 3060 12 GB o superior, RTX 4060, RTX 4070, RTX 4080, RTX 4090; modelos profesionales como A100 o H100 sobradamente capacitados para servir varias instancias en paralelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6-8 GB de VRAM para Q4_K_M y Q5_K_M; el cuello de botella real sera la memoria reservada al proyector de vision y a las imagenes procesadas.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan, Open WebUI; tambien es compatible con libreria transformers por los metadatos del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En un modelo de 2,27 B con cuantizacion Q4_K_M se espera uso en tiempo real en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables o datos de benchmarking de alternativas de vision-lenguaje GGUF de tamano similar. Como referencia, el propio repositorio declara su ascendencia a `Qwen/Qwen3.5-2B`, que podria considerarse una alternativa en la misma familia, pero no se dispone de datos de comparativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Ronmamiento |
|---|---|---|---|---|---|
| `ggufvault/caption_grounding_2B-GGUF` | 2,27 B | no disponible | apache-2.0 | GGUF | no disponible |
| Comparativas adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre el dataset de entrenamiento del modelo base, por lo que no se pueden evaluar sesgos demograficos, culturales ni geograficos; el modelo es de talla pequena (2,27 B), lo que suele correlacionar con menor robustez en dominio abierto.
- Riesgo de alucinacion: el captioning y el grounding de un modelo de 2,27 B pueden inventar objetos no presentes en la imagen o generar coordenadas inexactas; en tareas de deteccion conviene verificar con un detector dedicado.
- Limitaciones de contexto e idiomas: la longitud de contexto no esta disponible, y el soporte multilingue no esta documentado; se recomienda asumir ingles y verificar el comportamiento en castellano antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion, siempre que se conserve el aviso de licencia y se marquen los cambios; no incluye clausulas de uso aceptable adicionales en la informacion proporcionada.
- Calibracion: las cuantizaciones K-Quant se calibraron con un corpus sesgado hacia chat, funciones, codigo y matematicas, no hacia tareas de vision o grounding, lo que puede degradar la precision del modelo en tareas visuales respecto a los pesos originales en fp16/bf16.
- Plantilla y compatibilidad: la model card advierte de que la plantilla Jinja2 es compleja (7.755 caracteres) y crea `tool_call` con un formato concreto; integraciones que no la reproduzcan fielmente pueden fallar en el grounding.
- Caveat de produccion: al tratarse de una cuantizacion de terceros, las garantias de reproduccion de resultados del modelo original no son equivalentes; conviene validar con pruebas propias antes de sustituir el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/caption_grounding_2B-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/caption_grounding_2B-i1-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
