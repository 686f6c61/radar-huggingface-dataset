# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF es una conversión a formato GGUF con cuantización ponderada mediante iMatrix del modelo multimodal Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, que a su vez deriva de la familia Qwen3.5 de 9B. El repositorio lo mantiene el usuario ggufvault y está pensado para ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPUs de centro de datos. El paquete publica únicamente dos niveles de cuantización de la familia i1 (IQ4_NL e IQ4_XS) junto con el proyector multimodal `mmproj`, lo que permite inferencia imagen-texto en equipos de consumo.

El modelo base combina la arquitectura Qwen3_5ForConditionalGeneration con un proceso de destilación de razonamiento atribuido a DeepSeek-V4-Pro y entrenamiento posterior mediante SFT y RL con GSPO (Group Sequence Policy Optimization), orientado a matemáticas, código y razonamiento de varios pasos con etiquetas think. Con 9,65 mil millones de parámetros y licencia Apache 2.0, cubre seis idiomas (inglés, chino, coreano, japonés, español y ruso) y soporta chat multi-turno con plantilla ChatML/Qwen con capacidad de tool calling.

Su relevancia radica en que ofrece una alternativa local y cuantizada de un modelo de razonamiento multimodal de ~9B, con cuantizaciones calibradas específicamente para uso con herramientas (function calling), código y cadena de pensamiento, lo que reduce la degradación típica de las cuantizaciones de 4 bits en tareas de razonamiento estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 9,65B (metadatos del Hub: 9.197.093.888 en el modelo base) |
| Parametros activos | no disponible (el modelo no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix ponderada); K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para visión); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base emplea `Qwen3_5ForConditionalGeneration`, una arquitectura transformer multimodal que procesa texto e imágenes (y vídeo, según la plantilla Jinja embebida con tokens `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>`). El entrenamiento combina destilación de razonamiento del linaje DeepSeek-V4-Pro/Qwen3.5, ajuste supervisado (SFT) y reinforcement learning con GSPO, orientado a potenciar razonamiento matemático y de varios pasos con etiquetas think.

Esta versión i1-GGUF de ggufvault no entrena el modelo, sino que cuantiza los pesos con imatrix ponderada tensor-a-tensor utilizando `llama.cpp` y un perfil protegido (`vlm_mmproj_sota`, corpus de referencia `bartowski_v6`). El corpus de calibración es un híbrido multi-dominio que mezcla `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que reparte la pérdida de cuantización entre chat multi-turno, tool calling, CoT matemático y código. La plantilla de chat es ChatML (Qwen / Thinking-Ready) con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporte de `--jinja`.

## Capacidades

- Generación de texto y razonamiento de varios pasos con etiquetas think.
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`), con soporte de vídeo declarado en la plantilla Jinja.
- Instrucciones de código y matemáticas, reforzadas por el corpus de calibración (Python y GSM8K).
- Tool calling / function calling en formato `<tool_call>{"name": ..., "arguments": ...}</tool_call>`.
- Conversaciones multi-turno con plantilla ChatML.
- Multilingüe: inglés, chino, coreano, japonés, español y ruso.
- Compatible con endpoints (tag `endpoints_compatible`) y con despliegue en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- **Atención al cliente automatizada**: el modelo gestiona diálogos multi-turno con plantilla ChatML y tool calling para consultar APIs o bases de datos de pedidos; los idiomas declarados (en, zh, ko, ja, es, ru) cubren mercados asiáticos y europeos.
- **Asistente de razonamiento matemático y tutoría**: el linaje incluye destilación de razonamiento y entrenamiento GSPO, y el corpus de calibración incluye GSM8K, por lo que mantiene calidad de CoT incluso en cuantización de 4 bits.
- **Generación de código en pipelines de desarrollo**: soporta tool calling y está calibrado con instrucciones de Python; se integra en flujos de CI/CD como revisor de código o generador asistido.
- **Análisis de imágenes en local**: con el archivo `mmproj` se realizan tareas de descripción de imágenes, OCR ligero o extracción de información visual en un equipo de consumo, sin enviar datos a servicios externos.
- **Agente multi-paso con herramientas**: la combinación de razonamiento y formato `<tool_call>` permite construir agentes que llaman funciones externas (calculadora, buscador, APIs REST) en entornos controlados.
- **Procesamiento de documentación técnica multilingüe**: el modelo cubre en, zh, ja, ko, es y ru, útil para traducción, resumen o extracción de información en corpus mixtos.
- **Despliegue embebido**: al existir en GGUF con solo dos perfiles de 4 bits, se puede distribuir en portátiles y estaciones de trabajo con GPU integrada o discreta básica.

## Benchmarks y rendimiento

La model card incluye una figura de resultados (`qwen3.5_small_size_score.png`) copiada de `unsloth/Qwen3.5-9B`, pero no se proporcionan valores numéricos de benchmarks en la información disponible. Tampoco se publican mediciones de calidad específicas para las cuantizaciones i1 (perplejidad, KL-divergence, etc.).

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: para un modelo de ~9,65B en cuantización de 4 bits, se estiman aproximadamente 5-6 GB de pesos, más overhead de contexto y el proyector multimodal `mmproj` (unos 0,5-1 GB adicionales). El total puede situarse en 8-10 GB de VRAM en IQ4_XS/IQ4_NL con contexto moderado.
- **GPU recomendadas**: RTX 4090 (24 GB) encaja con holgura; RTX 3090 (24 GB) equivalente; RTX 4080 (16 GB) también soporta el modelo con contexto amplio.
- **Consumer GPU**: sí cabe en tarjetas de 12 GB y superiores; en 8 GB funcionaría con cuantización y contexto reducido.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y mecanismo `mmproj` para visión en llama.cpp.
- **Latencia y throughput**: no disponible en la información proporcionada.
- **Almacenamiento**: el repositorio completo ocupa 12,6 GB (incluye los dos perfiles de cuantización).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF (este) | 9,65B | no disponible | Apache 2.0 | GGUF en HF | Multimodal imagen-texto, 6 idiomas, tool calling |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9,65B | no disponible | Apache 2.0 | HF (modelo base) | Pesos sin cuantizar; mismo linaje |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF | 9,65B | no disponible | Apache 2.0 | GGUF en HF | K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| unsloth/Qwen3.5-9B | ~9B | no disponible | Apache 2.0 | HF | Linaje upstream sin destilación DeepSeek-V4-Pro |

No se dispone de datos de rendimiento cuantitativos en la información proporcionada para comparar por benchmarks.

## Limitaciones y advertencias

- **Alucinación**: el modelo base es de 9B con razonamiento, por lo que sigue siendo susceptible de generar contenido plausible pero incorrecto, especialmente en cuantización de 4 bits.
- **Cuantización agresiva**: solo se publican IQ4_NL e IQ4_XS (4 bits); puede haber degradación respecto a los pesos originales en bf16/fp16, no cuantificada en la model card.
- **Idiomas**: no hay evaluación por idioma; el soporte multilingüe declarado no garantiza calidad homogénea en es, ko, ja o ru.
- **Contexto**: la longitud máxima de contexto no está documentada en la información disponible.
- **Imágenes en system prompt**: la plantilla Jinja impide imágenes en system message, lo que puede requerir ajustar el pipeline de entrada.
- **Licencia Apache 2.0**: permite uso comercial, pero procede revisar la licencia del modelo base y de la línea upstream (Qwen3.5) por si añaden condiciones adicionales.
- **Repositorio alternativo**: K-Quants estándar residen en otro repositorio (`ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF`), por lo que quien necesite Q5_K_M o Q6_K debe descargar de allí.
- **Mantenimiento**: el modelo fue creado el 2026-12-29; no hay garantías de soporte continuo del repositorio.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Linaje upstream: https://huggingface.co/unsloth/Qwen3.5-9B
- Repositorio K-Quants estándar: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
