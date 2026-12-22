# LuminaryAnalytics/Kimi-K3.1-Pro-E8RM13-GGUF

## Resumen

Kimi-K3.1-Pro-E8RM13-GGUF es una cuantización extrema del modelo base moonshotai/Kimi-K3.1-Pro, publicada por el usuario LuminaryAnalytics. Se trata de un modelo de mezcla de expertos (MoE) de 2,78 billones de parámetros totales con 104,4 B de parámetros activos, distribuido en 93 capas con 896 expertos enrutados por capa. La cuantización reduce el peso original de 5,45 TB en BF16 (o 1,56 TB en MXFP4) hasta 599,66 GB, lo que permite ejecutar el modelo completo en un único sistema con GPU Blackwell o incluso en una configuración estricta de RTX 5090 de 32 GB con 128 GB de RAM.

La relevancia radica en la técnica empleada: un formato nativo de GGML denominado `GGML_TYPE_E8RM13` con 1,6875 bits por peso, basado en cuantización vectorial esférica de 8 dimensiones con precisión FP16 de 4 KB, un grupo de signos Reed-Muller `[8,5,2]` de 5 bits y RHT-256, combinado con el sistema GeoTier v10.0 de gestión de caché y descarga desde NVMe. El modelo se publica bajo licencia MIT y está pensado para uso conversacional y de generación de código mediante llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (93 capas, 896 expertos enrutados por capa) |
| Parámetros totales | 2.779.661.661.792 (aproximadamente 2,78 T) |
| Parámetros activos | 104,4 B |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGML_TYPE_E8RM13 (1,6875 bpw), sub-2-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (16 splits, cada uno ≤ 38,95 GB) |
| Tamaño del repositorio | 601,1 GB |
| Modelo base | moonshotai/Kimi-K3.1-Pro |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 93 capas y 896 expertos enrutados por capa, lo que da un total de 2,78 billones de parámetros, de los cuales 104,4 B se activan por token. La cuantización E8RM13 aplica una cuantización vectorial esférica de 8 dimensiones con precisión FP16 de 4 KB por grupo, un grupo de signos Reed-Muller `[8,5,2]` de 5 bits y una transformada RHT-256, logrando una tasa de 1,6875 bits por peso. El sistema GeoTier v10.0 gestiona la caché de expertos, la descarga desde NVMe con Direct I/O y la decodificación especulativa mediante un modelo draft (Kimi-K3.1-Pro-DSpark-Q4_0) con hasta 16 tokens candidatos.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación concreta del modelo base más allá de su arquitectura MoE. La cuantización sí introduce innovaciones destacables: el formato GGML_TYPE_E8RM13 es nativo de llama.cpp (fork GeoTier-E8G2), y el sistema de caché permite ejecutar el modelo completo con un presupuesto de VRAM muy reducido (31,2 GiB en RTX 5090) descargando expertos desde NVMe a 6,4 GB/s.

## Capacidades

- Generación de texto conversacional en inglés (el model card solo muestra ejemplos en inglés; no se confirman otros idiomas).
- Generación de código: los benchmarks del model card reportan Python limpio verificado en 6 turnos de codificación.
- Razonamiento multi-turno: soporta conversaciones de varios turnos con contexto gestionado por el servidor llama.cpp.
- Decodificación especulativa con modelo draft DSpark (hasta 16 tokens candidatos, precisión de draft del 78,8 % al 87,8 %).
- Gestión de caché de expertos MoE con políticas configurables (TargetMass, HotPin v2, CC p_cold, nucleus sampling).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Ejecución local de un modelo de 2,8 T en hardware de consumo: con una RTX 5090 de 32 GB y 128 GB de RAM, el modelo alcanza 9,37 tok/s en 6 turnos de codificación, lo que permite experimentar con un MoE de escala frontera sin infraestructura de centro de datos.
- Generación de código en estaciones de trabajo: el modelo produce Python limpio verificado en los 6 turnos de benchmark, con una tasa de edición pico de 13,385 tok/s en la configuración de 32 GB, adecuado para asistentes de código locales.
- Investigación en cuantización extrema: el formato E8RM13 a 1,6875 bpw sirve como referencia reproducible (código y paper públicos) para estudiar el impacto de la compresión sub-2-bit en modelos MoE de gran escala.
- Servidores de inferencia con presupuesto de VRAM limitado: la configuración `v10_rm13_5090cap_96g_tm60` demuestra que se puede servir el modelo con 31,2 GiB de VRAM y descarga desde NVMe, útil en entornos con GPUs de gama alta pero no de centro de datos.
- Evaluación de decodificación especulativa: el modelo draft DSpark y la configuración `--spec-draft-n-max 16` permiten medir aceleraciones de decodificación en MoE con caché en disco.
- Prototipado de agentes conversacionales multi-turno: el servidor llama.cpp expone una API compatible con endpoints y gestiona conversaciones de varios turnos, aunque no se documenta soporte de tool calling.
- Benchmarking de sistemas de caché MoE: las métricas de acierto de caché (T2 Hit del 47,5 % al 67,2 %) y de tráfico NVMe (0,551 a 2,105 GiB/token) permiten comparar políticas de caché en cargas reales.

## Benchmarks y rendimiento

Los únicos datos publicados son los benchmarks de inferencia en vivo del model card, con 6 turnos de codificación (368 tokens, Python limpio verificado en los 6 turnos):

| Configuración | VRAM pico | NVMe sincronizado (GiB/tok) | T2 Hit | AGG 6 turnos | Estado estable | Edición pico | Precisión draft |
|---|---|---|---|---|---|---|---|
| `v10_rm13_cc45_n8` | 89,1 GiB | 410,0 GiB (1,114) | 52,63 % | 10,027 tok/s | 9,423 tok/s | 14,850 tok/s | 78,8 % (327/415) |
| `v10_rm13_tm60_hpv2_n16` | 89,2 GiB | 415,8 GiB (1,130) | 51,45 % | 15,086 tok/s | 20,763 tok/s | 20,489 tok/s | 87,5 % (336/384) |
| `v10_rm13_cc35_hpv2_n16` | 89,3 GiB | 202,9 GiB (0,551) | 67,19 % | 14,554 tok/s | 19,946 tok/s | 19,927 tok/s | 87,8 % (337/384) |
| `v10_rm13_5090cap_96g_tm60` | 31,2 GiB | 774,8 GiB (2,105) | 47,52 % | 9,370 tok/s | 13,206 tok/s | 13,385 tok/s | 85,2 % (335/393) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 89,1 a 89,3 GiB en configuraciones con GPU Blackwell; 31,2 GiB en la configuración estricta para RTX 5090 de 32 GB con 128 GB de RAM.
- GPU recomendadas: Blackwell (configuraciones de 89 GiB), RTX 5090 de 32 GB (configuración `5090cap`); el script de compilación soporta CUDA y Metal (Apple Silicon).
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con 128 GB de RAM del sistema, a 9,37 tok/s en 6 turnos.
- Opciones de despliegue: llama.cpp (fork GeoTier-E8G2 con `llama-server`), compilación con `./build_llama_cpp_e8g2.sh --cuda` o `--metal`.
- Almacenamiento: el modelo ocupa 599,66 GB en 16 splits de hasta 38,95 GB; se recomienda NVMe local (6,4 GB/s en los benchmarks).
- Latencia y throughput: 9,37 a 15,086 tok/s agregados en 6 turnos según configuración; estado estable de 9,423 a 20,763 tok/s; edición pico de 13,385 a 20,489 tok/s.
- Variables de entorno relevantes: `LLAMA_MOE_CACHE_DIRECT_IO=1`, `LLAMA_MOE_TARGET_MASS`, `LLAMA_MOE_NUCLEUS_P`, `LLAMA_MOE_P_VRAM`, `LLAMA_MOE_P_RAM`, `LLAMA_MOE_P_SHARED`, `LLAMA_MOE_RAM_CACHE_MIB`, `LLAMA_MOE_RAM_CACHE_POLICY`.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kimi-K3.1-Pro-E8RM13-GGUF | 2,78 T | 104,4 B | No disponible | E8RM13 (1,6875 bpw) | MIT | Hugging Face (601,1 GB) |
| moonshotai/Kimi-K3.1-Pro (base) | 2,78 T | 104,4 B | No disponible | BF16 (5,45 TB) / MXFP4 (1,56 TB) | No disponible | Hugging Face |
| Kimi-K3.1-Pro-DSpark-Q4_0 | No disponible | No disponible | No disponible | Q4_0 | No disponible | Referenciado como draft en el model card |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad o de alucinación; el único benchmark disponible es de velocidad de inferencia y verificación de Python en 6 turnos.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible y los idiomas soportados no se especifican; los ejemplos del model card están en inglés.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; sin embargo, la licencia del modelo base moonshotai/Kimi-K3.1-Pro no se detalla en la información disponible y conviene verificarla antes de uso comercial.
- Caveat de producción: el modelo requiere un fork específico de llama.cpp (GeoTier-E8G2) con soporte para `GGML_TYPE_E8RM13`; no funciona con llama.cpp estándar ni con vLLM, TGI u Ollama según la información disponible.
- El rendimiento depende críticamente del almacenamiento NVMe (6,4 GB/s en los benchmarks) y de la política de caché; con almacenamiento más lento el throughput caerá.
- El modelo ocupa 601,1 GB en disco y requiere al menos 128 GB de RAM del sistema en la configuración de 32 GB de VRAM.
- La cuantización a 1,6875 bpw puede degradar la calidad respecto al modelo base; no se han publicado métricas de calidad comparativas.
- El repositorio tiene 333 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- No se documenta soporte de tool calling, function calling, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/Kimi-K3.1-Pro-E8RM13-GGUF
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Código, kernels y build: https://github.com/Luminary-Analytics/GeoTier-E8G2
- Paper técnico (Zenodo): https://doi.org/10.5281/zenodo.25259531
