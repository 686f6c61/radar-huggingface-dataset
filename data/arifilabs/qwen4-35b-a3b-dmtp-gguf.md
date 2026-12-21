# ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF

## Resumen

ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF es un repositorio de conversiones GGUF de un drafter de decodificación especulativa denominado D-MTP (Diffusion Multi-Token Prediction), construido sobre el modelo base Qwen4-35B-A3B (358.857.216 parámetros según los metadatos del Hub) y publicado por ArifiLabs. No se trata de un modelo generativo completo, sino de un componente auxiliar que predice múltiples tokens por paso para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B en llama.cpp.

La relevancia del repositorio es de infraestructura: ofrece builds listos para usar (Q8_0 de 375,5 MiB y F16 de 695,3 MiB) destinados a ejecución portable con `ggml-vulkan` en mini-PC y portátiles con iGPU integrada, con soporte de contextos que van de 2K a ~1M tokens mediante el modo `--qsa-photon`. El repositorio incluye un script de conversión reproducible sin dependencias de PyTorch y benchmarks medidos de extremo a extremo sobre una Radeon 890M.

La licencia de los pesos upstream es Apache-2.0, mientras que las herramientas propias de ArifiLabs (kernels Vulkan/CPU, conversores, recetas de cuantización y documentación) se publican bajo MITNC-1.0, una variante de MIT con restricción adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GGUF con arquitectura `LLM_ARCH_DFLASH`; drafter D-MTP (Diffusion Multi-Token Prediction) con hyper-conexiones GatedResidual de Qwen4 (`hc_count=4`, `hc_low_rank=256`) |
| Parametros totales | 358.857.216 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 2K a ~1M tokens en las pruebas publicadas (2K, 32K, 64K, 128K, 472K, 944K) |
| Tipos de cuantizacion | Q8_0 y F16 (únicos ficheros publicados en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos upstream); MITNC-1.0 para el motor, conversores y documentación de ArifiLabs |
| Formato de pesos | GGUF (`dmtp-Qwen4-35B-A3B-Q8_0.gguf`, `dmtp-Qwen4-35B-A3B-F16.gguf`) |

Otros datos del repositorio: tamaño total del repo 1,1 GB, 455 descargas, 1 like, creado el 2026-12-15 y actualizado el 2026-12-20. Modelos base declarados: Qwen/Qwen4-35B-A3B y Piggy12/Qwen4-35B-A3B-dmtp.

## Arquitectura y entrenamiento

El drafter emplea una arquitectura de predicción multi-token por difusión (D-MTP) convertida a la arquitectura GGUF `LLM_ARCH_DFLASH`. La conversión aplica varias transformaciones de grafo: hyper-conexiones GatedResidual de Qwen4 con `hc_count=4` y `hc_low_rank=256`, gammas centradas en cero plegadas con `+1.0`, fusión de los pesos `hc_{attn,ffn}_down_inject` (lo que elimina 10 matmuls por bloque), convoluciones agrupadas nativas, un selector de candidatos top-16 de rango 256 y `mask_token_id=248280`. El resultado es un GGUF con verificación especulativa bit-exacta según el autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO para el drafter. El repositorio referencia el paper arXiv:2611.37561 como descripción del método. La conversión se realiza con `scripts/convert_dmtp_to_gguf.py`, escrito en Python puro con NumPy y `gguf-py`, sin dependencia de PyTorch, a partir de los safetensors Apache-2.0 de Piggy12/Qwen4-35B-A3B-dmtp.

## Capacidades

- Predicción multi-token especulativa para acelerar la decodificación del modelo objetivo Qwen4-35B-A3B en llama.cpp.
- Verificación especulativa bit-exacta: el autor reporta coincidencia exacta de hash SHA en modo 2K (`8361d0d35a107604`).
- Funcionamiento como modelo borrador (`-md`) emparejado con cuantizaciones del modelo objetivo, como Qwen4-35B-A3B-dondon-Q3_K_S o Unsloth UD-IQ3_S.
- Soporte de contextos largos con `--kv-tail 256` y, para prefill más rápido en rangos de 256K a 1M, con `--qsa-photon --qsa-photon-topk 512`.
- Ejecución portable sobre Vulkan, orientada a iGPU integradas (Radeon 890M) y memoria unificada DDR5.
- No es un modelo conversacional por sí mismo: no genera respuestas de forma autónoma, sino que asiste al modelo objetivo. El repositorio está etiquetado como `conversational` y `endpoints_compatible` en el Hub, pero las capacidades de diálogo, tool calling, agentes o multilingüismo corresponden al modelo objetivo Qwen4-35B-A3B, no al drafter.

## Casos de uso

- Aceleración de inferencia local en mini-PC y portátiles con iGPU: el drafter se carga con `-md` junto al modelo objetivo y reduce el coste por token en decodificación; en las pruebas del autor se alcanzan 44,15 tok/s en código y 38,12 tok/s en chat a 2K de contexto sobre una Radeon 890M.
- Despliegue de contexto largo (128K-1M) en hardware sin GPU dedicada: con `--qsa-photon --qsa-photon-topk 512` el autor reporta 45,62 tok/s a 128K, 33,91 tok/s a 472K y 25,42 tok/s a 944K, con una caché KV de 8.199,8 MiB en el caso de ~1M.
- Servidores de inferencia con `llama-server` y API HTTP: el repositorio está etiquetado como `endpoints_compatible` y el quickstart usa `llama-server` sin variables de entorno manuales, lo que facilita integrarlo en servicios internos de generación de texto.
- Reproducción y auditoría de pipelines de cuantización: el script de conversión y los hashes SHA-256 publicados permiten reconstruir los GGUF desde los safetensors originales y verificar la integridad de las descargas.
- Experimentación con decodificación especulativa: útil para investigadores que quieran medir tasas de aceptación del drafter (el autor reporta 59,7% a 2K, 100,0% a 32K y 89,5-91,9% en contextos de 64K a 944K) y comparar configuraciones de `--kv-tail` y `--qsa-photon`.
- Evaluación de motores alternativos de llama.cpp: el repo sirve como banco de pruebas para kernels Vulkan/CPU propios (MITNC-1.0) frente al upstream `ggml-org/llama.cpp`.
- Integración en entornos con memoria unificada: al ser un drafter de ~375 MiB en Q8_0, el sobrecoste de memoria es reducido frente a los varios GiB del modelo objetivo cuantizado a Q3_K_S.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos de extremo a extremo con `llama-server` (temperatura 0, seed 42, sin variables de entorno manuales) en un Minisforum AI X1 Pro (Ryzen AI 9 HX 370, Radeon 890M iGPU, 96 GB DDR5-5600, Vulkan portable) emparejado con Qwen4-35B-A3B-dondon-Q3_K_S.gguf:

| Contexto | Decode (tok/s) | Pico 2K (tok/s) | Prefill (tok/s) | Aceptación del drafter | Caché KV | Calidad / recall |
|---|---:|---:|---:|---:|---:|---|
| 2K (v1.2.7) | 44,15 código / 38,12 chat | 80,38 | 615,7 | 59,7% | 182,4 MiB | Hash SHA bit-exacto (`8361d0d35a107604`) |
| 32K | 37,68 | 37,68 | 598,7 | 100,0% | 412,0 MiB | 5/5 + 7747 recall exacto |
| 64K (PHOTON-512) | 49,73 | 49,73 | 651,4 | 89,5% | 718,1 MiB | 5/5 + 7747 recall exacto |
| 128K (v1.2.7) | 45,62 | 45,62 | 653,2 | 91,9% | 1.330,3 MiB | 5/5 + 7747 recall exacto |
| 472K (PHOTON-512) | 33,91 | 33,91 | 598,7 | 91,9% | 4.448,8 MiB | 5/5 + 7747 recall exacto |
| 944K (~1M, PHOTON-512) | 25,42 | 25,42 | 547,9 | 89,5% | 8.199,8 MiB | 5/5 + 7747 recall exacto |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden rendimiento de inferencia y tasa de aceptación del drafter, no calidad del modelo objetivo.

## Requisitos de hardware

- VRAM/espacio para el drafter: 375,5 MiB en Q8_0 y 695,3 MiB en F16, según los tamaños de fichero publicados.
- Memoria total necesaria: la del modelo objetivo Qwen4-35B-A3B cuantizado (por ejemplo Q3_K_S) más el drafter más la caché KV, que va de 182,4 MiB a 2K hasta 8.199,8 MiB a ~1M de contexto.
- GPU recomendadas: el autor valida sobre Radeon 890M (iGPU, Vulkan portable) con memoria unificada DDR5-5600. No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en iGPU integradas con memoria unificada; el drafter por sí solo ocupa menos de 1 GiB. La viabilidad depende del modelo objetivo y del contexto elegido.
- Opciones de despliegue: `llama-server` y binarios de ArifiLabs `llama.cpp` `v1.2.7-b13157` o superior (Windows y Linux con Vulkan). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: ver la tabla de benchmarks; el pico de decodificación reportado es 80,38 tok/s a 2K y el prefill máximo 653,2 tok/s a 128K.
- Flags relevantes de despliegue: `--lazy-mode on --kv-tail 256`, `-dev Vulkan0 -ngl 999 -ngld 999 -np 1 -c 131072 -fa on`, y opcionalmente `--qsa-photon --qsa-photon-topk 512` para contextos de 256K a 1M.

## Comparativa con modelos similares

No se dispone de información sobre otros drafters de decodificación especulativa comparables en la documentación proporcionada. La comparación se limita a los dos formatos del propio repositorio y a los modelos base referenciados.

| Modelo / fichero | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dmtp-Qwen4-35B-A3B-Q8_0.gguf | Drafter D-MTP cuantizado | 358.857.216 | 2K-1M (con el objetivo) | 44,15 tok/s decodificación a 2K en Radeon 890M | Apache-2.0 (pesos) / MITNC-1.0 (motor) | Hugging Face, 375,5 MiB |
| dmtp-Qwen4-35B-A3B-F16.gguf | Drafter D-MTP sin cuantizar | 358.857.216 | 2K-1M (con el objetivo) | no disponible | Apache-2.0 (pesos) / MITNC-1.0 (motor) | Hugging Face, 695,3 MiB |
| Piggy12/Qwen4-35B-A3B-dmtp | Pesos upstream en safetensors | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo objetivo | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- El drafter no es un modelo autónomo: requiere cargarse junto a Qwen4-35B-A3B en una versión concreta de llama.cpp; no produce respuestas por sí solo.
- Dependencia de un fork: el quickstart exige ArifiLabs `llama.cpp` `v1.2.7-b13157` o superior; no se garantiza compatibilidad con el upstream `ggml-org/llama.cpp`.
- La tasa de aceptación del drafter cae al 59,7% en contexto de 2K frente al 89,5-100% en contextos largos, por lo que la aceleración es menor en prompts cortos.
- Los benchmarks publicados corresponden a un único equipo (Minisforum AI X1 Pro con Radeon 890M) y a una única cuantización del modelo objetivo (Q3_K_S); no hay datos en GPU dedicadas ni en otras configuraciones.
- El consumo de caché KV crece de forma marcada con el contexto: 8.199,8 MiB a ~1M, lo que puede exceder la memoria disponible en equipos pequeños.
- Licencia del motor y conversores: MITNC-1.0 (MIT con restricción adicional, "No Claude"); conviene revisar sus términos antes de uso comercial de las herramientas de ArifiLabs. Los pesos upstream mantienen Apache-2.0.
- No se dispone de información sobre sesgos, riesgos de alucinación ni idiomas soportados; esas propiedades dependen del modelo objetivo Qwen4-35B-A3B y no están documentadas en este repositorio.
- El repositorio tiene un volumen de uso bajo (455 descargas, 1 like) y fue creado en diciembre de 2026; la validación comunitaria es limitada.
- La información sobre el método remite a un paper (arXiv:2611.37561) cuyos detalles no se incluyen en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF
- Pesos upstream del drafter: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper: https://arxiv.org/abs/2611.37561
- Motor llama.cpp de ArifiLabs (releases): https://github.com/ArifiLabs/llama.cpp/releases
- Script de conversión: https://github.com/ArifiLabs/llama.cpp/blob/main/scripts/convert_dmtp_to_gguf.py
- Licencia del motor: https://github.com/ArifiLabs/llama.cpp/blob/main/LICENSE
- Benchmarks interactivos: https://arifilabs.com/llama-cpp/
- Motor de voz complementario: https://github.com/ArifiLabs/llama-voice.cpp
- Más modelos GGUF de ArifiLabs: https://huggingface.co/ArifiLabs
