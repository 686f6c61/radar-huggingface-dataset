# ggufvault/caption_grounding_2B-i1-GGUF

## Resumen

caption_grounding_2B-i1-GGUF es la cuantizacion en formato GGUF del modelo ostris/caption_grounding_2B, un modelo de 2,27B de parametros orientado a generacion de texto condicionada por imagen, con enfasis en captioning y grounding (localizacion de objetos descritos en texto). La cuantizacion ha sido producida por ggufvault mediante llama.cpp con el perfil iMatrix IQ4_XS y proteccion de tensores de salida y embeddings en Q8_0. El modelo base deriva de la familia Qwen/Qwen3.5-2B y utiliza la arquitectura Qwen3_5ForConditionalGeneration.

El modelo resuelve el problema de ejecutar en local, sobre hardware de consumo, una tarea tradicionalmente reservada a modelos multimodal de mayor tamano: describir imagenes y vincular fragmentos de una descripcion con regiones concretas de la imagen. Al estar empaquetado en GGUF con un chat template compatible con Jinja2, puede desplegarse directamente en Ollama, LM Studio, Jan, Open WebUI o llama.cpp sin infraestructura adicional.

Su relevancia actual radica en que combina un tamano contenido (1,94B de parametros segun metadatos del Hub, 2,27B de pesos completos segun la model card) con licencia Apache 2.0, lo que permite uso comercial y adaptacion en pipelines de vision por computador sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con soporte de imagen y video) |
| Parametros totales | 1.942.653.248 (metadatos Hub) / 2,27B (model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con proteccion Q8_0 en tensores de salida y embeddings; los quants K estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, la clase multimodal de la familia Qwen3.5 pensada para entradas de texto e imagen (y, segun el chat template, tambien video mediante tokens de vision dedicados: `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`). El modelo base ostris/caption_grounding_2B se construye sobre Qwen/Qwen3.5-2B y se especializa en tareas de captioning y grounding de objetos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original, ni sobre si hubo etapas de RLHF o DPO en el modelo base. Lo que si documenta la model card es el proceso de cuantizacion: se emplea el perfil iMatrix `kaggle_27b_q8` con corpus de calibracion `bartowski_v6`, un dataset hibrido que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratifica conversacion multi-turno, tool calling, razonamiento matematico tipo chain-of-thought y codigo Python.

El empaquetado GGUF incluye el chat template ChatML completo (7.755 caracteres, con soporte de tool calling mediante bloques `<tool_call>` y listas de herramientas en el prompt de sistema), compatible con `--jinja` en llama.cpp. Los tokens de parada configurados son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto y conversacion multi-turno con el formato ChatML de Qwen.
- Procesamiento de entrada de imagen (el chat template admite multiples imagenes por mensaje) y de video.
- Captioning de imagenes y grounding: asociacion de descripciones textuales con regiones u objetos concretos.
- Tool calling / function calling mediante el esquema `<tool_call>` con argumentos JSON.
- Razonamiento en modo thinking, segun la etiqueta del chat template ("Thinking-Ready").
- Soporte de mensajes de sistema, usuario y asistente con contenido multimodal.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en pipelines de catalogacion de productos: el modelo genera captions detallados y puede referirse a objetos concretos dentro de la imagen, util para etiquetado masivo de inventario sin coste de API.
- Grounding de objetos para anotacion asistida: dado un texto de referencia y una imagen, el modelo vincula la descripcion con elementos visuales concretos, acelerando la creacion de datasets de deteccion de objetos.
- Accesibilidad: generacion de descripciones en tiempo real para imagenes en aplicaciones de asistencia a personas con discapacidad visual, ejecutando en local con cuantizacion IQ4_XS.
- Analisis de capturas en herramientas internas de QA: revision de imagenes de interfaces o documentos con instrucciones de sistema especificas, aprovechando el soporte de system prompt y chat template.
- Extraccion estructurada con tool calling: el modelo puede emitir llamadas a funciones para devolver datos en JSON a partir de contenido visual y texto.
- Monitorizacion de video con deteccion de contenido: el chat template soporta tokens de video, por lo que puede integrarse en pipelines que describen escenas o eventos a partir de fotogramas.
- Prototipado de agentes multimodales locales: con tool calling y modo thinking, sirve como base para agentes que alternan analisis de imagenes y llamadas a herramientas, desplegados en Ollama o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,94B de parametros en IQ4_XS, el peso del modelo ocupa aproximadamente 1,1-1,3 GB (el repositorio completo pesa 1,4 GB); sumando cache KV y buffer de vision, se estima un consumo de 2-4 GB de VRAM segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; las RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 ejecutan el modelo sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer reciente con 4-8 GB de VRAM; tambien es viable en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas citadas en la model card). El repositorio esta etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/caption_grounding_2B-i1-GGUF | 1,94B (2,27B en card) | no disponible | Apache 2.0 | GGUF (IQ4_XS) | Cuantizacion iMatrix del modelo de grounding |
| ostris/caption_grounding_2B | 2,27B | no disponible | Apache 2.0 | Safetensors (transformers) | Modelo base original |
| ggufvault/caption_grounding_2B-GGUF | 2,27B | no disponible | Apache 2.0 | GGUF (K-quants estandar) | Misma base, cuantizacion Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Qwen/Qwen3.5-2B | aproximadamente 2B | no disponible | no disponible | no disponible | Modelo progenitor en la linea de ascendencia |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos de grounding de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos, alucinacion ni evaluacion cualitativa del modelo base en la informacion disponible; el riesgo de alucinacion en descripciones generadas es inherente a los modelos generativos y debe validarse antes de uso en produccion.
- La longitud de contexto y los idiomas soportados no estan documentados; no se puede asumir soporte fiable en idiomas distintos del ingles o del chino sin evaluacion previa.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo en safetensors; para tareas de grounding fino que requieran coordenadas o cajas precisas, se recomienda validar con los quants K estandar (Q5_K_M o superiores) o con el modelo base.
- Para ejecutar entradas de imagen o video en llama.cpp es necesario un runtime con soporte multimodal para la arquitectura Qwen3.5; no todos los frontends (por ejemplo Ollama o LM Studio) garantizan esa funcionalidad en todos sus lanzamientos.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.5-2B y de ostris/caption_grounding_2B no estan verificadas en la informacion aportada y conviene revisarlas antes de productos derivados.
- El repositorio tiene 0 likes y 1220 descargas; la cuantizacion no cuenta con validacion independiente de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/caption_grounding_2B-i1-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Linea de ascendencia: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizaciones K estandar: https://huggingface.co/ggufvault/caption_grounding_2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
