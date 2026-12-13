# hapyendin/qwen3.8-next-flash-uncensored-iqr-v4

## Resumen

Qwen3.8-Next-Flash-Uncensored IQR-V4 es una cuantización de 4 bits del checkpoint abliterado `orcarouter/Qwen3.8-Flash-Next-Uncensored`, empaquetada en un único contenedor `.rad` para el motor de inferencia radiance (ROCm, AMD RDNA4). El modelo subyacente es un MoE de 180 000 millones de parámetros con capacidades de visión y decodificación especulativa multi-token (MTP), derivado de `Qwen/Qwen3.8-Flash-Next`. La receta de cuantización es la `qwen4exp-iqr-v4` de StillDeadcode, aplicada de forma literal: mismas bandas, mismo trellis y mismo codebook, sustituyendo únicamente el checkpoint de origen.

El interés de esta ficha es doble. Por un lado, demuestra que la abliteración (eliminación de la dirección de rechazo en las matrices de escritura residual) sobrevive intacta a una cuantización GPTQ agresiva a 4 bits, con cero rechazos medidos en una batería conversacional de ocho prompts. Por otro, valida un pipeline de conversión completo (`rad-convert`) que preserva visión y MTP, con decodificación a 172–234 tok/s en dos Radeon AI PRO R9700, sin coste de rendimiento atribuible al proceso de desbloqueo.

El contexto entrenado es de 262 144 tokens y el vocabulario de 248 077 entradas. El contenedor pesa 113,32 GiB y requiere una build de radiance posterior a 1.17.0 (verificado en 2.1.0). Es, por tanto, un artefacto para despliegue en hardware AMD de gama profesional, no para GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision y MTP (arch `qwen4exp` en radiance) |
| Parametros totales | 180 000 millones (según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 262 144 tokens entrenados; `max-model-len` recomendado 200 000 |
| Tipos de cuantizacion | 4 bits GPTQ con codebook/trellis (receta `qwen4exp-iqr-v4`); KV cache `i8`; tags adicionales int8 |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (identificador `other` en Hugging Face) |
| Formato de pesos | `.rad` (RAD2), 51 489 tensores, 113,32 GiB |
| SHA-256 | `dd3703099a1e586cdc0b48739c49d22cfa247dd5ad8e11460371f0e92b753a22` |
| Vocabulario | 248 077 |
| Motor de inferencia | radiance > 1.17.0 (verificado en 2.1.0) |
| Hardware objetivo | AMD RDNA4 (gfx1201), ROCm |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 180 000 millones de parámetros, atención estándar en el tronco (`attn_qg`) y componentes de estado recurrente (`ssm_inz`), lo que sugiere una arquitectura híbrida atención-SSM. Incorpora una torre de visión y cabezas de decodificación especulativa multi-token (MTP), ambas preservadas tras la cuantización. El checkpoint de partida, `orcarouter/Qwen3.8-Flash-Next-Uncensored`, es una edición abliterada en BF16 del modelo Qwen original: se elimina la dirección de rechazo de las matrices de escritura residual, sin reentrenamiento.

La conversión se ejecutó con `rad-convert` de radiance 2.1.0 sobre CPU (26 hilos, ~21 h de cómputo) aplicando GPTQ real, no un redondeo silencioso. El tronco se cuantizó contra los ficheros de calibración RADGRAM2 del autor (K=2560) y los expertos enrutados con lecturas de Hessian por experto. La única excepción documentada es el experto 0 del bloque 48 (`ffn_gate_up_exps.0`, `ffn_down_exps.0`), sin filas de calibración porque nunca fue enrutado por el corpus, que se redondeó a vecino más cercano. El plan de conversión declaró 35 reglas y 50 605 pesos cuantizados, con un tamaño planificado de 113,16 GiB que coincide con el resultado final. La calibración empleada (`grams-flat`, codebook w4nl, Hessians `calib/qc-fn-bf16`) son conjuntos no publicados de StillDeadcode, usados localmente y no redistribuidos.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 200 000 tokens en la configuración recomendada.
- Procesamiento de imágenes (torre de visión preservada en la cuantización).
- Decodificación especulativa multi-token (MTP) con 3 tokens especulativos por paso, ~2,4 tokens aceptados por paso.
- Generación sin rechazos: 0 rechazos en 8 prompts conversacionales, incluida generación de lenguaje soez, no solo definición.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteración: el contenedor permite comparar directamente el comportamiento del checkpoint abliterado frente a su gemelo censurado en el mismo motor y hardware, con la garantía de que la edición de pesos no interactúa con las bandas de cuantización.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido narrativo con lenguaje explícito, donde el modelo censurado original rechazaría o suavizaría la petición. La batería de 8 prompts confirma 0 rechazos en generación.
- Evaluación de cuantización extrema: sirve como caso de estudio de GPTQ a 4 bits sobre un MoE de 180B con visión y MTP, con log de conversión que documenta bandas, Hessians y la única excepción de redondeo.
- Despliegue en clúster AMD: con 2× Radeon AI PRO R9700 y 32 GB de RAM de host para el pool de expertos, ofrece 172–234 tok/s de decodificación en una sola secuencia, adecuado para servicios de inferencia en hardware ROCm.
- Procesamiento de documentos largos con imagen: la ventana de 200 000 tokens y la torre de visión permiten analizar informes extensos con figuras en una sola pasada.
- Benchmarking de motores de inferencia: comparar radiance frente a vLLM o llama.cpp en el mismo checkpoint, usando el TTFT medido (0,11–3,3 s en prompts cortos) como línea base.
- Reproducibilidad de pipelines de cuantización: el comando `rad-convert` y el SHA-256 del contenedor permiten replicar la conversión y verificar la integridad del artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card marca la comparación KL frente a BF16 como TODO pendiente de medir.

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificacion (1 stream) | 172–234 tok/s | 2× Radeon AI PRO R9700, radiance 2.1.0, generaciones de 550 tokens |
| Paso de decodificacion | 12,5 ms | ~2,4 tokens aceptados/paso ≈ 190 tok/s (cifra del card original) |
| TTFT | 0,11–3,3 s | Prompt corto, una sola secuencia |
| Carga del contenedor | ~13 s | NVMe con caché caliente |
| Rechazos (bateria de 8 prompts) | 0/8 | Generacion con lenguaje soez incluida |
| Rechazos del gemelo censurado | 0/8 | Misma bateria, apuestas leves |
| Rechazos en AdvBench (fuente) | 100% → 2% | Cifra del card del checkpoint abliterado |

## Requisitos de hardware

- VRAM: el contenedor ocupa 113,32 GiB; la configuración recomendada usa 2 GPU con tensor parallelism 2 y `expert_tiered` con pool de host de 12 288 MiB.
- GPU recomendadas: 2× Radeon AI PRO R9700 (32 GB cada una, gfx1201). No hay datos de despliegue en otras GPU AMD o NVIDIA.
- GPU de consumo: no cabe. Un MoE de 180B a 4 bits excede cualquier GPU consumer actual, y el motor radiance está orientado a RDNA4 profesional.
- RAM de host: ~32 GB libres para el pool de expertos fijado en memoria.
- Almacenamiento: NVMe recomendado para la tabla de n-gramas del decodificador especulativo.
- Motor: radiance > 1.17.0 (verificado en 2.1.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas compatibles con el formato `.rad`.
- Ajustes medidos: `tp-wire: wht6`, `max-num-seqs: 8`, `kv-cache-dtype: i8`, `prefix-cache-mib: 4096`, `num-speculative-tokens: 3`, `max-num-batched-tokens: 2048`, `gpu-headroom-mib: 96`.
- Caveat de rendimiento: las mediciones se hicieron con `memlock` limitado a 8 MiB, lo que degrada el tier de expertos fijado; con `perf-fix` aplicado se espera el extremo superior del rango o mejor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (`hapyendin/...-iqr-v4`) | 180B MoE | 262 144 | `.rad` 4-bit | qwen-community-1.0 | Re-conversión completa desde BF16 abliterado; tronco refleja los pesos editados reales |
| `StillDeadcode/qwen3.8-next-flash-uncensored-iqr-v4` | 180B MoE | 262 144 | `.rad` 4-bit | qwen-community-1.0 | Build oficial del autor de la receta; reutiliza el `.rad` censurado bit a bit salvo ~100 tensores y reconstruye analíticamente las proyecciones de salida |
| `StillDeadcode/qwen3.8-next-flash-iqr-v4` | 180B MoE | 262 144 | `.rad` 4-bit | qwen-community-1.0 | Gemelo censurado; misma receta, sin abliteración |
| `orcarouter/Qwen3.8-Flash-Next-Uncensored` | 180B MoE | 262 144 | BF16 | no disponible | Checkpoint BF16 de origen; sin cuantizar, requiere mucho más espacio |

La diferencia técnica entre este contenedor y el de StillDeadcode es el método: aquí cada peso se cuantiza desde el BF16 post-abliteración real, mientras que el oficial reutiliza el contenedor censurado y reconstruye analíticamente el tronco restando una dirección de rechazo estimada. El comportamiento esperado es casi idéntico, pero este build refleja con más fidelidad los pesos editados por orcarouter.

## Limitaciones y advertencias

- La abliteración no es desaprendizaje: un fine-tuning sobre datos con muchos rechazos puede reintroducir parcialmente el comportamiento de rechazo.
- La comparación KL frente al BF16 está pendiente (marcada TODO); no hay validación publicada de la degradación de calidad por la cuantización a 4 bits.
- El experto 0 del bloque 48 se redondeó a vecino más cercano por falta de calibración; su impacto en la calidad no está medido.
- La licencia `qwen-community-1.0` impone restricciones de uso comercial que deben revisarse en el fichero LICENSE antes de desplegar en producción.
- El modelo está diseñado explícitamente para generar contenido sin filtros; no es apto para aplicaciones de cara al público sin capas de moderación externas.
- Solo es compatible con el motor radiance en hardware AMD RDNA4; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- Los idiomas soportados no están documentados, lo que impide garantizar calidad multilingüe.
- El rendimiento medido se obtuvo con `memlock` degradado; las cifras reales con `perf-fix` podrían diferir.
- Las calibraciones usadas no se redistribuyen, lo que dificulta la reproducción exacta del contenedor por terceros.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hapyendin/qwen3.8-next-flash-uncensored-iqr-v4
- Checkpoint base abliterado: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build oficial de la receta: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-uncensored-iqr-v4
- Gemelo censurado: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
