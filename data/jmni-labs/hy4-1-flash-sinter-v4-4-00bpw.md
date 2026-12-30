# JMNI-Labs/Hy4.1-Flash-Sinter-v4-4.00bpw

## Resumen

Hy4.1-Flash-Sinter-v4-4.00bpw es un artefacto experimental de cuantizacion publicado por JMNI-Labs sobre el modelo base tencent/Hy4.1-flash. No es un checkpoint autonomo: contiene unicamente las 41 capas LatentMoE de expertos enrutados del modelo, cuantizadas en formato Sinter v4 (`bvt_v4_n32k64` / `HYB-E4M3`, tasa R400 de 4,00 bpw) y orientadas a Apple Silicon mediante Metal 4 (superalloy + grain). El repositorio ocupa 74,5 GB (69,37 GiB) distribuidos en 45 archivos y suma 148,58 mil millones de parametros solo en las capas MoE cuantizadas.

La relevancia de esta publicacion es metodologica: emplea trellis quantization con rotacion Walsh-Hadamard H128 y una LUT canonica `P1_8K_D2`, logrando un SQNR de 23,12-23,20 dB frente al ~18,5 dB tipico de una cuantizacion uniforme INT4 g128. Sin embargo, al excluir las tablas Engram (118,02 GiB en BF16), la espina densa no-MoE, las capas de atencion, los embeddings, el `lm_head`, la torre de vision SigLIP2, el drafter DFly2.1 y el `config.json`, el artefacto no se puede cargar en `transformers`, `vllm` ni `llama.cpp`.

Se trata, por tanto, de un material de investigacion para entornos de despliegue especificos, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LatentMoE (41 capas de expertos enrutados, 512 expertos por capa) derivada de tencent/Hy4.1-flash; el modelo base usa atencion hibrida MLA/SWA con scorer IndexPool, 4-stream iHC y tablas Engram |
| Parametros totales | 148,58 mil millones en las 41 capas MoE incluidas; el modelo base completo no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis quantization Sinter v4 `bvt_v4_n32k64`, tasa R400 (4,00 bpw), `rate_id=7`, `k_step=8`, `s_bits=8`, `S=256`, `L=16`, anillos circulares `D=64` |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (derivada de tencent/Hy4.1-flash) |
| Formato de pesos | safetensors por capa (`layer_01` a `layer_41`), mas LUT `codebook_lut_p1_8k_d2.safetensors`, `bvt_manifest.json` y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El artefacto cuantiza las 41 capas LatentMoE del modelo base, cada una con 512 expertos enrutados y proyecciones `gate_up_proj` (`[512, 3072, 1536]`) y `down_proj` (`[512, 1536, 1536]`), descompuestas en tensores `U32` y `F16` segun el diseno trellis. El proceso aplica una rotacion Walsh-Hadamard H128, un sign-XOR `hash_msb_d2` (`HYB_HMUL=0x61C86A4D`, `HYB_HADD=0x85EBCA6B`) y una LUT canonica `P1_8K_D2` (`4096 x u16`, `sigma=16.0`, `rms=15.998380`). La calibracion es experimental y sin Hessian (`H = I`): pase WAVA con `--scale-iters 2` en las capas 01-24 y `--scale-iters 1` en las capas 25-41, generada con la herramienta `JMNI-labs/sinter` y el script `scripts/nebius_quant_hy41_v4.py`. No se ha aplicado Hessian LDLQ ni QAD de segunda etapa.

La calidad de reconstruccion medida en las 41 capas es de SQNR 23,12-23,20 dB y NMSE 0,00478-0,00487, con cierre de ciclo directo del 98,6-98,7 % (el resto se cierra mediante fallback anclado) y verificacion de desempaquetado bit-exacta con `spot max_abs_diff = 0.0` en todas las capas frente al decodificador de referencia. El perfil objetivo en un Apple M5 Ultra de 96 GB con 88 GiB cableados cifra los pesos residentes en unos 76,5 GiB (69,37 GiB MoE Sinter v4 mas ~7,1 GiB de Spine A), con 9,5-11,5 GiB libres para cache KV FP8 o la RowCache de Engram.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base tencent/Hy4.1-flash, pero no verificables de forma autonoma con este artefacto porque las capas no-MoE no estan incluidas.
- Capacidades de codigo, matematicas y vision: no disponibles en este repositorio; la torre SigLIP2 de vision y el resto de componentes quedan fuera.
- Tool calling y function calling: no disponible de forma directa; depende de los componentes no incluidos del modelo base.
- Agents y razonamiento multi-paso: no disponible sin el drafter DFly2.1 ni la espina completa.
- Multilingue: no disponible como dato declarado en el repositorio.
- Capacidad especifica del artefacto: decodificacion trellis BVT v4 bit-exacta frente al decodificador de referencia, verificada con el manifiesto `bvt_manifest.json` y `SHA256SUMS.txt`.
- Integracion con Apple Silicon via Metal 4 (superalloy y grain) sobre el manifiesto de capas MoE.

## Casos de uso

- Investigacion de cuantizacion trellis: evaluar el impacto de Sinter v4 y de la rotacion H128 sobre capas MoE reales, usando el manifiesto y los checksums publicados para reproducir los SQNR/NMSE medidos.
- Prototipado de despliegue en Apple Silicon: combinando estos shards con la Spine A (~7,1 GiB) y las tablas Engram en SSD, construir una instancia de Hy4.1-Flash en un M5 Ultra de 96 GB con 76,5 GiB de pesos residentes.
- Comparacion de calibraciones: contraste entre metodos sin Hessian (esta version WAVA) y metodos con Hessian LDLQ o QAD de segunda etapa sobre el mismo set de 148,58B parametros MoE.
- Auditoria de integridad de formatos cuantizados: aplicacion practica de `shasum -a 256 -c SHA256SUMS.txt` y verificacion bit-exacta `spot max_abs_diff = 0.0` en pipelines de CI del propio toolkit.
- Estudio de almacenamiento en memoria: analisis del ahorro de memoria (1,94 GiB frente a INT4 g128) y del presupuesto libre para cache KV FP8 en despliegues de gran contexto.
- Benchmark interno de decodificadores: uso del manifiesto `bvt_manifest.json` como referencia para validar implementaciones de decodificacion `bvt_v4_n32k64` en `JMNI-labs/sinter` o en `eidonix-ai/bvt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de reconstruccion de cuantizacion: SQNR 23,12-23,20 dB, NMSE 0,00478-0,00487, cierre de ciclo directo 98,6-98,7 % y `spot max_abs_diff = 0.0` por capa. Se referencia un valor tipico de ~18,5 dB para INT4 g128 uniforme, pero sin benchmark comparable de tarea (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/RAM estimada: 69,37 GiB para los shards Sinter v4 MoE; ~76,5 GiB de pesos residentes cableados al anadir la Spine A (~7,1 GiB) en Apple M5 Ultra de 96 GB (88 GiB cableados).
- Memoria adicional: 118,02 GiB en BF16 de tablas Engram, intencionalmente no cuantizadas y servidas en streaming por NVMe (`SSD_DIRECT`) con RowCache opcional en RAM.
- GPU/SoC recomendados: Apple M5 Ultra de 96 GB (objetivo declarado); Apple Silicon con Metal 4 (superalloy y grain). No se indica soporte para NVIDIA A100, H100 ni RTX 4090.
- Compatibilidad consumer: disenado para Apple Silicon de gama alta; no disponible para GPUs de consumo NVIDIA por el formato Sinter v4 especifico.
- Opciones de despliegue: superalloy / alloys (Metal 4), biblioteca `sinter`; no se puede cargar en `transformers`, `vllm` ni `llama.cpp`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (MoE incluidos) | Tasa de bits | Contexto | Licencia | Carga en transformers/vllm |
|---|---|---|---|---|---|
| JMNI-Labs/Hy4.1-Flash-Sinter-v4-4.00bpw (este) | 148,58B en 41 capas MoE | 4,00 bpw Sinter v4 | no disponible | tencent-hy-license | No |
| tencent/Hy4.1-flash (BF16 base) | no disponible (incluye MoE + espina + Engram + vision + drafter) | 16 bpw BF16 | no disponible | tencent-hy-license | Si (modelo base completo) |
| tencent/Hy4.1-flash-INT4 | no disponible | 4-bit INT4 g128 | no disponible | tencent-hy-license | Si |
| INT4 g128 generico de referencia | no disponible | 4,00 bpw uniforme | no disponible | segun base | dependiente |

La comparativa directa contra alternativas equivalentes es limitada: el repositorio solo declara el ahorro de 1,94 GiB frente a `tencent/Hy4.1-flash-INT4` y una mejora de SQNR de unos 4,6 dB sobre INT4 g128 uniforme. Otros datos de contexto y rendimiento por tarea no estan disponibles.

## Limitaciones y advertencias

- Artefacto experimental de investigacion; no es un checkpoint autonomo y no se puede cargar en `transformers`, `vllm` ni `llama.cpp`.
- No incluye: tablas Engram (118,02 GiB BF16), espina no-MoE (layer 0 dense FFN de 13.824, 41 expertos compartidos, atencion hibrida MLA/SWA e IndexPool, 4-stream iHC), token embeddings, `lm_head`, torre de vision SigLIP2 (0,43B), drafter DFly2.1 (0,85B), tokenizer ni `config.json`.
- Calibracion sin Hessian (`H = I`) y sin QAD de segunda etapa: la calidad puede variar al completar el modelo con otros componentes o calibraciones.
- Cierre de ciclo directo del 98,6-98,7 %: el resto depende de un fallback anclado; no se especifica su coste en produccion.
- Licencia tencent-hy-license heredada del modelo base: el uso comercial queda sujeto a los terminos de Tencent, no verificados en la informacion disponible.
- Idiomas y sesgos no declarados en el repositorio.
- Riesgo de alucinacion no cuantificado para este artefacto; no hay benchmarks de tarea publicados.
- Dependencia de hardware Apple Silicon con Metal 4 (superalloy/grain); sin soporte documentado en otras plataformas.
- Reconstruccion verificada bit-exacta, pero la calidad end-to-end de generacion no se ha validado en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Hy4.1-Flash-Sinter-v4-4.00bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Variante base INT4: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Toolkit de cuantizacion: https://github.com/JMNI-labs/sinter
- Especificacion BVT v4: https://github.com/eidonix-ai/bvt
- Script de cuantizacion: `scripts/nebius_quant_hy41_v4.py` dentro del repositorio `JMNI-labs/sinter` (segun la model card)
