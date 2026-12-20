# ggufvault/caption_grounding_2B-GGUF

## Resumen

`ggufvault/caption_grounding_2B-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `ostris/caption_grounding_2B`, un modelo de vision-lenguaje de aproximadamente 2.000 millones de parametros (1.942.653.248 segun los metadatos del Hub, 2,27B segun la model card) especializado en captioning de imagenes y grounding de objetos. Lo publica el usuario `ggufvault`, que actua como cuantizador, no como desarrollador del modelo original. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, lo que situa su linaje en la familia Qwen3.5 de Qwen.

El modelo resuelve dos tareas concretas de vision por computador: generar descripciones textuales de imagenes (captioning) y localizar objetos dentro de la imagen a partir de una referencia textual (grounding / object detection guiado por lenguaje). Al estar distribuido en GGUF con cuantizaciones estaticas K-Quant (`Q6_K`, `Q5_K_M`, `Q4_K_M`) y con soporte de `mmproj`, puede ejecutarse localmente en `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

Es relevante porque cubre un nicho poco servido en el ecosistema open source: modelos de 2B con capacidad de grounding visual, licencia Apache 2.0 y despliegue en hardware de consumo. El repositorio ocupa 5,1 GB e incluye plantilla de chat ChatML compatible con tool calling y con las etiquetas think de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, linaje Qwen3.5) |
| Parametros totales | 1.942.653.248 (metadatos Hub) / 2,27B (model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (estaticas K-Quant); variantes iQuant (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en repo separado `ggufvault/caption_grounding_2B-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para el codificador visual); repo de 5,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de tipo vision-lenguaje que combina un codificador visual con un decodificador de lenguaje basado en Qwen3.5. La plantilla Jinja2 embebida en el GGUF confirma el manejo de contenido multimodal: procesa listas de elementos con tipo `image`, `image_url` o `video`, insertando los tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` para imagenes y `<|vision_start|>`, `<|video_pad|>`, `<|vision_end|>` para video. Esto implica soporte tanto de imagen como de video como entrada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO en el modelo base `ostris/caption_grounding_2B`. Lo que si documenta la model card es el corpus de calibracion empleado para la cuantizacion: `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se trata de una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo. La cuantizacion se realizo con `llama.cpp` mediante conversion estatica K-Quant.

## Capacidades

- Generacion de descripciones de imagenes (captioning) en lenguaje natural.
- Grounding de objetos: localizacion de elementos de la imagen referidos por texto.
- Deteccion de objetos guiada por lenguaje (object detection con prompts textuales).
- Entrada multimodal de imagen y video, segun la plantilla de chat embebida.
- Conversacion multi-turno con plantilla ChatML.
- Tool calling / function calling con el formato `<tool_call>` y `<function=...>` / `<parameter=...>` documentado en la plantilla.
- Compatibilidad con modo thinking de Qwen (la plantilla se etiqueta como "Thinking-Ready").
- Capacidad multilingue: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Etiquetado automatico de datasets de vision: el modelo puede generar captions y bounding boxes para grandes volumenes de imagenes antes de entrenar otros modelos, reduciendo el coste de anotacion manual.
- Accesibilidad: generacion de descripciones textuales de imagenes para lectores de pantalla o interfaces de asistencia, ejecutandose localmente sin enviar datos a la nube.
- Moderacion y analisis de contenido visual: deteccion de objetos concretos descritos por texto (por ejemplo, "armas", "vehiculos") en pipelines de revision de imagenes subidas por usuarios.
- Automatizacion de inventario y comercio electronico: localizacion de productos y generacion de descripciones a partir de fotos de catalogo, con grounding para verificar que el articulo descrito aparece en la imagen.
- Robotica y vision embebida: grounding de referencias textuales sobre la escena captada por la camara para tareas de manipulacion o navegacion asistida, aprovechando el tamano reducido de 2B.
- Asistentes conversacionales con vision en local: integracion en Ollama o LM Studio para responder preguntas sobre imagenes en entornos sin conexion o con requisitos de privacidad estrictos.
- Generacion de datos sinteticos para entrenamiento: produccion de pares imagen-texto y anotaciones de grounding para aumentar datasets de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la composicion del corpus de calibracion, sin metricas de evaluacion (MMLU, HumanEval, GSM8K, POPE, RefCOCO u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en `Q4_K_M`, 1,7-1,9 GB en `Q5_K_M`, 2,1-2,3 GB en `Q6_K` y 2,5-2,7 GB en `Q8_0`, a los que hay que sumar el `mmproj` del codificador visual (tipicamente entre 300 MB y 800 MB segun precision) y el overhead de contexto KV.
- Cabe con holgura en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, e incluso en GPUs de 6-8 GB si se usa `Q4_K_M` con contexto moderado.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o L4 para despliegues con muchas peticiones concurrentes; en consumer, RTX 4090 o RTX 3090.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF y `mmproj`. El repo se marca como `endpoints_compatible`.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/caption_grounding_2B-GGUF` | 1,94B / 2,27B | no disponible | Captioning y grounding visual | Apache 2.0 | GGUF en HF |
| `ostris/caption_grounding_2B` | 2,27B | no disponible | Captioning y grounding visual | Apache 2.0 | Pesos originales en HF |
| `Qwen/Qwen3.5-2B` | ~2B | no disponible | Lenguaje (base del linaje) | no disponible | HF |
| `Qwen2.5-VL-3B` | ~3B | no disponible | Vision-lenguaje general | no disponible | HF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de `caption_grounding_2B` frente a alternativas. Las comparativas de parametros y licencia son las unicas verificables con la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones cuantitativas; el rendimiento real en grounding y captioning es desconocido.
- No se declaran idiomas soportados, por lo que el comportamiento fuera de ingles es incierto.
- No se especifica la longitud de contexto, lo que impide planificar despliegues con prompts largos o muchas imagenes por conversacion.
- Riesgo de alucinacion en descripciones de imagenes: los modelos de captioning pueden inventar objetos no presentes, especialmente en escenas complejas o con baja resolucion.
- El modelo es una cuantizacion de terceros (`ggufvault`), no una publicacion oficial del autor original; conviene validar la fidelidad frente a `ostris/caption_grounding_2B` antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base `ostris/caption_grounding_2B` y el linaje `Qwen3.5-2B` mantengan condiciones compatibles.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni reportes de fallos.
- La plantilla de chat no permite imagenes en mensajes de sistema ni videos en mensajes de sistema; hay que respetar esa restriccion al construir prompts.
- El soporte de video existe en la plantilla, pero no se documenta su calidad ni su coste computacional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/caption_grounding_2B-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Linaje Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variantes iQuant: https://huggingface.co/ggufvault/caption_grounding_2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (referenciados en la model card)
