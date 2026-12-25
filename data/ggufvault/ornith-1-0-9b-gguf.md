# ggufvault/Ornith-1.0-9B-GGUF

## Resumen

Ornith-1.0-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Ornith-1.0-9B, desarrollado por el laboratorio ornith-ai y distribuida por el usuario ggufvault. El modelo base es un modelo de generacion de texto e imagenes a texto (*image-text-to-text*) de aproximadamente 9.000 millones de parametros, construido sobre la arquitectura `Qwen3_5ForConditionalGeneration` y bajo licencia MIT. Esta publicacion concreta empaqueta los pesos en cuantizaciones estaticas k-quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con llama.cpp, junto con el adaptador `mmproj` necesario para procesar imagenes y video.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 9B en hardware de consumo, mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI, sin necesidad de GPU de centro de datos. El repositorio recoge 8.953.803.264 parametros en los metadatos del Hub y ocupa 32,0 GB en total, incluyendo todas las variantes de cuantizacion.

No se han publicado en la informacion disponible datos sobre la longitud de contexto, el numero de tokens de entrenamiento del modelo base ni resultados completos de benchmarks, por lo que dichos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, texto + vision) |
| Parametros totales | 8.953.803.264 (~9B; el badge de la model card indica "1M", dato inconsistente con los metadatos del Hub y con el nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticos k-quants: `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`; variantes iMatrix iQuants (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en el repositorio hermano `ggufvault/Ornith-1.0-9B-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) + adaptador `mmproj` para vision |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que combina un modelo de lenguaje con un codificador visual y proyectores de tokens de imagen y video. El chat template incluido en el GGUF define tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) y soporta mensajes con imagenes y videos en contenido estructurado, con la restriccion de que los mensajes de sistema no admiten contenido visual. El formato de prompt es ChatML compatible con Qwen y con modo de razonamiento (etiquetas think), y los tokens de parada son `<|im_end|>` e `<|im_start|>`.

La cuantizacion se realizo con llama.cpp y el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), que mezcla chat multi-turno, llamadas a funciones, razonamiento matematico y code snippets. La composicion concreta del dataset de calibracion incluye `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parametros `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibracion. No se dispone de informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) o innovaciones adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes y video (pipeline `image-text-to-text`), con conteo de imagenes y videos en la plantilla Jinja2.
- Soporte de tool calling / function calling con formato `<tool_call>` y parametros con nombre.
- Modo de razonamiento (etiquetas think) segun la plantilla "Thinking-Ready".
- Generacion de codigo, reforzada por el corpus de calibracion con instrucciones de Python.
- Razonamiento matematico, segun la inclusion de `openai/gsm8k` en la calibracion.
- Compatible con endpoints (`endpoints_compatible`) y despliegue local via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada con soporte visual: el modelo puede recibir una captura de pantalla o foto del producto del usuario e interpretarla dentro de una conversacion multi-turno, gracias a su pipeline image-text-to-text y al adaptador `mmproj`.
- Asistente de accesibilidad: descripcion de imagenes y videos en tiempo real sobre llama.cpp en un equipo local, generando texto alternativo o narraciones a partir de contenido visual.
- Generacion de codigo en local para CI/CD: el soporte de tool calling y el formato `<tool_call>` permiten integrar el modelo en pipelines que invocan funciones de build, test o despliegue mediante un servidor llama.cpp.
- Razonamiento matematico asistido: el modo de razonamiento y el entrenamiento de calibracion con GSM8K lo hacen util para tutoria y resolucion de problemas paso a paso, mostrando el razonamiento con etiquetas think.
- Analisis de documentacion tecnica con capturas: para equipos que revisan manuales o diagramas, el modelo puede procesar imagenes junto con texto en una misma consulta y devolver resumenes estructurados.
- Prototipado de agentes multi-paso en estacion de trabajo: con Ollama o LM Studio el investigador puede construir agentes que encadenen llamadas a herramientas y lectura de imagenes sin depender de la nube, aprovechando la licencia MIT.
- Despliegue en portfolio personal o intranet: la disponibilidad en GGUF con varias cuantizaciones permite correr el modelo en una RTX 4090 o incluso en CPU con `Q4_K_M`, sirviendo una API compatible con OpenAI via llama.cpp server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El tag `eval-results` aparece en los metadatos, pero la model card no incluye tabla de resultados de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos; el KV cache y el `mmproj` anaden consumo): `Q4_K_M` ~5,5-6 GB; `Q5_K_M` ~6,5-7 GB; `Q6_K` ~7,5-8 GB; `Q8_0` ~10-11 GB. Cifras orientativas a partir de los 8,95B parametros y el tamano total del repo (32,0 GB para todas las variantes).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para `Q8_0` sin penalizacion; RTX 4070 (12 GB) o RTX 3080 (10 GB) para `Q4_K_M` y `Q5_K_M`.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas para cuantizaciones `Q4_K_M`/`Q5_K_M`; con 12 GB o mas para `Q6_K`; con 12-16 GB para `Q8_0` si se limita el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidor `llama.cpp` con API compatible con OpenAI (`endpoints_compatible`).
- Para procesar imagenes y video es obligatorio cargar el adaptador `mmproj` junto con el GGUF principal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada, ni de resultados de benchmarks del modelo que permitan una comparacion cuantitativa. Las alternativas de su misma categoria (multimodales de ~9B en GGUF) serian otros modelos image-text-to-text en formato GGUF, pero no hay datos en la informacion disponible para construir la tabla.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.0-9B-GGUF (este) | ~9B | no disponible | MIT | GGUF (Q4_K_M a Q8_0) | Arquitectura Qwen3_5ForConditionalGeneration |
| Alternativas | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- No se dispone de datos de benchmarks publicados en la informacion proporcionada; el rendimiento real no esta cuantificado.
- Riesgo de alucinacion propio de los modelos generativos; no hay evaluaciones de fidelidad disponibles.
- La model card indica "Parameters: 1M" en el badge, lo que contradice el nombre (9B) y los metadatos del Hub (8.953.803.264); hay que verificar el dato antes de tomar decisiones de hardware.
- El chat template prohibe imagenes y videos en el mensaje de sistema; intentarlo lanza una excepcion.
- Los mensajes de contenido visual deben seguir la estructura de items (`image`, `image_url`, `video` o `text`); cualquier otro tipo lanza error.
- El idioma del modelo base no esta documentado; la calidad en castellano no se puede garantizar sin evaluacion propia.
- La cuantizacion puede degradar la calidad frente al modelo en precision original, especialmente en las variantes mas agresivas (`Q4_K_M`).
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantia y no hay informacion sobre los datos de entrenamiento del modelo base ni sobre posibles sesgos.
- Para vision es imprescindible el archivo `mmproj`; cargar solo el GGUF dara como resultado un modelo solo de texto.

## Enlaces

- [Hugging Face - ggufvault/Ornith-1.0-9B-GGUF](https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF)
- [Modelo base - ornith-ai/Ornith-1.0-9B](https://huggingface.co/ornith-ai/Ornith-1.0-9B)
- [Repositorio de variantes iMatrix - ggufvault/Ornith-1.0-9B-i1-GGUF](https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF)
- [Perfil de ggufvault en Hugging Face](https://huggingface.co/ggufvault)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
