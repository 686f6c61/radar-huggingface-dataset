# karwin7664/VX-P6-Uncensored-NL3-XXS

## Resumen

VX-P6-Uncensored-NL3-XXS es una cuantización personalizada de tipo no lineal de 3 bits (`NL3_32`, tipo 51 con empaquetado L4) del modelo Qwen3.8-Flash-Next en su variante sin censura (`Uncensored`), publicada por el usuario karwin7664. Está construida sobre la base `orcarouter/Qwen3.8-Flash-Next-Uncensored` (fuente en `Q8_0`) y derivada a su vez de `Qwen/Qwen3.8-Flash-Next`, con 176.943.899.520 parámetros totales y arquitectura MoE según las etiquetas del repositorio. El objetivo es ofrecer una versión compacta de 48 GB de VRAM (`2.96 bpw`, 46,52 GB de shard en GPU más 28,80 GB de PLE `IQ4_NL` residente en RAM) totalmente recuantizada (`copied_from_base_models_bytes = 0`).

El modelo está diseñado específicamente para el motor de inferencia VoltaXceed (`>= v0.1.1`), un fork de CUDAXceed orientado a GPUs Volta (V100, Titan V, `sm_70`), e incluye decodificación especulativa mediante `mtp.vxd` y soporte de `speculative-decoding`. La relevancia actual radica en que permite ejecutar un MoE de gran tamaño en configuraciones multi-GPU de 48 GB (3× V100-16GB NVLink) o 64 GB (4× V100-16GB NVLink) con precisión efectiva de 3 bits no lineal, algo no posible con cuantizaciones estándar de `llama.cpp`.

La model card está redactada en inglés y coreano, y el repositorio ocupa 77,2 GB con pesos en formato GGUF divididos en shards (`00001-of-00002` y `00002-of-00002`). Los idiomas declarados son inglés, coreano y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repositorio); arquitectura base no detallada en la información disponible |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan evaluaciones de prefill hasta 32K) |
| Tipos de cuantización | `NL3_32` (tipo 51, 3 bits no lineal empaquetado L4, `2.96 bpw`) + PLE en `IQ4_NL` |
| Idiomas soportados | en, ko, zh |
| Licencia | `qwen-community-1.0` (`other`) |
| Formato de pesos | GGUF (dos shards) |
| Modelo base | `Qwen/Qwen3.8-Flash-Next`, `orcarouter/Qwen3.8-Flash-Next-Uncensored`, `mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF` |
| Motor compatible | VoltaXceed `>= v0.1.1` (fork de CUDAXceed) |
| Tamaño del repositorio | 77,2 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo original más allá de los datos de metadatos. Las etiquetas del repositorio indican que se trata de un modelo MoE con decodificación especulativa y MTP (`mtp.vxd`), derivado de Qwen3.8-Flash-Next y posteriormente de la variante `Uncensored` de orcarouter. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detaille en la información disponible la naturaleza de la capa PLE (`IQ4_NL`) más allá de que se mantiene residente en RAM mientras los pesos del experto se cuantizan en `NL3_32` para GPU.

La innovación técnica destacable es la cuantización no lineal de 3 bits (`NL3_32`, tipo 51, empaquetado L4) con recuantización completa desde la fuente `Q8_0`, que permite un shard de GPU de 46,52 GB complementado por 28,80 GB de PLE en RAM. Esta cuantización solo es decodificable de forma nativa por VoltaXceed; `llama.cpp` estándar no soporta los tipos `NL3_*`. El modelo incluye `mtp.vxd` para decodificación especulativa, con resultados de velocidad medidos en configuraciones de 3 y 4 V100-16GB.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y decodificación especulativa mediante MTP (`mtp.vxd`).
- MoE con pesos cuantizados en `NL3_32` y PLE en `IQ4_NL`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Variante sin censura (`uncensored`, `abliterated`) orientada a reducir rechazos.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- **Inferencia en clústeres Volta**: ejecución de un MoE de 177B parámetros en 3× V100-16GB NVLink (48 GB) o 4× V100-16GB NVLink (64 GB) gracias a la cuantización `NL3_32` y al PLE en RAM; ideal cuando no se dispone de GPUs Ampere o superiores.
- **Generación de texto conversacional en inglés, coreano y chino**: el modelo está entrenado y validado en esos tres idiomas, por lo que encaja en aplicaciones multilingües de chat con esos idiomas como público principal.
- **Servicio de inferencia vía HTTP**: VoltaXceed expone `vx serve` con `--host 0.0.0.0 --port 8080`, lo que permite desplegar el modelo detrás de la API compatible con endpoints.
- **Investigación en cuantización no lineal de 3 bits**: útil como referencia reproducible para estudiar el impacto de `NL3_32` frente a cuantizaciones estándar (Q4, Q3) en modelos MoE.
- **Evaluación de decodificación especulativa con MTP**: el modelo incorpora `mtp.vxd` y se han publicado velocidades de decodificación (187,24 tok/s con 3 V100 y 272,70 tok/s con 4 V100), lo que lo convierte en un banco de pruebas para medir el beneficio de MTP en producción.
- **Despliegue de modelos sin censura**: la variante `abliterated`/`uncensored` es adecuada para entornos de investigación donde se requiere minimizar rechazos, con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

La model card publica mediciones de velocidad de inferencia (no de calidad) en `V100-SXM2-16GB @ 1,053 MHz`, configuración `#120` de 12 prompts y `512t`, `KV f16`, `relax 0.30`, con `0 mismatches`:

| Hardware y modo | Decode (`+ mtp.vxd`) | Prefill 4K | Prefill 16K | Prefill 32K |
|---|---:|---:|---:|---:|
| 3× V100-16GB NVLink (48 GB, PP-3, 97,9 % VRAM con MTP) | 187,24 tok/s (32,75 s) | 1.421,7 tok/s | 2.965,2 tok/s | 3.528,2 tok/s (9,29 s) |
| 4× V100-16GB NVLink (64 GB, TP-4+EP-4, todo en VRAM) | 272,70 tok/s (`chain7c0.5`; `c3`: 257,67) | 4.511,9 tok/s | 5.863,5 tok/s | 5.841,5 tok/s (5,61 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 46,52 GB en GPU (shard `NL3_32` a `2.96 bpw`) más 28,80 GB de PLE `IQ4_NL` en RAM. Configuraciones verificadas: 3× V100-16GB NVLink (48 GB, ~97,9 % de VRAM) y 4× V100-16GB NVLink (64 GB, todo en VRAM).
- **GPUs recomendadas**: V100 SXM2-16GB en configuraciones de 3 o 4 unidades con NVLink (Volta, `sm_70`). El motor VoltaXceed está orientado a V100 y Titan V; CUDAXceed y sus forks cubren `sm_61..sm_121a`, pero esta cuantización `NL3_32` se ha validado específicamente en V100.
- **Compatibilidad con GPU de consumo**: no cabe en una GPU de consumo individual; requiere entorno multi-GPU de 48 GB o más. No se documentan pruebas en RTX 4090 ni similares.
- **Opciones de despliegue**: VoltaXceed (`vx chat`, `vx serve`) y, en general, los motores de la familia CUDAXceed con fork compatible. `llama.cpp` estándar **no** soporta los tipos `NL3_*`.
- **Latencia y throughput estimados**: 187,24 tok/s de decodificación con 3× V100-16GB; 272,70 tok/s con 4× V100-16GB. Prefill de hasta 5.863,5 tok/s a 16K con 4× V100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-NL3-XXS | 176.943.899.520 (MoE) | no disponible | 187,24 / 272,70 tok/s decode en 3× / 4× V100-16GB | qwen-community-1.0 | Hugging Face, requiere VoltaXceed |
| VX-P6-NL3-XXS (base, karwin7664) | no disponible en la información | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| VX-P6-Uncensored-NL3-CNY256 (64 GB VRAM) | no disponible en la información | no disponible | 297,48 / 315,47 tok/s (32K: 5.850 tok/s) | qwen-community-1.0 | Hugging Face, requiere VoltaXceed `>= v0.1.1` |
| Qwen/Qwen3.8-Flash-Next-Uncensored (orcarouter, fuente `Q8_0`) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de modelos comparables de terceros con benchmarks de calidad en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad de motor**: solo funciona con VoltaXceed `>= v0.1.1` (o forks compatibles de CUDAXceed); `llama.cpp` estándar no soporta los tipos `NL3_*` (tipo 51).
- **Restricciones de licencia**: licencia `qwen-community-1.0` etiquetada como `other`; es necesario revisar el fichero `LICENSE` del repositorio antes de cualquier uso comercial.
- **Naturaleza `uncensored`/`abliterated`**: al estar abliterated, el modelo puede producir contenido no filtrado; requiere revisión y políticas de seguridad propias antes de exponerlo a usuarios finales.
- **Idiomas**: solo se declaran inglés, coreano y chino; no hay soporte documentado de español.
- **Riesgo de alucinación**: no se publican evaluaciones de calidad (MMLU, HumanEval, etc.) que permitan cuantificar el impacto de la cuantización de 3 bits sobre la fidelidad del modelo.
- **Hardware**: no cabe en GPU de consumo individual; requiere 48 GB o 64 GB de VRAM en configuración multi-GPU Volta, además de 28,80 GB de RAM para el PLE.
- **Metadatos incompletos**: la longitud de contexto, los parámetros activos y el detalle de la arquitectura no están documentados en la información disponible.
- **Trazabilidad**: la cuantización es completamente nueva (`copied_from_base_models_bytes = 0`) pero no se incluye comparación sistemática con la fuente `Q8_0` más allá del recuento de `0 mismatches`.
- **Dependencia de `mtp.vxd`**: las velocidades publicadas asumen el uso de `mtp.vxd`; sin él, el rendimiento puede ser inferior.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored (orcarouter): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Versión base de la familia: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Versión 64 GB: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Versión 64 GB Uncensored: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork Volta): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
