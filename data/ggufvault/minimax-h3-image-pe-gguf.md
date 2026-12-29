# ggufvault/MiniMax-H3-Image-PE-GGUF

## Resumen

MiniMax-H3-Image-PE-GGUF es la version cuantizada en formato GGUF del modelo MiniMax-H3-Image-PE, publicada por el usuario ggufvault. El modelo base pertenece a MiniMax y esta orientado a tareas de expansion de prompts para generacion de imagenes (prompt expansion), tarea en la que el modelo recibe entradas de texto e imagen y devuelve texto enriquecido. La arquitectura se corresponde con `Qwen3_5ForConditionalGeneration`, con 26.895.999.266 parametros (~27,36B) y una ventana de contexto que no aparece explicitamente documentada en la model card.

La relevancia de esta ficha radica en que permite ejecutar el modelo en local con llama.cpp, Ollama o LM Studio mediante cuantizacion estatica K-Quant en Q6_K, sin necesidad de GPU de gran capacidad. El repo ocupa 23,3 GB e incluye un chat template embebido (formato ChatML, compatible con modo de razonamiento con etiquetas think) y soporte de tool calling. La licencia es "other", por lo que las condiciones de uso comercial dependen del contrato del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformers, multimodal vision-language) |
| Parametros totales | 27,36B (26.895.999.266) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (cuantizacion estatica K-Quant via llama.cpp) |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF |
| Tarea (pipeline) | image-text-to-text |
| Modelo base | MiniMaxAI/MiniMax-H3-Image-PE |
| Linaje upstream | Qwen/Qwen3.8-27B |
| Formato de chat | ChatML (Qwen / thinking-ready) |
| Tokens de parada | `<\|im_end\|>`, `<\|im_start\|>` |
| Tamano del repo | 23,3 GB |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Qwen3_5ForConditionalGeneration` y sus etiquetas declaran soporte multimodal con modulo de proyeccion de vision (`mmproj`), etiquetas de vision, `image-text-to-text` y `prompt-expansion` orientado a generacion de imagenes. El chat template embebido muestra marcadores de imagen (`<vision_start><image_pad><vision_end>`) y video (`<vision_start><video_pad><vision_end>`), lo que confirma el soporte de entradas visuales en conversaciones. El template tambien define niveles de esfuerzo de razonamiento (`xhigh`, `medium` y `low`, por defecto `xhigh`) y activa un modo de razonamiento con etiquetas think.

No se publican en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o decodificacion especulativa. La cuantizacion de este repo se realizo con `llama.cpp` mediante cuantizacion estatica K-Quant. El proceso de calibracion empleo el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `calendar_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). La card no indica el metodo de cuantizacion del modelo base (etiquetas `fp4` y `qwen3_5`, sin detalle).

## Capacidades

- Generacion de texto y conversacion multi-turno con chat template ChatML embebido.
- Entrada de imagenes y video en conversaciones (`image-text-to-text`, marcadores `image_pad` y `video_pad`).
- Expansion de prompts para generacion de imagenes (tarea declarada: `prompt-expansion`, `text-to-image`).
- Modo de razonamiento con etiquetas think y esfuerzo configurable (`xhigh`, `medium`, `low`, por defecto `xhigh`).
- Tool calling y function calling en el formato documentado (`<tool_call>` y JSON de herramientas).
- Soporte de agentes y razonamiento multi-paso mediado por tool calling.
- Capacidad multilingue: limitada al ingles segun los metadatos (`language: en`).
- Compatible con servidores de endpoints y con runtimes tipo llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Expansion de prompts en pipelines generativos: el modelo recibe una descripcion breve o una imagen de referencia junto con un prompt y devuelve un prompt detallado apto para un generador de imagenes. Es adecuado porque la tarea `prompt-expansion` y `text-to-image` es explicitamente la que se declara en los metadatos.
- Asistentes visuales locales en escritorio: con el GGUF y un `mmproj`, el modelo puede responder preguntas sobre imagenes cargadas en LM Studio u Open WebUI sin enviar datos a terceros.
- Agentes con tool calling en flujos de automatizacion: el template incluido permite inyectar herramientas en JSON y parsear llamadas `<tool_call>`, lo que facilita integrar el modelo en frameworks de agentes.
- Razonamiento con presupuesto de computo configurable: el uso de esfuerzo de razonamiento `low`/`medium`/`xhigh` permite ajustar la latencia y el coste en produccion segun la criticidad de la consulta.
- Procesamiento de video para descripcion o analisis de escenas en entornos con GPU consumer, aprovechando los marcadores de video del template y el reparto en cuantizacion Q4_K_M.
- Prototipado e investigacion offline: al poder ejecutarse en llama.cpp y Ollama, es adecuado para validar tecnicas de expansion de prompts o evaluaciones comparativas sin infraestructura cloud.
- Despliegue en servidores moderados: el formato GGUF con Q6_K reduce el uso de VRAM frente al modelo base, permitiendo servir la tarea en GPU de 24-48 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta los parametros de cuantizacion y calibracion, sin tablas de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para Q6_K: en torno a 27-30 GB por el peso del modelo mas overhead de contexto; no disponible como dato oficial.
- VRAM estimada para Q4_K_M: aproximadamente 18-22 GB, lo que permite ejecucion en GPU como una RTX 4090 de 24 GB o una A6000.
- Q8_0 y Q6_K recomiendan GPU profesionales: A100 40/80 GB, H100, RTX 4090 (Q4_K_M) o A6000.
- Cabe en GPU consumer en cuantizaciones Q4_K_M si se dispone de 24 GB o mas; en Q6_K no cabe en GPU de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card menciona tambien sglang entre las etiquetas.
- Se recomienda usar el archivo `mmproj` junto al GGUF para la parte multimodal de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-PE-GGUF (este) | 27,36B | no disponible | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | other | Hugging Face (ggufvault) |
| MiniMaxAI/MiniMax-H3-Image-PE (base) | ~27,36B | no disponible | pesos originales (etiqueta fp4, sin detalle) | other | Hugging Face (MiniMaxAI) |
| Qwen/Qwen3.8-27B | 27B aprox. (referencia) | no disponible | pesos originales | no disponible | Hugging Face (Qwen) |

La comparativa con otros cuantizadores de la misma familia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma soportado segun los metadatos es unicamente ingles (`en`); el rendimiento en castellano no esta documentado.
- Al ser un modelo orientado a expansion de prompts para generacion de imagenes, su utilidad generalista (codigo, matemticas o QA complejo) no esta verificada por benchmarks publicados.
- La licencia es "other": es necesario revisar las condiciones del modelo base de MiniMax para uso comercial.
- El proceso de cuantizacion Q6_K introduce una perdida de calidad frente al modelo base que no ha sido cuantificada en la card.
- El chat template aplica razonamiento `xhigh` por defecto, lo que incrementa la latencia si no se configura `medium` o `low`.
- La ventana de contexto no esta documentada, por lo que los limites de longitud deben validarse experimentalmente.
- Riesgo de alucinacion inherente a modelos generativos, no medido en esta version cuantizada.
- El repo no incluye resultados de evaluacion ni pruebas de reproducibilidad de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniMax-H3-Image-PE-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image-PE
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Autor del cuantizado: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
