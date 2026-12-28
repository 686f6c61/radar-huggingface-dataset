# ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF es la version cuantizada en formato GGUF, publicada por el usuario ggufvault, del modelo huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated, a su vez derivado de Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled. Se trata de un modelo denso multimodal (image-text-to-text) de aproximadamente 4.326 millones de parametros (los metadatos de la model card indican 4,66B), basado en la arquitectura `Qwen3_5ForConditionalGeneration`, que combina capacidades de vision con razonamiento en cadena de pensamiento.

El repositorio ofrece cuantizaciones estaticas K-Quant (`Q6_K`, `Q5_K_M`, `Q4_K_M`, ademas de `Q8_0`) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La variante "abliterated" implica que el modelo ha sido modificado para eliminar la capa de rechazo del modelo original, lo que resulta relevante para usuarios que necesitan respuestas sin filtros de contenido por defecto.

Su relevancia actual radica en que permite ejecutar en hardware de consumo un modelo multimodal con razonamiento, licencia Apache 2.0 y soporte de tool calling, en un tamano que cabe en GPUs de gama alta de consumo y en equipos con 8-16 GB de VRAM. El repo ocupa 10,4 GB en total e incluye ficheros `mmproj` para el componente de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer denso multimodal, image-text-to-text) |
| Parametros totales | 4.326.350.848 (metadatos del Hub); 4,66B segun la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos). Variantes iMatrix (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 4.047 caracteres, lista para `--jinja` |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |
| Repo tamano | 10,4 GB |
| Pipeline (Hub) | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, una familia transformer densa de Qwen3.5 con proyector multimodal para entrada de imagenes (los ficheros `mmproj` del repo gestionan la parte visual). La variante "Claude-4.6-Opus-Reasoning-Distilled" indica que fue destilada a partir de trazas de razonamiento generadas por un modelo tipo Claude 4.6 Opus, lo que le confiere un estilo de razonamiento en cadena (chain-of-thought) y soporte de etiquetas think heredadas del proceso de destilacion. A su vez, la version "abliterated" de huihui-ai fue obtenida mediante tecnicas de ablation de direcciones en el espacio de activaciones para suprimir el comportamiento de rechazo.

La cuantizacion GGUF se realizo con llama.cpp mediante K-Quants estaticos, calibrados con el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)". La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que busca preservar calidad en chat multi-turno, tool calling, matematicas con razonamiento y codigo Python. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO en la fase de destilacion.

## Capacidades

- Generacion de texto y razonamiento en cadena (thinking mode con etiquetas think integradas en la plantilla de chat).
- Procesamiento de imagenes en tareas image-text-to-text (pipeline multimodal con ficheros `mmproj`).
- Generacion de codigo, con soporte de Python segun la composicion del dataset de calibracion.
- Razonamiento matematico, entrenado/evaluado con gsm8k.
- Tool calling y function calling mediante el formato `<tool_call>` con JSON (`{"name": ..., "arguments": ...}`) embebido en la plantilla Jinja2.
- Soporte de conversaciones multi-turno y multi-step tool use (la plantilla gestiona `<tool_response>` y multi_step_tool).
- Capacidades multilingues: no disponible (los metadatos de idiomas no estan publicados en el Hub).
- Modo "uncensored" por la ablation aplicada al modelo base: reduce los rechazos por defecto en contenido sensible.
- Compatible con endpoints `endpoints_compatible` y pipeline conversacional.

## Casos de uso

- Asistente local multimodal en escritorio: cargar el GGUF con `mmproj` en LM Studio u Ollama para describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas sin enviar datos a la nube, gracias al formato image-text-to-text y al tamano de 4-5 GB en Q4/Q5.
- Agente personal con tool calling offline: la plantilla ChatML incluye el bloque `<tools>` y el parser `<tool_call>`, por lo que puede gestionar bucles multi-step de tool use en frameworks como Open WebUI, llamando a funciones locales (calendario, ficheros, busquedas) desde una GPU de consumo.
- Generacion de codigo asistida en editor local: con Q6_K o Q5_K_M y un contexto razonable, integrarlo como backend de continuacion o de explicacion de codigo Python en plugins de VS Code o Neovim via llama.cpp server, evitando enviar codigo propietario a APIs externas.
- Prototipado rapido de investigacion sobre razonamiento: el modelo destilado conserva el estilo chain-of-thought con etiquetas think, lo que permite estudiar trazas de razonamiento en un modelo de 4B ejecutable en una RTX 4090 o 3090, comparando GPQA Diamond entre baseline y destilado (33,82 vs 38,88).
- Clasificacion y moderacion de imagenes en local: al estar abliterated y soportar Q4_K_M, puede procesar lotes de imagenes para etiquetado o descripcion sin restricciones de politica de proveedor, util en pipelines de curaduria de datasets.
- Chat conversational educativo y matemático: resolver problemas de aritmetica y algebra con explicacion paso a paso (modo razonamiento), usando Q8_0 o Q6_K para preservar precision numérica en tareas tipo gsm8k.
- Despliegue en edge con Ollama: publicar el modelo como modificador de Ollama con `--jinja` para servirlo en un servidor domestico y exponerlo por API local compatible con OpenAI mediante endpoints compatibles.

## Benchmarks y rendimiento

Las cifras disponibles corresponden al modelo pre-cuantizacion (Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled), no al GGUF cuantizado:

| Benchmark | Baseline (4B) | Distilled (4B) |
|---|---|---|
| GPQA Diamond (0-shot) | 33,82 | 38,88 |
| AI2 ARC-Challenge (25-shot) | 64,59 | 66,38 |

No se han publicado resultados de benchmarks del modelo cuantizado ni de la variante abliterated en la informacion disponible.

## Requisitos de hardware

- VRAM estimada de inferencia (solo pesos, sin KV cache): Q8_0 ~4,7 GB; Q6_K ~3,6 GB; Q5_K_M ~3,2 GB; Q4_K_M ~2,8 GB. Anadir aproximadamente 0,5-1 GB para el `mmproj` de vision y el KV cache segun contexto.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para Q6_K/Q8_0 con contexto amplio; RTX 3070/4060 Ti (8-12 GB) para Q5_K_M/Q4_K_M con margen.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas en Q4_K_M, y en 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (nativo, `--jinja`), Ollama, LM Studio, Jan, Open WebUI; el repo incluye mmproj para vision y variantes iMatrix en repo aparte para mayor compresion.
- Latencia y throughput: no disponibles; el repo no publica mediciones de tokens por segundo ni tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF | 4,33B (4,66B card) | no disponible | si (image-text-to-text) | Apache 2.0 | GGUF en HF, uso local |
| huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated (base) | 4,33B | no disponible | si | Apache 2.0 | safetensors en HF |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled | 4B | no disponible | no disponible | Apache 2.0 (heredada) | safetensors en HF |
| Variantes iMatrix de ggufvault (IQ4_NL/IQ4_XS/IQ3_M) | 4,33B | no disponible | si | Apache 2.0 | GGUF en repo separado |

No se dispone de datos de modelos comparables de otras familias con benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- La ablation ("abliterated") elimina rechazos de seguridad por defecto, lo que incrementa el riesgo de contenido ofensivo, peligroso o sesgado; no es adecuado para productos expuestos a usuarios sin moderacion adicional.
- Riesgo de alucinacion inherente a un modelo de 4B destilado; las trazas de razonamiento pueden contener pasos plausibles pero incorrectos, especialmente en GPQA o tareas de dominio especifico.
- No se publica la longitud de contexto ni los idiomas soportados en la model card; validar empiricamente el contexto real y el comportamiento en castellano antes de produccion.
- La cuantizacion K-Quant estatica puede degradar ligeramente el rendimiento respecto a Q8_0 o al modelo en safetensors; las cifras de benchmarks del repo son pre-cuantizacion.
- La licencia Apache 2.0 se hereda del modelo base; aunque permite uso comercial, la cadena de derivacion (distilacion de un modelo Claude) conviene revisarla legalmente si se usa en productos comerciales.
- El formato `<tool_call>` requiere el parser correcto del framework de despliegue; usar la plantilla Jinja2 embebida con `--jinja` para evitar errores de formato.
- La model card no documenta el corpus de entrenamiento del modelo base, por lo que no se pueden evaluar sesgos especificos ni sesgos de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated
- Linea upstream (distilled): https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled
- Variante iMatrix del autor: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
