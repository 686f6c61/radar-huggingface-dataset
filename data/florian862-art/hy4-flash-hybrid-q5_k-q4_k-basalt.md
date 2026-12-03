# florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt

## Resumen

Hy4-flash Hybrid 25L-Q5_K / 16L-Q4_K-Q5_K es un empaquetado cuantizado no oficial del modelo multimodal tencent/Hy4-flash, desarrollado por el usuario florian862-art para el motor de inferencia Basalt. El modelo base, de Tencent, es un transformer de mezcla de expertos (MoE) con 220.000 millones de parametros totales y 12.000 millones activos por token, con capacidad de entrada imagen-texto y soporte para ingles y chino. Esta version reduce el peso del modelo original en BF16 a un archivo de 159,67 GiB combinando cuantizacion Q5_K para 25 capas MoE sensibles y Q4_K/Q5_K para las 16 capas restantes.

El pack esta disenado para ejecutarse en equipos con entre 128 y 192 GiB de RAM y una o dos GPU NVIDIA, manteniendo 98,2 GiB cargados en RAM+VRAM (la tabla Engram de 59 GiB permanece mapeada en SSD via mmap). Frente al pack oficial NVFP4, reduce el KLD medio un 30,9% y mejora el Top-1 en 2,72 puntos porcentuales, a costa de requerir un parche de una linea en el kernel CUDA de Basalt para habilitar el tipo Q5_K (tipo 13) en las proyecciones down de los expertos MoE.

Es relevante porque demuestra que la cuantizacion directa desde el checkpoint BF16 oficial, sin datos de calibracion ni imatrix, puede superar en fidelidad a los packs oficiales NVFP4, y porque amplia la compatibilidad a GPUs Ada y Ampere (RTX 3090, 4090) ademas de Blackwell. No obstante, su uso requiere modificar el codigo del motor, por lo que no funciona con Basalt upstream sin parchear.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base tencent/Hy4-flash) |
| Parametros totales | 220.000 millones (modelo base) |
| Parametros activos | 12.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K (25 capas MoE), Q4_K/Q5_K (16 capas), Q8_0 densas, BF16 cabeza/SigLIP2/DFly2, F8_E4M3_RAW Engram |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | .basalt v2 (archivo autocontenido) |
| Tamano en disco | 159,67 GiB (171.442.325.083 bytes) |
| RAM+VRAM cargada | 98,2 GiB |
| SHA-256 | c1f5fd552db143f3acbd66fee4c861a18a7a826c0865feac2b011670b0a71ff7 |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash emplea una arquitectura de mezcla de expertos con 220.000 millones de parametros totales y 12.000 millones activos por token, orientada a tareas multimodales de imagen-texto. Incluye un codificador visual SigLIP2 y un drafter DFly2 para decodificacion especulativa, ambos conservados en BF16 en este pack. La tabla Engram, de 59,01 GiB, se almacena en formato F8_E4M3_RAW y permanece mapeada en SSD mediante mmap, por lo que no consume RAM residente.

Este empaquetado concreto no realiza entrenamiento adicional: es una cuantizacion determinista y sin calibracion construida al 100% desde los 148 shards del checkpoint BF16 oficial de Tencent, sin pesos de terceros ni datos de calibracion/imatrix. La estrategia asigna Q5_K a las 25 capas MoE mas sensibles y Q4_K (gate/up) mas Q5_K (down) a las 16 capas menos sensibles, sustituyendo el NVFP4 del pack anterior para eliminar valores atipicos y mejorar la estabilidad de cola (p99 KLD 2,4083 frente a 2,4752). Las capas densas se cuantizan a Q8_0 y la cabeza de salida se mantiene en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones heredados del modelo base Hy4-flash.
- Procesamiento de imagenes mediante codificador SigLIP2 en BF16.
- Decodificacion especulativa gracias al drafter DFly2 incluido en BF16.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de mezcla de expertos con 12.000 millones de parametros activos por token.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en hardware de gama alta para consumidores: el pack cabe en 128-192 GiB de RAM con una o dos GPU (2x RTX 5070 Ti 16 GB, 1x RTX 5090 32 GB o 2x RTX 3090/4090 24 GB), permitiendo desplegar un modelo de 220B totales en estaciones de trabajo no empresariales.
- Procesamiento de documentos con imagenes en ingles o chino: al ser un modelo image-text-to-text, puede extraer y razonar sobre contenido visual y textual combinado en pipelines de digitalizacion.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para comparar fidelidad (KLD, Top-1) entre esquemas Q5_K/Q4_K, NVFP4 y BF16 en modelos MoE multimodales.
- Investigacion en decodificacion especulativa: el drafter DFly2 en BF16 permite estudiar el impacto del borrador especulativo en latencia sobre pesos cuantizados.
- Despliegue en entornos con GPUs Ada/Ampere: a diferencia del pack NVFP4, funciona nativamente en RTX 3090 y 4090 sin requerir Blackwell, lo que facilita reutilizar infraestructura existente.
- Pruebas de compatibilidad de motores de inferencia: util para validar el soporte del tipo Q5_K (tipo 13) en kernels CUDA y AVX2 de Basalt y contribuir parches upstream.
- Serving de asistentes bilingues en/zh con moderacion de coste: los 12B parametros activos por token reducen el coste computacional frente a un modelo denso de 220B, aunque el requisito de memoria sigue siendo alto.

## Benchmarks y rendimiento

Resultados medidos con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8` sobre 25.500 filas (100 chunks), PPL base 18,4162, en 2x RTX 5070 Ti 16 GB + Intel Core Ultra 7 270K Plus + 192 GB DDR5.

| Pack | Disco / Cargado | KLD medio | KLD mediana | p99 KLD | Top-1 | Mean abs(dlogp) |
|---|---:|---:|---:|---:|---:|---:|
| Oficial Hy4-flash-NVFP4 | 147,8 / 85,4 GiB | 0,209 | no disponible | ~3,21 | 86,14% | no disponible |
| Hybrid Q6_K / NVFP4 | 169,6 / 107,2 GiB | 0,13973 | 0,01590 | 2,4752 | 89,29% | 0,21104 |
| Este pack (Q5_K / Q4_K-Q5_K) | 159,7 / 98,2 GiB | 0,14435 | 0,01673 | 2,4083 | 88,86% | 0,21779 |
| Compact Q4_K / Q3_K | 139,7 / 78,2 GiB | 0,23735 | no disponible | 3,7949 | 85,08% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 98,2 GiB cargados en RAM+VRAM; la tabla Engram de 59,01 GiB queda en SSD via mmap.
- RAM recomendada: 128-192 GiB (192 GB recomendado; 128 GB es ajustado).
- GPU compatibles: 2x RTX 5070 Ti 16 GB, 1x RTX 5090 32 GB, 2x RTX 3090 o 4090 24 GB. Funciona en Blackwell, Ada y Ampere.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU de 16-32 GB por tarjeta combinadas con RAM del sistema.
- Opciones de despliegue: exclusivamente el motor Basalt (formato .basalt v2). Requiere parche CUDA de una linea (anadir `X(13)` a `D_FMTS` en `src/kernels/cuda/iq_kernels.cu`) y, opcionalmente, kernels AVX2 multi-token Q4_K/Q5_K para CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Este pack (Q5_K / Q4_K-Q5_K) | 220B total / 12B activos | no disponible | .basalt | tencent-hy-license | Requiere parche CUDA |
| Hybrid Q6_K / NVFP4 | 220B total / 12B activos | no disponible | .basalt | tencent-hy-license | Stock Basalt (ideal Blackwell) |
| Oficial Hy4-flash-NVFP4 | 220B total / 12B activos | no disponible | .basalt | tencent-hy-license | Stock Basalt (Blackwell) |
| Compact Q4_K / Q3_K | 220B total / 12B activos | no disponible | .basalt | tencent-hy-license | Stock Basalt (3090/4090/50xx) |

## Limitaciones y advertencias

- No es compatible con Basalt upstream sin modificacion: requiere anadir `X(13)` a `D_FMTS` en `src/kernels/cuda/iq_kernels.cu` para habilitar Q5_K en proyecciones down de expertos MoE.
- Es un pack no oficial de la comunidad; no esta respaldado por Tencent y puede divergir de futuras versiones del modelo base.
- Licencia tencent-hy-license: revisar las condiciones de uso comercial antes de desplegar en produccion.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en este pack.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Requiere hardware con 128-192 GiB de RAM, lo que excluye la mayoria de equipos de consumo de gama media.
- La cuantizacion introduce degradacion medible (KLD medio 0,14435, Top-1 88,86%) frente a BF16; no apta para tareas que exijan maxima fidelidad.
- El rendimiento depende de kernels AVX2 multi-token en CPU; sin ellos, la decodificacion en CPU puede ser lenta.
- Fecha de creacion del repositorio (2026-12-02) posterior a la fecha actual de referencia; verificar disponibilidad real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- Pack alternativo Q6_K / NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack alternativo Compact Q4_K / Q3_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Pack oficial NVFP4: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Documentacion de precision de Basalt: docs/precision/hy4-flash.md (en el repositorio del motor)
