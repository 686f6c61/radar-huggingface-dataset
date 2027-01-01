# ggufvault/LFM2.5-230M-GGUF

## Resumen

LFM2.5-230M-GGUF es la conversión a formato GGUF del modelo LFM2.5-230M de LiquidAI, realizada por ggufvault y publicada el 29 de diciembre de 2026. Se trata de un modelo de lenguaje de 229.693.184 parámetros (aproximadamente 230M) orientado a despliegue en el borde (edge), con una ventana de contexto máxima de 128.000 tokens, arquitectura `Lfm2ForCausalLM` y capacidades conversacionales y de tool calling.

La relevancia de esta versión reside en que ofrece pesos cuantizados estáticos K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite inferencia local en hardware muy modesto. El modelo base está entrenado para conversación multilingüe en ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español) y su plantilla de chat es compatible con ChatML y con formato "thinking-ready".

Es una opción interesante para desarrolladores que necesitan un modelo pequeño con contexto largo (128K) y soporte de function calling en entornos con recursos limitados, como dispositivos de borde, navegadores o servidores de bajo coste, sin depender de APIs externas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2ForCausalLM` (transformer causal) |
| Parametros totales | 229.693.184 (~230M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estático); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (generado con llama.cpp) |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Plantilla de chat | ChatML (Qwen / thinking-ready), 4.762 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Sampling por defecto | temperature=0.1, top_k=50, repetition_penalty=1.05 |
| Tamaño del repositorio | 0,8 GB |
| Corpus de calibración | bartowski_v6 Hybrid (Chat + Tool + Code + CoT) |
| Descargas / likes | 720 / 1 |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura `Lfm2ForCausalLM`, que corresponde a la familia LFM2 de LiquidAI: un transformer causal autorregresivo de 230M de parámetros. El contexto máximo es de 128.000 tokens. La ficha no describe en detalle la composición del dataset de preentrenamiento ni si se aplicaron fases de RLHF o DPO, por lo que estos datos figuran como no disponibles.

La conversión GGUF se ha realizado con llama.cpp mediante cuantización K-Quant estática, calibrada con el corpus `bartowski_v6` (combinación de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), lo que busca preservar calidad en chat multiturno, tool calling, razonamiento matemático y código. La plantilla de chat embebida en el GGUF es ChatML con soporte de preservación de razonamiento y bloques `<tool_call>` para function calling.

## Capacidades

- Generación de texto conversacional multiturno con contexto de hasta 128.000 tokens.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de argumentos.
- Capacidades de agentes y razonamiento en varios pasos (el nombre de la plantilla apunta a "thinking-ready", con etiquetas think).
- Multilingüe en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Razonamiento matemático y de cadena de pensamiento (CoT), reforzado por el corpus de calibración (`gsm8k`).
- Generación de código e instrucciones de Python (incluido en la calibración).
- Compatibilidad con endpoints y motores estándar (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- **Asistente en el borde (edge) para dispositivos con pocos recursos**: con 230M de parámetros y cuantización Q4_K_M, el modelo puede ejecutarse en CPUs modernas, Raspberry Pi o móviles; la ventana de 128K permite mantener historiales de conversación extensos sin recortar contexto.
- **Chatbot de atención al cliente multilingüe**: los ocho idiomas soportados y la ventana larga permiten gestionar conversaciones multi-turno y documentación adjunta en inglés, español, árabe, chino y otros idiomas europeos y asiáticos.
- **Agente ligero con function calling**: la plantilla nativa con `<tool_call>` permite integrar el modelo en pipelines de agentes que invocan APIs (por ejemplo, consultas de catálogo, CRM o búsqueda) en entornos locales.
- **Generación de código a pequeña escala**: útil para autocompletar snippets de Python en editores o scripts de CI/CD con requisitos de privacidad, ya que todo el procesamiento ocurre en local.
- **Razonamiento matemático guiado**: los datos de calibración con `gsm8k` y el modo thinking permiten resolver problemas aritméticos paso a paso en tutores o herramientas de apoyo educativo.
- **Resumen y Q&A sobre documentos extensos**: el contexto de 128K permite introducir informes largos o transcripciones completas en una sola pasada sin técnicas de chunking complejas.
- **Prototipado rápido con Ollama / LM Studio**: la disponibilidad en GGUF simplifica la puesta en marcha local con un `ollama run` o descarga directa, ideal para pruebas de concepto antes de migrar a modelos mayores.

## Benchmarks y rendimiento

Datos copiados de la ficha del modelo base (figuras de referencia previas a la cuantización):

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF |
|---|---|---|---|---|---|
| LFM2.5-230M | 25.41 | 20.25 | 71.71 | 38.40 | 37.70 |
| LFM2.5-350M | 30.64 | 20.01 | 76.96 | 40.69 | 44.92 |
| LFM2-350M | 27.58 | 19.29 | 64.96 | 18.20 | 32.92 |
| Granite 4.0-H-350M | 22.32 | 13.14 | 61.27 | 17.22 | 28.70 |
| Granite 4.0-350M | 25.91 | 12.84 | 53.48 | 15.98 | 24.21 |
| Qwen3.5-0.8B (Instruct) | 27.41 | 37.42 | 59.94 | 22.87 | 41.68 |
| Gemma 3 1B IT | 23.89 | 14.04 | 63.49 | 20.33 | 44.25 |

| Modelo | CaseReportBench | BFCLv3 | BFCLv4 | τ²-Bench Telecom | τ²-Bench Retail |
|---|---|---|---|---|---|
| LFM2.5-230M | 22.51 | 43.26 | 21.03 | 5.26 | 13.68 |
| LFM2.5-350M | 32.45 | 44.11 | 21.86 | 18.86 | 17.84 |
| LFM2-350M | 11.67 | 22.95 | 12.29 | 10.82 | 5.56 |
| Granite 4.0-H-350M | 12.44 | 43.07 | 13.28 | 13.74 | 6.14 |
| Granite 4.0-350M | 0.84 | 39.58 | 13.73 | 2.92 | 6.14 |
| Qwen3.5-0.8B (Instruct) | 13.83 | 35.08 | 18.70 | 12.57 | 6.14 |
| Gemma 3 1B IT | 2.28 | 16.61 | 7.17 | 9.36 | 6.43 |

## Requisitos de hardware

- **VRAM estimada por cuantización** (solo pesos; añadir KV cache proporcional al contexto usado):
  - Q8_0: ~250 MB
  - Q6_K: ~200 MB
  - Q5_K_M: ~180 MB
  - Q4_K_M: ~150 MB
- **GPU recomendadas**: cualquier GPU de consumo con más de 512 MB de VRAM; el modelo cabe con holgura en RTX 3060/4060/4090, GPUs de portátil integradas con memoria unificada y en CPUs ARM (Raspberry Pi 5, dispositivos móviles con llama.cpp).
- **Consumer GPU**: sí, en prácticamente cualquier GPU moderna; incluso en CPU es viable (inferencia en ms por token con llama.cpp).
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, Open WebUI; soporte de plantilla Jinja con `--jinja`.
- **Latencia y throughput estimados**: no disponibles en la ficha; al ser un modelo de 230M y cuantización 4-8 bits, la latencia sería muy baja en GPU de consumo (órdenes de cientos de tokens por segundo), pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | MMLU-Pro | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| **LFM2.5-230M-GGUF** | 230M | 128K | 25,41 | 20,25 | 71,71 | other | GGUF en HF (este repo) |
| LFM2.5-350M | 350M | no disponible | 30,64 | 20,01 | 76,96 | other | HF (LiquidAI) |
| Granite 4.0-H-350M | 350M | no disponible | 22,32 | 13,14 | 61,27 | no disponible | HF (IBM) |
| Qwen3.5-0.8B Instruct | 800M | no disponible | 27,41 | 37,42 | 59,94 | no disponible | HF (Alibaba) |
| Gemma 3 1B IT | 1B | no disponible | 23,89 | 14,04 | 63,49 | no disponible | HF (Google) |

## Limitaciones y advertencias

- **Licencia "other"**: es una licencia personalizada de LiquidAI, no estándar (no es Apache 2.0 ni MIT). Revisar los términos antes de uso comercial.
- **Tamaño reducido (230M)**: en tareas complejas de razonamiento (GPQA Diamond 25,41; MMLU-Pro 20,25) queda por detrás de modelos de 0,8B-1B; adecuado para tareas sencillas y controladas, no para razonamiento de alto nivel.
- **Rendimiento en tool calling**: BFCLv3 (43,26) y τ²-Bench (5,26 / 13,68) son modestos; en agentes críticos conviene validar antes de producción.
- **Riesgo de alucinación**: típico en modelos pequeños; el contexto largo (128K) no compensa la falta de capacidad de razonamiento del modelo.
- **Cuantización**: los benchmarks mostrados corresponden a los pesos originales (pre-cuantización). La calidad con Q4_K_M puede degradarse respecto a Q8_0, especialmente en razonamiento y tool calling.
- **Idiomas**: el español está soportado pero la evaluación publicada está orientada al inglés; la calidad en español no está verificada con benchmarks.
- **Plantilla ChatML**: requiere usar la plantilla embebida o `--jinja`; un formateo incorrecto degradará significativamente la calidad.

## Enlaces

- Repositorio Hugging Face (esta versión GGUF): https://huggingface.co/ggufvault/LFM2.5-230M-GGUF
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-230M
- Linaje upstream base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Repo i1-GGUF (iQuants IMatrix): https://huggingface.co/ggufvault/LFM2.5-230M-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
