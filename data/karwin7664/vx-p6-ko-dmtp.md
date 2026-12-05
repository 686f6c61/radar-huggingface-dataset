# karwin7664/vx-p6-ko-dmtp

## Resumen

`vx-p6-ko-dmtp` es un drafter especulativo bilingüe (coreano e inglés) desarrollado por el usuario karwin7664 para su uso con el motor de inferencia VoltaXceed (v0.1.7 o superior) sobre el modelo objetivo Qwen3.8-Flash-Next. No es un modelo de lenguaje autónomo, sino un componente auxiliar de decodificación especulativa que predice tokens futuros en paralelo para acelerar la generación del modelo principal. Su arquitectura es una red de 5 capas con 616 millones de parámetros totales, empaquetada en 84 tensores BF16 y un tamaño de repositorio de 1,2 GB.

La innovación principal es el mecanismo DMTP (Diffusion-MTP), que combina la cabeza MTP nativa del modelo objetivo (que predice el primer token especulativo, T1) con una pasada bidireccional de 5 capas que genera simultáneamente los tokens T2 a T7. Un selector de candidatos de dos etapas (248K a top-16) refina las predicciones. El drafter está especializado en prosa coreana, código y salidas estructuradas, y se distribuye bajo licencia Apache 2.0.

El modelo está claramente orientado a despliegues en hardware Volta (Tesla V100) con configuración multi-GPU, y su relevancia radica en que ofrece aceleraciones verificadas de hasta 3,05 veces sobre la línea base sin MTP en inferencia single-request, con un rendimiento especialmente bueno en inglés y en contextos largos de hasta 12K tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas bidireccional con acondicionamiento T1 (DMTP, Diffusion-MTP) |
| Parámetros totales | 616.177.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el drafter; el modelo objetivo se ejecuta con `--ctx 16384` en los ejemplos |
| Tipos de cuantización | BF16 (84 tensores); el modelo objetivo usa GGUF |
| Idiomas soportados | coreano (ko), inglés (en); incluye código y salidas estructuradas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (drafter); GGUF para el modelo objetivo |

## Arquitectura y entrenamiento

El drafter es una red de 5 capas con atención bidireccional y `block_size = 8`, que captura taps de las capas 5, 15, 25, 35 y 45 del modelo objetivo (`target_layer_ids = [5, 15, 25, 35, 45]`). El flujo DMTP funciona en dos fases: primero, la cabeza MTP nativa de Qwen3.8-Flash-Next predice T1 y transmite su estado oculto post-normalización (`h_MTP`) de forma asíncrona a la GPU auxiliar mediante `VX_DMTP_P2P`. Después, el drafter fusiona el embedding de T1 con `h_MTP` a través de un `mtp_prefix_conditioner` (con `norm1`, `norm2` y `linear_fc` usando GEMV Q8 fusionado con residual para Volta con M=1) y predice T2 a T7 en una sola pasada. Un `CandidateSelector` de dos etapas reduce 248K candidatos a los 16 mejores para el reranking final.

El entrenamiento se realizó en dos etapas sobre 1.200 prompts estratificados en coreano e inglés (480 de prosa coreana, 300 de código, 240 estructurados y 180 de replay en inglés), con trayectorias objetivo emparejadas mediante `D2TAP02` (t_match del 99,53%) y `MTPHID1`. La etapa 1 consistió en 5 épocas con DDP sobre 6 V100, con una pérdida compuesta de 88% Soft-KL y 12% CE, reduciendo la KL de validación de 2,4586 a 2,3693 y mejorando la precisión p1 en coreano del 55,08% al 58,75% sin olvido en inglés. La etapa 2 añadió 4 épocas con el `CandidateSelector`, reduciendo la pérdida de selección de 0,8715 a 0,7875 y elevando la precisión de reranking del 72,52% al 74,44%.

## Capacidades

- Decodificación especulativa paralela: predice hasta 7 tokens por ventana (T1 a T7) con verificación exacta contra el modelo objetivo.
- Acondicionamiento nativo MTP: aprovecha la cabeza MTP del modelo objetivo para anclar la predicción y reducir la divergencia.
- Prefill con tensor cores en S4: captura taps de 5 capas dentro del prefill fragmentado, reduciendo el TTFT de 12K de 26,25 s a 5,89 s (4,46 veces).
- Soporte multi-slot: procesamiento batcheado en GPU con N de 1 a 8, con fallback automático a MTP nativo a partir de N=4 (`VX_DMTP_BATCH_MIN_CAP=4`).
- Especialización lingüística: optimizado para prosa coreana, inglés, código y salidas estructuradas.
- Verificación de integridad: modo reproducible con comprobación de invariancia y cancelación anticipada, con 0 discrepancias en N=1, 2, 4 y 8.
- No soporta tool calling, agentes ni visión por sí mismo; esas capacidades dependen del modelo objetivo Qwen3.8-Flash-Next.

## Casos de uso

- Aceleración de servidores de inferencia en coreano: el drafter mejora la tasa de aceptación en prosa coreana (KO Avg de 268,62 tok/s frente a 268,07 del MTP nativo) y mantiene la coherencia en textos largos, lo que lo hace adecuado para servicios de generación de contenido en coreano sobre infraestructura V100.
- Despliegue de chat multi-turno con contexto largo: con el prefill S4 y 16K de contexto en el modelo objetivo, el TTFT de 12K se reduce a 5,89 s, lo que permite conversaciones con historial extenso sin penalización severa en la primera respuesta.
- Generación de código en pipelines de desarrollo: la especialización en código (300 prompts de entrenamiento) y la decodificación especulativa aceleran la autocompletación y generación de fragmentos en editores e integraciones de CI/CD.
- Salidas estructuradas y JSON: los 240 prompts estructurados del entrenamiento y el selector de candidatos favorecen la generación de formatos rígidos con menor tasa de error, útil en extracción de datos y APIs.
- Serving concurrente en clústeres V100: con N=2 alcanza 398,57 tok/s en modo estricto y con N=4 iguala al MTP nativo (500,40 tok/s), lo que permite atender múltiples usuarios por nodo sin degradación.
- Investigación en decodificación especulativa: el diseño DMTP con acondicionamiento T1 y selector de dos etapas sirve como banco de pruebas para estudiar tasas de aceptación y trade-offs entre latencia y throughput en GPUs Volta.
- Replicación bilingüe coreano-inglés: el replay en inglés (180 prompts) evita el olvido catastrófico y permite servir ambos idiomas con un único drafter en entornos mixtos.

## Benchmarks y rendimiento

Resultados verificados en 6× Tesla V100-SXM2-16GB (4× NVLink 2.0 TP+EP + 1× PIX Aux, HBM a 1.053 MHz, NL3-CNY256), single-request #120 con 12 prompts y EOS natural (Relax 0.30, chain7c0.5), frente a S1 sin MTP (98,03 tok/s):

| Configuración | Overall (tok/s) | vs No-MTP | Tau media (tok/win) | EN Avg | KO Avg | KO Prose |
|---|---:|---:|---:|---:|---:|---:|
| Solo MTP nativo (4× NV2) | 285,56 | 2,91× | 3,832 | 311,27 | 268,07 | 209,7 |
| 4+1 DFlash2 Gen3 (B=16) | 301,09 | 3,07× | 4,116 | 334,17 | 276,65 | 211,7 |
| 4+1 vx-p6-ko-dmtp (B=8) | 299,32 | 3,05× | 4,294 | 343,56 | 268,62 | 209,5 |

Contexto largo S4 (512 a 12K) y concurrencia:

| Métrica | Valor |
|---|---|
| Media Relax en 6 rangos S4 (512..12K) | 222,07 tok/s |
| Throughput a 512 tokens | 339,2 tok/s |
| TTFT a 12K | 5,89 s |
| Decode a 12K | 226,0 tok/s |
| Consistencia S1 == S2 | 0 discrepancias |
| N=1 Relax / Strict | 299,32 / 268,95 tok/s |
| N=2 Relax / Strict | 410,88 / 398,57 tok/s (+7,2% vs MTP nativo 377,52) |
| N=4 Relax / Strict (fallback automático) | 500,40 / 459,86 tok/s (igual que MTP nativo, <0,1%) |

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 1,2 GB en BF16 (tamaño del repositorio), más el espacio del modelo objetivo Qwen3.8-Flash-Next en GGUF.
- GPU validadas: Tesla V100-SXM2-16GB en configuración de 6 GPUs (4 principales con NVLink 2.0 TP+EP y 1 auxiliar PIX para DMTP).
- GPU consumer: no se han validado configuraciones consumer en la información disponible; el diseño está optimizado para Volta (GEMV Q8 fusionado con M=1).
- Despliegue: exclusivamente mediante VoltaXceed v0.1.7 o superior, con las variables `VX_DFLASH2_MODEL`, `VX_DFLASH2_DEV=1`, `VX_DFLASH2_S4_PREFILL=1` y `VX_DFLASH2_VOCAB`, y el flag `--drafter ./mtp.vxd`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: TTFT de 12K en 5,89 s; decode de 226,0 tok/s a 12K; hasta 500,40 tok/s con N=4 en modo Relax.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput (N=1) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| vx-p6-ko-dmtp | 616 M (drafter) | no disponible (objetivo 16K) | 299,32 tok/s | Apache 2.0 | Hugging Face |
| MTP nativo de Qwen3.8-Flash-Next | 1 capa (cabeza MTP) | el del modelo objetivo | 285,56 tok/s | la del modelo objetivo | integrado en VoltaXceed |
| DFlash2 Gen3 4+1 | no disponible | el del modelo objetivo | 301,09 tok/s | no disponible | VoltaXceed |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: requiere el modelo objetivo Qwen3.8-Flash-Next y el motor VoltaXceed v0.1.7+; no puede usarse de forma independiente.
- Dependencia de hardware específico: validado solo en Tesla V100 con NVLink 2.0 y GPU auxiliar; el rendimiento en otras arquitecturas (Ampere, Hopper, consumer) no está documentado.
- Cobertura lingüística limitada a coreano e inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Riesgo de divergencia en dominios no cubiertos: el entrenamiento usó 1.200 prompts estratificados, por lo que dominios muy alejados (prosa técnica especializada, lenguajes de programación exóticos) pueden reducir la tasa de aceptación.
- El modo Relax 0.30 implica verificación exacta contra el objetivo, pero la precisión de reranking es del 74,44%, lo que deja margen de error en la selección de candidatos.
- Sin datos publicados sobre sesgos, alucinación o robustez adversarial; al ser un drafter, la calidad final del texto depende del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo y el motor VoltaXceed pueden tener condiciones propias que deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido, sin evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base alternativo (uncensored): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
