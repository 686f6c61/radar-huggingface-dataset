# florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt

## Resumen

Hy4-flash Hybrid Q6_K/NVFP4 es un empaquetado comunitario del modelo `tencent/Hy4-flash`, un transformer multimodal con arquitectura Mixture of Experts (MoE) de 220 mil millones de parametros totales y 12 mil millones activos por token, desarrollado originalmente por Tencent. Este pack, publicado por el usuario `florian862-art`, no entrena ni modifica pesos: recuantiza selectivamente el checkpoint BF16 oficial de Tencent para el runtime Basalt, combinando expertos enrutados en Q6_K en las 25 capas MoE mas sensibles y NVFP4 en las 16 restantes.

El problema que resuelve es de compromiso entre calidad y huella de memoria. El pack NVFP4 oficial ocupa 148 GiB y el Q6_K completo 184 GiB, demasiado para equipos de 192 GiB de RAM. Esta mezcla ocupa 169,6 GiB y recupera aproximadamente el 74 % de la diferencia de KLD (divergencia KL) respecto al BF16, con una velocidad de decodificacion un 20-25 % superior al Q6_K completo.

Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de 220B en hardware de consumo profesional (1-2 GPU Blackwell con 16-32 GB de VRAM y 192 GB de RAM), con licencia Tencent Hy v1.0 y soporte de vision, tool calling y decodificacion especulativa mediante el drafter DFly2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (MLA, expertos compartidos, Engram table, torre de vision SigLIP2) |
| Parametros totales | 220B |
| Parametros activos | 12B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (expertos enrutados en 25 capas), NVFP4 (expertos en 16 capas), Q8_0 (densos, proyecciones MLA/latent/shared-expert, embeddings), BF16 (cabeza de salida, vision, drafter), F8_E4M3_RAW (tabla Engram) |
| Idiomas soportados | en, zh |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-license`) |
| Formato de pesos | `.basalt` v2 (runtime Basalt), 182.108.789.618 bytes (169,60 GiB) |
| Numero de capas MoE | 41 (L01-L41), 512 expertos por capa |
| Drafter especulativo | DFly2 en BF16 |
| Torre de vision | SigLIP2 en BF16 |
| SHA-256 | `dc7e7747f81ef6578cb238a69f82ee18c23e2d4753b1d01fd0583a4038d67319` |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` es un transformer MoE multimodal con 220B parametros totales y 12B activos, que combina atencion MLA (Multi-head Latent Attention), proyecciones de expertos compartidos, una tabla Engram de 4 capas (660M x 96 entradas) y una torre de vision SigLIP2 para entrada image-text-to-text. Incluye ademas un drafter especulativo DFly2 que permite decodificacion especulativa multi-token.

Este pack concreto no entrena ni afina el modelo: es una recuantizacion determinista y sin calibracion realizada directamente desde los safetensors BF16 oficiales de Tencent. Las 25 capas MoE seleccionadas (L01-L08 y L17-L33) se cuantizan a Q6_K usando `quantize_row_q6_K_ref` de `ggml`; las 16 restantes (L09-L16 y L34-L41) se heredan byte a byte del pack `jesdga/Hy4-flash-Basalt` en NVFP4. La seleccion de capas se justifica con un barrido de sensibilidad de 5 bloques sobre 20 chunks de WikiText-2: L17-24 aporta -0,0434 KLD, L01-08 -0,0372, L25-33 -0,0250, mientras que L09-16 (+0,0047) y L34-41 (+0,0014) apenas pierden calidad en NVFP4. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multirrotacion en ingles y chino.
- Procesamiento multimodal image-text-to-text mediante la torre SigLIP2 en BF16.
- Razonamiento multi-paso y soporte de agentes (arquitectura MoE con expertos compartidos y atencion MLA).
- Decodificacion especulativa integrada mediante drafter DFly2, que acelera la generacion en modo `--spec`.
- Inferencia con KV cache en fp8 (`--kv fp8`).
- Capacidad de ejecucion en modo multi-GPU con reparto ponderado por `blob_bytes` (PR #938 de Basalt).
- Kernel CPU AVX2/AVX-512 multi-token para expertos Q6_K, compatible con AMD e Intel.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: con 43-70 t/s de generacion en 2x RTX 5070 Ti y 192 GB de RAM, el modelo puede mantener sesiones de programacion interactivas sin depender de la nube, usando el drafter DFly2 para reducir latencia.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o formularios escaneados combinando la torre SigLIP2 con el razonamiento del MoE.
- Despliegue en estaciones de trabajo de gama alta: cabe en 1x RTX 5090 (32 GB) o 2x RTX 5070 Ti (16 GB cada una) con 192 GiB de RAM DDR5, lo que habilita prototipos de 220B en hardware no-datacenter.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir KLD frente a BF16 (0,13973 de media en 100 chunks) y validar recetas de cuantizacion hibrida en pipelines de investigacion.
- Generacion de texto largo en ingles y chino: el modelo base esta orientado a ambos idiomas, por lo que sirve para redaccion, resumen y traduccion bidireccional en entornos bilingues.
- Servicio de inferencia con vLLM o llama.cpp: aunque el formato nativo es `.basalt`, el modelo base puede desplegarse con otros runtimes si se dispone del checkpoint original; este pack esta pensado para Basalt.
- Experimentacion con decodificacion especulativa: el drafter DFly2 incluido permite medir el impacto de `--spec 8` en throughput sobre hardware consumer.

## Benchmarks y rendimiento

Calidad medida con `basalt-bench --kld 100 --kld-base hy4flash-bf16-base.kld` (T=1, PPL base 18,4162, `--gpu-mode split --kv fp8`) sobre 2x RTX 5070 Ti 16 GB + Intel Core Ultra 7 270K Plus + 192 GB DDR5:

| Pack (100 chunks, 25.500 filas vs BF16) | Tamano | KLD medio | KLD mediana | p99 KLD | Top-1 | Media \|dlogp\| |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 oficial (`docs/precision/hy4-flash.md`) | 148,0 GiB | 0,209 | no disponible | ~3,21 | 86,14 % | no disponible |
| Este pack (25L Q6_K / 16L NVFP4) | 169,6 GiB | 0,13973 (-33,1 %) | 0,01590 | 2,4752 | 89,29 % (+3,15 pp) | 0,21104 |

Barrido de sensibilidad por bloques (20 chunks WikiText-2, `--kv fp8`):

| Bloque de capas | Delta KLD | Formato final |
|---|---:|---|
| L17-24 | -0,0434 | Q6_K |
| L01-08 | -0,0372 | Q6_K |
| L25-33 | -0,0250 | Q6_K |
| L09-16 | +0,0047 | NVFP4 |
| L34-41 | +0,0014 | NVFP4 |

Rendimiento de referencia (2x RTX 5070 Ti 16 GB + 192 GB DDR5, `--gpu-mode split --kv fp8 --spec 8`):

| Metrica | Valor |
|---|---|
| `pp16384` (prefill) | 1.499 t/s |
| `tg` conversacional | 43 t/s |
| `tg` estructurado | 70 t/s |
| `tg` prosa | 49 t/s |
| Sesiones de codigo en vivo | ~45-52 t/s |

## Requisitos de hardware

- RAM: 192 GiB recomendados (el pack ocupa 169,6 GiB en disco y debe residir parcialmente en memoria del sistema).
- VRAM: 1-2 GPU NVIDIA Blackwell; ejemplos citados: 2x RTX 5070 Ti 16 GB o 1x RTX 5090 32 GB.
- No cabe en GPUs consumer de gama media (RTX 4060/4070) ni en configuraciones con menos de 192 GiB de RAM.
- CPU: se recomienda AVX2 o AVX-512 (Intel Core Ultra 7 270K Plus usado en las pruebas) para el kernel multi-token Q6_K.
- Despliegue: runtime Basalt con `--gpu-mode split`, reparto dinamico por `blob_bytes` (PR #938) y `--kv fp8`. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan soportados para este formato `.basalt`.
- Latencia y throughput: prefill 1.499 t/s, generacion 43-70 t/s segun tarea (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Hy4-flash Hybrid Q6_K/NVFP4 (este pack) | 220B | 12B | no disponible | Tencent Hy v1.0 | `.basalt` | 169,6 GiB, KLD 0,13973, Top-1 89,29 % |
| Hy4-flash NVFP4 oficial | 220B | 12B | no disponible | Tencent Hy v1.0 | `.basalt` | 148,0 GiB, KLD 0,209, Top-1 86,14 % |
| Hy4-flash Q6_K completo (41 capas) | 220B | 12B | no disponible | Tencent Hy v1.0 | `.basalt` | 184 GiB, no cabe en 192 GiB RAM |
| Hy4-flash BF16 (original) | 220B | 12B | no disponible | Tencent Hy v1.0 | safetensors | Referencia de calidad, PPL 18,4162 |

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Es un repack no oficial: no esta afiliado ni respaldado por Tencent ni por el equipo de Basalt.
- Requiere el runtime Basalt y el formato `.basalt` v2; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion adicional.
- La licencia Tencent Hy v1.0 impone restricciones de uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- La cuantizacion introduce divergencia respecto al BF16 (KLD medio 0,13973, p99 2,4752), con impacto potencial en tareas de alta precision.
- El modelo base puede alucinar y presentar sesgos; no se han publicado evaluaciones de sesgo en la informacion disponible.
- El tamano de 169,6 GiB exige 192 GiB de RAM; configuraciones menores no son viables.
- La fecha de creacion (2026-11-29) y el ecosistema Basalt sugieren un proyecto reciente con posible inestabilidad en kernels y herramientas.
- No se dispone de informacion sobre tool calling, function calling ni longitud de contexto del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Modelo base original: https://huggingface.co/tencent/Hy4-flash
- Pack Basalt de referencia: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Licencia Tencent Hy v1.0: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt/blob/main/NOTICE
- Repositorio del runtime Basalt: https://github.com/jesdga95/basalt
