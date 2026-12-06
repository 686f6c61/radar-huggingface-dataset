# Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.0bpw es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen y publicado bajo licencia Apache 2.0. La cuantización la firma Mia-AiLab y emplea el formato EXL3 (codebook `mcg`, `out_scales=always`) para reducir el peso de los pesos del modelo a 3,00 bits por peso (bpw) en las proyecciones de expertos enrutados, manteniendo en 8 bpw (sin pérdida) las capas densas, atención lineal, self-attention, indexador QSA, shared_expert, proyecciones PLE, hiperconexiones y `lm_head`, y en BF16 exacto la torre de visión, routers, norms y `conv1d`.

El objetivo declarado es permitir el despliegue de un modelo MoE multimodal de gran tamaño en GPUs de consumo de 16-24 GB de VRAM. La huella de pesos en GPU es de 15,79 GB (14,71 GiB), mientras que el checkpoint completo en disco ocupa 57,77 GB, ya que parte de los pesos (embed_tokens y la tabla Engram PLE de la capa 1) residen en RAM de host mediante memmap.

Se trata de un modelo de tipo image-text-to-text, con arquitectura MoE, soporte de visión, MTP (multi-token prediction) y un mecanismo "Engram" de memoria n-gram en host. El dato real de safetensors indica 28.884.764.179 parámetros totales, aunque el nombre comercial del modelo base es Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, self-attention, indexador QSA, hiperconexiones, MTP y torre de visión (multimodal image-text-to-text) |
| Parametros totales | 28.884.764.179 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | A3B (aproximadamente 3B activos, según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: 3,00 bpw en expertos enrutados (40 capas MoE, 30.720 proyecciones), 8 bpw en capas densas y `lm_head`, BF16 en visión/routers/norms/conv1d; MTP a 2,2,3 bpw en enrutados y 8 bpw en densos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 128.641 tensores en 13 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atención lineal, self-attention, un indexador QSA, hiperconexiones y una torre de visión que lo convierte en un modelo image-text-to-text. Incorpora además MTP (multi-token prediction) y un mecanismo denominado "Engram" que consiste en una tabla PLE de n-gramas de la capa 1 alojada en RAM de host (40,96 GB en 128 shards), lo que permite ampliar la memoria efectiva del modelo sin consumir VRAM.

Esta ficha corresponde únicamente a la cuantización EXL3 realizada por Mia-AiLab, no al entrenamiento del modelo base. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; esos datos corresponden al modelo original Qwen/Qwen4-35B-A3B y no se incluyen en la información disponible. La innovación técnica destacable de esta versión es la cuantización de precisión mixta: 3,00 bpw en los 30.720 expertos enrutados con 0 fallbacks, 8 bpw sin pérdida en las capas sensibles y BF16 byte-exacto en visión, routers y normas, verificada con paridad de empaquetado GPU de 0.000000e+00.

## Capacidades

- Generación de texto conversacional multi-turno (dominios `chat`, `chat_multi`, `chat_short` evaluados).
- Razonamiento matemático (dominio `math` evaluado con PPL 1,67).
- Generación y edición de código (dominios `code`, `code_edit`, `code_agentic` evaluados).
- Tool calling y function calling, incluido paralelo (`tools`, `tools_parallel`) y multi-paso (`tools_multistep`), con detección de no-llamada (`tools_nocall`).
- Razonamiento agéntico multi-paso (`code_agentic`, `tools_multistep`).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, torre de visión en BF16).
- Soporte de MTP (multi-token prediction) para decodificación especulativa.
- Memoria Engram en host para ampliar contexto efectivo mediante tabla n-gram.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multi-turno en local: el modelo mantiene conversaciones con contexto ampliado gracias a la tabla Engram en RAM de host, y su cuantización a 3 bpw permite ejecutarlo en GPUs de 16-24 GB sin sacrificar calidad conversacional (KL de 0,02290 en dominio `chat`).
- Automatización de tool calling en producción: soporta llamadas paralelas y multi-paso con alta fidelidad (Top-1 de 98,65% en `tools_parallel` y 94,73% en `tools_multistep`), adecuado para orquestadores de agentes que encadenan APIs.
- Generación de código en pipelines de CI/CD: los dominios `code` y `code_edit` mantienen PPL prácticamente idéntica al BF16 (Δ -0,81% y -1,31%), por lo que puede integrarse en revisión automática de parches y generación de tests.
- Agentes de código autónomos: el dominio `code_agentic` muestra Top-1 de 95,65% y una mejora de PPL del -2,37% frente a BF16, lo que lo hace apto para bucles de razonamiento y edición de repositorios.
- Análisis de documentos e imágenes: al conservar la torre de visión en BF16 byte-exacto, puede usarse para tareas image-text-to-text como extracción de información de capturas, facturas o diagramas sin degradación visual.
- Despliegue en estaciones de trabajo con una sola GPU de consumo: con 14,71 GiB de pesos en GPU y el resto en RAM de host, encaja en tarjetas de 16 GB (con margen ajustado) o 24 GB, permitiendo prototipado e inferencia local sin clúster.
- Evaluación de razonamiento matemático asistido: el dominio `math` conserva PPL de 1,67 con Top-1 de 95,54%, útil para tutores o verificadores de problemas.

## Benchmarks y rendimiento

La model card proporciona una evaluación held-out frente al BF16 exacto sobre 128.266 tokens de asistente en 11 dominios:

| Dominio | KL asistente ↓ | Top-1 ↑ | PPL BF16 → EXL3 | Δ PPL |
|---|---|---|---|---|
| `tools` | 0,01019 | 98,12% | 1,3926 → 1,3924 | -0,02% |
| `tools_parallel` | 0,01315 | 98,65% | 1,3341 → 1,3386 | +0,34% |
| `chat` | 0,02290 | 94,74% | 2,8810 → 2,8799 | -0,04% |
| `math` | 0,02695 | 95,54% | 1,6826 → 1,6749 | -0,46% |
| `code` | 0,02704 | 94,55% | 2,4327 → 2,4130 | -0,81% |
| `chat_multi` | 0,02789 | 94,52% | 2,7967 → 2,7923 | -0,16% |
| `chat_short` | 0,02992 | 94,10% | 2,9523 → 2,9383 | -0,47% |
| `tools_multistep` | 0,03064 | 94,73% | 2,4300 → 2,4341 | +0,17% |
| `tools_nocall` | 0,03396 | 93,54% | 2,7948 → 2,7926 | -0,08% |
| `code_edit` | 0,03869 | 96,58% | 1,8587 → 1,8345 | -1,31% |
| `code_agentic` | 0,05236 | 95,65% | 2,4278 → 2,3704 | -2,37% |
| **Global (128.266 tok)** | **0,02743** | **95,25%** | **2,2999 → 2,2921** | **-0,34%** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son métricas de fidelidad de cuantización, no de capacidad absoluta.

## Requisitos de hardware

- VRAM estimada: 14,71 GiB de pesos en GPU (15,79 GB), más overhead de activaciones y caché KV; el resto del checkpoint (embed_tokens de 1,02 GB y tabla Engram de 40,96 GB) reside en RAM de host mediante memmap.
- RAM de host recomendada: al menos ~42 GB adicionales para embed_tokens y la tabla Engram PLE (40,96 GB en 128 shards).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 Super (16 GB, ajustado), A100 40/80 GB, H100. El objetivo declarado es 16-24 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con holgura y en GPUs de 16 GB con margen limitado.
- Opciones de despliegue: motor TensorFold (citado en la model card); el formato EXL3 requiere el runtime de exllamav3. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La model card incluye una comparativa interna de la propia serie EXL3 sobre el mismo set de evaluación:

| Modelo | BPW enrutado | VRAM GPU | KL asistente ↓ | Top-1 ↑ |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79% |
| Qwen4-35B-A3B-EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66% |
| Qwen4-35B-A3B-EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38% |
| **Qwen4-35B-A3B-EXL3-3.0bpw (esta)** | **3,00** | **14,71 GiB** | **0,02743** | **95,25%** |
| Qwen4-35B-A3B-EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97% |
| Qwen4-35B-A3B-EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53% |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados son métricas de fidelidad de cuantización (KL, Top-1, PPL) frente al BF16, no evaluaciones de capacidad absoluta; no hay datos de MMLU, HumanEval o GSM8K.
- El modelo base puede presentar sesgos y alucinaciones propios de los LLM; la cuantización no corrige estos comportamientos y puede introducir degradación adicional en dominios no evaluados.
- La calidad se degrada de forma medible en `code_agentic` (KL 0,05236, el peor de los dominios) y `code_edit` (KL 0,03869); conviene validar en producción para tareas agénticas de código.
- La longitud de contexto no se especifica en la información disponible; no se puede garantizar el comportamiento en ventanas largas.
- El despliegue requiere el runtime EXL3 (exllamav3) y el motor TensorFold; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Requiere RAM de host significativa (~42 GB) para embed_tokens y la tabla Engram, lo que limita el despliegue en entornos con poca memoria del sistema.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar los términos del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Variante 2.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Variante 16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Variante 3.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante 24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de serving TensorFold: https://github.com/ashhart/TensorFold
- Perfil de Mia-AiLab: https://huggingface.co/Mia-AiLab
