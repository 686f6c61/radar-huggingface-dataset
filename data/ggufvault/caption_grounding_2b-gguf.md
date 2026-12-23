# ggufvault/caption_grounding_2B-GGUF

## Resumen

`ggufvault/caption_grounding_2B-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `ostris/caption_grounding_2B`, un modelo de vision-lenguaje de 2.27B parametros orientado a tareas de captioning y grounding (deteccion y localizacion de objetos descritos en texto). La cuantizacion la realiza el usuario `ggufvault` mediante `llama.cpp`, generando ficheros estaticos K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) listos para ejecutarse en runtimes locales como Ollama, LM Studio, Jan o llama.cpp.

El modelo base deriva de la linea Qwen3.5-2B y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, con pipeline `image-text-to-text`. Su proposito principal es generar descripciones textuales de imagenes y, simultaneamente, localizar los objetos mencionados (grounding), lo que lo hace util para pipelines de vision por computador que necesitan texto estructurado y coordenadas sin depender de APIs en la nube.

La relevancia actual radica en que permite desplegar un modelo multimodal de ~2B parametros en hardware consumer, con licencia Apache 2.0 y soporte de plantilla ChatML con tool calling, lo que facilita su integracion en aplicaciones de inspeccion visual, accesibilidad o anotacion automatica de datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal con encoder de vision y LLM Qwen3.5-2B) |
| Parametros totales | 2.27B (1.942.653.248 pesos en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado `-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero `mmproj` para el encoder de vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un diseno multimodal que combina un encoder de vision con un LLM backbone basado en Qwen3.5-2B. La plantilla de chat embebida en el GGUF (`tokenizer.chat_template`, 7.755 caracteres) soporta contenido multimodal con marcadores `<|vision_start|><|image_pad|><|vision_end|>` para imagenes y `<|vision_start|><|video_pad|><|vision_end|>` para video, lo que indica capacidad de procesar tanto imagenes como fotogramas de video en la misma conversacion.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se ha realizado con `llama.cpp` usando un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus mezcla chat multi-turno, tool calling, razonamiento matematico y codigo, lo que sugiere que la calibracion busca preservar capacidades conversacionales y de agente ademas de las puramente visuales.

## Capacidades

- Generacion de texto a partir de imagenes (image-to-text) con pipeline `image-text-to-text`.
- Captioning descriptivo de escenas y objetos.
- Grounding: localizacion de objetos mencionados en texto sobre la imagen (tags `grounding`, `object-detection`).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` de ChatML con bloque `<tools>`.
- Conversacion multi-turno con plantilla ChatML compatible con `--jinja` en llama.cpp.
- Procesamiento de imagenes y video (marcadores `image_pad` y `video_pad` en la plantilla).
- Modo "thinking-ready" segun la model card (plantilla ChatML Qwen / Thinking-Ready).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Anotacion automatica de datasets de vision: el modelo puede generar captions y bounding boxes a partir de imagenes para preetiquetar datos de entrenamiento, reduciendo el coste de anotacion manual en proyectos de deteccion de objetos.
- Accesibilidad para personas con discapacidad visual: integrado en una app movil o de escritorio, el modelo describe el contenido de una imagen capturada por camara y localiza objetos relevantes, funcionando en local gracias a su tamano de ~2B y cuantizacion Q4_K_M.
- Inspeccion visual en entornos industriales: en un pipeline con llama.cpp u Ollama, el modelo puede analizar fotos de lineas de produccion y devolver descripciones con ubicacion de defectos, sin enviar imagenes a servicios externos.
- Moderacion de contenido visual: combinado con tool calling, el modelo puede clasificar imagenes y llamar a funciones de registro o escalado cuando detecta elementos descritos en un prompt.
- Asistente de catalogo de producto: generacion automatica de descripciones y etiquetas de productos a partir de fotos, con grounding para resaltar la zona de la imagen que corresponde a cada atributo.
- Analisis de video de vigilancia o trafico: la plantilla soporta `video_pad`, lo que permite procesar fotogramas y generar descripciones con localizacion de objetos de interes en cada frame.
- Integracion en agentes conversacionales locales: con tool calling y ChatML, el modelo puede formar parte de un agente que recibe imagenes del usuario y decide invocar funciones (busqueda, guardado, envio) segun lo observado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q4_K_M, 3-3,5 GB en Q5_K_M, 3,5-4 GB en Q6_K y 4-4,5 GB en Q8_0, incluyendo el fichero `mmproj` del encoder de vision.
- GPU recomendadas: cualquier GPU con >=6 GB de VRAM para Q4_K_M/Q5_K_M (RTX 3060, RTX 4060, RTX 2070); RTX 4090, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM usando Q4_K_M o Q5_K_M; en Q8_0 se recomienda >=8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye plantilla Jinja compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/caption_grounding_2B-GGUF` | 2.27B | no disponible | Captioning + grounding multimodal | Apache 2.0 | GGUF en HF, Ollama/LM Studio |
| `ostris/caption_grounding_2B` (base) | ~2.27B | no disponible | Captioning + grounding multimodal | Apache 2.0 | Pesos originales en HF |
| Qwen3.5-2B (linea upstream) | ~2B | no disponible | LLM texto (base del multimodal) | Apache 2.0 | HF |
| Modelos de captioning tipo BLIP-2 / LLaVA-1.5-7B | 1.2B-7B | variable | Image-to-text generalista | variable | HF |

La comparativa con modelos de grounding especifico (como Grounding DINO o Florence-2) no esta disponible en la informacion proporcionada. Frente a LLaVA-1.5-7B, este modelo es aproximadamente tres veces menor en parametros y esta optimizado para grounding, aunque no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-2B y de un dataset de calibracion mayoritariamente en ingles, es probable que el rendimiento en castellano sea inferior al de ingles.
- Riesgo de alucinacion: como todo modelo de vision-lenguaje de 2B, puede describir objetos inexistentes o localizar incorrectamente elementos; en tareas de grounding conviene validar las coordenadas devueltas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados no estan disponibles en la ficha del repo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base `ostris/caption_grounding_2B` y de Qwen3.5-2B por si imponen condiciones adicionales.
- Caveats para produccion: la cuantizacion Q4_K_M puede degradar la precision del grounding respecto al modelo en precision completa; para tareas criticas se recomienda Q6_K o Q8_0. El repo tiene 0 likes y 674 descargas, por lo que la validacion comunitaria es limitada.
- El fichero `mmproj` es imprescindible para el encoder de vision; sin el, el modelo no procesa imagenes correctamente en llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/caption_grounding_2B-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Variante iQuant: https://huggingface.co/ggufvault/caption_grounding_2B-i1-GGUF
- Linea upstream Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
