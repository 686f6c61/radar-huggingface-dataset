# litert-community/Qwen3-4B-Instruct-2507

## Resumen

Qwen3-4B-Instruct-2507 (LiteRT-LM) es una variante cuantizada y empaquetada del modelo Qwen/Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por la comunidad litert-community y optimizada para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google AI Edge. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del checkpoint original a un formato `.litertlm` con cuantización mixta INT4/INT8 y operadores compuestos StableHLO para atención y caché KV, pensada para ejecutarse en GPUs móviles (OpenCL) y en WebGPU de escritorio.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4 mil millones de parámetros con una ventana de contexto nativa muy amplia (262 144 tokens en el checkpoint original), entrenado por el equipo Qwen y publicado bajo licencia Apache 2.0. Esta conversión LiteRT-LM, sin embargo, fija el contexto de ejecución en 2048 tokens y el artefacto ocupa 2535,88 MiB en disco, lo que la hace apta para despliegue en smartphones y portátiles sin conexión.

Su relevancia actual radica en que demuestra que un modelo de 4B con calidad de instrucción moderna puede correr a ~20 tok/s de decodificación en un Snapdragon 8 Elite Gen 5 con un pico de memoria de ~1,5 GB, abriendo la puerta a asistentes locales, procesamiento de texto sin conectividad y aplicaciones de privacidad estricta. El repo acumula 3408 descargas y 6 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en el artefacto LiteRT-LM (el base soporta hasta 262 144) |
| Tipos de cuantizacion | Mixta: INT4 por bloques (group size 32, escalas en coma flotante) en proyecciones lineales elegibles; INT8 weight-only en embeddings; coma flotante en normalización, reducciones y caché KV |
| Idiomas soportados | en (declarado en la model card; el base Qwen3 es multilingüe, pero esta ficha solo declara inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), 2535,88 MiB |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer decoder-only denso de 4B parámetros, parte de la familia Qwen3 descrita en el informe técnico arXiv:2505.09388. La variante Instruct-2507 es un ajuste de instrucción sobre el modelo base, orientado a conversación y seguimiento de instrucciones, sin modo de razonamiento explícito (no emplea etiquetas think en esta iteración). El entrenamiento exacto, la composición del dataset y las etapas de RLHF/DPO no se detallan en la información proporcionada.

La conversión a LiteRT-LM aplica una receta "quantize-first" basada en TorchAO: las proyecciones lineales elegibles se almacenan en INT4 por bloques con group size 32 y escalas en coma flotante; los embeddings de tokens usan INT8 weight-only; y las rutas de normalización, reducción y los tensores de caché KV permanecen en coma flotante. El bundle emplea operadores compuestos StableHLO propios de LiteRT-LM para atención y caché (`odml.runtime_bmm` y `odml.cache_update`), lo que permite delegar la ejecución a GPU (OpenCL en Android, WebGPU en escritorio) sin salir del grafo compilado.

## Capacidades

- Generación de texto y seguimiento de instrucciones conversacionales multi-turno dentro de la ventana de 2048 tokens.
- Razonamiento y respuesta a preguntas generales (el ejemplo de la model card es "What is the capital of France?").
- Generación de código y matemáticas básicas heredadas del modelo base Qwen3-4B-Instruct.
- Soporte de plantilla de chat (chat template) integrada en el artefacto; requiere pasar `message.content` como string o usar `--chat-template` con runtimes ≥ 0.18.0.
- Ejecución totalmente local en dispositivo, sin llamadas a red.
- Capacidades multilingües del base Qwen3 potencialmente presentes, aunque la model card solo declara inglés.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en esta conversión.

## Casos de uso

- Asistentes locales en smartphones: el artefacto corre en GPU OpenCL con ~19,9 tok/s de decodificación y ~1,5 GB de pico de memoria en un Galaxy S26, lo que permite chatbots sin conexión con privacidad total y sin coste de API.
- Respuesta a preguntas sobre documentos cortos: con 2048 tokens de contexto se pueden procesar correos, notas o fragmentos de manuales y responder en el dispositivo, útil en entornos con requisitos de confidencialidad (sanidad, legal, banca).
- Autocompletado y reescritura de texto en aplicaciones de escritorio: el backend WebGPU alcanza 1324,75 tok/s de prefill y 100,75 tok/s de decodificación en una AMD Radeon AI PRO R9700, suficiente para edición interactiva en tiempo real.
- Traducción y resumen de párrafos en apps móviles: la latencia de primer token de ~0,7 s en GPU móvil permite interacciones percibidas como instantáneas para textos de una o dos frases.
- Filtrado y clasificación de contenido en el borde: al ejecutarse sin red, se puede usar para moderar o etiquetar mensajes antes de enviarlos a un servidor, reduciendo coste y exposición de datos.
- Prototipado de agentes conversacionales offline: el modelo sirve como motor de diálogo en demos de asistentes de voz o wearables donde no hay conectividad fiable.
- Educación y tutores personales: generación de explicaciones y ejercicios en dispositivos de bajo consumo, con la ventaja de que el estudiante no necesita cuenta ni conexión.

## Benchmarks y rendimiento

Rendimiento de inferencia publicado en la model card (no son benchmarks de calidad tipo MMLU o HumanEval, sino medidas de throughput y latencia):

| Dispositivo / Backend | Prefill (tok/s) | Decode (tok/s) | TTFT (s) | Pico de memoria privada |
|---|---:|---:|---:|---:|
| Desktop GPU WebGPU (AMD Radeon AI PRO R9700) | 1324,75 | 100,75 | 0,20 | 1697 MB |
| Samsung SM-S937U1 GPU OpenCL | 375,67 | 18,51 | 0,74 | 1587 MB |
| vivo V2502A GPU OpenCL | 174,12 | 12,60 | 1,55 | 4720 MB |
| TECNO LJ9 GPU OpenCL | 102,57 | 9,65 | 2,60 | 4903 MB |

Medición comunitaria adicional en Galaxy S26 (SM-S942Q, Snapdragon 8 Elite Gen 5, Android 16, litert-lm v0.16.0, prompt fijo de 203 tokens):

| Backend | Prefill | Decode | TTFT | Init | Peak RSS |
|---|---|---|---|---|---|
| GPU (OpenCL) | 305,7–306,2 tok/s | 19,87–19,88 tok/s | 0,71 s | 15,6–21,4 s | 1533–1534 MB |
| CPU (XNNPACK) | 46,1–55,6 tok/s | 8,4–9,2 tok/s | 3,8–4,5 s | 2,6–3,5 s | 4582–6093 MB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta conversión.

## Requisitos de hardware

- VRAM/memoria: el artefacto pesa 2535,88 MiB en disco; el pico de memoria privada medido va de ~1,5 GB (GPU móvil y escritorio) a ~4,6–6,1 GB en la ruta CPU de Android.
- GPU recomendadas: cualquier GPU móvil con OpenCL (Adreno, Mali, Immortalis) y GPUs de escritorio vía WebGPU (probado en AMD Radeon AI PRO R9700).
- Cabe en GPUs de consumo: sí, en teléfonos de gama alta recientes (Snapdragon 8 Elite Gen 5, Samsung SM-S937U1) y en portátiles con WebGPU; no se documenta soporte para RTX 4090, A100 o H100 con este runtime.
- Opciones de despliegue: LiteRT-LM (`uvx litert-lm run --from-huggingface-repo=...`), con backends GPU OpenCL, WebGPU y CPU XNNPACK. No se soportan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: TTFT de 0,20 s en escritorio WebGPU, 0,71 s en Galaxy S26 GPU y ~4 s en CPU móvil; decodificación de ~20 tok/s en GPU móvil y ~100 tok/s en escritorio. La inicialización del motor GPU en móvil es de 16–21 s por proceso, frente a 2,6–3,5 s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 LiteRT-LM (este) | 4B | 2048 | Apache 2.0 | `.litertlm`, LiteRT-LM | Optimizado para on-device, cuantización mixta INT4/INT8 |
| Qwen/Qwen3-4B-Instruct-2507 (original) | 4B | hasta 262 144 | Apache 2.0 | safetensors, transformers/vLLM | Mayor contexto y precisión, no apto para móvil |
| Gemma 3 4B (Google) | 4B | 128K | Gemma license | safetensors / GGUF / LiteRT | Alternativa on-device de Google con ecosistema LiteRT |
| Phi-4-mini (Microsoft) | 3,8B | 128K | MIT | safetensors / GGUF | Orientado a razonamiento y matemáticas en dispositivo |

No se dispone de comparativas de calidad (MMLU, HumanEval) en la información proporcionada para establecer diferencias de rendimiento entre estos modelos.

## Limitaciones y advertencias

- La ventana de contexto del artefacto es de solo 2048 tokens, muy inferior a los 262 144 del modelo base; conversaciones largas o documentos extensos se truncan.
- La model card declara únicamente inglés; el rendimiento en castellano no está verificado y podría degradarse.
- La cuantización mixta INT4/INT8 introduce pérdida de precisión frente al checkpoint original, especialmente en tareas de razonamiento matemático o código complejo.
- Riesgo de alucinación inherente a modelos de 4B; no debe usarse como fuente de verdad sin verificación.
- Incompatibilidad conocida: desde LiteRT-LM 0.18.0 el runtime pasa `message.content` como lista de partes tipadas, pero la plantilla de este artefacto solo lee un string, lo que produce un turno de usuario vacío y respuestas fuera de tema sin error visible (observado en 0.19.0, no en 0.17.1). Se recomienda usar `--chat-template` con una plantilla que lea las partes.
- La inicialización del motor GPU en móvil tarda 16–21 s por proceso, lo que penaliza arranques en frío en apps interactivas.
- Los benchmarks de hardware fueron medidos por los autores en dispositivos de retail y no están avalados por Samsung, vivo, Qualcomm, MediaTek, Google, MLCommons ni Hugging Face; dependen de SKU, build de SO, estado térmico, modo de batería y versión de runtime.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución al modelo base Qwen.
- No se documenta soporte de tool calling ni agentes multi-paso, por lo que no es adecuado para pipelines de automatización que requieran function calling fiable.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3-4B-Instruct-2507
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Informe técnico Qwen3: https://arxiv.org/abs/2505.09388
- Documentación LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- Ejemplos LiteRT: https://github.com/google-ai-edge/litert-samples
- Instalación de uv: https://docs.astral.sh/uv/getting-started/installation/
