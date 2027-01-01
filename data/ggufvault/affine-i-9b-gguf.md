# ggufvault/Affine-I-9B-GGUF

## Resumen

Affine-I-9B-GGUF es un repositorio de cuantizaciones estáticas GGUF (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp por el usuario ggufvault a partir del modelo multimodal affine-sn120/Affine-I-9B, que a su vez deriva por destilación y SFT de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. Está pensado para desplegar el modelo en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin necesidad de GPU de datacenter ni de infraestructura de servidor. El modelo base tiene 9,41B de parámetros según la model card (8.953.803.264 en los metadatos del Hub) y arquitectura Qwen3_5ForConditionalGeneration con soporte de visión (pipeline image-text-to-text y ficheros mmproj).

El interés de esta versión está en que empaqueta en un único repo las cuantizaciones K-quant listas para usar, manteniendo la plantilla de chat ChatML (Qwen/thinking-ready) y el formato de tool calling del modelo original, lo que permite que el modelo se comporte como agente con función calling en claves que no tienen acceso a la versión de precisión completa. Los tags del autor destacan orientación a agente, código y contexto largo, aunque estos datos no están cuantificados en la ficha.

La licencia MIT y la disponibilidad en formatos GGUF lo hacen especialmente atractivo para prototipado local y para equipos que quieran ejecutar razonamiento multimodal (imagen + texto) en hardware consumer. El repo acumula 2.183 descargas desde su publicación el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, familia Qwen3.5) |
| Parametros totales | 9,41B (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los tags indican "long-context") |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); versiones IQ4_NL, IQ4_XS, IQ3_M en ggufvault/Affine-I-9B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp/Ollama/LM Studio); MMProj para proyección visual |

Datos adicionales: chat template ChatML (Qwen / Thinking-Ready, 3.915 caracteres, compatible con `--jinja`); stop/EOS tokens `<|im_end|>` y `<|im_start|>`; temperatura 0.6, top_p 0.95 y top_k 20 en `generation_config.json`; tamaño del repo 22,0 GB.

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 con 9,41B de parámetros, enmarcado en el pipeline `image-text-to-text`. La plantilla de chat (Jinja2 embebida en el GGUF) contempla series especiales para imagen (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y vídeo (`<|vision_start|>`, `<|video_pad|>`, `<|vision_end|>`), además de audio en la línea MiMo (`<|mimo_audio_start|>`, `<|audio_pad|>`, `<|mimo_audio_end|>`), lo que indica una arquitectura multimodal nativa con proyecciones específicas por modalidad. Los ficheros `mmproj` incluidos en el repo sirven precisamente como proyector visual para que llama.cpp/llama-server pueda procesar imágenes.

El linaje declarado es XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, lo que implica un proceso de destilación desde un modelo de la familia MiMo (Xiaomi) sobre backbone Qwen. A partir de ahí, el autor original (affine-sn120) habría realizado un SFT orientado a agente, código y razonamiento en el entorno Bittensor subnet 120 (SN120). No se dispone en la información proporcionada de número de tokens de entrenamiento, composición del dataset del SFT, ni de si se aplicó RLHF o DPO. La cuantización se ha realizado con llama.cpp usando la calibración `bartowski_v6` Hybrid v6 (mezcla de Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca) para cubrir chat multi-turno, tool calling, razonamiento con cadena de pensamiento y código.

## Capacidades

- Generación de texto multimodal: entrada de imagen o vídeo junto con texto (pipeline image-text-to-text, con ficheros mmproj).
- Razonamiento y cadena de pensamiento con plantilla ChatML "thinking-ready" (etiquetas think) y stop tokens específicos.
- Tool calling / function calling en formato JSON con `<tool_call>{...}</tool_call>` y bloque `<tools>` en el system prompt.
- Capacidades de agente: los benchmarks del modelo base incluyen AutomationBench, Terminal Bench 2.1, Toolathlon-Verified y JobBench, lo que señala entrenamiento específico para tareas agenticas.
- Programación y reparación de código: SWE Verified, SWE Pro y un benchmark propio de código.
- Matemáticas y razonamiento cuantitativo (componente gsm8k en la calibración).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad visual: MiMo Visual Coding (mini) y manejo de imágenes mediante tokens de visión.
- Compatible con runtimes locales (`llama.cpp`, Ollama, LM Studio, Jan, Open WebUI) y endpoints compatibles (`endpoints_compatible`).

## Casos de uso

- Despliegue de asistente multimodal en estación de trabajo: usando llama.cpp con `--mmproj`, el modelo responde a prompts con imágenes (capturas de pantalla, diagramas, despliegues de error) en GPUs consumer de 12-16 GB con Q4_K_M.
- Agente de programación en editor o CLI: el modo de tool calling JSON y la orientación a SWE lo hacen adecuado para agentes que aplican parches, ejecutan tests y leen ficheros, con el chat template ya integrado en el GGUF para Ollama/LM Studio.
- Automatización de tareas de terminal (Terminal Bench): agentes que ejecutan comandos y razonan sobre la salida, encadenando varios pasos con cadena de pensamiento.
- Atención interna sobre tickets con imágenes: recepción de capturas de usuarios para triage automatizado; el modelo puede describir pantallas y sugerir respuestas técnicas.
- Preprocesado de documentación técnica con OCR visual: extracción de información de diagramas, tablas y capturas para generar informes o issues.
- Prototipos offline o en entornos air-gapped: la licencia MIT y el formato GGUF permiten uso comercial y distribución cerrada sin salida a Internet.
- Evaluación y benchmarking interno: uso del modelo como referencia local para comparar políticas de cuantización con `bartowski_v6` antes de llevarlas a producción.

## Benchmarks y rendimiento

Los datos aportados corresponden al modelo base antes de cuantizar, copiados de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. Para el GGUF cuantizado no se han publicado resultados propios.

| Dominio | Benchmark | Métrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---:|---:|---:|
| Código | SWE Verified | avg@3 | 60,0 | 61,1 |
| Código | SWE Pro | avg@3 | 32,0 | 44,6 |
| Código | MiMo Code (mini)† | avg@3 | 19,5 | 51,6 |
| Ciberseguridad | MiMo Cyber (mini)† | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini)† | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini)† | avg@1 | 61,7 | 64,0 |

Los benchmarks marcados con † son internos del autor. El SFT de MiMo supera al Qwen3.5 base de forma notable en tareas agenticas y de código, especialmente en MiMo General (28,5 → 62,2) y MiMo Code (19,5 → 51,6). No hay datos de MMLU, HumanEval, GSM8K ni de pérdida por cuantización Q4_K_M frente a Q8_0.

## Requisitos de hardware

- VRAM estimada (inferencia con llama.cpp, contextos cortos): Q4_K_M ~5,5-6,5 GB; Q5_K_M ~6,5-7,5 GB; Q6_K ~7,5-8,5 GB; además hay que sumar el `mmproj` para entrada visual (típicamente 0,5-1,5 GB) y el KV cache, que crece con la longitud de contexto.
- GPUs recomendadas: RTX 4090 (24 GB) para Q6_K y multimodal con contexto largo; RTX 3090/4080 (24/16 GB) para Q5_K_M y Q4_K_M; A100 40/80 GB y H100 80 GB si se necesita servir con vLLM o llama-server a concurrencia alta.
- GPUs consumer compatibles: sí, en tarjetas con 8 GB o más para Q4_K_M con contexto moderado; 12 GB permiten Q5_K_M con `mmproj`; 16 GB permiten Q6_K con ventana media. Por debajo de 8 GB solo caben cuantizaciones IQ de la variante i1 y en CPU (no recomendado para multimodal).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--mmproj` y `--jinja`), Ollama, LM Studio, Jan, Open WebUI. El repo no publica safetensors originales, por lo que vLLM/TGI no son directamente aplicables sin reconvertir desde el modelo base.
- Latencia y throughput: no disponibles. El autor no publica cifras de tok/s ni TTFT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Affine-I-9B-GGUF (este) | 9,41B | no disponible | MIT | GGUF | Cuantizado K-quant con calibración bartowski_v6 |
| affine-sn120/Affine-I-9B (base) | ~9,4B | no disponible | MIT | safetensors | Versión original, apta para transformers/vLLM |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | safetensors | Linaje directo; benchmarks de la tabla anterior |
| ggufvault/Affine-I-9B-i1-GGUF | ~9,4B | no disponible | MIT | GGUF | Variante con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de comparación directa en benchmarks con Qwen3.5-9B u otros modelos de 9B para esta versión cuantizada; la única referencia es la tabla del modelo base.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce pérdida frente a la versión safetensors; en tareas de código y agenticas sensibles a errores de un único token conviene validar con el modelo base antes de producción.
- La versión GGUF se ejecuta en llama.cpp/Ollama/LM Studio; funcionalidades como tool calling y thinking dependen de que el cliente aplique correctamente la plantilla ChatML (usar `--jinja` en llama.cpp o el template embebido en Ollama/LM Studio).
- El audio aparece en la plantilla pero no hay fichero `mmproj` de audio en la información proporcionada; no se garantiza soporte de audio en este runtime.
- No existe información sobre idiomas soportados, sesgos, PII o filtros de seguridad; el repositorio no documenta mitigaciones.
- El modelo base es un ajuste sobre una cuantización de MiMo-V2.6; no se publica el dataset de SFT ni la composición de tokens, lo que dificulta evaluar riesgos de alucinación en dominios específicos.
- Los benchmarks del modelo base incluyen varios internos (MiMo *) no verificables externamente; los únicos públicos son SWE Verified, SWE Pro, AutomationBench, Terminal Bench 2.1 y Toolathlon-Verified.
- Licencia MIT en los metadatos del Hub; conviene conservar los avisos de copyright de ggufvault, affine-sn120 y XiaomiMiMo al redistribuir.
- El contexto máximo declarado oficialmente no se publica en esta ficha; el tag "long-context" es orientativo y debe validarse empíricamente por el consumidor.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Affine-I-9B-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Linaje (MiMo): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Variante iQuant iMatrix: https://huggingface.co/ggufvault/Affine-I-9B-i1-GGUF
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
