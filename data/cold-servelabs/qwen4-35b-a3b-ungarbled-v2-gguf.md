# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF es una cuantización GGUF publicada por Cold-Serve Labs, un laboratorio independiente de pesos abiertos, sobre el modelo base Qwen/Qwen4-35B-A3B. El objetivo concreto del proyecto es corregir la fuga multilingüe del modelo original: en generación con modo razonamiento (Thinking-HIGH) y sin él (Thinking-OFF), Qwen4 tiende a filtrar tokens en inglés o chino simplificado dentro de respuestas en alemán, francés, japonés y polaco. Esta versión fusiona dos LoRA (una propia de Cold-Serve Labs y otra de Max77788990) directamente en los pesos GGUF de unsloth, sin sobrecarga en tiempo de ejecución.

El modelo mantiene la arquitectura MoE del original, con 56.376.690.560 parámetros totales según los safetensors del repo base, 256 expertos enrutados por capa y una cabeza MTP (multi-token prediction) embebida para decodificación especulativa. La fusión se hace por concatenación exacta de bloques de bajo rango en CPU, con error de truncamiento de rango declarado como 0.000000, y verificación SHA-256 de que los 660 tensores no adaptados de Shard 1 permanecen bit-idénticos al upstream.

La relevancia práctica está en que ofrece una alternativa lista para desplegar en llama.cpp/Ollama/LM Studio con tres cuantizaciones (UD-Q4_K_XL, UD-Q6_K, Q8_0) que reducen la tasa de fuga multilingüe del 64,0% al 9,1% en Thinking-HIGH y del 60,8% al 15,2% en Thinking-OFF, sin regresión estadísticamente significativa en HumanEval, GSM8K, IFEval ni en renderizado HTML/Three.js.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, hyper-connections, indexer, PLE (n-gram) y cabeza MTP |
| Parámetros totales | 56.376.690.560 (dato de safetensors del repo) |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-Q4_K_XL, UD-Q6_K, Q8_0 (esta ficha); Q2_K_XL, IQ3_XXS, IQ3_S en repo GSQ-RCO aparte |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Shard 1 + Shard 2 PLE con mmap en CPU; mmproj incluido) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados por capa más un shared expert, router gates, proyecciones PLE (tabla n-gram de 20,5B parámetros en Shard 2) y una cabeza MTP embebida en blk.40 para decodificación especulativa. Incorpora también capas Gated DeltaNet (atención lineal con compuerta) e hyper-connections, según se deduce de los nombres de tensores adaptados (attn_qkv_gate, ssm_out, ssm_beta_alpha).

El ajuste de esta versión no entrena desde cero: parte de la LoRA v1 de Cold-Serve Labs (JP-DE-FR-PL) y la combina con la German-Fix-LoRA de Max77788990 mediante concatenación exacta de bloques de bajo rango en CPU, con error de truncamiento declarado de 0.000000. La fusión se aplica sobre 251 tensores GGUF (311 módulos PEFT): 250 proyecciones no-expertas del cuerpo (atención completa, Gated DeltaNet y shared_expert) fusionadas en F16, más output.weight (lm_head) en F32 para retención exacta del delta. Los 660 tensores no tocados de Shard 1 (expertos enrutados, routers, token_embd, hyper-connections, indexer, proyecciones PLE y cabeza MTP) y la tabla PLE de Shard 2 se verifican SHA-256 bit-idénticos al upstream. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional multilingüe en alemán, francés, japonés, polaco, neerlandés, inglés y chino.
- Modo razonamiento (Thinking-HIGH) y modo directo (Thinking-OFF), con etiquetas think en el primero.
- Decodificación especulativa mediante cabeza MTP embebida (blk.40), que acelera la generación en llama.cpp.
- Razonamiento multi-paso y matemáticas (evaluado en GSM8K).
- Generación de código (evaluado en HumanEval, 164/164 sin regresión).
- Seguimiento de instrucciones (evaluado en IFEval, n=200).
- Generación creativa de HTML y Three.js (renderizado verificado sin regresión).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Visión: el repo incluye mmproj, lo que sugiere soporte multimodal, aunque no se detalla en la model card.

## Casos de uso

- Atención al cliente multilingüe en Europa: el modelo cubre alemán, francés, neerlandés y polaco con fuga reducida al 9,1% en Thinking-HIGH, lo que permite conversaciones multi-turno sin mezclar inglés o chino en la respuesta.
- Localización de documentación técnica: generación y revisión de textos en japonés, alemán y francés con menos contaminación de tokens foráneos, adecuado para pipelines de traducción asistida.
- Generación de código en producción: HumanEval sin regresión (164/164) y soporte de decodificación especulativa MTP permiten integrarlo en asistentes de código o pipelines de CI/CD con latencia reducida.
- Razonamiento matemático en entornos educativos: GSM8K con empate exacto al 94,0% respecto al base, útil para tutores automáticos que resuelven problemas paso a paso en varios idiomas.
- Generación creativa web (HTML/Three.js): renderizado verificado sin regresión, apto para prototipado rápido de demos interactivas.
- Despliegue en GPU de consumo: la cuantización UD-Q4_K_XL (36,49 GiB totales, 25,76 GiB en Shard 1) permite ejecución en GPUs de 24-32 GB con la tabla PLE en CPU vía mmap.
- Investigación sobre mitigación de code-switching: el repo documenta metodología de fusión LoRA verificable por SHA-256, útil como referencia para estudiar fuga multilingüe en MoE.

## Benchmarks y rendimiento

| Benchmark | Resultado Ungarbled-v2 | Referencia / nota |
|---|---|---|
| Fuga multilingüe Thinking-HIGH | 9,1% (desde 64,0%) | Excluye abreviaturas latinas benignas; 0,0% fugas cross-script chino/coreano |
| Fuga multilingüe Thinking-OFF | 15,2% (desde 60,8%) | 0/125 fugas cross-script |
| HumanEval | 164/164 | Sin regresión estadísticamente significativa |
| GSM8K (n=100) | 94,0% exacto | Empate exacto con el base |
| IFEval (n=200) | Sin regresión significativa | No se publica cifra exacta |
| Renderizado HTML/Three.js | Sin regresión | Verificación cualitativa |

No se han publicado resultados de MMLU ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: UD-Q4_K_XL requiere ~25,76 GiB en GPU para Shard 1 más 10,73 GiB de PLE mapeados en CPU; UD-Q6_K, ~29,80 GiB + 20,27 GiB; Q8_0, ~38,23 GiB + 20,27 GiB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada; en consumer, RTX 4090 (24 GB) solo con Q2_K_XL/IQ3_XXS del repo GSQ-RCO, no con las cuantizaciones de esta ficha.
- Cabe en consumer GPU: no para UD-Q4_K_XL con PLE en CPU en GPUs de 24 GB; sí las variantes dinámicas de menor bits del repo hermano (16-24 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, clientes compatibles con API OpenAI (endpoints_compatible); vLLM solo con la LoRA runtime de 153,25 MiB, no con estos GGUF fusionados.
- Latencia y throughput: no disponible; la cabeza MTP embebida está pensada para decodificación especulativa y reducir latencia en llama.cpp.
- Aviso crítico de sampling: fijar presence_penalty=0.0; el preset por defecto de Qwen4 (1,5) penaliza gramática nativa y kanji y empuja hacia inglés o chino simplificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GGUF | 56,38B totales / 3B activos | no disponible | de, fr, ja, pl, nl, en, zh | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales / 3B activos | no disponible | multilingüe (sin detalle) | Apache-2.0 | safetensors |
| unsloth/Qwen4-35B-A3B-GGUF | 56,38B totales / 3B activos | no disponible | multilingüe | Apache-2.0 | GGUF |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA | 56,38B totales / 3B activos | no disponible | de, fr, ja, pl | Apache-2.0 | LoRA PEFT |

La diferencia frente al base y al GGUF de unsloth es la fusión de las dos LoRA y la reducción de fuga multilingüe; frente a la v1, añade la German-Fix-LoRA y la verificación SHA-256 de tensores no adaptados.

## Limitaciones y advertencias

- La fuga multilingüe se reduce pero no desaparece: 9,1% en Thinking-HIGH y 15,2% en Thinking-OFF.
- El preset de sampling por defecto de Qwen4 (presence_penalty=1,5) degrada la salida europea y japonesa; hay que forzar 0.0.
- Las cuantizaciones de esta ficha no caben en GPUs de 24 GB; para ello hay que usar el repo GSQ-RCO (Q2_K_XL, IQ3_XXS, IQ3_S).
- La tabla PLE de 20,5B parámetros se mapea en CPU (mmap), lo que añade presión de RAM y latencia en sistemas con poca memoria.
- No se documentan sesgos conocidos, datos de entrenamiento ni evaluación de alucinación en la información proporcionada.
- No se detalla el soporte real de tool calling ni de agentes; el mmproj sugiere visión pero no se especifica.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los componentes upstream y de la German-Fix-LoRA (también Apache-2.0 según la model card).
- El modelo se publicó el 2026-12-07 con 790 descargas y 1 like: ecosistema y validación comunitaria aún muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GGUF
- Repo GSQ-RCO (cuantizaciones de menor VRAM): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- LoRA runtime v2: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- LoRA v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- German-Fix-LoRA: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF upstream: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Investigación: https://coldservelabs.com/research
- Web del autor: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
