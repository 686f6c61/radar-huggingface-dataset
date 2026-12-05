# ahrazzle/siliqwen4-v2-b2pro

## Resumen

SiliQwen-4 v2 es un empaquetado cuantizado del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario ahrazzle en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una redistribución de los pesos del modelo Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales, 3B activos según el nombre del modelo base) comprimidos en un único archivo binario propietario con extensión `.slqw` en su versión v5, de 14,6105 GiB. El objetivo declarado es ejecutar el modelo dentro de un sobre de memoria de 8 GiB de VRAM y 31 GiB de RAM de sistema.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el autor declara explícitamente que los kernels de ejecución (permutación de páginas PLE por niveles, caché KV en NVFP4, indexado disperso QSA Block-4) "permanecen sin verificar pendientes de la evaluación GPU de la etapa 3". Es decir, el paquete existe y sus comprobaciones de integridad han pasado, pero no hay evidencia publicada de que el modelo funcione a la velocidad, con la precisión ni dentro del presupuesto de VRAM prometidos. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

La verificación realizada en la etapa 2 se limita a comprobaciones en CPU: geometría de la cabecera binaria, CRC-32 y SHA-256 del payload, paridad con SHA256SUMS y SQNR de desquantización zero-shot frente a los safetensors originales. La perplejidad de lenguaje causal, la recuperación LoRA con K=1 y la ejecución real en GPU Ampere de 8 GiB están marcadas como `NOT_RUN_IN_STAGE2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de Qwen4-35B-A3B); 40 capas, hidden 2048, vocab 248320 |
| Parametros totales | 35B (según nombre del modelo base); 21502 tensores empaquetados, 364 eliminados |
| Parametros activos | 3B (según nombre del modelo base, no verificado de forma independiente) |
| Longitud de contexto | 32768 tokens (objetivo de runtime, no verificado en etapa 2) |
| Tipos de cuantizacion | Codecs propios: D4_SHIFT256_H64 (2,125 bpw), D4_4D4STAR_H64 (1,5625 bpw), E8_H64 (4,125 bpw), MXFP8_G32 (8,25 bpw), FP32_RAW, INT64_RAW |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Binario propietario `.slqw` v5 (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: redistribuye los pesos de Qwen/Qwen4-35B-A3B fijados al commit `849378c8db0d4537b7c6731738147378729d8920`. La arquitectura subyacente es un transformer con mezcla de expertos (256 expertos, top-8 según la tabla de codecs lineales), 40 capas, dimensión oculta 2048 y vocabulario de 248320 tokens. El autor elimina 364 tensores correspondientes a visión y a cabezas auxiliares MTP, por lo que el checkpoint resultante es estrictamente de texto.

La innovación técnica del paquete es el códec de compresión por bloques: cada tensor se asigna a un codec según su sensibilidad (E8_H64 para tensores sensibles, D4_SHIFT256_H64 para MLP y MoE, MXFP8_G32 para embeddings y LM head, FP32_RAW para parámetros exactos). Las tasas de almacenamiento van de 1,5625 a 8,25 bits por peso. El diseño de runtime previsto incluye permutación de páginas PLE por niveles con una puerta de centroide R²_adj ≥ 0,30, caché KV en NVFP4 y indexado disperso QSA Block-4. Ninguno de estos kernels ha sido validado en GPU según la model card.

## Capacidades

- Generación de texto: capacidad heredada del modelo base Qwen4-35B-A3B, sujeta a la precisión efectiva tras la cuantización (no evaluada en etapa 2).
- Razonamiento y matemáticas: presumiblemente heredadas del modelo base, sin benchmarks publicados para este paquete.
- Generación de código: presumiblemente heredada, sin verificación publicada.
- Tool calling / function calling: no confirmado en la información disponible para este paquete.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles (el campo de idiomas no está poblado).
- Capacidades especiales: modo texto únicamente; visión, vídeo y audio explícitamente excluidos (tensores eliminados). No hay modo thinking documentado.

## Casos de uso

- Investigación sobre compresión de pesos extrema: el paquete sirve como material de estudio para evaluar codecs D4/E8/MXFP8 y su impacto en SQNR, con métricas reproducibles en CPU.
- Validación de pipelines de integridad de artefactos: el repositorio incluye SHA256SUMS, CRC-32 y recibos de verificación, útil como ejemplo de empaquetado reproducible de modelos.
- Experimentación con cuantización sub-3 bits: las tasas de 1,5625 y 2,125 bpw permiten estudiar el límite práctico de compresión en modelos MoE de 35B.
- Pruebas de kernels de runtime personalizados: el formato `.slqw` v5 requiere implementar o adaptar kernels CUDA propios, lo que lo hace adecuado para proyectos de investigación en sistemas.
- Reproducción de evaluaciones de SQNR: los recibos permiten replicar las comprobaciones de desquantización zero-shot frente a los safetensors originales.
- Benchmarking de sobre de memoria: útil para medir si un MoE de 35B puede ejecutarse en 8 GiB de VRAM con caché KV NVFP4, una vez implementados los kernels.

No se recomienda su uso en producción: no hay evidencia de funcionamiento end-to-end, ni benchmarks de precisión, ni throughput medido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son las comprobaciones de SQNR de desquantización en CPU:

| Codec | Tensor (muestra) | Elementos | SQNR (dB) | RMSE | Error abs. máx. |
|---|---|---|---|---|---|
| E8_H64 | capa 12, block_inject_weight | 32768 / 32768 (100 %) | 17,9789 | 0,005906 | 0,047852 |
| MXFP8_G32 | embed_tokens | 262144 / 508559360 (0,05 %) | 31,4821 | 0,000255 | 0,003906 |
| FP32_RAW | capa 1, ple.norm_query | 8192 / 8192 (100 %) | 99,0000 | 0,000000 | 0,000000 |
| D4_SHIFT256_H64 | capa 11, mlp.gate | 524288 / 524288 (100 %) | 9,9335 | 0,009139 | 0,068359 |
| D4_SHIFT256_H64 | capa 0, experts.down_proj.expert_0 | 1048576 / 1048576 (100 %) | 9,9589 | 0,008255 | 0,109375 |

SQNR mínimo global: 9,9335 dB (suelo calibrado ≥ 8,0 dB). Media solo de tensores cuantizados: 17,3383 dB (suelo ≥ 12,50 dB). Media global: 33,6707 dB. Sin valores no finitos. Perplejidad, recuperación LoRA K=1 y ejecución en GPU Ampere de 8 GiB: `NOT_RUN_IN_STAGE2`.

## Requisitos de hardware

- VRAM objetivo: 8 GiB (declarado, no verificado en runtime).
- RAM de sistema objetivo: 31 GiB (declarado, no verificado).
- GPU recomendadas: el autor menciona "hardware Ampere de 8 GiB" como objetivo de validación; no se especifican modelos concretos (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB serían candidatas por capacidad, pero no está confirmado).
- ¿Cabe en GPU de consumo? El objetivo declarado es sí, en GPU de 8 GiB, pero no hay evidencia publicada de que funcione.
- Opciones de despliegue: ninguna estándar. El formato `.slqw` v5 no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere el runtime CUDA personalizado del autor, cuyos kernels no están publicados ni verificados.
- Latencia y throughput: no disponibles (telemetría NVML ausente; estado `UNCONTROLLED_LAPTOP_NOT_CLAIMED`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| SiliQwen-4 v2 (este) | 35B totales / 3B activos | 32768 (objetivo) | `.slqw` v5 | Apache 2.0 | Empaquetado verificado en CPU; runtime no verificado |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en esta ficha | safetensors | Apache 2.0 | Modelo upstream de referencia |
| Alternativas cuantizadas estándar (GGUF/AWQ/GPTQ de MoE 30-40B) | ~30-40B | variable | GGUF, safetensors | según base | Ecosistema maduro con runtimes verificados |

La comparación directa con alternativas cuantizadas estándar es desfavorable para este paquete en madurez: los formatos GGUF, AWQ y GPTQ cuentan con runtimes ampliamente probados (llama.cpp, vLLM, TGI), mientras que `.slqw` v5 carece de implementación pública verificada.

## Limitaciones y advertencias

- Runtime no verificado: los kernels de ejecución (PLE, NVFP4 KV, QSA) están declarados como no verificados; no hay evidencia de que el modelo funcione en 8 GiB de VRAM.
- Precisión no evaluada: perplejidad, exactitud en tareas y recuperación LoRA K=1 marcadas como `NOT_RUN_IN_STAGE2`.
- SQNR bajo en tensores clave: los codecs D4_SHIFT256_H64 presentan SQNR de ~9,93-9,96 dB, lo que implica un error de cuantización sustancial en MLP y MoE; el impacto en calidad es desconocido.
- Solo texto: visión, vídeo y audio eliminados del paquete.
- Idiomas no declarados: no hay información sobre cobertura multilingüe.
- Formato propietario: no compatible con herramientas estándar; requiere runtime propio.
- Licencia: Apache 2.0 heredada, uso comercial permitido sujeto a los términos del modelo base; consultar LICENSE y NOTICE_UPSTREAM_LICENSE.txt del repositorio.
- Riesgo de alucinación: no evaluado para este paquete; heredado del modelo base y potencialmente agravado por la cuantización.
- Madurez: 0 descargas y 0 likes; sin comunidad ni soporte.
- Telemetría energética ausente: no hay mediciones de consumo ni de tokens por julio.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/siliqwen4-v2-b2pro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream (commit fijado): https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
