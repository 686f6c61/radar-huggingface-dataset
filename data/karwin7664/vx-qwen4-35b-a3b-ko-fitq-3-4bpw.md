# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw es una cuantización GGUF nativa del modelo Qwen/Qwen4-35B-A3B realizada por el usuario karwin7664 bajo el paraguas del proyecto VoltaXceed. Se trata de una versión orientada a hardware Volta (Tesla V100) que aplica la receta FITQ-128 sin calibración (zero-imatrix) y añade una adaptación al coreano mediante una LoRA fusionada en las proyecciones densas. El resultado es un fichero de aproximadamente 28,7 GB en repositorio, con un núcleo en GPU de 17,16 GB más un shard PLE de 11,52 GB residente en RAM.

El modelo base es un transformer de tipo Mixture-of-Experts con 40 capas, dimensión oculta de 2048, 256 expertos enrutados de los cuales 8 están activos más 1 experto compartido, y dimensión de feed-forward de 512. El checkpoint safetensors reporta 56.376.690.560 parámetros totales, aunque el nombre comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros con 3 mil millones activos, dato que no coincide con el recuento de safetensors y que conviene tratar con cautela.

La relevancia actual del modelo radica en su enfoque: despliegue de un MoE de gran tamaño en GPUs Volta antiguas mediante cuantización agresiva a 3,4 bits por peso, decodificación especulativa con un drafter MTP embebido y un guard de idioma que reduce fugas de tokens extranjeros en un factor de 87,7 veces. Está pensado para inferencia en producción sobre V100 con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff=512) |
| Parametros totales | 56.376.690.560 (safetensors); nombre comercial "35B-A3B" |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | Hasta 128K con KV en f16 (según tier flagship); no confirmado explícitamente para este tier |
| Tipos de cuantizacion | FITQ_T3 (gate/up), FITQ_T3P5 (down), Q8_0 (proyecciones densas), BF16 (routers), IQ4_NL (expertos del drafter MTP) |
| Idiomas soportados | Coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards, split 00001-of-00002) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 40 capas, dimensión oculta de 2048, 256 expertos enrutados con 8 activos por token más un experto compartido, y dimensión de feed-forward de 512 por experto. Esta configuración permite un cómputo efectivo bajo por token a pesar del elevado número de parámetros totales, algo característico de los MoE modernos.

La cuantización aplicada por karwin7664 emplea la receta FITQ-128 en modo zero-imatrix (sin calibración): tipo FITQ_T3 para las matrices gate y up, FITQ_T3P5 para down, Q8_0 para proyecciones densas con una LoRA coreana fusionada (m=0,15) y BF16 para los routers (SQNR de 15,88 y 19,19 dB). Adicionalmente, se incorpora el drafter MTP oficial del 7 de diciembre de 2026 (commit e45bb95) como capa blk.40 embebida, con vocabulario de borrador de 64K que preserva hangul, y se ofrece compatibilidad opcional con un drafter auxiliar DMTP-v3 de 770 MiB mediante taps attn_mix en L20/24/28/32/36. El formato GGUF usa tipos de tensor nativos FITQ_T2..FITQ_T5 (58..63) que requieren el motor VoltaXceed (PR #7 / PR #8+).

## Capacidades

- Generación de texto conversacional multi-turno en coreano, inglés y chino.
- Razonamiento y generación de código, heredados del modelo base Qwen4-35B-A3B.
- Soporte de decodificación especulativa con drafter MTP embebido y opción de drafter auxiliar DMTP-v3 (τ hasta 2,928).
- Guard de idioma (`--lang-guard auto`) que reduce fugas de tokens extranjeros de 1,9206% a 0,0219% y mantiene peticiones JSON/GBNF estructuradas intactas.
- Compatibilidad con servidor HTTP estilo OpenAI y Ollama (`vx serve`).
- Soporte de solicitudes estructuradas JSON/GBNF.
- Capacidad de prefill por chunks (S4) para contextos largos (hasta 32K verificado).
- No se menciona soporte explícito de tool calling, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en coreano sobre infraestructura V100: el modelo incorpora una LoRA coreana y un guard de idioma que evita fugas de tokens chinos o japoneses, lo que lo hace adecuado para atención al usuario en coreano con prompts mixtos.
- Servidor compatible con OpenAI/Ollama en producción: mediante `vx serve` se expone una API HTTP que permite integrar el modelo en aplicaciones existentes sin reescribir clientes.
- Generación estructurada de JSON para pipelines de datos: el modelo pasa peticiones JSON/GBNF sin degradación, útil para extracción de información y validación de esquemas.
- Despliegue en clústeres legacy de V100: con 17,16 GB de núcleo en GPU más 11,52 GB de PLE en RAM, se puede servir en 1×V100-32GB o 2×V100-16GB, aprovechando hardware que de otro modo quedaría infrautilizado.
- Razonamiento y generación de código asistida: al heredar las capacidades del Qwen4 base, puede emplearse en autocompletado y revisión de código, aunque sin datos de benchmark específicos de HumanEval en esta ficha.
- Procesamiento de documentos largos: el prefill por chunks S4 alcanza 5.157,7 tok/s a 32K, lo que permite resumir o analizar documentos extensos con latencia razonable.
- Investigación en cuantización: el modelo sirve como referencia reproducible de la receta FITQ-128 y de la escalera de 7 tiers publicada por el autor, útil para estudiar el compromiso entre bpw y KL.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL_mean vs KO-Q8_0 (N=27 prompts, n_pos=4.946) | 0,17944 [0,1566, 0,2062] |
| KL_med vs KO-Q8_0 | 0,04414 |
| p95 KL | 0,68834 |
| Argmax agreement | 85,83% (4.245/4.946) |
| Throughput 4×V100-16GB NVLink, sin MTP | 134,97 tok/s |
| Throughput con drafter @embedded (strict) | 220,94 tok/s |
| Throughput con DMTP-v3 4+1 (strict) | 257,42 tok/s (τ=2,604, 1,91×) |
| Throughput con DMTP-v3 4+1 (relax) | 262,66 tok/s (τ=2,928, 1,95×) |
| Prefill S4 4K | 4.437,8 / 6.329,7 tok/s |
| Prefill S4 32K | 5.157,7 tok/s (def) / 8.054,3 tok/s (pf_hi) |
| Post-PR #8 + MTP Dec 7 (bench12) | τ=2,569 (233,93 tok/s, pico 295,95 tok/s) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son métricas de fidelidad de cuantización y throughput, no de calidad de tarea.

## Requisitos de hardware

- VRAM estimada: 17,16 GB de núcleo en GPU más 11,52 GB de PLE en RAM del host.
- GPU recomendadas: 1× Tesla V100-32GB, 2× V100-16GB o 4× V100-16GB (0 misses reportados).
- Cabe en consumer GPU: no se indica compatibilidad con RTX 4090 u otras GPUs consumer; el motor VoltaXceed está orientado a Volta.
- Opciones de despliegue: VoltaXceed (obligatorio, PR #7 / PR #8+); para variante compatible con llama.cpp estándar se remite a VX-Qwen4-35B-A3B-KO-Q8_0.
- Throughput: hasta 262,66 tok/s con DMTP-v3 en 4×V100-16GB NVLink a 877,5 MHz; 134,97 tok/s sin MTP.
- Prefill: hasta 8.054,3 tok/s a 32K con `--opt-in pf_hi`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL_med vs Q8_0 | Tamano nucleo | VRAM recomendada | Licencia |
|---|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw | ~35B-A3B | no disponible | 0,08513 | 15,15 GB | 1×32G / 2×16G | Apache 2.0 |
| **VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw** | ~35B-A3B | hasta 128K (flagship) | 0,04414 | 17,16 GB | 1×32G / 2×16G / 4×16G | Apache 2.0 |
| VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw | ~35B-A3B | no disponible | 0,01742 | 20,52 GB | 1×32G / 2×16G / 4×16G | Apache 2.0 |
| VX-Qwen4-35B-A3B-KO-Q8_0 (referencia) | ~35B-A3B | no disponible | 0,00000 | 38,13 GB | 4×16G / 2×32G | Apache 2.0 |

Las alternativas comparables dentro de la misma familia son los otros tiers de la escalera FITQ-128 del mismo autor. No se dispone de datos para comparar con cuantizaciones GGUF estándar (Q4_K_M, Q5_K_M) del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- Requiere el motor VoltaXceed: los tipos de tensor FITQ_T2..FITQ_T5 (58..63) no son compatibles con llama.cpp estándar; para ello existe la variante Q8_0.
- El recuento de parámetros de safetensors (56,4B) no coincide con el nombre comercial "35B-A3B"; conviene verificar la arquitectura real antes de dimensionar infraestructura.
- La adaptación coreana se implementa como LoRA fusionada en proyecciones densas; el comportamiento en otros idiomas puede degradarse respecto al modelo base.
- El guard de idioma está verificado sobre el conjunto komix15; su eficacia en dominios no cubiertos por esa evaluación no está garantizada.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de factualidad en esta ficha.
- El modelo está orientado a hardware Volta; no se confirma funcionamiento en GPUs Ampere, Hopper o consumer.
- La licencia Apache 2.0 permite uso comercial, pero el motor VoltaXceed tiene su propia licencia que debe revisarse por separado.
- Los benchmarks publicados son de fidelidad de cuantización y throughput, no de calidad de tarea (MMLU, HumanEval, GSM8K no disponibles).
- El repositorio tiene 0 likes y 666 descargas en el momento de la consulta; es un artefacto de nicho con validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
