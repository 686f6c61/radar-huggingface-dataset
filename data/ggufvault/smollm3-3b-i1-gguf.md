# ggufvault/SmolLM3-3B-i1-GGUF

## Resumen

SmolLM3-3B i1-GGUF es una versión cuantizada del modelo SmolLM3-3B de Hugging Face (HuggingFaceTB), publicada por ggufvault el 22 de diciembre de 2026. El modelo original es un transformer causal de 3.075.098.624 parámetros (3,08B) con una ventana de contexto máxima de 65.536 tokens, diseñado para generación de texto y conversación en ocho idiomas: inglés, francés, español, italiano, portugués, chino, árabe y ruso. Esta ficha se centra en la distribución GGUF, pensada para inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta cuantización radica en que permite ejecutar un modelo de 3B con contexto de 64K en hardware de consumo. La build emplea cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con el método imatrix, con protección de tensores de salida y embeddings en Q8_0. El perfil de calibración, denominado `bartowski_v6` (GGUFVault v6 Hybrid), combina corpus de chat multi-turno, llamadas a herramientas, razonamiento matemático y código.

Al tratarse de una cuantización y no de un modelo nuevo, las capacidades y métricas de referencia corresponden al modelo base SmolLM3-3B, cuyos datos se reproducen en las secciones de benchmarks. La licencia Apache 2.0 del modelo original se mantiene en esta distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (SmolLM3ForCausalLM) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix); tensores de salida y embeddings protegidos en Q8_0 |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,3 GB) |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B es un transformer causal denso de 3,08B parámetros, sin mezcla de expertos, con una ventana de contexto máxima de 65.536 tokens. La template de chat es ChatML (compatible con modo razonamiento, etiquetas think) heredada del modelo original y lista para `--jinja` en llama.cpp. Los valores por defecto de muestreo del modelo base son temperature 0,6 y top_p 0,95.

El proceso de cuantización de ggufvault utiliza imatrix con un corpus de calibración estratificado (`bartowski_v6`): `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La composición busca cubrir de forma equilibrada conversación multi-turno, tool calling, razonamiento matemático y fragmentos de código. Los detalles sobre datos de entrenamiento del modelo original (número de tokens, composición del dataset, fases de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con hasta 65.536 tokens de contexto.
- Razonamiento y conocimientos generales evaluados en benchmarks (MMLU, HellaSwag, ARC-CF, BoolQ, entre otros).
- Matemáticas: GSMM8k (5-shot) y MATH (4-shot) medidos en el modelo base.
- Generación de código: HumanEval+ y MBPP+ en el modelo base.
- Soporte de modo razonamiento mediante la ChatML con etiquetas think del modelo original.
- Capacidades multilingües en ocho idiomas (en, fr, es, it, pt, zh, ar, ru), con métricas específicas para francés, español, alemán e italiano en el modelo base.
- Compatibilidad con `endpoints_compatible` y despliegue en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de visión, audio ni tool calling verificado experimentalmente en esta cuantización; el corpus de calibración incluye datos de function calling, pero no se aportan métricas específicas al respecto.

## Casos de uso

- Desarrollo local en portátiles: el modelo cabe en GPU de consumo con cuantizaciones IQ4_XS o IQ4_NL, lo que permite ejecutar conversaciones de hasta 64K tokens sin servidor.
- Asistentes de código offline en entornos con requisitos de privacidad: integración vía llama.cpp o LM Studio para autocompletado y explicación de código, con el modelo calibrado con `python_code_instructions_18k_alpaca`.
- Atención al cliente multilingüe en español y otros siete idiomas: uso de la ventana de 64K para mantener historiales largos de conversación con matices culturales en español, cuya puntuación MLMM Hellaswag es 65,85 frente a 58,25 en Qwen2.5-3B.
- Razonamiento matemático asistido en educación: el modelo base alcanza 67,63 en GSM8k (5-shot) y 46,10 en MATH (4-shot), suficiente para tareas tutorizadas en contextos controlados.
- Prototipado de agentes con contexto largo: la template ChatML con etiquetas think y un Ruler de 67,85 en 64K permiten cadenas de razonamiento con historial extenso, aunque sin verificación experimental específica en la cuantización.
- Evaluación comparativa en investigación: usar esta distribución como base para estudios de degradación por cuantización IQ frente a K-quants estándar (Q4_K_M disponible en el repo hermano ggufvault/SmolLM3-3B-GGUF).
- Despliegue en edge o Raspberry Pi con llama.cpp: el tamaño preciso de cada archivo IQ3_M permite ajustar al límite de RAM disponible de un dispositivo embebido.

## Benchmarks y rendimiento

Los datos corresponden al modelo base SmolLM3-3B antes de la cuantización y se copian de la model card.

| Categoria | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento | HellaSwag | **76,15** | 74,19 | 75,52 | 60,52 | 74,37 |
| Razonamiento | ARC-CF (media) | **65,61** | 59,81 | 58,58 | 55,88 | 62,11 |
| Razonamiento | Winogrande | 58,88 | **61,41** | 58,72 | 57,06 | 59,59 |
| Razonamiento | CommonsenseQA | 55,28 | 49,14 | **60,60** | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | **47,65** |
| Conocimiento | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | **24,92** |
| Conocimiento | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | **41,07** |
| Conocimiento | PIQA | **78,89** | 78,35 | 78,51 | 75,35 | 77,58 |
| Conocimiento | BoolQ | **78,99** | 73,61 | 75,33 | 74,46 | 74,28 |
| Codigo | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | **54,87** |
| Codigo | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | **63,75** |
| Matematicas | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | **51,20** |
| Matematicas | GSM8k (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | **74,14** |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | **83,98** |
| Contexto largo | Ruler 64k | 67,85 | 64,90 | **72,93** | 57,18 | 60,29 |
| Contexto largo | Ruler 128k | 61,03 | 62,23 | **71,30** | 43,03 | 47,23 |

Resultados multilingües del modelo base (extracto de la model card):

| Idioma | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Frances | MLMM Hellaswag | **63,94** | 57,47 | 57,66 | 51,26 | 61,00 |
| Frances | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | **41,80** |
| Español | MLMM Hellaswag | **65,85** | 58,25 | 59,39 | 52,40 | 61,85 |
| Español | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | **41,22** |
| Aleman | MLMM Hellaswag | **59,56** | 49,99 | 53,19 | 46,10 | 56,43 |
| Aleman | Flores-200 (5-shot) | **56,60** | 50,63 | 54,95 | 52,58 | 50,48 |
| Italiano | MLMM Hellaswag | **62,49** | 53,21 | 54,96 | 48,72 | 58,76 |

No se han publicado resultados de benchmarks específicos de esta cuantización GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,3 GB para IQ3_M, 3,2 GB para IQ4_XS e IQ4_NL (estimación basada en 3,08B parámetros; los tamaños exactos de cada archivo no están disponibles en la información proporcionada).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más, como RTX 3050, RTX 4060, RTX 3060, RTX 4070, RTX 4090; también funciona en Apple Silicon (M1 en adelante) y en modo CPU.
- Cabe en GPU de consumo: sí, todas las cuantizaciones listadas (IQ3_M, IQ4_XS, IQ4_NL) son aptas para GPU consumer con 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponible.
- Nota: para aprovechar la ventana completa de 65.536 tokens es necesario ampliar el KV cache, por lo que la VRAM real de ejecución excede la de los pesos (no cuantificada en la información disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-CF (media) | HumanEval+ | GSM8k (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SmolLM3-3B (este, en GGUF) | 3,08B | 64K | 44,13 | 30,48 | 67,63 | Apache 2.0 | HF (ggufvault, smolLM3-3B-GGUF) |
| Qwen2.5-3B | ~3B | no disponible | 42,93 | 34,14 | 70,13 | Qwen (no especificada) | HF oficial |
| Llama 3.2-3B | ~3B | no disponible | 41,32 | 25,00 | 25,92 | Llama 3.2 Community | HF oficial |
| Qwen3-4B-Base | ~4B | no disponible | 47,65 | 54,87 | 74,14 | Apache 2.0 | HF oficial |

La información de licencias y disponibilidad de los modelos comparados proviene del contexto general del autor; solo los benchmarks están respaldados por la model card.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado sobre datos web y de chat, es esperable sesgo de género, geografía y representación cultural.
- Alucinación: como modelo de 3B, la tendencia a alucinar es mayor que en modelos de mayor escala; los resultados de MMLU Pro CF (19,61) reflejan un conocimiento factual limitado.
- Contexto e idioma: aunque soporta 64K tokens, el Ruler a 64K cae a 67,85 y a 128K a 61,03, por lo que el uso de contextos muy extensos degrada la calidad. Aunque se listan ocho idiomas, las métricas multilingües solo se reportan para francés, español, alemán e italiano; el rendimiento en árabe, ruso y chino no está cuantificado en la información disponible.
- Cuantización: las IQ3_M e IQ4_XS pierden calidad frente al modelo en fp16, especialmente en tareas de código y matemáticas; utilice IQ4_NL si el presupuesto de VRAM lo permite. No hay benchmarks específicos de la cuantización publicados.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia original del modelo base y de los datasets de calibración (OpenHermes-2.5 es un dataset derivado con condiciones propias).
- Producción: los archivos IQ requieren una versión de llama.cpp o runtime compatible con cuantizaciones imatrix; versiones antiguas de Ollama o LM Studio pueden no cargarlos. El modelo de 3B no es fiable para tareas críticas sin supervisión humana.
- Reputación: la cuantización tiene 0 likes y 3.558 descargas; el repo hermano con K-quants estándar (Q4_K_M, Q5_K_M, Q6_K, Q8_0) es una alternativa más testada en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolLM3-3B-i1-GGUF
- Repo hermano con K-quants: https://huggingface.co/ggufvault/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base pre-entrenado: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Organización ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
