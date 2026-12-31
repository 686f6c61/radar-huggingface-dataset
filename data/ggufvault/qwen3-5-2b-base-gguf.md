# ggufvault/Qwen3.5-2B-Base-GGUF

## Resumen

Qwen3.5-2B-Base-GGUF es la version cuantizada en formato GGUF del modelo Qwen3.5-2B-Base, un modelo multimodal de ~2.000 millones de parametros desarrollado por el equipo Qwen (Alibaba) y convertido a cuantizacion estatica K-Quant por ggufvault. El repositorio ofrece los ficheros Q6_K, Q5_K_M y Q4_K_M listos para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite ejecutar el modelo en equipos de consumo sin necesidad de GPU de datacenter.

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con pipeline `image-text-to-text` y soporte explicito de vision (incluye fichero `mmproj` para el proyector multimodal). El modelo base emplea una plantilla de chat ChatML "thinking-ready", con tokens de parada `<|im_start|>` y `<|im_end|>`, y admite tool calling mediante el formato `<tool_call>` que el chat template inyecta cuando se pasan herramientas.

Su relevancia actual radica en que combina tres factores poco frecuentes en un modelo de 2B: multimodalidad (texto e imagen), cuantizacion GGUF de baja huella de memoria y licencia Apache 2.0, lo que lo hace viable para despliegues locales y prototipos de agentes con vision en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | ~2,27B segun model card; 1.942.653.248 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp); la variante i1-GGUF ofrece IQ4_NL, IQ4_XS, IQ3_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj para vision), generado desde safetensors del modelo base |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de `Qwen/Qwen3.5-2B-Base` y que la conversion se ha realizado con `llama.cpp` mediante cuantizacion estatica K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M). La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, coherente con un modelo multimodal de tipo vision-language que procesa imagen y texto mediante un proyector (`mmproj`) y un transformer de lenguaje. El template Jinja embebido en el GGUF confirma el soporte de mensajes con imagenes y videos mediante los tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que implica que el modelo base fue entrenado con datos multimodales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original, ni sobre si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. La unica informacion de entrenamiento disponible corresponde al proceso de cuantizacion: el corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este mix estratificado busca preservar calidad en chat multi-turno, tool calling, razonamiento matematico (CoT) y generacion de codigo tras la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML (Qwen / Thinking-Ready).
- Procesamiento de imagen y video como entrada (pipeline `image-text-to-text`), con tokens de vision dedicados.
- Tool calling / function calling: el template incluye una seccion `# Tools` y el formato `<tool_call>` con `<function=...>` y `<parameter=...>`.
- Modo "thinking" habilitado en la plantilla (etiquetas think) para razonamiento paso a paso.
- Capacidades de codigo y matematicas inferidas del corpus de calibracion (GSM8K, instrucciones de Python), aunque no se publican benchmarks que lo confirmen.
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local con vision en portatil: el modelo puede responder preguntas sobre capturas de pantalla o fotos usando el fichero `mmproj` junto con el GGUF cuantizado a Q4_K_M, que cabe en GPUs de 6-8 GB de VRAM.
- Agente de automatizacion con tool calling: el template inyecta herramientas y el modelo emite llamadas `<tool_call>` estructuradas, util para orquestar APIs en flujos de un solo paso o cadenas cortas.
- Analisis de documentos con imagenes: extraccion de informacion de recibos, formularios o graficos en un pipeline offline sin enviar datos a la nube, gracias a la licencia Apache 2.0 y al despliegue local.
- Generacion de codigo asistida en IDE: integrable via Ollama o llama.cpp como backend de autocompletado o explicacion de fragmentos, aprovechando el calibrado sobre instrucciones de Python.
- Chatbot de atencion al cliente en prototipos: conversaciones multi-turno con system prompt y herramientas (consultas a base de datos, ticketing) en entornos donde el coste por token es critico.
- Educacion y tutoria matematica: el modelo puede generar cadenas de razonamiento (modo thinking) para resolver problemas tipo GSM8K, util en aplicaciones de aprendizaje offline.
- Clasificacion y resumen de imagenes en lote: procesamiento por lotes con llama.cpp server para etiquetar imagenes o generar descripciones en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del LLM, sin contar el proyector de vision ni el KV cache): Q6_K ~1,7-1,9 GB, Q5_K_M ~1,5-1,6 GB, Q4_K_M ~1,2-1,4 GB. Con contexto largo y el `mmproj` cargado, la huella real puede subir a 3-5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en datacenter funciona en A100, H100, L40S sin problemas, aunque el modelo esta claramente orientado a hardware de consumo.
- Cabe en consumer GPU: si, en GPUs de 6-8 GB con Q4_K_M o Q5_K_M; tambien en CPUs modernas con llama.cpp (rendimiento menor).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier servidor compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base-GGUF (este) | ~2,27B | no disponible | Si (imagen/video) | Apache 2.0 | GGUF en HF, runtimes locales |
| Qwen2.5-VL-3B | ~3B | no disponible en esta ficha | Si (imagen/video) | Apache 2.0 (segun modelo base) | safetensors y GGUF de terceros |
| Llama 3.2 3B Vision | ~3B | no disponible en esta ficha | Si (imagen) | Llama 3.2 Community License | safetensors y GGUF de terceros |
| Gemma 3 4B | ~4B | no disponible en esta ficha | Si (imagen) | Gemma Terms of Use | safetensors y GGUF de terceros |

Los datos de los modelos comparables no estan verificados en la informacion proporcionada; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Es una cuantizacion de terceros (ggufvault), no una publicacion oficial de Qwen; la calidad puede degradarse respecto al modelo base, especialmente en Q6_K frente a Q4_K_M.
- El modelo base es "Base", no instruct ni chat afinado: aunque el template ChatML y el modo thinking estan presentes, el comportamiento conversacional puede ser inferior al de una variante instruct.
- La cuantizacion K-Quant de 2B puede perder precision en tareas sensibles como matematicas o tool calling estructurado; conviene validar en el caso de uso concreto.
- No se publican benchmarks, evaluaciones de sesgo ni datos de idiomas soportados; el soporte multilingue es incierto.
- Riesgo de alucinacion inherente a modelos de 2B, agravado en tareas de vision con imagenes complejas.
- El contexto maximo no esta documentado en la ficha; no asumir ventanas largas sin verificar en el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales que conviene revisar en `Qwen/Qwen3.5-2B-Base`.
- La fecha de creacion del repositorio (2026-12-21) y el numero de descargas (2022) indican un modelo reciente con poca validacion comunitaria; usar con cautela en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Variante i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Qwen3.5-2B-Base-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
