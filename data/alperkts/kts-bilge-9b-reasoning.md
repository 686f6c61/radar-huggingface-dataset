# AlperKTS/KTS-Bilge-9B-Reasoning

## Resumen

KTS-Bilge-9B-Reasoning es un ajuste fino (finetune) experimental del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario independiente AlperKTS sobre la arquitectura Qwen3. Con 9.031.693.312 parámetros y pesos en BF16 (repositorio de 36,1 GB), está especializado en razonamiento y conversación en turco e inglés, con soporte nativo de tool calling en la plantilla de chat.

El modelo destaca por incorporar cuatro modos de razonamiento configurables (`off`, `low`, `medium`, `high`) controlables mediante el parámetro `reasoning_effort` o `enable_thinking`, lo que permite ajustar el coste de cómputo y la latencia según la tarea. Se entrenó sobre una mezcla extensa de datasets turcos e ingleses, incluyendo datos de cadena de pensamiento (CoT), matemáticas, instrucciones y pares DPO, además de datos de razonamiento y uso de herramientas.

Es relevante porque cubre un nicho poco poblado: modelos de razonamiento de ~9B con calidad en turco, una lengua con menor representación en el ecosistema open source. El autor lo etiqueta explícitamente como experimental y aclara que no es una publicación oficial de TÜBİTAK/BİLGEM ni cuenta con certificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según etiquetas del Hub) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (modelo denso; no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (principal); GGUF, MLX 4-bit, MLX 8-bit, FP8 y NVFP4 disponibles en repositorios derivados |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (categoría "other") |
| Formato de pesos | safetensors (Transformers); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un modelo de 9.031 millones de parámetros con arquitectura basada en Qwen3 (según las etiquetas del Hub). El ajuste se realizó como finetune supervisado sobre una mezcla de 22 datasets, mayoritariamente en turco e inglés, que incluye datos de instrucciones (Marul-SFT-TR, Turkish-SFT-Dataset-v1.0, turkish_instructions), conversación (turkish-chat-max-25k, Turkish-Chat_GPT-4O), razonamiento y CoT (ThinkingData-200K-Turkish, Turkish-CoT-Instruct-Dataset, turkish-reasoning-distilled-sft), matemáticas (turkish-math-rlvr, OpenR1-Math-220k), DPO (distilabel-intel-orca-dpo-pairs-tr, Turkish-STEM-DPO-Dataset, orca_dpo_pairs-tr, Turkish DPO Constraint Following), exámenes de acceso a la universidad en Turquía, TQuAD2 y datos de tool calling (hermes_reasoning_tool_use).

La rama principal (`main`) contiene pesos v4-GRPO/v2, mientras que la rama `v1` conserva una versión anterior. La innovación técnica principal es el control de esfuerzo de razonamiento en cuatro niveles y la integración de las etiquetas de tool calling en la plantilla de chat. El autor recomienda parámetros de muestreo distintos por modo (temperatura 0,55-0,65; top_p 0,90-0,95; top_k 20; min_p 0,05; `max_tokens` entre 1024 y 4096 según el modo). No se detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Razonamiento en cuatro modos (`off`, `low`, `medium`, `high`) con control de esfuerzo mediante `reasoning_effort` o `enable_thinking`.
- Capacidad de cadena de pensamiento (CoT) para matemáticas y problemas de lógica, con `max_tokens` recomendado de hasta 4096 en modo `high`.
- Soporte nativo de tool calling / function calling mediante las etiquetas de tool call y tool response en la plantilla de chat.
- Resolución de problemas matemáticos y de ciencias (el dataset incluye preguntas de examen de acceso a la universidad turca y datos STEM).
- Cumplimiento de restricciones de formato e instrucciones (dataset específico de constraint following).
- Comprensión lectora en turco (entrenado con TQuAD2).
- Capacidades multilingües limitadas a turco e inglés.
- No dispone de capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Atención al cliente automatizada en turco: el modelo gestiona conversaciones multi-turno con instrucciones de sistema personalizadas y puede operar en modo `off` para respuestas rápidas sin coste de razonamiento.
- Asistente de matemáticas y ciencias para estudiantes turcos: el modo `high` con hasta 4096 tokens permite resolver problemas paso a paso, aprovechando el entrenamiento con preguntas de acceso a la universidad y datasets STEM.
- Integración en pipelines de agentes con tool calling: las etiquetas de tool call y tool response permiten conectar el modelo a APIs externas, bases de datos o buscadores en flujos multi-paso.
- Generación de código y resolución de problemas de programación en turco: el modo `low` (por defecto) está optimizado para matemáticas, código y llamadas a herramientas con menor latencia.
- Traducción y conversación rápida turco-inglés: el modo `off` elimina la latencia de razonamiento y está indicado para tareas de traducción y chat cotidiano.
- Procesamiento de exámenes y evaluación educativa: el modelo puede responder preguntas tipo test o explicar soluciones, útil en plataformas de estudio o corrección asistida.
- Prototipado de asistentes de razonamiento en entornos con recursos limitados: las versiones GGUF, MLX 4-bit/8-bit, FP8 y NVFP4 permiten desplegar el modelo en GPUs de consumo o Apple Silicon.
- Investigación sobre ajuste fino de modelos de razonamiento en lenguas de bajos recursos: el modelo y sus datasets asociados sirven como referencia para experimentos con CoT y DPO en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 20-24 GB en la práctica).
- VRAM estimada en cuantizaciones: GGUF Q4 alrededor de 5-6 GB; Q8 alrededor de 9-10 GB; MLX 4-bit y NVFP4 en torno a 5-6 GB; MLX 8-bit y FP8 en torno a 9-10 GB.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs de 8-12 GB para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16 y cuantizado), RTX 3090/4080 (cuantizado) y GPUs de 8 GB o más en cuantización 4-bit.
- Opciones de despliegue: Transformers, llama.cpp y Ollama vía GGUF, MLX en Apple Silicon, vLLM/TGI compatibles con arquitectura Qwen3 (el Hub indica `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El modo `off` reduce la latencia al eliminar tokens de razonamiento; el modo `high` la incrementa al generar hasta 4096 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning | 9,03 B | No disponible | tr, en | bilge-community-1.0 | Hugging Face (BF16, GGUF, MLX, FP8, NVFP4) |
| BILGEM-AI/Bilge-9B-base | 9 B (aprox.) | No disponible | tr, en | bilge-community-1.0 (según modelo base) | Hugging Face |
| Qwen3-8B | 8 B (aprox.) | No disponible en esta ficha | Multilingüe (amplio) | Apache 2.0 (según versión) | Hugging Face |
| KTS-Bilge-9B-Sohbet | 9 B (aprox.) | No disponible | tr, en | bilge-community-1.0 (según modelo base) | Hugging Face |

La comparativa se limita a la información disponible: los modelos derivados de Bilge comparten base y licencia, mientras que Qwen3-8B es el referente arquitectónico más cercano, aunque con cobertura multilingüe más amplia.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como "experimental" y no ofrece garantías de calidad en producción.
- No es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; no cuenta con aprobación ni certificación oficial.
- Licencia bilge-community-1.0 (categoría "other"): es necesario revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no están detalladas en la información disponible.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible: no se puede confirmar la ventana máxima soportada.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que midan exactitud factual ni tasas de alucinación.
- Sesgos conocidos no documentados en la información proporcionada.
- Los parámetros de muestreo recomendados varían por modo; usar los valores por defecto de otras herramientas puede degradar la calidad de salida.
- El repositorio principal pesa 36,1 GB por incluir múltiples revisiones (v1 y v2); conviene descargar solo la rama deseada.
- El modo `high` consume hasta 4096 tokens de salida, lo que incrementa coste y latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Versión GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Versión MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Versión MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Versión FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Versión NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Variante Sohbet: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Variante Sohbet GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Cuaderno Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
