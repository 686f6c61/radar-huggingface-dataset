# ggufvault/MiniMax-H3-Image-PE-GGUF

## Resumen

MiniMax-H3-Image-PE-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF del modelo multimodal MiniMaxAI/MiniMax-H3-Image-PE, producido por el usuario ggufvault. El modelo base es un modelo de 27.360 millones de parámetros con arquitectura Qwen3_5ForConditionalGeneration (linaje Qwen/Qwen3.8-27B), orientado a tareas image-text-to-text, expansión de prompts y generación de texto conversacional. Este repo permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de infraestructura GPU de datacenter.

La relevancia de esta publicación radica en que ofrece archivos GGUF con cuantización K-Quant estática (Q6_K y variantes Q8_0, Q5_K_M y Q4_K_M), junto con el proyector multimodal (mmproj) necesario para el procesamiento de imagen. El repo ocupa 46,0 GB e incluye la plantilla de chat ChatML (Qwen / Thinking-Ready) embebida en cada GGUF, con soporte para system prompt, tool calling y razonamiento explícito mediante etiquetas think. Registra 1.645 descargas y 1 like a 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 26.895.999.266 (27,36B segun el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K, Q8_0, Q5_K_M, Q4_K_M (K-Quant estatica); el modelo base se distribuye tambien en FP4 |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la torre de vision; transformers como libreria de origen |

## Arquitectura y entrenamiento

El modelo base es MiniMax-H3-Image-PE, derivado del linaje Qwen/Qwen3.8-27B, con arquitectura Qwen3_5ForConditionalGeneration. Se trata de un modelo multimodal de tipo image-text-to-text: incorpora un proyector de vision (mmproj) que convierte imágenes y vídeo en tokens con marcadores `<|vision_start|>`, `<|image_pad|>` o `<|video_pad|>` y `<|vision_end|>`, según la plantilla Jinja2 incluida en el repo. La plantilla admite también un bloque de herramientas (`<tools>...</tools>`) y respuestas de tool calling mediante `<tool_call>`. No se detallan la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La cuantización se realizó con llama.cpp mediante conversión K-Quant estática, usando el corpus de calibración bartowski_v6 en su variante GGUFVault v6 Hybrid (Chat + Tool + Code + CoT). La composición del calibrado combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibración). Los valores por defecto de muestreo del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=20`. La plantilla admite un modo de razonamiento con esfuerzo configurable (`xhigh` por defecto, `medium` o `low`) y las etiquetas think se usan para delimitar el razonamiento cuando está activado.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML de Qwen.
- Procesamiento de imagen y vídeo como entrada (pipeline image-text-to-text, con mmproj).
- Razonamiento explícito configurable: el nivel de esfuerzo puede fijarse en `xhigh`, `medium` o `low` mediante la plantilla de chat.
- Tool calling y function calling con el formato `<tool_call>` sobre el bloque `<tools>`.
- Expansión de prompts (`prompt-expansion`) y casos relacionados con text-to-image.
- Razonamiento matemático (el corpus de calibración incluye gsm8k) y generación de código (python_code_instructions_18k_alpaca).
- Soporte de inferencia conversacional con system prompt, user y assistant.
- No se documentan capacidades de audio ni de otros modos fuera de texto, imagen y vídeo.

## Casos de uso

- **Atención al cliente automatizada:** el modelo puede gestionar conversaciones multi-turno con system prompt persistente, gracias a la plantilla ChatML embebida y al soporte de tool calling para consultar APIs internas. La ventana de contexto no está publicada, por lo que habría que medirla antes de dimensionar sesiones largas.
- **Agentes con llamada a herramientas:** la plantilla incluye un bloque `<tools>` y la convención `<tool_call>` que permiten orquestar funciones desde Ollama o llama.cpp en flujos multi-paso (búsqueda, cálculo, base de datos).
- **Expansión de prompts para generación de imágenes:** el modelo está etiquetado como `prompt-expansion` y `text-to-image`, por lo que puede reescribir una instrucción breve del usuario en una descripción detallada para modelos difusores.
- **Análisis y descripción de imágenes:** los archivos mmproj y los marcadores `<|image_pad|>` permiten pasar una imagen al modelo y obtener descripciones, resúmenes o extracción de datos estructurados.
- **Procesamiento de vídeo a texto:** la plantilla Jinja2 contempla elementos de tipo vídeo (`video`, `<|video_pad|>`), por lo que el modelo puede resumir o etiquetar fotogramas en flujos de análisis de contenido.
- **Asistente de código y matemáticas en local:** las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en una estación de trabajo con una única GPU consumer, integrándolo en editores vía LM Studio u Open WebUI para explicar código y resolver problemas aritméticos.
- **Prototipado de pipelines multimodales con Open WebUI:** los GGUF y el mmproj se cargan directamente en Open WebUI, Jan u Ollama, lo que facilita experimentar con entradas mixtas sin montar un servidor vLLM.
- **Comparativa de razonamiento con modo thinking:** el parámetro `reasoning_effort` (`low`, `medium`, `xhigh`) permite ajustar coste y precisión de razonamiento en tareas como clasificación o resolución de problemas matemáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada (Q6_K, uso típico):** un modelo de 27,36B parámetros en Q6_K ocupa del orden de 20-23 GB de pesos; sumando el mmproj y el contexto, planificar 24-28 GB de VRAM.
- **Q4_K_M:** alrededor de 15-17 GB de pesos; apunta a GPU de 24 GB o a dos GPU de 12 GB.
- **Q5_K_M:** alrededor de 18-20 GB; requiere 24-32 GB de VRAM.
- **Q8_0 y Q6_K:** pensados para A100 80 GB, H100, RTX A6000 o configuraciones de doble GPU de 24 GB; en una RTX 4090 de 24 GB Q6_K puede caber ajustando contexto y capas parciales en CPU.
- **Consumer GPU:** cabe en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M agresivos; en RTX 3090 o 4080 de 16 GB solo con Q4_K_M y contexto reducido; en 12 GB requiere offload a CPU.
- **Opciones de despliegue:** llama.cpp (nativo), Ollama, LM Studio, Jan, Open WebUI; el repo también se etiqueta como compatible con SGLang y con endpoints compatibles, aunque los GGUF estáticos se ejecutan en llama.cpp.
- **Latencia y throughput:** no disponible; depende de cuantización, backend (CUDA, Metal, ROCm) y longitud de contexto, y el modelo no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/MiniMax-H3-Image-PE-GGUF | 27,36B | no disponible | other | GGUF (Q6_K y otros) | Cuantizacion K-Quant de MiniMax-H3-Image-PE; multimodal imagen/video |
| MiniMaxAI/MiniMax-H3-Image-PE | 27,36B | no disponible | other | safetensors / FP4 (segun tags) | Modelo base oficial; requiere transformers o SGLang |
| Qwen/Qwen3.8-27B | 27B (linaje) | no disponible | no disponible en esta ficha | safetensors | Modelo textual del linaje; no multimodal |
| Modelos GGUF de 27B de estilo Qwen (p. ej. familia Qwen3) | ~27B | no disponible | no disponible | GGUF | No verificados en esta ficha; alternativas solo de texto |

Los modelos comparables se limitan al propio base MiniMax-H3-Image-PE y a su ancestro Qwen3.8-27B; no se dispone de datos de benchmarks para comparar rendimiento numéricamente.

## Limitaciones y advertencias

- **Idioma:** el modelo declara solo inglés (`en`). No hay evidencia de rendimiento sólido en castellano y no debe asumirse calidad multilingüe.
- **Licencia `other`:** no se explicita el uso comercial permitido. Hay que revisar la licencia original de MiniMaxAI/MiniMax-H3-Image-PE antes de desplegar el modelo en producción.
- **Riesgo de alucinación:** no se publican evaluaciones de fidelidad o alucinación; los datos de calibración incluyen datasets generales (OpenHermes, gsm8k, instrucciones de Python), no dominios específicos.
- **Contexto no documentado:** la longitud de contexto del modelo base no se indica en esta ficha, aunque la plantilla de chat reconoce hasta imágenes y vídeos; el coste en VRAM del contexto multimodal crece rápidamente con el número de fotogramas o imágenes.
- **Restricciones de la plantilla:** el modo vídeo e imagen no se permite en mensajes de sistema (`System message cannot contain images.` / `videos.`), según la plantilla Jinja2.
- **Cuantización estática:** Q6_K y Q8_0 están calibrados sobre un corpus mixto de 20.480 tokens; con cuantizaciones agresivas (Q4_K_M) puede haber degradación en tareas de razonamiento o generación de código.
- **Origen de la cuantización:** es un repo de terceros (ggufvault), no oficial. No hay garantía de reproducibilidad respecto al modelo base y no se ofrece suma de verificación ni procedimiento de validación.
- **Datos de evaluación ausentes:** no hay benchmarks MMLU, HumanEval, GSM8K ni comparativas publicadas para confirmar calidad frente a alternativas.
- **Etiqueta FP4 y SGLang:** se mencionan en tags, pero el contenido de este repo es GGUF; no confundir los requisitos de memoria de uno y otro formato.
- **Muestreo por defecto:** `temperature=1.0`, `top_p=0.95`, `top_k=20`; en aplicaciones deterministas conviene reducir la temperatura y fijar semilla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniMax-H3-Image-PE-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image-PE
- Linaje Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Web del usuario para descargas y demos: https://huggingface.co/ggufvault (no se han encontrado papers, blogs ni demos adicionales en la información disponible).
