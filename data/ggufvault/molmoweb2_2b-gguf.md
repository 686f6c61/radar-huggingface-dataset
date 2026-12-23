# ggufvault/molmoweb2_2B-GGUF

## Resumen

`ggufvault/molmoweb2_2B-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `allenai/molmoweb2_2B`, desarrollado por el Allen Institute for AI (AI2). Se trata de un modelo de vision-lenguaje (image-text-to-text) especializado en tareas de agente web y automatizacion de navegador (computer-use, browser-automation), construido sobre la arquitectura `Qwen3_5ForConditionalGeneration` con aproximadamente 2,21 mil millones de parametros.

Su relevancia radica en que ofrece capacidades de agente web en un tamano muy reducido (2B), lo que permite desplegarlo localmente en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y dispone de cuantizaciones estaticas Q8_0 y Q6_K junto con el proyector multimodal (`mmproj`) necesario para el procesamiento de imagenes.

Esta ficha describe la version GGUF publicada por `ggufvault`; los datos de entrenamiento, arquitectura y benchmarks corresponden al modelo base `allenai/molmoweb2_2B` referenciados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 2,21B (1.881.825.088 parametros en los metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K (GGUF estatico, con mmproj) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base `allenai/molmoweb2_2B` emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de tipo vision-lenguaje derivado de la familia Qwen3.5-2B. El modelo procesa imagenes (capturas de pantalla de navegador) junto con texto y genera respuestas conversacionales orientadas a la ejecucion de acciones en entornos web. La version GGUF incluye el proyector multimodal (`mmproj`) necesario para que llama.cpp pueda procesar las entradas visuales.

El entrenamiento se realizo sobre los datasets `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` y `allenai/MolmoWebMix2-Grounding`, orientados a tareas de agente web, respuesta visual a preguntas y grounding. La model card del modelo base reporta un entrenamiento por etapas (Stage 1 SFT, Stage 2 SFT y RL), con mejoras notables en la tasa de rechazo segura (WebTailBench-Refusals) tras la segunda etapa de SFT. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento ni sobre la composicion completa del dataset en la informacion proporcionada.

La plantilla de chat embebida en el GGUF es ChatML (formato Qwen, compatible con modo thinking), con tokens de parada `<|im_end|>` y `<|im_start|>`. El modelo soporta tool calling mediante bloques `<tool_call>`.

## Capacidades

- Generacion de texto conversacional multimodal (image-text-to-text).
- Comprension de capturas de pantalla de navegador y entornos web.
- Automatizacion de navegador y computer-use (web-agent).
- Soporte de tool calling / function calling mediante el formato ChatML con bloques `<tool_call>`.
- Razonamiento multi-paso orientado a agentes web.
- Grounding visual (localizacion de elementos en imagenes), segun el dataset `MolmoWebMix2-Grounding`.
- Modo thinking (la plantilla ChatML se describe como "Thinking-Ready").
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Automatizacion de navegador local: el modelo puede interpretar capturas de pantalla y decidir acciones (clics, escritura, navegacion) en un pipeline de agente web ejecutado en local con llama.cpp u Ollama, sin depender de APIs externas.
- Agente de computer-use en escritorio: integrado en herramientas como Open WebUI o LM Studio, permite construir asistentes que operan sobre interfaces graficas para tareas repetitivas (rellenado de formularios, extraccion de datos de paginas).
- Extraccion de informacion de paginas web: dado un screenshot, el modelo responde preguntas visuales (VQA) sobre el contenido, util para scraping asistido por vision cuando el HTML es dinamico o dificil de parsear.
- Testing automatizado de interfaces web: el modelo puede actuar como agente de QA que navega por una aplicacion y verifica el estado visual de la UI, aprovechando su entrenamiento en grounding y WebVoyager.
- Prototipado de agentes de investigacion: con 2B parametros y licencia Apache 2.0, es adecuado para experimentar con tecnicas de RL y SFT en agentes web sin costes de licencia ni requisitos de GPU de datacenter.
- Asistente de accesibilidad: el modelo puede describir el contenido de una pantalla y guiar al usuario en la navegacion, gracias a su capacidad image-text-to-text en ingles.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en local via GGUF, las capturas de pantalla y datos de navegacion no salen del equipo, lo que resulta relevante para sectores regulados.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base `allenai/molmoweb2_2B` (pre-cuantizacion) y a modelos comparables, segun la model card del autor. No se han publicado resultados especificos de la version GGUF cuantizada.

| Modelo | Tamano | WebVoyager | Online-Mind2Web (GPT-6 Luna) | DeepShop | WebTailBench2 (process) | WebTailBench2 (outcome) | Odysseys (rubric avg) | Odysseys (perfect) |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|
| Qwen3.5-2B | 2B | 29,7 | 10,3 | 17,3 | 4,6 | 0,8 | 5,5 | 0,0 |
| Qwen3.5-4B | 4B | 55,6 | 23,9 | 25,6 | 8,3 | 3,6 | 3,3 | 0,0 |
| Qwen3.5-9B | 9B | 70,0 | 29,9 | 43,8 | 26,9 | 13,5 | 16,4 | 3,7 |
| Fara-7B | 7B | 73,5 | -- | 26,6 | 48,8 | 24,1 | -- | -- |
| GUI-Owl-1.5 | 8B | 78,1 | -- | -- | -- | -- | -- | -- |
| Fara1.5-4B | 4B | 80,8 | 46,9 | 49,1 | 60,3 | 27,4 | 54,1 | 24,7 |
| GLM-5.3-Flash (SFT Teacher) | 320B | 95,4 | 70,7 | 69,1 | 70,5 | 47,3 | 74,4 | 39,2 |

Nota: la model card no incluye una fila explicita con los resultados de `MolmoWeb2-2B` en la tabla anterior; solo se reportan sus metricas de seguridad y rechazo.

| Modelo | WebTailBench-Refusals (refusal rate) | SafeArena (Normalized Safety Score) |
|:--|--:|--:|
| MolmoWeb2-2B (Stage 1 SFT) | 6,3 | -- |
| MolmoWeb2-2B (Stage 2 SFT) | 96,7 | -- |
| MolmoWeb2-2B (RL) | 93,4 | -- |
| Fara1.5-4B | 92,5 | 28,6 |
| Fara1.5-9B | 93,4 | 23,9 |
| Fara1.5-27B | 93,1 | 47,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 4,1 GB, por lo que las cuantizaciones Q8_0 y Q6_K requieren aproximadamente 2,5-4 GB de VRAM (incluyendo el proyector multimodal `mmproj`).
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM o superior (RTX 3060, RTX 4060, RTX 4070, RTX 4090). En datacenter, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WebVoyager) | Licencia | Disponibilidad |
|:--|:--|:--|--:|:--|:--|
| MolmoWeb2-2B (base de este GGUF) | 2,21B | no disponible | no reportado en la tabla de la model card | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Qwen3.5-2B | 2B | no disponible | 29,7 | no disponible en la informacion | Hugging Face |
| Fara1.5-4B | 4B | no disponible | 80,8 | no disponible en la informacion | Hugging Face |
| GUI-Owl-1.5 | 8B | no disponible | 78,1 | no disponible en la informacion | Hugging Face |

La ventaja principal de `molmoweb2_2B-GGUF` frente a alternativas de mayor tamano es su reducido footprint (2,21B parametros, 4,1 GB en disco) y su licencia Apache 2.0, que permite uso comercial sin restricciones. Frente a Qwen3.5-2B (su modelo upstream), el ajuste especifico en tareas de agente web (MolmoWebMix2) supone una mejora sustancial en tareas de navegacion, aunque no se dispone de la cifra exacta de WebVoyager para MolmoWeb2-2B en la tabla proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion proporcionada; al estar entrenado exclusivamente en ingles, el rendimiento en otros idiomas sera limitado.
- Riesgo de alucinacion: como todo modelo de vision-lenguaje de 2B parametros, puede generar descripciones o acciones incorrectas sobre capturas de pantalla; se recomienda validacion en entornos de produccion.
- Limitaciones de contexto o idioma: solo soporta ingles y no se especifica la longitud de contexto; para tareas de agente web con historiales largos de interaccion, esto puede ser restrictivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base `allenai/molmoweb2_2B` debe mantenerse como referencia de atribucion.
- Caveats para produccion: la version GGUF es una cuantizacion estatica (Q8_0, Q6_K) que puede introducir una ligera perdida de precision frente al modelo base en safetensors; no se han publicado benchmarks de la version cuantizada. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria extensa.
- El modelo esta orientado a tareas de agente web; su uso como modelo conversacional general puede ser inferior a alternativas generalistas del mismo tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/molmoweb2_2B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Modelo upstream (Qwen3.5-2B): https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
