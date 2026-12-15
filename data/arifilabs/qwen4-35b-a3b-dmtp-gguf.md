# ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF

## Resumen

ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF es un repositorio de conversiones GGUF del drafter D-MTP (Diffusion Multi-Token Prediction) para el modelo Qwen4-35B-A3B, desarrollado por ArifiLabs a partir de los pesos de Piggy12/Qwen4-35B-A3B-dmtp. No se trata del modelo generador principal, sino de un modelo auxiliar de decodificación especulativa que acelera la inferencia del Qwen4-35B-A3B objetivo en entornos con GPU integrada (iGPU) mediante el backend ggml-vulkan.

El repositorio incluye dos ficheros: una versión Q8_0 de 375,5 MiB (recomendada por el autor como opción por defecto) y una versión F16 de 695,3 MiB como referencia sin cuantizar. Los pesos completos declarados en el Hub suman 358.857.216 parámetros. La conversión produce un GGUF con arquitectura LLM_ARCH_DFLASH, hiperconexiones GatedResidual de Qwen4 (hc_count=4, hc_low_rank=256), gammas centradas en cero con +1.0 plegado, pesos hc_{attn,ffn}_down_inject fusionados (ahorrando 10 matmuls por bloque), convoluciones agrupadas nativas, selector de candidatos top-16 de rango 256 y mask_token_id=248280.

Su relevancia radica en que permite ejecutar decodificación especulativa sobre hardware modesto (mini-PC con Ryzen AI 9 HX 370 y Radeon 890M) con contextos que van de 2K a casi 1M tokens, manteniendo tasas de aceptación del draft entre el 59,7% y el 100% según el contexto. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM_ARCH_DFLASH (drafter D-MTP de decodificacion especulativa sobre Qwen4 GatedResidual) |
| Parametros totales | 358.857.216 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 944K (~1M) con PHOTON-512; 131072 por defecto en el ejemplo de lanzamiento |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml-vulkan) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa D-MTP (Diffusion Multi-Token Prediction) asociado al modelo objetivo Qwen4-35B-A3B. La conversión a GGUF genera una arquitectura LLM_ARCH_DFLASH que incorpora las hiperconexiones GatedResidual propias de Qwen4 con hc_count=4 y hc_low_rank=256, gammas centradas en cero con +1.0 plegado, y pesos hc_{attn,ffn}_down_inject fusionados que eliminan 10 matmuls por bloque. También incluye convoluciones agrupadas nativas, un selector de candidatos top-16 de rango 256 y un mask_token_id=248280.

La conversión se realizó con el script scripts/convert_dmtp_to_gguf.py del repositorio ArifiLabs/llama.cpp, escrito en Python puro con NumPy y gguf-py, sin dependencia de PyTorch. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO en el modelo base o en el drafter. El paper de referencia es arXiv:2611.37561.

## Capacidades

- Decodificación especulativa multi-token sobre Qwen4-35B-A3B, con verificación bit-exacta en el modo Q8_0.
- Ejecución portable en ggml-vulkan sobre mini-PC y portátiles con iGPU integrada.
- Soporte de contextos ultralargos: de 2K a 944K (~1M) tokens con la opción --qsa-photon --qsa-photon-topk 512.
- Selector de candidatos top-16 de rango 256 para la propuesta de tokens.
- Compatibilidad con llama-server (API HTTP compatible con endpoints).
- No es un modelo conversacional por sí mismo: actúa como drafter auxiliar del modelo objetivo.
- Capacidades de generación de texto, razonamiento, código o visión: no disponibles en la información proporcionada para este drafter.

## Casos de uso

- Aceleración de inferencia en mini-PC con iGPU: el drafter se carga junto a Qwen4-35B-A3B-dondon-Q3_K_S.gguf mediante llama-server -m ... -md dmtp-Qwen4-35B-A3B-Q8_0.gguf, logrando 44,15 tok/s en código y 38,12 tok/s en chat a 2K de contexto sobre una Radeon 890M.
- Despliegue en portátiles sin GPU dedicada: al requerir solo 375,5 MiB en Q8_0, cabe en memoria unificada DDR5 junto al modelo objetivo cuantizado, sin necesidad de VRAM dedicada.
- Procesamiento de documentos largos: con --qsa-photon --qsa-photon-topk 512 se mantienen 33,91 tok/s a 472K y 25,42 tok/s a 944K, adecuado para tareas de recuperación exacta sobre contextos de casi un millón de tokens.
- Pipelines de CI/CD con verificación bit-exacta: la versión Q8_0 produce verificación exacta (SHA 8361d0d35a107604 a 2K), útil cuando se requiere reproducibilidad en pruebas automatizadas.
- Investigación en decodificación especulativa: el repositorio documenta la receta reproducible de conversión (convert_dmtp_to_gguf.py) y los benchmarks de escalado de 2K a 1M, sirviendo como base para experimentos con otros drafters D-MTP.
- Evaluación de hardware Vulkan: los benchmarks publicados permiten comparar el rendimiento de iGPUs (Radeon 890M) frente a otras configuraciones antes de adquirir hardware.
- Experimentos de cuantización personalizada: la versión F16 (695,3 MiB) sirve como referencia sin cuantizar para generar variantes propias.

## Benchmarks y rendimiento

Medidos con llama-server HTTP API (temperature=0, seed=42) sobre Minisforum AI X1 Pro (Ryzen AI 9 HX 370, Radeon 890M iGPU, 96 GB DDR5-5600) emparejado con Qwen4-35B-A3B-dondon-Q3_K_S.gguf:

| Contexto | Decode (tok/s) | 2K Peak (tok/s) | Prefill (tok/s) | Draft Acc | KV Cache | Calidad |
|---|---:|---:|---:|---:|---:|---|
| 2K (v1.2.7) | 44,15 código / 38,12 chat | 80,38 | 615,7 | 59,7% | 182,4 MiB | Bit-exact SHA (8361d0d35a107604) |
| 32K | 37,68 | 37,68 | 598,7 | 100,0% | 412,0 MiB | 5/5 + 7747 exact recall |
| 64K (PHOTON-512) | 49,73 | 49,73 | 651,4 | 89,5% | 718,1 MiB | 5/5 + 7747 exact recall |
| 128K (v1.2.7) | 45,62 | 45,62 | 653,2 | 91,9% | 1.330,3 MiB | 5/5 + 7747 exact recall |
| 472K (PHOTON-512) | 33,91 | 33,91 | 598,7 | 91,9% | 4.448,8 MiB | 5/5 + 7747 exact recall |
| 944K (~1M) (PHOTON-512) | 25,42 | 25,42 | 547,9 | 89,5% | 8.199,8 MiB | 5/5 + 7747 exact recall |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria para el drafter: 375,5 MiB en Q8_0 y 695,3 MiB en F16; se suma a la memoria del modelo objetivo.
- Memoria total estimada: con Qwen4-35B-A3B en Q3_K_S y KV cache de 182,4 MiB a 2K, el conjunto cabe en los 96 GB de memoria unificada del equipo de referencia; a 944K la KV cache asciende a 8.199,8 MiB.
- GPU recomendadas: Radeon 890M iGPU (verificado); no se han publicado pruebas con A100, H100 o RTX 4090.
- Cabe en consumer GPU: sí, el drafter por sí solo cabe en cualquier GPU consumer; el modelo objetivo completo requiere cuantización agresiva (Q3_K_S o UD-IQ3_S) para caber en GPUs de gama alta.
- Opciones de despliegue: llama-server de ArifiLabs llama.cpp v1.2.7-b13157 o superior (Vulkan portable, Windows y Linux); requiere -dev Vulkan0 -ngl 999 -ngld 999 -np 1 -c 131072 -fa on.
- Latencia y throughput: ver tabla de benchmarks; pico de 80,38 tok/s a 2K y 25,42 tok/s a 944K en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF (Q8_0) | 358.857.216 | hasta 944K | 44,15 tok/s código a 2K (Radeon 890M) | Apache-2.0 | Hugging Face |
| Piggy12/Qwen4-35B-A3B-dmtp | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (safetensors) |
| Qwen/Qwen4-35B-A3B (modelo objetivo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros drafters D-MTP comparables en la información proporcionada.

## Limitaciones y advertencias

- El drafter no es un modelo autónomo: requiere cargarse junto a Qwen4-35B-A3B y un motor compatible (ArifiLabs llama.cpp v1.2.7-b13157 o superior).
- La tasa de aceptación del draft cae al 59,7% a 2K de contexto, lo que reduce la ganancia de la decodificación especulativa en contextos cortos.
- La aceleración depende del hardware: los benchmarks solo cubren la Radeon 890M; el rendimiento en otras GPU no está verificado.
- El uso de contextos de 944K exige 8.199,8 MiB de KV cache, lo que limita el despliegue a equipos con memoria unificada o VRAM abundante.
- No se dispone de información sobre sesgos, alucinaciones o cobertura idiomática del drafter; estas propiedades dependen del modelo objetivo Qwen4-35B-A3B.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución a los autores upstream (Piggy12 y Qwen).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La información sobre el pipeline y los idiomas soportados no está disponible en el Hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF
- Pesos upstream: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia: https://arxiv.org/abs/2611.37561
- Motor llama.cpp (releases): https://github.com/ArifiLabs/llama.cpp/releases
- Script de conversión: https://github.com/ArifiLabs/llama.cpp/blob/main/scripts/convert_dmtp_to_gguf.py
- Benchmarks interactivos: https://arifilabs.com/llama-cpp/
- Motor de voz complementario: https://github.com/ArifiLabs/llama-voice.cpp
- Más modelos GGUF de ArifiLabs: https://huggingface.co/ArifiLabs
