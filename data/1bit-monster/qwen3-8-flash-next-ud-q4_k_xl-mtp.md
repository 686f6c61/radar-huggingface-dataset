# 1bit-MONSTER/Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP

## Resumen
Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP es un paquete de cuantización GGUF publicado por el usuario 1bit-MONSTER sobre el modelo base Qwen/Qwen3.8-Flash-Next, un MoE de aproximadamente 175.000 millones de parámetros con 512 expertos y top-10 de activación. El repositorio no introduce pesos nuevos: empaqueta en un solo bundle la cuantización dinámica UD-Q4_K_XL de Unsloth (4 shards) junto con su cabeza de predicción multi-token (MTP) en Q8_0, con el objetivo de servir el modelo con decodificación especulativa en hardware de consumo AMD (iGPU Strix Halo).

La relevancia de esta ficha radica en que documenta una combinación concreta de cuantización y drafter MTP con mediciones de velocidad y calidad: el decode pasa de ~26 tok/s en residente sin drafter a 40-49 tok/s con la cabeza MTP activada y `--spec-draft-n-max 3`. El paquete ocupa 115,5 GB en el Hub y requiere del orden de 110 GB de RAM residente para los pesos, por lo que está orientado a máquinas con gran capacidad de memoria unificada o a despliegues con offload selectivo.

El modelo se distribuye bajo la licencia qwen-community-1.0, con el aviso explícito por parte del autor de que la procedencia exacta de los ficheros GGUF no está registrada (`provenance-unrecorded`) y de que la calidad medida frente a Q8_0 queda por debajo del umbral del 95 % en coincidencia de top-p (92,641 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (metadata GGUF: `qwen4exp`), 512 expertos, top-10 de activación |
| Parametros totales | 176.943.899.520 (~176,9 B) |
| Parametros activos | no disponible (top-10 de 512 expertos; el número exacto de parámetros activos no se publica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Dynamic 2.0 de Unsloth) para el modelo base; Q8_0 para la cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (campo `license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | GGUF (4 shards para el modelo base + 1 fichero MTP), 115,5 GB totales en el repo |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo mezcla de expertos (MoE) con 512 expertos y enrutamiento top-10, identificado en la metadata GGUF como arquitectura `qwen4exp`. Los pesos completos en precisión original suman unos 335 GiB en safetensors, lo que da una idea del orden de magnitud del modelo (~175 B de parámetros). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o similar, ya que la model card del repositorio de cuantización no cubre esos detalles y el modelo base no se describe en la información proporcionada.

La innovación técnica destacable de este paquete es el emparejamiento con una cabeza MTP (multi-token prediction) que actúa como drafter para decodificación especulativa. El autor indica que la combinación UD-Q4_K_XL + MTP Q8_0 con `--spec-type draft-mtp -md MTP/mtp-Qwen3.8-Flash-Next-Q8_0.gguf -ngld 99 --spec-draft-n-max 3` fue el punto dulce de velocidad medido dentro de la familia Qwen3.8, y que `--spec-draft-n-max 5` resultó más lento que 3. Como caveat, el autor señala que el `llama.cpp` upstream en el momento de la medición (2026-09-24) no podía cargar la cabeza MTP `qwen4exp` de forma independiente (`check_tensor_dims: output_hc_norm.weight not found`), por lo que las cifras se obtuvieron con la rama `qwen4exp/mtp` de `danielhanchen/llama.cpp`; el fix upstream (`ggml-org#28243`) se integró en el motor propio del autor (PR #110), pero la ruta nativa del motor no se ha re-verificado con benchmark.

## Capacidades
- Generación de texto conversacional (el tag `conversational` está presente en el repositorio).
- Razonamiento y matemáticas: capacidades esperables del modelo base Qwen3.8, aunque no se documentan explícitamente en la información disponible.
- Generación de código: no documentada en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Decodificación especulativa mediante cabeza MTP: sí, es la característica diferencial del paquete, con ganancia medida de ~26 tok/s a 40-49 tok/s.
- Modo thinking, visión o audio: no documentados en la información disponible.

## Casos de uso
- Inferencia local en hardware de gran memoria unificada (Strix Halo u similar): el paquete está medido y optimizado para este escenario, con ~110 GB residentes y 40-49 tok/s con MTP activado, lo que permite servir un MoE de ~175 B en una máquina de consumo de gama alta.
- Servicio de chat conversacional de larga duración: el tag `conversational` y el formato GGUF con endpoints compatibles permiten integrarlo en un servidor de inferencia local para conversaciones multi-turno, siempre que se acepte el coste de memoria.
- Evaluación de cuantizaciones: útil como referencia reproducible para comparar UD-Q4_K_XL frente a Q8_0 en métricas de calidad (PPL 3,3346 ± 0,0547 frente a 3,3139 ± 0,054; KLD 0,00672 ± 0,00312; same top-p 92,641 ± 0,204 %).
- Investigación sobre decodificación especulativa: el bundle permite reproducir el efecto de la cabeza MTP con distintos valores de `--spec-draft-n-max` (3 frente a 5) y medir el trade-off velocidad/calidad en un MoE grande.
- Despliegue con offload selectivo en entornos con RAM limitada: el autor documenta `-ot per_layer_token_embd=CPU` (libera ~27 GB, baja a 17-23 tok/s) y `--cpu-moe` (10-17 tok/s) como configuraciones de compromiso para máquinas con menos memoria.
- Benchmarking de motores de inferencia: el repositorio sirve como caso de prueba para validar la carga de cabezas MTP `qwen4exp` en `llama.cpp` y en el motor 1bit, incluido el fix `ggml-org#28243`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de calidad de la cuantización y de velocidad de inferencia:

| Metrica | Valor | Referencia |
|---|---|---|
| PPL | 3,3346 ± 0,0547 | Unsloth Qwen3.8-Flash-Next-GGUF Q8_0 @ f5d175de (PPL base 3,3139 ± 0,054) |
| Mean KLD | 0,00672 ± 0,00312 | mismo base Q8_0 |
| RMS Δp | 7,795 ± 0,152 % | mismo base Q8_0 |
| Same top-p | 92,641 ± 0,204 % | mismo base Q8_0 (umbral del autor: 95 %) |
| Median Δp | −0,003 % (cola 1 %: −27,7 %; cola 0,1 %: −60,0 %; mínimo −85,8 %) | mismo base Q8_0 |
| Decode residente UD-Q4_K_XL | ~26 tok/s | MTP off |
| Decode con cabeza MTP | 40-49 tok/s | MTP on, `--spec-draft-n-max 3` |
| Decode con `-ot per_layer_token_embd=CPU` | 17-23 tok/s | MTP off, libera ~27 GB |
| Decode con `--cpu-moe` | 10-17 tok/s | MTP off |
| Prefill | no medido | — |

Las mediciones de calidad se realizaron el 2026-12-06 con `-c 512 -b 512 --chunks 64`, `-ngl 0 --no-repack`, en CPU y con 64/64 chunks. La referencia BF16 completa (335 GiB en safetensors) no cabe en la máquina de medición, por lo que la comparación es frente a Q8_0 y no frente a BF16.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: del orden de 110 GB residentes solo para los pesos en UD-Q4_K_XL; el repo completo ocupa 115,5 GB.
- GPU recomendadas: el autor ha medido en iGPU AMD Strix Halo (memoria unificada). No se documentan mediciones en A100, H100 ni RTX 4090; por el tamaño (~110 GB residentes) no cabe en GPUs de consumo con 24 GB ni en configuraciones de 48 GB sin offload.
- Cabe en consumer GPU: no en el sentido habitual; solo en plataformas con memoria unificada grande (Strix Halo y similares) o con offload a CPU.
- Opciones de despliegue: `llama.cpp` (rama `qwen4exp/mtp` de `danielhanchen/llama.cpp` para la cabeza MTP; upstream requiere el fix `ggml-org#28243`), motor 1bit (`1bit serve --mtp`), y el formato GGUF es compatible con endpoints. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: decode 40-49 tok/s con MTP activado; ~26 tok/s sin MTP; 17-23 tok/s con `-ot per_layer_token_embd=CPU`; 10-17 tok/s con `--cpu-moe`. Prefill no medido.
- Flags recomendados por el autor: `--spec-type draft-mtp -md MTP/mtp-Qwen3.8-Flash-Next-Q8_0.gguf -ngld 99 --spec-draft-n-max 3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP (este) | ~176,9 B (MoE, 512 expertos, top-10) | no disponible | Decode 40-49 tok/s con MTP en Strix Halo; same top-p 92,641 % vs Q8_0 | qwen-community-1.0 | GGUF en Hugging Face (115,5 GB) |
| Qwen3.8-Flash-Next (base, safetensors) | ~176,9 B | no disponible | Referencia BF16 (335 GiB) | qwen-community-1.0 | Hugging Face (Qwen/Qwen3.8-Flash-Next) |
| unsloth/Qwen3.8-Flash-Next-GGUF (Q8_0) | ~176,9 B | no disponible | Referencia de calidad en las mediciones del autor; PPL 3,3139 ± 0,054 | qwen-community-1.0 | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Procedencia no registrada: el autor declara explícitamente `provenance-unrecorded`; no puede afirmar el comando de cuantización ni el sha256 de origen de los cinco ficheros, y ninguna revisión de `unsloth/Qwen3.8-Flash-Next-GGUF` publica exactamente esos bytes (comprobado el 2026-12-01 frente a los 42 commits que tocan la ruta UD-Q4_K_XL). Los sha256 por fichero del propio repo son el único anclaje disponible.
- Calidad por debajo del umbral del autor: same top-p de 92,641 % frente a Q8_0, por debajo del 95 % que el autor considera aceptable; la divergencia se concentra en el ~5 % inferior de tokens (cola 0,1 %: −60,0 %; mínimo −85,8 %). La comparación es frente a Q8_0 y no frente a BF16, porque la referencia BF16 (335 GiB) no cabe en la máquina de medición.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible; al tratarse de una cuantización Q4, la divergencia en la cola de probabilidad puede afectar a tokens de baja probabilidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: qwen-community-1.0 (`license: other`); deben revisarse los términos del fichero LICENSE antes de cualquier uso comercial.
- Caveat de despliegue: la cabeza MTP `qwen4exp` no cargaba en `llama.cpp` upstream en el momento de la medición; la ruta nativa del motor 1bit (`1bit serve --mtp`) está marcada como "should work, not yet re-verified" tras integrar `ggml-org#28243`.
- Requisitos de memoria muy altos: ~110 GB residentes para los pesos; las alternativas de offload reducen la velocidad a 17-23 tok/s o 10-17 tok/s.
- Prefill no medido: no hay datos de latencia de prefill para este bundle.
- Fecha de creación del repositorio: 2026-09-26; última actualización: 2026-12-16.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Colección de variantes Qwen3.8 de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Issue de seguimiento de calidad (engine#3723): https://github.com/1bit-MONSTER/engine/issues/3723#issuecomment-7453823125
- Fix upstream de carga de la cabeza MTP: https://github.com/ggml-org/llama.cpp/pull/28243
