# ggufvault/gemma-4-31B-it-assistant-i1-GGUF

## Resumen

`ggufvault/gemma-4-31B-it-assistant-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato iMatrix (i1-GGUF) del modelo base `google/gemma-4-31B-it-assistant`, publicado por el usuario ggufvault. A pesar del nombre comercial del repositorio (que hace referencia a "31B"), los metadatos del Hub y la propia model card indican que el checkpoint cuantizado contiene 469.518.852 parámetros (aproximadamente 470M), con arquitectura `Gemma4AssistantForCausalLM` (etiqueta `gemma4_assistant`) y pipeline de text-generation.

El propósito del repositorio es ofrecer versiones ligeras y ejecutables localmente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS e IQ3_M), con protección de tensores de salida y embeddings en Q8_0. El modelo base se describe con etiqueta `any-to-any`, lo que sugiere capacidades multimodales en el modelo original, aunque el repositorio cuantizado se orienta a generación de texto.

Es relevante ahora porque permite desplegar un modelo de la familia Gemma 4 en hardware muy modesto (alrededor de 1 GB de RAM/VRAM según la model card), lo que facilita pruebas locales, integración en pipelines de agentes y evaluación rápida sin necesidad de GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4AssistantForCausalLM (`gemma4_assistant`) |
| Parametros totales | 469.518.852 (~470M) según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona benchmarks de 128k del modelo base, pero no confirma el contexto del checkpoint cuantizado) |
| Tipos de cuantizacion | IQ4_NL (~4.50 bpw), IQ4_XS (~4.25 bpw), IQ3_M (iMatrix, con tensores de salida/embeddings en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El checkpoint cuantizado deriva de `google/gemma-4-31B-it-assistant` y se etiqueta con la arquitectura `Gemma4AssistantForCausalLM`. La model card no detalla la arquitectura interna del modelo base (tipo de atención, número de capas, dimensiones ocultas ni si incorpora mecanismos híbridos o de atención lineal), por lo que estos datos quedan como no disponibles en la información proporcionada.

El proceso de cuantización se realizó con llama.cpp usando cuantizaciones no lineales IQ con iMatrix, calibradas sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantización aplica protección de tensores (`sota_protect`) con tensores de salida y embeddings en Q8_0. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto en formato de turnos Gemma 4 (`<bos><|turn>system ... <turn|><|turn>user ... <turn|><|turn>model`), con tokens de parada `<turn|>` y `<eos>`.
- La etiqueta `any-to-any` del modelo base sugiere capacidades multimodales (visión y audio) en el modelo original, aunque la model card del repositorio cuantizado no detalla qué modalidades conserva el GGUF.
- La model card del modelo base incluye benchmarks de visión (MMMU Pro, OmniDocBench, MATH-Vision, MedXPertQA MM) y audio (CoVoST, FLEURS), lo que indica que el modelo base soporta entrada de imagen y audio.
- Razonamiento y matemáticas: los benchmarks del modelo base incluyen AIME 2026, GPQA Diamond, HLE y BigBench Extra Hard.
- Generación de código: LiveCodeBench v6 y Codeforces ELO en los benchmarks del modelo base.
- Tool calling y agentes: el benchmark Tau2 (promedio de 3) y la composición del corpus de calibración (chat, tool/function calling, CoT, código) indican soporte para uso con herramientas.
- Contexto largo: el modelo base reporta resultados en MRCR v2 con 128k y 8 needles.
- Capacidades multilingües: el modelo base reporta MMMLU, pero la lista de idiomas del checkpoint cuantizado no está disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en llama.cpp u Ollama con alrededor de 1 GB de RAM/VRAM, lo que permite desplegar un asistente de chat multi-turno en portátiles o equipos sin GPU dedicada.
- Integración en pipelines de agentes con tool calling: el formato de turnos Gemma 4 y el soporte de function calling (evidenciado por el benchmark Tau2 del modelo base y el corpus de calibración) permiten conectar el modelo a herramientas externas mediante APIs compatibles con OpenAI en llama.cpp u Ollama.
- Generación y revisión de código en entornos de desarrollo: el modelo base obtiene 80.0% en LiveCodeBench v6 y 2150 de ELO en Codeforces, por lo que el checkpoint cuantizado puede usarse como asistente de código en editores o scripts de CI/CD.
- Razonamiento matemático y resolución de problemas: los resultados del modelo base en AIME 2026 (89.2%) y GSM8K en el corpus de calibración lo hacen adecuado para tareas de matemáticas y razonamiento paso a paso.
- Procesamiento de documentos con visión (si el GGUF conserva las capacidades multimodales): el modelo base reporta 0.131 de distancia de edición media en OmniDocBench 1.5 y 76.9% en MMMU Pro, lo que lo hace útil para extracción de información de documentos e imágenes.
- Evaluación rápida de modelos en investigación: al ser un checkpoint pequeño (~470M) y con cuantizaciones IQ, es adecuado para prototipado, ablaciones y comparativas de cuantización en entornos con recursos limitados.
- Despliegue en edge o dispositivos con poca memoria: las cuantizaciones IQ3_M e IQ4_XS permiten ejecutar el modelo en dispositivos con menos de 1 GB de memoria disponible, útil para aplicaciones embebidas o demos offline.

## Benchmarks y rendimiento

Los benchmarks disponibles en la model card corresponden al modelo base `google/gemma-4-31B-it-assistant` antes de la cuantización, no al checkpoint GGUF. Se reproducen a continuación tal como aparecen en la documentación:

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85.2% | 82.6% | 77.2% | 69.4% | 60.0% | 67.6% |
| AIME 2026 no tools | 89.2% | 88.3% | 77.5% | 42.5% | 37.5% | 20.8% |
| LiveCodeBench v6 | 80.0% | 77.1% | 72.0% | 52.0% | 44.0% | 29.1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84.3% | 82.3% | 78.8% | 58.6% | 43.4% | 42.4% |
| Tau2 (average over 3) | 76.9% | 68.2% | 69.0% | 42.2% | 24.5% | 16.2% |
| HLE no tools | 19.5% | 8.7% | 5.2% | - | - | - |
| HLE with search | 26.5% | 17.2% | - | - | - | - |
| BigBench Extra Hard | 74.4% | 64.8% | 53.0% | 33.1% | 21.9% | 19.3% |
| MMMLU | 88.4% | 86.3% | 83.4% | 76.6% | 67.4% | 70.7% |
| MMMU Pro (visión) | 76.9% | 73.8% | 69.1% | 52.6% | 44.2% | 49.7% |
| OmniDocBench 1.5 (menor es mejor) | 0.131 | 0.149 | 0.164 | 0.181 | 0.290 | 0.365 |
| MATH-Vision | 85.6% | 82.4% | 79.7% | 59.5% | 52.4% | 46.0% |
| MedXPertQA MM | 61.3% | 58.1% | 48.7% | 28.7% | 23.5% | - |
| CoVoST (audio) | - | - | 38.5 | 35.54 | 33.47 | - |
| FLEURS (audio, menor es mejor) | - | - | 0.069 | 0.08 | 0.09 | - |
| MRCR v2 8 needle 128k | 66.4% | 44.1% | 43.4% | 25.4% | 19.1% | 13.5% |

No se han publicado resultados de benchmarks del checkpoint cuantizado específico en la información disponible. Tampoco se indica una evaluación de degradación por cuantización.

## Requisitos de hardware

- VRAM/RAM mínima estimada: alrededor de 1.0 GB según la model card para IQ4_NL e IQ4_XS; IQ3_M debería requerir algo menos, aunque no se especifica cifra exacta.
- Tamaño de archivo: 0.41 GB para IQ4_NL e IQ4_XS; no se indica el tamaño exacto de IQ3_M en la información proporcionada.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) y también puede ejecutarse solo en CPU con llama.cpp u Ollama.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la model card no menciona vLLM ni TGI.
- Latencia y throughput: no disponible.
- Perfil de cuantización: IQ4_NL (~4.50 bpw) e IQ4_XS (~4.25 bpw) son las opciones recomendadas por el autor; IQ3_M es la opción más comprimida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-31B-it-assistant-i1-GGUF (este) | ~470M | no disponible | apache-2.0 | GGUF en Hugging Face | Cuantizaciones IQ (IQ4_NL, IQ4_XS, IQ3_M) con iMatrix |
| ggufvault/gemma-4-31B-it-assistant-GGUF | no disponible | no disponible | apache-2.0 | GGUF en Hugging Face | Cuantizaciones K-quant estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo modelo base |
| google/gemma-4-31B-it-assistant | no disponible | no disponible | apache-2.0 | Pesos originales en Hugging Face | Modelo base sin cuantizar; benchmarks reportados en la model card |

No se dispone de información suficiente en la documentación proporcionada para comparar con modelos de otros autores de la misma categoría (mismo tamaño o misma tarea).

## Limitaciones y advertencias

- La discrepancia entre el nombre del repositorio ("31B") y el número real de parámetros (~470M) puede llevar a confusión; conviene verificar el tamaño real antes de desplegar.
- No se han publicado evaluaciones del impacto de la cuantización IQ sobre el rendimiento respecto al modelo base; los benchmarks mostrados son del modelo base sin cuantizar.
- Riesgo de alucinación: no se proporcionan datos específicos sobre tasas de alucinación del checkpoint cuantizado.
- Idiomas soportados: no disponibles; el modelo base reporta MMMLU, pero no se detalla la cobertura lingüística del GGUF.
- Longitud de contexto: no confirmada para el checkpoint cuantizado; los benchmarks de 128k corresponden al modelo base.
- Licencia apache-2.0: permite uso comercial, pero deben revisarse los términos del modelo base `google/gemma-4-31B-it-assistant` y las condiciones de atribución.
- Las cuantizaciones IQ3_M pueden degradar la calidad de forma más notable que IQ4_XS o IQ4_NL; el autor recomienda IQ4_XS como mejor equilibrio.
- La model card no especifica si el checkpoint GGUF conserva las capacidades multimodales (visión, audio) del modelo base; debe verificarse antes de usarlo en tareas multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Repositorio de cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS recomendado: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF/resolve/main/gemma-4-31B-it-assistant.i1-IQ4_XS.gguf
