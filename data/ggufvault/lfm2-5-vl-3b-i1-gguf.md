# ggufvault/LFM2.5-VL-3B-i1-GGUF

## Resumen

LFM2.5-VL-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM2.5-VL-3B, publicada por el usuario ggufvault. El modelo base es un vision-language modelo de aproximadamente 3,1 mil millones de parametros desarrollado por Liquid AI, disenado para tareas de imagen-texto-a-texto y conversacion multimodal en entornos de edge. Esta version concreta emplea cuantizacion ponderada con iMatrix (metodo i1) en formato IQ4_NL y se distribuye con el proyector multimodal (mmproj) para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un VLM capaz de razonamiento visual, OCR, grounding, graficos y tool calling en hardware local de consumo, algo dificil con VLM de mayor tamano. Su relevancia actual radica en la combinacion de tamano reducido (3,1B), soporte multilingue en ocho idiomas, una plantilla de chat ChatML lista para "thinking" y tool calling, y cifras de referencia que en el modelo base superan o igualan a alternativas como Gemma4 E2B/E4B, InternVL 3.5 y Qwen3.5-2B/4B en varios benchmarks visuales (MuirBench, RealWorldQA, MathVista, ChartQA).

La ficha describe el modelo base y su distribucion GGUF, incluyendo arquitectura, especificaciones, capacidades, casos de uso, requisitos de hardware y comparativas. Los datos de rendimiento proceden exclusivamente de la model card del repositorio cuantizado, que los copia del modelo base de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2VlForConditionalGeneration (`lfm2_vl`), vision-language transformer con proyector multimodal |
| Parametros totales | 3,12B (metadatos Hub: 2.697.198.592) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (metodo i1 con iMatrix ponderado), con archivo mmproj para vision |
| Idiomas soportados | arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano |
| Licencia | other |
| Formato de pesos | GGUF (compatible con llama.cpp; repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM2.5 de Liquid AI y su linaje incluye LiquidAI/LFM2.5-2.6B-Base. La arquitectura declarada es `Lfm2VlForConditionalGeneration` (`lfm2_vl`), un modelo multimodal de imagen-texto-a-texto con proyector visual empaquetado como `mmproj` en la version GGUF. El pipeline es `image-text-to-text` y la plantilla de chat embebida es ChatML ("Qwen / Thinking-Ready"), con tokens de parada `<|im_start|>` y `<|im_end|>`. En la configuracion de generacion del modelo base figuran `temperature=0.2`, `top_k=50` y `repetition_penalty=1.0`.

No se dispone en la informacion proporcionada de detalles sobre corpus de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. La cuantizacion se realizo con llama.cpp aplicando iMatrix ponderado para preservar la calidad en un tamano de 3,1B; el repositorio embebe la plantilla Jinja2 de chat en `tokenizer.chat_template` (5.436 caracteres) y un formato de tool calling basado en bloques `<tool_call>`.

## Capacidades

- Generacion de texto y conversacion multi-turno con imagenes (image-text-to-text).
- Razonamiento visual, grounding y localizacion de objetos (RefCOCO, ScreenSpot-v2).
- Comprension de graficos, tablas y documentos (ChartQA, OCRBenchv2, MathVista).
- Conteo de objetos (CountBenchQA) y populacion en imagenes (POPE).
- Tool calling / function calling mediante bloques `<tool_call>` en la plantilla de chat, con soporte en prompts de sistema para listas de herramientas.
- Soporte de agentes y razonamiento multi-paso, con cifras de referencia en ToolSandBox y BFCLv4.
- Capacidades multilingues en ocho idiomas: arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano.
- Modo de pensamiento ("thinking") segun la plantilla ChatML declarada en el modelo base.
- Compatible con endpoints de la Hub (`endpoints_compatible`) y con entornos de ejecucion local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Atencion al cliente con imagenes: el modelo puede analizar capturas o fotos enviadas por el cliente y responder en ocho idiomas gracias a su pipeline image-text-to-text y plantilla ChatML; adecuado para aplicaciones de bajo coste en edge.
- Automatizacion de agentes GUI y pruebas de interfaz: con cifras de referencia de 80,7 en ScreenSpot-v2, el modelo puede identificar elementos en pantallas y generar acciones de clic; util en entornos de testing y automatizacion robots.
- Digitalizacion y extraccion de documentos: soporta OCR y comprension de tablas y graficos (OCRBenchv2 47,5; ChartQA 81,3), lo que permite procesar facturas, formularios e informes en local sin enviar datos a la nube.
- Asistente multimodal en edge y dispositivos: con 3,12B parametros cuantizado a IQ4_NL, puede desplegarse en portatiles o equipos con GPU de consumo, lo que es util para aplicaciones de accesibilidad, photos-speak o descripcion de imagenes offline.
- Analisis de imagenes medicas de bajo riesgo o documentacion tecnica: uso como ayuda de lectura de graficos y capturas, siempre con supervision humana, aprovechando la licencia `other` que debe revisarse antes de uso medico.
- Integracion en pipelines RAG multimodales: el modelo puede actuar como capa de compresion visual y entendimiento de imagenes o paginas de PDF dentro de un pipeline con vector store; su soporte multilingue de ocho idiomas ayuda en corpus internacionales.
- Automatizacion de tareas con herramientas: el tool calling en formato `<tool_call>` permite encadenar lecturas de imagen, consultas a APIs y acciones en un agente multi-paso (referencia ToolSandBox 59,5).
- Prototipado rapido con Ollama o LM Studio: para demos de vision en local, el GGUF IQ4_NL y el mmproj permiten ejecutar el modelo en un folio sin GPU dedicada, reduciendo el coste frente a APIs cerradas.

## Benchmarks y rendimiento

Los datos proceden de la model card del repo y corresponden al modelo base (`LiquidAI/LFM2.5-VL-3B`) antes de cuantizar; no hay datos independientes de la version IQ4_NL en la informacion disponible.

| Benchmark | LFM2.5-VL-3B (3.1B) | LFM2-VL-3B (3.1B) | Gemma4 E2B (5.1B) | Gemma4 E4B (8B) | InternVL 3.5 4B (4.7B) | Qwen3.5-2B (2.3B) | Qwen3.5-4B (4.7B) |
|---|---|---|---|---|---|---|---|
| ScreenSpot-v2 (avg) | 80,7 | - | 31,1 | 50,9 | **84,2** | 66,5 | 78,5 |
| RefCOCO (Macro Prec@1) | 87,9 | 57,1 | 67,3 | 72,1 | **88,9** | 78,5 | 86,6 |
| BLINK | 61,5 | 50,2 | 51,8 | 56,4 | 57,4 | 59,3 | **65,0** |
| MuirBench | 58,3 | 34,9 | 40,7 | 48,9 | 53,4 | 49,0 | **67,0** |
| ToolSandBox | 59,5 | 26,4 | 56,5 | 61,6 | n/a | 47,7 | **65,0** |
| BFCLv4 | 32,5 | 20,5 | 33,2 | 40,0 | n/a | 33,9 | **53,6** |

| Benchmark | LFM2.5-VL-3B (3.1B) | LFM2-VL-3B (3.1B) | Gemma4 E2B (5.1B) | Gemma4 E4B (8B) | InternVL 3.5 2B (2.4B) | InternVL 3.5 4B (4.7B) | Qwen3.5-2B (2.3B) | Qwen3.5-4B (4.7B) |
|---|---|---|---|---|---|---|---|---|
| MME | 73,1 | 73,0 | 54,9 | 68,1 | 73,3 | 80,8 | 76,4 | 79,5 |
| MMStar | 63,3 | 57,7 | 57,9 | 61,9 | 57,5 | 65,3 | 67,9 | 73,3 |
| RealWorldQA | 73,1 | 71,1 | 56,2 | 61,8 | 61,4 | 68,6 | 71,4 | 76,2 |
| CountBenchQA | 87,3 | 92,2 | 70,8 | 80,1 | 70,6 | 82,5 | 83,2 | 86,9 |
| MMMB | 83,0 | 81,9 | 75,7 | 80,5 | 76,4 | 81,5 | 73,6 | 83,4 |
| MM-IF Eval | 60,6 | 51,4 | 64,5 | 66,7 | 48,4 | 54,6 | 52,1 | 63,8 |
| MathVista | 68,5 | 68,5 | 62,1 | 52,9 | 56,6 | 59,1 | 68,8 | 69,7 |
| MMMU Pro | 30,5 | 28,7 | 34,5 | 39,1 | 27,4 | 31,6 | 43,5 | 60,9 |
| ChartQA | 81,3 | 80,4 | 43,5 | 41,9 | 81,8 | 86,5 | 78,3 | 84,2 |
| OCRBenchv2 | 47,5 | 43,9 | 44,7 | 48,7 | 45,5 | 49,2 | 48,0 | 58,8 |
| POPE | 88,7 | 89,2 | 84,0 | 86,9 | 87,3 | 88,9 | 88,7 | 86,0 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,7 GB en disco para el GGUF IQ4_NL mas el archivo mmproj; se estiman entre 2 y 3 GB de VRAM en funcion de la longitud de contexto y del framework.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080/4090 y GPUs de portatil con 6-8 GB son suficientes; en GPU de datacenter (A10, L4, A100, H100) el modelo queda muy infrautilizado y es mas adecuado para altas concurrencias que para capacidad.
- Cabe en consumer GPU y en CPU: por su tamano (3,12B) y cuantizacion IQ4_NL, es desplegable en portatiles sin GPU dedicada y en equipos de escritorio con 8 GB de RAM, segun el autor, orientado a edge.
- Opciones de despliegue: llama.cpp (runtime de referencia del repo), Ollama, LM Studio, Jan, Open WebUI; el tag `transformers` y `endpoints_compatible` indica compatibilidad con la Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponible; no se han publicado cifras de tokens por segundo en la informacion proporcionada.
- Configuracion de generacion recomendada por la model card del base: `temperature=0.2`, `top_k=50`, `repetition_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destacado (segun tabla base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-3B (este) | 3,1B | no disponible | ScreenSpot-v2 80,7; RefCOCO 87,9; RealWorldQA 73,1; MathVista 68,5 | other | GGUF IQ4_NL en Hub (transformers/llama.cpp) |
| LFM2-VL-3B | 3,1B | no disponible | Version anterior; cae en ScreenSpot-v2, MuirBench (-23,4), ToolSandBox (-33,1) | other (no confirmado) | LiquidAI/LFM2-VL-3B |
| Gemma4 E2B | 5,1B | no disponible | BFCLv4 33,2; CountBenchQA 70,8 | no disponible | no disponible en la busqueda |
| Gemma4 E4B | 8B | no disponible | ToolSandBox 61,6; BFCLv4 40,0; MME 68,1 | no disponible | no disponible en la busqueda |
| InternVL 3.5 4B | 4,7B | no disponible | ScreenSpot-v2 84,2; RefCOCO 88,9; MME 80,8 | no disponible | no disponible en la busqueda |
| Qwen3.5-2B | 2,3B | no disponible | MME 76,4; MMStar 67,9 | no disponible | no disponible en la busqueda |
| Qwen3.5-4B | 4,7B | no disponible | Mejor en MuirBench 67,0; BLINK 65,0; MMMU Pro 60,9 | no disponible | no disponible en la busqueda |

## Limitaciones y advertencias

- Es una cuantizacion IQ4_NL; el autor no publica evaluaciones del modelo cuantizado, por lo que los benchmarks de la tabla corresponden al modelo base sin cuantizar y el rendimiento real puede degradarse en tareas sensibles (OCR, conteo, grounding fino).
- Licencia `other`: no es una licencia abierta estandar; antes de uso comercial es obligatorio revisar los terminos de LiquidAI/LFM2.5-VL-3B en el repositorio base, ya que la licencia del GGUF hereda la del upstream.
- Riesgo de alucinacion en descripciones visuales y OCR, especialmente en documentos de baja resolucion o graficos densos; el benchmark OCRBenchv2 (47,5) y MMMU Pro (30,5) son moderados.
- Ventana de contexto y resolucion de imagen maxima: no disponibles en la informacion proporcionada; conviene fijar politicas de truncado y pruebas de estres antes de produccion.
- Cobertura de idiomas limitada a los ocho declarados (ar, zh, en, fr, de, hi, id, it); el castellano no figura explicitamente en la lista de idiomas del repo, por lo que no hay garantia de calidad en espanol.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente de un tercero (ggufvault) no afiliado a LiquidAI, por lo que se recomienda verificar hashes y la plantilla de chat embebida antes de usarlo en produccion.
- La plantilla de chat usa ChatML con etiquetas de tipo "thinking"; si se integra con clientes que no las gestionan correctamente, pueden aparecer artefactos en las respuestas.
- En tool calling, las cifras del modelo base (ToolSandBox 59,5; BFCLv4 32,5) son inferiores a Qwen3.5-4B y Gemma4 E4B; validar el parser de `<tool_call>` en el framework elegido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-VL-3B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Linaje upstream: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Activos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
- Runtime recomendado: https://github.com/ggml-org/llama.cpp
