# florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt

## Resumen

Hy4-flash Hybrid 25L-Q6_K / 16L-NVFP4 es un empaquetado comunitario cuantizado del modelo multimodal tencent/Hy4-flash, un transformer MoE de 220B parametros totales y 12B activos desarrollado por Tencent. Esta version, publicada por el usuario florian862-art, aplica una estrategia de cuantizacion hibrida sobre 41 capas MoE: las 25 capas mas sensibles a la cuantizacion (L01-L08 y L17-L33) se guardan en Q6_K, mientras que las 16 restantes (L09-L16 y L34-L41) permanecen en NVFP4. El resultado es un unico archivo de 169,6 GiB que mejora la fidelidad respecto al pack NVFP4 oficial manteniendo compatibilidad total con el motor Basalt.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en hardware de gama alta pero asequible (192 GB de RAM DDR5 mas una o dos GPUs Blackwell), ofreciendo una relacion calidad-espacio mejor que el pack oficial NVFP4. Segun las mediciones del autor, reduce la divergencia KL media un 33,1% (de 0,209 a 0,13973) y eleva el Top-1 un 3,15 puntos porcentuales (de 86,14% a 89,29%) frente a la referencia BF16.

Es relevante ahora porque demuestra que la cuantizacion selectiva por capas, guiada por un barrido de sensibilidad, permite recuperar calidad casi BF16 en modelos MoE multimodales sin requerir calibracion ni pesos de terceros, todo construido directamente desde los safetensors BF16 oficiales de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), 41 capas MoE |
| Parametros totales | 220B |
| Parametros activos | 12B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hibrida: Q6_K (25 capas MoE), NVFP4 (16 capas MoE), Q8_0 (proyecciones), BF16 (torre de vision SigLIP2, drafter DFly2), F8_E4M3_RAW (tabla Engram) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | tencent-hy-license (otra, no estandar) |
| Formato de pesos | .basalt v2 (Q6_K, NVFP4, Q8_0, BF16, F8_E4M3_RAW) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de 220B parametros totales y 12B activos, con capacidad multimodal image-text-to-text. Incluye una torre de vision SigLIP2 en BF16, una tabla Engram de 59,0 GiB en E4M3, proyecciones Q8_0 y un drafter especulativo DFly2 en BF16. El empaquetado comunitario se construyo al 100% desde el checkpoint BF16 oficial de Tencent usando redondeo determinista y sin calibracion (cero pesos de terceros, cero datos de calibracion), aplicando `quantize_row_q6_K_ref` de ggml sobre las capas seleccionadas.

La innovacion principal de este pack es la seleccion de capas por sensibilidad: un barrido de 5 bloques contra la referencia KLD BF16 mostro que aproximadamente el 95% de la ganancia de calidad de Q6_K se concentra en tres bloques (L17-24: -0,0434 KLD; L01-08: -0,0372 KLD; L25-33: -0,0250 KLD), mientras que L09-16 (+0,0047 KLD) y L34-41 (+0,0014 KLD) permanecen practicamente sin perdida en NVFP4. El pack incluye ademas decodificacion especulativa mediante el drafter DFly2.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento multimodal image-text-to-text mediante la torre de vision SigLIP2.
- Razonamiento multi-paso y uso en agentes (soporte de decodificacion especulativa via DFly2).
- Inferencia con memoria externa mediante tabla Engram mapeada en NVMe.
- Compatibilidad con kernels AVX2 / AVX-512 para expertos en CPU (PR #955).
- Soporte de split multi-GPU con balanceo ponderado por `blob_bytes` (PR #938).
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue de un MoE multimodal de 220B en un servidor de gama alta con 192 GB de RAM DDR5 y una o dos GPUs Blackwell (por ejemplo, 2x RTX 5070 Ti 16 GB o 1x RTX 5090 32 GB), donde el pack Q6_K completo de 184 GiB no cabria.
- Sustitucion del pack NVFP4 oficial en pipelines existentes de Basalt: al ser 100% compatible con el formato `.basalt` v2 estandar, se puede intercambiar sin parchear el motor, obteniendo un 33,1% menos de KLD medio.
- Procesamiento de documentos con imagenes y texto en ingles o chino: la torre SigLIP2 en BF16 permite tareas image-text-to-text con fidelidad de pesos de vision intacta.
- Investigacion en cuantizacion de MoE: el pack sirve como referencia reproducible de cuantizacion selectiva por capas construida directamente desde BF16, util para comparar estrategias de sensibilidad.
- Inferencia con contexto largo asistida por memoria externa: la tabla Engram de 59,0 GiB mapeada en NVMe permite ampliar capacidad efectiva sin consumir RAM cargada.
- Servicio de agentes multi-paso: el drafter especulativo DFly2 en BF16 acelera la generacion en cargas interactivas donde la latencia importa.
- Evaluacion comparativa de calidad de cuantizacion: los datos de KLD y Top-1 publicados permiten auditar el impacto de la cuantizacion hibrida frente a BF16.

## Benchmarks y rendimiento

Medido con `basalt-bench --kld 100 --kld-base hy4flash-bf16-base.kld` (T=1, PPL base 18,4162, `--gpu-mode split --kv fp8`) sobre 2x RTX 5070 Ti 16 GB, Intel Core Ultra 7 270K Plus (24 nucleos) y 192 GB DDR5, con 100 chunks y 25.500 filas frente a BF16:

| Pack | Tamano en disco | Cargado en RAM (total) | KLD media | KLD mediana | KLD p99 | Top-1 | \|dlogp\| media |
|---|---:|---:|---:|---:|---:|---:|---:|
| Hy4-flash-NVFP4 oficial | 147,8 GiB | 77,8 GiB (85,4) | 0,209 | no disponible | ~3,21 | 86,14% | no disponible |
| Este pack (25L Q6_K / 16L NVFP4) | 169,6 GiB | 100,0 GiB (107,2) | 0,13973 (-33,1%) | 0,01590 | 2,4752 | 89,29% (+3,15 pp) | 0,21104 |

Barrido de sensibilidad por bloques (20 chunks WikiText-2, `--kv fp8`):

| Bloque de capas | Delta KLD | Tratamiento |
|---|---:|---|
| L17-24 | -0,0434 | Q6_K |
| L01-08 | -0,0372 (L05-08: -0,0330) | Q6_K |
| L25-33 | -0,0250 | Q6_K |
| L09-16 | +0,0047 | NVFP4 |
| L34-41 | +0,0014 | NVFP4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM del sistema: recomendado 192 GB (128 GB es ajustado); RAM cargada de 100,0 GiB mas ~7,2 GiB en GPU (107,2 GiB total).
- Almacenamiento: 169,6 GiB para el archivo `.basalt` mas 59,0 GiB de tabla Engram mapeada en NVMe SSD.
- GPUs recomendadas: NVIDIA Blackwell, por ejemplo 2x RTX 5070 Ti 16 GB o 1x RTX 5090 32 GB, en modo `--gpu-mode split`.
- Cabe en GPU de consumo: si, en configuraciones Blackwell de 16-32 GB combinadas con 192 GB de RAM DDR5.
- Opciones de despliegue: motor Basalt (formato `.basalt` v2 nativo); no compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Aceleracion en CPU: kernels AVX2 / AVX-512 multi-token para expertos Q6_K (PR #955), utiles ante fallos de cache en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / pack | Parametros | Contexto | Calidad (KLD media / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (25L Q6_K / 16L NVFP4) | 220B total / 12B activos | no disponible | 0,13973 / 89,29% | tencent-hy-license | Comunidad, Basalt |
| Hy4-flash-Hybrid 25L-Q5_K / 16L-Q4_K-Q5_K | 220B total / 12B activos | no disponible | 0,14435 / 88,86% | tencent-hy-license | Comunidad, Basalt |
| Hy4-flash-NVFP4 oficial | 220B total / 12B activos | no disponible | 0,209 / 86,14% | tencent-hy-license | Oficial, Basalt |
| Hy4-flash-Hybrid 25L-Q4_K / 16L-Q3_K (compacto) | 220B total / 12B activos | no disponible | 0,23735 / 85,08% | tencent-hy-license | Comunidad, Basalt |

## Limitaciones y advertencias

- Licencia tencent-hy-license (no estandar): revisar los terminos antes de cualquier uso comercial, ya que no es una licencia open source convencional.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion anade divergencia respecto a BF16 (KLD p99 de 2,4752, Top-1 del 89,29%), por lo que no es una replica exacta del modelo original.
- Requiere hardware especifico: 192 GB de RAM DDR5 y GPUs Blackwell; no es desplegable en configuraciones consumer convencionales ni en motores estandar como vLLM o llama.cpp.
- Dependencia del motor Basalt y de sus versiones `main` o releases `> v0.6.2`; el rendimiento en CPU requiere kernels AVX2/AVX-512.
- Es un empaquetado comunitario no oficial, no validado por Tencent; la calidad de las mediciones proviene del propio autor.
- El uso de NVMe para la tabla Engram puede introducir latencia adicional en accesos no cacheados.
- Contexto maximo no documentado: no se puede garantizar el comportamiento en ventanas largas.

## Enlaces

- Hugging Face del pack: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Modelo base oficial: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Pack Basalt de referencia: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Pack hermano Q5_K/Q4_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack compacto Q4_K/Q3_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion del modelo en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Informe de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- PR #955 (kernels AVX2 K-quant): https://github.com/jesdga95/basalt/pull/955
- PR #938 (split balanceado): https://github.com/jesdga95/basalt/pull/938
- PR #1239: https://github.com/jesdga95/basalt/pull/1239
- PR #1225 (fix split 64 GB): https://github.com/jesdga95/basalt/pull/1225
