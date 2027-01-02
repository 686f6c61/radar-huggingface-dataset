# FujitsuPolycom/NemoChonk-Flash-422B-BVT4-FLARE

## Resumen

NemoChonk-Flash-422B-BVT4-FLARE es una distribución cuantizada y empaquetada para inferencia en dos GPU del modelo multimodal NemoChonk-Flash-422B-A24B-Preview, desarrollado por Mistral y publicado bajo su licencia de ecosistema abierto. El paquete lo prepara y firma FujitsuPolycom y se apoya en el runtime HyperFlare (CLI `flare` v0.8.0 o superior) para ejecutar pesos cuantizados BVT v4 en formato híbrido E4M3 de 2,75 bits por peso, con `0` pasos de QAD (post-entrenamiento puro).

El modelo combina texto y visión (torre Pixtral), es un MoE con 422.000 millones de parámetros totales y 24.000 millones activos, y añade un cabezal de decodificación especulativa MTP-5 en NVFP4 para acelerar la generación. Su relevancia práctica ahora es que demuestra inferencia multimodal de un MoE de 422B en hardware de estación de trabajo Blackwell (2× RTX PRO 6000 de 96 GB) o en dos DGX Spark de 128 GB, sin parches del runtime, con caché KV en VRAM de 1,65–2,52 millones de tokens y prefill de 10.977 tok/s en `@gb202`.

El repositorio ocupa 344,5 GB; la descarga por nodo ocupa unos 156,2 GiB en `@gb202` y unos 163,8 GiB en `@gb10`. El modelo se distribuye con pipeline `image-text-to-text` y librería `flare`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (torre de visión Pixtral más modelo de lenguaje MoE), con decodificación especulativa MTP |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | No disponible de forma explícita en la documentación; la caché KV verificada cubre 2,52M tokens en `@gb202` y 1,65–1,81M en `@gb10` a concurrencia 16/32 |
| Tipos de cuantizacion | BVT v4 `hyb_n32k64` / `hash_msb_d2`, 2,75 bpw, híbrido E4M3 (`hyb-e4m3`), PTQ puro (0 QAD); MXFP8 denso/GDP/LM-head y NVFP4 en el cabezal MTP-5 |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (`license: other`) |
| Formato de pesos | Pesos nativos del runtime HyperFlare `flare` (`library_name: flare`), repositorio de 344,5 GB con ramas `@gb202` y `@gb10` |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un MoE de 422B totales con 24B activos, multimodal con torre de visión Pixtral y cabezal de predicción multi-token (MTP). Esta variante parte de la cuantización `eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw` (BVT v4, esquema `hyb_n32k64` / `hash_msb_d2`, 2,75 bpw, PTQ sin QAD) y la empaqueta como "cores" de HyperFlare para ejecución tensor-parallel con `TP=2`.

La configuración verificada en `@gb202` (2× RTX PRO 6000, SM120) usa `TP=2`, `DCP=2`, concurrencia 16, chunk de 4K y visión en 2 vías; en `@gb10` (2× DGX Spark, SM121) usa `TP=2`, `DCP=1`, concurrencia 32, chunk de 8K, visión en 4 vías y NVFP4 dual. Ambas ramas integran kernels de prefill `M96/M192` sin *spills* de registros en todos los cubin de MoE, caché KV íntegramente en VRAM y decodificación especulativa con cabezal MTP-5 en NVFP4 (con `--mtp-adaptive-verification`). No se publican detalles sobre el corpus de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento en un MoE de 422B con 24B activos.
- Comprensión de imagen combinada con texto (pipeline `image-text-to-text`, torre de visión Pixtral).
- Decodificación especulativa integrada mediante cabezal MTP-5 en NVFP4, con verificación adaptativa.
- Procesamiento de contextos muy largos: caché KV en VRAM de hasta 2,52M tokens en `@gb202` y 1,65–1,81M en `@gb10`, con un recall de 100 % en la prueba NIAH en frío.
- Concurrencia por lotes con planificación `balanced` y hasta 16 peticiones (`@gb202`) o 32 (`@gb10`).
- Despliegue tensor-parallel `TP=2` sobre dos GPU con comunicación PCIe P2P o RoCEv2.
- Soporte de tool calling, agentes, visión en audio o modo "thinking": no disponible en la documentación.

## Casos de uso

- Documentos largos con evidencia visual: análisis de contratos, informes o expedientes con tablas escaneadas e imagen adjunta, aprovechando la ventana KV de millones de tokens y la torre Pixtral para referenciar páginas concretas.
- Asistentes técnicos sobre repositorio y documentación extensa: resúmenes, búsqueda y razonamiento sobre manuales de más de un millón de tokens en `@gb202`, con prefill de 128K a 10.682 tok/s para respuestas conversacionales rápidas tras la carga inicial.
- Revisión de calidad visual en pipelines de fabricación o inspección: clasificación y descripción de imágenes con texto asociado, ejecutada en dos GPU locales para no enviar datos industriales a la nube.
- Backend de chat multimodal en intranet: hasta 16 (o 32 en Spark) conversaciones simultáneas con 1.388 tok/s agregados en `@gb202`, adecuado para equipos internos con carga moderada.
- Procesamiento por lotes de capturas y pantallazos para soporte de software: generación de descripciones estructuradas y diagnóstico de errores a partir de imagen y log, aprovechando la rama JSON con 383,5 tok/s en decodificación individual.
- Evaluación e investigación de cuantización: banco de pruebas reproducible con `flare run` para medir impacto de BVT v4 a 2,75 bpw y del MTP-5 frente al modelo base, usando las métricas publicadas de `lil-bench`.
- Prototipado en clúster mini: despliegue en dos DGX Spark con enlace RoCEv2 de 200 GbE y concurrencia 32, para pruebas de concepto multimodales sin servidores de centro de datos.

## Benchmarks y rendimiento

Las cifras publicadas corresponden a rendimiento de inferencia del paquete, no a benchmarks de calidad tipo MMLU o HumanEval, que no aparecen en la documentación disponible.

| Metrica | `@gb202` (2× RTX PRO 6000) | `@gb10` (2× DGX Spark) |
|---|---:|---:|
| Prefill 32K | 10.977 tok/s (TTFT 2,985 s) | 2.608 tok/s |
| Prefill 128K | 10.682 tok/s (TTFT 12,27 s) | 2.549 tok/s |
| Decode `C=1`, MTP-5 | 383,5 JSON / 233,3 prosa / 218,9 `lil-bench` | 64,3 JSON / 47,7 Python / 42,3–45,0 `lil-bench` |
| Decode `C=16`, `lil-bench` | 1.388,3 tok/s (1.484,1 greedy) | 230,1 tok/s a 64K |
| Decode `C=32`, MTP-2 | no disponible | 238,28 tok/s |
| Contexto 0 / 64K / 128K (C=1) | 218,9 / 209,1 / 208,6 | no disponible |
| Contexto 0 / 64K / 128K (C=16) | 1.388,3 / 1.331,9 / 1.281,1 | no disponible |
| Arranque en frío | 28,1–28,7 s | 18,9–19,8 s en caliente |
| Tejido | `p2pmark` 56,4 GB/s 1:1, 111,1 GB/s all-to-all, latencia 0,95 µs | no disponible |
| Memoria cargada por GPU | 82,72 GiB, KV 2,52M tokens | 87,30 GiB, KV 1,65–1,81M tokens |

## Requisitos de hardware

- VRAM: el paquete exige dos aceleradores compatibles; el modelo cargado ocupa 82,72 GiB por GPU en `@gb202` y 87,30 GiB por GPU en `@gb10`, con caché KV adicional en VRAM regulada por `--kv-cache-limit memory` y margen de memoria fijado con `--memory-limit`.
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120, `gb202`, PCIe P2P) o 2× NVIDIA DGX Spark de 128 GB (SM121, `gb10`, ConnectX-7 RoCEv2).
- GPU de consumo: no es viable en tarjetas de consumo con 24 GB o menos; el paquete solo está verificado para las dos configuraciones anteriores.
- Almacenamiento: SSD NVMe local con 156,2 GiB (`@gb202`) o 163,8 GiB (`@gb10`); el autor recomienda evitar recursos de red o imágenes loopback.
- Despliegue: CLI `flare` v0.8.0 o superior con HyperFlare, sin parches; se lanza con `flare run FujitsuPolycom/NemoChonk-Flash-422B-BVT4-FLARE` y la rama de hardware se selecciona automáticamente. Se verifican claves firmadas con `--publisher-keys publisher.json`.
- Latencia y rendimiento: TTFT de 2,985 s para 32K y 12,27 s para 128K en `@gb202`; arranque en frío de 28 s en `@gb202` y 19 s en caliente en `@gb10`; throughput agregado de hasta 1.388 tok/s (`@gb202`) y 238 tok/s (`@gb10`). Los resultados se midieron en NVMe local con 0 kB de swap y 0 *spills* de registros.
- Otras opciones de runtime (llama.cpp, vLLM, Ollama, TGI): no disponible; el formato de pesos no es GGUF ni safetensors estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto / KV | Licencia | Hardware |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-BVT4-FLARE (este) | 422B | 24B | Hasta 2,52M KV (VRAM) | Mistral 5 ecosystem open weight | 2× RTX PRO 6000 o 2× DGX Spark, `flare` v0.8+ |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (base) | 422B | 24B | no disponible | Mistral 5 ecosystem open weight | no disponible; pesos sin cuantizar |
| `eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw` | 422B | 24B | no disponible | Mistral 5 ecosystem open weight | no disponible; cuantización BVT v4 sin empaquetado HyperFlare |
| Otros MoE multimodal de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere hardware muy específico: solo están verificadas 2× RTX PRO 6000 Blackwell SM120 y 2× DGX Spark SM121; no se documenta compatibilidad con Ampere, Ada u Hopper.
- Dependencia fuerte de HyperFlare (`flare` v0.8.0+): no hay pesos en safetensors ni GGUF, por lo que la portabilidad a vLLM, llama.cpp u Ollama no está soportada.
- Licencia `mistral-5-ecosystem-open-weight-license` (`license: other`): conviene revisar el archivo `LICENSE.md` antes de uso comercial o redistribución; no es una licencia Apache ni MIT.
- Idiomas soportados no declarados: no hay garantía explícita de calidad en castellano ni de cobertura multilingüe.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K): las cifras publicadas miden velocidad y capacidad de contexto, no precisión.
- Cuantización agresiva de 2,75 bpw en PTQ puro sin QAD: se espera degradación frente al modelo base, aunque el autor no publica la delta de calidad.
- La afirmación de 100 % de recall en NIAH en frío procede de la autoevaluación del autor y no de una reproducción independiente.
- Las cifras de rendimiento se obtuvieron con NVMe local, 0 kB de swap y sin compartición de red: entornos con almacenamiento remoto pueden degradarse.
- El paquete está firmado por `FujitsuPolycom` y requiere `publisher.json`; los mecanismos de verificación de firma deben configurarse correctamente en producción.
- Fecha y disponibilidad: el repositorio se creó el 29 de diciembre de 2026 y tiene 265 descargas y 2 "likes", por lo que es muy reciente y con poca validación comunitaria.
- Riesgo de alucinación no cuantificado en la documentación; en tareas de visión o documentos largos habrá que añadir comprobaciones y citas de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FujitsuPolycom/NemoChonk-Flash-422B-BVT4-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantización de origen: https://huggingface.co/eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw
- Runtime HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Bench `lil-bench` `@gb202`: https://flare.local-inference-lab.ai/bench/runs/W_L_EosERbHF
- Bench `lil-bench` `@gb10`: https://flare.local-inference-lab.ai/bench/runs/0C69EHNQD-N1
- Licencia: archivo `LICENSE.md` en el repositorio de Hugging Face
