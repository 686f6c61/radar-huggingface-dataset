# karwin7664/VX-P6-NL3-CNY256

## Resumen

VX-P6-NL3-CNY256 es una cuantizacion personalizada de 3 bits no lineal (tipos `NL3_32` y `NL3_8`, basados en sketching de Hessian por columnas con rango Nystrom 256 y block-LDLQ) del modelo Qwen3.8-Flash-Next, publicada por el usuario karwin7664. El modelo base es un transformer MoE de 48 capas con arquitectura interna `qwen4exp` y configuracion `512E-K10`, con 176.943.899.520 parametros segun los metadatos del Hub. La cuantizacion esta disenada especificamente para el motor VoltaXceed (v0.1.1 o superior), orientado a GPUs NVIDIA Volta (V100), y no es decodificable por llama.cpp estandar.

El objetivo practico de esta ficha es hacer caber el modelo completo en 64 GB de VRAM sin fallos de expertos: los shards 1 a 3 (55,5 GB) contienen los pesos densos y los 24.576 expertos enrutados, mientras que el shard 4 (28,8 GB) es una tabla PLE residente en RAM mapeada por page cache. Incluye ademas un borrador especulativo Multi-Token Prediction (`mtp.vxd`, 1,89 GB) que acelera la decodificacion sin perdida de precision.

Su relevancia actual radica en que demuestra una via para ejecutar modelos MoE de gran tamano en hardware Volta con memoria limitada, combinando cuantizacion no lineal calibrada con decodificacion especulativa nativa. Los idiomas declarados son ingles, coreano y chino; la licencia es `qwen-community-1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, arquitectura interna `qwen4exp`, 48 capas, `512E-K10` |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NL3 no lineal de 3 bits (`NL3_32` / `NL3_8`, tipos de tensor 51/53); cuantizacion calibrada con Hessian (column-Nystrom rank-256 + diagonal exacta + block-LDLQ) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | GGUF con tipos personalizados NL3; borrador especulativo en `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer MoE de 48 capas con arquitectura `qwen4exp` y configuracion `512E-K10`. La cuantizacion aplicada por karwin7664 re-cuantiza 27 capas MoE enrutadas (`gate_up_proj`) mediante sketching de Hessian column-Nystrom de rango 256, diagonal exacta y block-LDLQ, mapeando el resultado a codebooks escalares no lineales de 8 niveles (`NL3_32` / `NL3_8`). La calibracion se realizo con 300.000 tokens multilingues y de codigo. El autor indica que esta aproximacion preserva la precision muy por encima de una cuantizacion uniforme de 3 bits con redondeo simple (RTN).

La inferencia se apoya en kernels de dequantizacion alineados con Tensor Cores y warps de Volta, implementados en VoltaXceed. Ademas se incluye un borrador `mtp.vxd` de 1 capa (1,89 GB, fingerprint `5a393b88a1ee86be`), convertido desde el MTP oficial `Qwen3.8-Flash-Next-MTP-de4b8e4d` con una cabeza compacta `Q4_K`; propone entre 1 y 7 tokens candidatos en aproximadamente 1,9 ms y el modelo objetivo los verifica en una unica pasada paralela. No hay informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion de su dataset ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de cuantizacion MoE con tipos personalizados NL3 para VoltaXceed.
- Decodificacion especulativa mediante Multi-Token Prediction (`mtp.vxd`, 1 capa, hasta 7 tokens candidatos por paso).
- Compatibilidad con endpoints estandar del Hub (`endpoints_compatible`).
- Capacidades multilingues limitadas a ingles, coreano y chino.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento agente en la informacion disponible.

## Casos de uso

- Inferencia de modelos MoE grandes en infraestructura Volta: el modelo permite ejecutar un MoE de 48 capas en 4x V100-SXM2 de 16 GB (o combinaciones de 16+16+32 GB) con cero fallos de expertos, algo inviable con cuantizaciones uniformes de mayor tamano.
- Despliegue en un solo GPU de 80 GB: los shards 1 a 3 (55,5 GB) caben integramente en una A100/H100 de 80 GB con VoltaXceed o sus forks compatibles (`AmpereXceed`, `BlackwellXceed`), dejando la tabla PLE en RAM.
- Servicio de texto multilingue en ingles, coreano y chino: el modelo esta calibrado con tokens de esos idiomas y puede atender tareas conversacionales en los tres.
- Aceleracion de decodificacion en produccion: con `mtp.vxd` activado se pasa de 114,5 a 295,5 tok/s (2,58x) sin GPUs adicionales y con cero discrepancias frente a la decodificacion autoregresiva.
- Investigacion sobre cuantizacion no lineal: los codebooks `NL3_32` / `NL3_8` y la calibracion con Hessian permiten estudiar el compromiso entre precision y huella de memoria en modelos MoE de 176.000 millones de parametros.
- Topologia hibrida 4+1 con DFlash2: si se dispone de una quinta V100, el autor ofrece emparejar `mtp.vxd` con `karwin7664/vx-p6-ko-dflash2-gen3` para combinaciones de borradores especulativos.
- Evaluacion de kernels de dequantizacion: el modelo sirve como banco de pruebas para kernels de decodificacion de tipos NL3 alineados con Tensor Cores Volta.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son de decodificacion especulativa:

| Metrica | Sin `mtp.vxd` | Con `mtp.vxd` | Mejora |
|---|---|---|---|
| Velocidad de decodificacion (4x V100 NVLink) | 114,5 tok/s | 295,5 tok/s | 2,58x |
| Discrepancias frente a decodificacion autoregresiva | - | 0 | sin perdida |
| Coste de propuesta de borrador | - | ~1,9 ms (1-7 tokens) | - |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 55,5 GB para los shards 1 a 3 con todos los expertos residentes; 28,8 GB adicionales de tabla PLE en RAM mediante page cache (sin VRAM).
- Configuraciones de GPU validadas por el autor: 4x V100-SXM2 de 16 GB (64 GB totales) o combinacion 16+16+32 GB, con cero fallos de expertos; tambien 1 GPU de 80 GB.
- GPUs recomendadas: V100 como objetivo primario (VoltaXceed); compatibles via forks Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S) y Blackwell (B200, RTX PRO 6000, RTX 50). No cabe en GPUs de consumo de menos de 64 GB.
- Opciones de despliegue: VoltaXceed >= v0.1.1 o el hub CUDAXceed con sus forks por arquitectura. llama.cpp estandar no decodifica los tipos NL3 personalizados.
- Throughput: 114,5 tok/s en decodificacion autoregresiva y 295,5 tok/s con el borrador MTP en 4x V100 NVLink. La latencia del borrador es de ~1,9 ms por propuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-NL3-CNY256 | 176,9 G (total) | no disponible | NL3 no lineal 3 bits de 3 bits conimo | qwen-community-1.0 | Hugging Face, motor VoltaXceed |
| Qwen/Qwen3.8-Flash-Next (base) | 176,9 G (total) | no disponible | pesos originales | qwen-community-1.0 | Hugging Face |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible | no disponible | GGUF GSQ-RCO | no disponible | Hugging Face |

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor NL3 (`51` / `53`) solo se decodifican en VoltaXceed o en el hub CUDAXceed y sus forks; llama.cpp estandar y otros motores GGUF no los soportan.
- Requiere hardware de al menos 64 GB de VRAM o combinacion equivalente; no es desplegable en GPUs de consumo convencionales.
- Calibracion basada en 300.000 tokens, lo que puede penalizar la precision en dominios poco representados en ese conjunto.
- La cuantizacion a 3 bits no lineal, aunque el autor afirma que supera a RTN uniforme, introduce perdida de precision no cuantificada publicamente frente al modelo base en benchmarks estandar.
- Riesgo de alucinacion inherente a un modelo de este tamano y a la cuantizacion; no se han publicado evaluaciones de seguridad ni de sesgos.
- Idiomas limitados a ingles, coreano y chino; el castellano no figura entre los soportados.
- Licencia `qwen-community-1.0` (no permisiva estandar): deben revisarse sus condiciones antes de uso comercial.
- El borrador `mtp.vxd` esta ligado a un fingerprint concreto (`5a393b88a1ee86be`) y a la version del motor; cambios de version pueden romper la deteccion automatica.
- No disponible informacion sobre longitud de contexto maxima, parametros activos ni datos de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion intermedia GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y guia de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
