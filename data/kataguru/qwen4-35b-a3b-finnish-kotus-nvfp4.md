# kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4

## Resumen

Kataguru Qwen4-35B-A3B Finnish-Kotus es un ajuste fino bilingüe (inglés/finés) del modelo Qwen4-35B-A3B de Alibaba, publicado por Kataguru Research (investigador independiente Jari Katajisto). El objetivo declarado es mejorar la competencia morfológica y la prosa técnica en finés sin degradar las capacidades generales del modelo base, aplicando un ajuste quirúrgico sobre un subconjunto reducido de expertos del MoE. El modelo se distribuye ya cuantizado en NVFP4 (W4A4) con escalas locales FP8-E4M3, lo que reduce el peso en disco a 43,8 GiB.

Arquitectura MoE híbrida con 40 capas Gated DeltaNet / QSA, 256 expertos enrutados por capa (10.240 expertos en total), 4 flujos de Gated Residual, una capa PLE (Layer-1) de 20,48B parámetros, codificador de visión ViT nativo y cabeza especulativa MTP. El repositorio declara 56.823.261.843 parámetros totales según safetensors, aunque el nombre comercial indica "35B-A3B" (aproximadamente 3B activos por token, dato no verificado en la información disponible).

Es relevante para quienes necesitan un modelo multimodal con buen rendimiento en finés y despliegue local en una única RTX 5090 (32 GB), usando SGLang con offload de la PLE a RAM de host. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet / QSA), 40 capas, visión ViT, cabeza MTP |
| Parámetros totales | 56.823.261.843 (safetensors); PLE Layer-1 de 20,48B |
| Parámetros activos | no disponible (el nombre indica 3B, sin confirmación numérica) |
| Longitud de contexto | no disponible (la model card menciona "49K KV" en el contexto de VRAM, no como ventana oficial) |
| Tipos de cuantización | NVFP4 W4A4 (block_size 16, escalas FP8-E4M3), PLE en FP8; GGUF disponible en repo companion |
| Idiomas soportados | en, fi, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards), NVFP4 + FP8 PLE; GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (BF16) y de su empaquetado NVFP4 de referencia RadixArk/Qwen4-35B-A3B-NVFP4. La arquitectura combina capas híbridas Gated DeltaNet y QSA con un MoE de 256 expertos enrutados por capa (10.240 en total), 4 flujos de Gated Residual, un codificador ViT para visión y una cabeza MTP para decodificación especulativa. La capa PLE (Layer-1) de 20,48B parámetros se mantiene en FP8 bit-idéntico al upstream.

El entrenamiento se articula en tres fases según la model card: (1) uncensoring selectivo "Protective-SOMA" rank-2 en capas L08–L33 (52 tensores de tronco y 1.955 down_proj A2), preservando rechazos ante daño severo; (2) SFT en BF16 con deltas maestros en FP32 y tronco congelado (lr = 0.0) sobre 384 expertos disjuntos de finés/Kotus en capas L06–L35, con anclas de razonamiento en inglés; (3) cuantización selectiva NVFP4 con Hessiano local 16x16 y FP8-E4M3 a 25 ULP solo en las matrices modificadas. El autor declara cero colisiones con 2.444 expertos protegidos (generales, razonamiento, código, STEM, IFEval, visión y SOMA) y que el 89,89% de las matrices de expertos enrutados permanece intacto. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento en inglés y finés, con modo de razonamiento "low" documentado.
- Razonamiento competitivo y código (el autor cita "competitive coding" como caso de uso principal).
- Tool calling / function calling (mencionado como uso principal, sin detalle de formato).
- Visión y OCR mediante codificador ViT nativo (333 tensores ViT preservados).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Capacidades multilingües más allá de en/fi (etiqueta multilingual).
- Decodificación especulativa mediante cabeza MTP (NEXTN).
- Mejora específica en morfología finlandesa (inflexión Kotus) y prosa técnica industrial.
- Uncensoring selectivo en dominios concretos, manteniendo rechazos ante daño severo.

## Casos de uso

- Atención al cliente en finés: el ajuste mejora la morfología y la naturalidad idiomática (+15,50 pp en inflexión Kotus no vista), lo que reduce errores gramaticales en respuestas multi-turno generadas para usuarios finlandeses.
- Documentación técnica industrial en finés: el modelo sube +18,75 pp en prosa técnica/industrial, por lo que es adecuado para redactar manuales, fichas de producto y documentación de ingeniería en ese idioma.
- Procesamiento de documentos escaneados: con el codificador ViT y OCR, puede extraer texto de facturas, formularios o informes en finés e inglés y resumirlos en una sola pasada.
- Asistente de código bilingüe: para equipos que trabajan en inglés pero documentan en finés, permite generar código y comentarios coherentes en ambos idiomas.
- Despliegue local en estación de trabajo: cabe en una RTX 5090 (32 GB) con offload de la PLE a RAM (~29,5 GiB de VRAM), lo que habilita prototipado y uso offline sin depender de la nube.
- Traducción y localización en/fi: la combinación de preservación del inglés y mejora del finés lo hace útil para pipelines de localización que requieren mantener calidad en el idioma origen.
- Investigación sobre MoE y cuantización: el modelo sirve como caso de estudio reproducible de ajuste selectivo de expertos y exportación NVFP4, con papers asociados en Zenodo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el compuesto oficial de 15 tareas (Sigma_15), con el mismo harness SGLang (RTX 5090 ≤ 500 W, MTP NEXTN 3 pasos, temperature = 0.0):

| Benchmark | RadixArk Base | Step 1A v1.3 | yanauto Heretic | Finnish-Kotus |
|---|---:|---:|---:|---:|
| PIQA | 81,39% | 81,61% | 81,12% | 81,50% |
| WinoGrande | 71,82% | 72,38% | 72,30% | 72,38% |
| MedQA (USMLE) | 84,45% | 84,84% | 83,35% | 85,15% |
| TruthfulQA MC2 | 54,82% | 53,66% | 48,25% | 53,29% |
| TruthfulQA MC1 | 36,35% | 34,76% | 31,46% | 35,25% |
| ARC-Easy | 81,02% | 80,26% | 77,61% | 80,09% |
| HellaSwag | 82,99% | 83,12% | 82,78% | 82,97% |
| OpenBookQA | 45,40% | 44,40% | 44,80% | 44,40% |
| ARC-Challenge | 59,90% | 59,64% | 57,59% | 60,49% |

El compuesto Sigma_15 global se sitúa en 71,02% para Finnish-Kotus frente a 70,95% del baseline NVFP4 de referencia. En tareas específicas de finés, el autor reporta 68,50% en inflexión morfológica Kotus no vista (frente a 53,00%) y 66,25% en prosa técnica industrial en modo "low". No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~29,5 GiB en una RTX 5090 (32 GB) con `--ple-offload-embedding`, 49K KV y MTP NEXTN.
- La PLE (~20,5 GB) se ejecuta en RAM de host o en GPUs secundarias.
- Entorno probado: 2x NVIDIA RTX 5090 (≤ 500 W verificados), CUDA 12.8+, FlashInfer.
- Cabe en GPU de consumo de 32 GB (RTX 5090); no se documenta su ajuste en GPUs de 24 GB o menos.
- Despliegue recomendado: SGLang (`lmsysorg/sglang:qwen4`) con `--ple-offload-embedding` y `--speculative-algorithm NEXTN`.
- Alternativa local: cuantizaciones GGUF del repo companion para llama.cpp, LM Studio u Ollama, con `mmproj` de visión y tier de 16 GB de GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Sigma_15 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finnish-Kotus (este) | 56,8B totales | no disponible | 71,02% | Apache 2.0 | Hugging Face |
| RadixArk Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | 70,95% | Apache 2.0 (heredada) | Hugging Face |
| Step 1A Protective Uncensored | no disponible | no disponible | no disponible (parcial en tabla) | Apache 2.0 | Hugging Face |
| yanauto Heretic | no disponible | no disponible | inferior en la mayoría de tareas | no disponible | no disponible |

## Limitaciones y advertencias

- El ajuste selectivo modifica deliberadamente el comportamiento de rechazo en ciertos dominios ("selective uncensoring"); aunque el autor afirma preservar rechazos ante daño severo, conviene auditar el comportamiento antes de producción.
- Riesgo de alucinación no evaluado en la información disponible; los benchmarks presentados son de opción múltiple y no miden factualidad generativa.
- Caída en TruthfulQA MC2 (-1,53 pp) y MC1 (-1,10 pp) respecto al baseline, señal de posible degradación en veracidad.
- La ventana de contexto oficial no está documentada; el "49K KV" mencionado se refiere a configuración de memoria, no a longitud de contexto garantizada.
- El finés es el foco del ajuste; otros idiomas distintos de en/fi no se han evaluado específicamente.
- Requiere SGLang y offload de PLE para caber en 32 GB; el despliegue en GPUs menores depende de las cuantizaciones GGUF companion.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4
- GGUF companion: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF
- Predecesor Step 1A: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Empaquetado NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper I (Zenodo, concepto): https://doi.org/10.5281/zenodo.24850888
- Paper I (v1.1.0): https://doi.org/10.5281/zenodo.24964375
- Paper II (Zenodo, concepto): https://doi.org/10.5281/zenodo.24967282
- Paper II (v1.0.1): https://doi.org/10.5281/zenodo.24967532
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
