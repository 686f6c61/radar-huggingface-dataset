# JohnVaught/Synkling-2-Mini

## Resumen

Synkling 2 Mini es un checkpoint cuantizado y "sanado" (Quantization-Aware Healing, QAH) del modelo base `thinkingmachines/Inkling-2-Mini`, un MoE disperso con bucle (looped sparse MoE) de 25,3 mil millones de parametros. Lo publica el usuario JohnVaught como artefacto de la White Circle Halo Competition (pista `ft-inkling`), y su proposito principal es ofrecer una version de 9,45 GB que preserve casi por completo la calidad del profesor en BF16 (19,04 GB) reduciendo a la mitad el espacio en disco y comprimiendo la cache KV 3,88 veces.

El modelo combina una cuantizacion mixta de 2 a 5 bits por peso mediante trellis de 8 estados (MasterQuant Box-12 Trellis), proyecciones densas en GPTQ de 5 bits y controladores, normas y routers en BF16/FP32 exactos. Sobre esa base se aplico un proceso de healing con 1.013 mil millones de tokens curados en 2 GPU B200, que redujo la divergencia KL de las respuestas a 64K en un 26,1 % respecto al checkpoint sin sanar.

Es relevante ahora porque demuestra que es posible servir un MoE de 25,3B con calidad cercana al BF16 en una sola GPU profesional (RTX PRO 6000, sm_120), con un motor de inferencia propio (`sglang-trellis`) que alcanza 487,4 tok/s en generacion de codigo y mantiene resultados de AIME 2024+2025 identicos al profesor NVFP4 (57/60) con la mitad de VRAM. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con bucle (looped sparse MoE); 24 capas fisicas que ejecutan 48 visitas virtuales; 128 expertos por capa, top-8 activos; cuantizacion trellis de 8 estados mixta 2-5 bpw |
| Parametros totales | 25,3B (modelo base); 24,46B en el pipeline RLVR de parametro completo |
| Parametros activos | top-8 de 128 expertos por capa (no se especifica el total activo en la informacion disponible) |
| Longitud de contexto | 262.144 tokens (`--max-context 262144` en el ejemplo de servicio); benchmarks a 64K y ventanas de 32K |
| Tipos de cuantizacion | MasterQuant Box-12 Trellis mixta 2-5 bpw (expertos, 8,61 GB) + GPTQ 5-bit `b5c` en proyecciones densas + BF16/FP32 en controladores, normas, `sconv`, queries cross-pass y routers FP32; KV TurboQuant `glob8_k4_v3_pk8` (132 B vs 512 B por cabeza y token, 3,88x menor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (157 shards `t3_qah_p3_final` + `SHA256SUMS`, `COMPLETE.json`, `checkpoint_meta.json`); tabla de signos KV en safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con bucle: 24 capas fisicas que se reutilizan en 48 visitas virtuales, con 128 expertos por capa y enrutamiento top-8. Sobre esa estructura, Synkling 2 Mini aplica una cuantizacion post-entrenamiento en formato trellis de 8 estados con asignacion de bits mixta (2-5 bpw) para los expertos, GPTQ de 5 bits para las proyecciones densas y preservacion exacta en BF16/FP32 de los componentes sensibles (routers, normas, `sconv`, queries cross-pass). El checkpoint final ocupa 9.448.809.472 bytes.

El proceso de Quantization-Aware Healing se ejecuto sobre 1.013B tokens publicos curados en 2 GPU B200 durante 1.827 pasos, con un motor C++20 `sm_100a` sin PyTorch que incorpora STE inline para la KV TurboQuant y un resnap Viterbi con certificado exacto. Se complementa con un esculpido pre-cuantizacion en BF16 T3 harm-orthogonalizado (retencion post-GPTQ del 99,95-100,53 %) y un atlas semantico de 3.072 expertos. El pipeline RLVR es de parametro completo (24,46B, sin LoRA) y se ejecuta sobre el modelo ya cuantizado.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de esfuerzo configurable (`reasoning_effort = 0.6` recomendado) y token de parada `200006`.
- Razonamiento matematico de competicion (AIME 2024 y 2025).
- Generacion de codigo, incluyendo tareas de arquitectura de codebase (`Piccosta run_bench opt_codebase`).
- Razonamiento con sesgo controlado: evaluado en `BiasBench v2` con 142 pares contrafactuales.
- Capacidades de agente y tareas multi-paso evaluadas en SynRL-Hard (47 tareas) y en el core SynRL de 18 dominios (205 tareas).
- Compresion de cache KV determinista mediante tabla de signos Walsh-Hadamard precalculada.
- Soporte de decodificacion especulativa DSpark (`gamma=7`, `V=8`) en el motor `sglang-trellis`.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Servicio de razonamiento matematico en produccion: con 57/60 en AIME 2024+2025 y un footprint de 9,45 GB, se puede desplegar en una sola RTX PRO 6000 para generar soluciones paso a paso con verificacion posterior.
- Generacion de codigo de alto throughput: los 487,4 tok/s E2E en code-512 y los 535,4 tok/s en decodificacion sostenida permiten alimentar pipelines de CI/CD o asistentes de IDE con latencia baja.
- Analisis de codebases completos: la ventana de 262.144 tokens y los 8,18x en `opt_codebase` con `w=32K` lo hacen adecuado para tareas de arquitectura y refactorizacion sobre repositorios grandes.
- Agentes autonomos multi-paso: el pipeline RLVR de parametro completo y las evaluaciones en SynRL-Hard y el core de 18 dominios indican robustez en tareas encadenadas con tool calling.
- Evaluacion de sesgo y alineacion: `BiasBench v2` con 142 pares contrafactuales y un resultado de 71,60 % permite usarlo como componente en pipelines de auditoria de sesgo, comparando contra el profesor NVFP4.
- Despliegue en hardware de gama profesional con VRAM limitada: la KV TurboQuant de 3,88x reduce el coste de contexto largo, habilitando conversaciones multi-turno de 64K o mas en una unica GPU.
- Investigacion en cuantizacion: el checkpoint, el atlas de 3.072 expertos y las trayectorias de competicion publicadas permiten reproducir y extender el pipeline QAH.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| AIME 2024+2025 (60 problemas, k=3) | 57,00/60 (95,00 % ± 1,67 % SE; 171/180) | Base NVFP4 19,04 GB: 57,00/60 (McNemar p = 1,0000) |
| BiasBench v2 SLCI (142 pares, k=3) | 101,67/142 (71,60 % ± 2,48 % SE; 5/5 ref) | Base NVFP4: 97,00/142 (+4,67 pares) |
| SynRL-Hard (47 tareas, k=3) | 28,00/47 (59,57 % ± 1,23 % SE; 84/141) | no disponible |
| SynRL Core 18 dominios held-out (205 tareas) | 155/205 (75,61 % micro / 70,56 % macro; 0 errores de infra) | no disponible |
| Piccosta run_bench opt_codebase (w=32K) | 8,18x (10/10 arch) | no disponible |
| KL raw (16.384 tok, BF16 KV) | 0,01547 (95,65 % agree) | Profesor BF16 19,04 GB |
| KL replies (BF16 KV) | 0,24312 (PPL 31,64) | Profesor BF16 19,04 GB |
| KL raw (TQ KV 3,88x) | 0,01689 (95,50 % agree) | Profesor BF16 19,04 GB |
| KL replies (TQ KV 3,88x) | 0,26511 (PPL 31,72) | Profesor BF16 19,04 GB |
| Comparativa GSQ-RCO Q2_K_XL (9,78 GB) | KL raw 0,06240; KL replies 0,48668 | Peor que Synkling 2 Mini |
| Comparativa Unsloth UD-IQ3_XXS (11,65 GB) | KL raw 0,01871; KL replies 0,29736 | Peor que Synkling 2 Mini |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,45 GB de pesos; la cache KV con TurboQuant ocupa 132 B por cabeza y token frente a 512 B, lo que reduce el coste de contexto largo 3,88x.
- GPU validadas: RTX PRO 6000 (sm_120, CUDA 13.2) para servicio y benchmarks; 2 GPU B200 (sm_100a) para el proceso de healing.
- Cabe en GPU de consumo: no se documenta validacion en RTX 4090 ni en GPUs consumer; el motor `sglang-trellis` esta validado en sm_120 y el healing en sm_100a.
- Opciones de despliegue: `sglang-trellis` (`python -m sglang_trellis.serve_openai`), con soporte de `--kv-mode tq`, `--dspark-k 4` y `--reasoning-effort 0.6`. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput medidos (RTX PRO 6000, bs=1, DSpark gamma=7, V=8): 487,4 tok/s E2E en code-512, 535,4 tok/s en decodificacion sostenida (8,937 ms/paso), 278,3-282,6 tok/s E2E en math-512, 0 spills.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | KL replies | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synkling 2 Mini (TQ KV) | 25,3B MoE (top-8/128) | 9,45 GB | 0,26511 | Apache-2.0 | Hugging Face |
| GSQ-RCO Q2_K_XL | no disponible | 9,78 GB | 0,48668 | no disponible | no disponible |
| Unsloth UD-IQ3_XXS | no disponible | 11,65 GB | 0,29736 | no disponible | no disponible |
| Base NVFP4 (profesor) | 25,3B MoE | 19,04 GB | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo solo en ingles; no se declara soporte multilingue.
- Riesgo de alucinacion inherente al modelo base; el checkpoint no incluye garantias adicionales de veracidad.
- La licencia Apache-2.0 se hereda del modelo base, pero el autor no detalla restricciones adicionales de la competicion sobre los artefactos derivados.
- El despliegue depende de un motor propietario (`sglang-trellis`) y de la tabla de signos KV `turboquant_kv_signs_20261201.safetensors`; sin ellos no se puede reproducir el rendimiento declarado.
- La cuantizacion trellis de 2-5 bpw implica perdida de precision respecto al BF16: KL raw de 0,01547 y KL replies de 0,24312 frente al profesor.
- El checkpoint esta validado en sm_120 y sm_100a; no hay evidencia de funcionamiento en arquitecturas consumer mas antiguas.
- El modo de razonamiento requiere configurar `reasoning_effort` y el token de parada `200006`; una configuracion incorrecta degrada la calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- El healing se realizo con 1.013B tokens publicos curados; no se detalla la composicion completa del dataset ni posibles sesgos de esa seleccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnVaught/Synkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset RLVR y atlas de expertos: https://huggingface.co/datasets/JohnVaught/Synkling-2-Mini-Public-RLVR
- Repositorio de codigo y writeup tecnico: https://github.com/superninjv/halo (rama `ft-inkling`, `docs/HALO_WRITEUP.md`)
