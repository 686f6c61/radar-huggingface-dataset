# jaynet-orch/Qwen4-35B-A3B-MXFP4-W4A8-SABER

## Resumen

Qwen4-35B-A3B-MXFP4-W4A8-SABER es un pack de inferencia autocontenido publicado por el usuario jaynet-orch que empaqueta el modelo Qwen4-35B-A3B de Qwen Team (Alibaba Cloud) en formato MXFP4 con activaciones W4A8, junto con la tabla PLE host-streamed, una torre de visión en BF16 y un drafter especulativo DFlash2. No se trata de un checkpoint estándar de transformers ni de un GGUF, sino de un conjunto de packs binarios nativos para el motor Saber JayNet (v0.13.0+), un fork del Saber Engine de GGZ14 orientado a GPUs AMD RDNA4.

El modelo base es un transformer MoE de 40 capas con 4-stream Hyper-Connections, atención híbrida Gated DeltaNet más QSA dispersa top-512 con GQA de 8 cabezas, y 256 expertos en la capa MoE. El pack está dimensionado para ejecutarse en TP=2/EP=2 sobre dos AMD Radeon AI PRO R9700 (32 GiB cada una), con un footprint en disco de 63,61 GB y un uso de VRAM de aproximadamente 13,15 GiB por rank a 262.144 tokens de contexto.

Su relevancia radica en que demuestra un stack completo de cuantización de bajo nivel (MXFP4 W4A8), decodificación especulativa sin pérdida y visión nativa sobre hardware AMD consumer/prosumer, algo poco habitual en el ecosistema, dominado por CUDA. La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`): 40 capas, 4-stream Hyper-Connections, atencion hibrida Gated DeltaNet + QSA dispersa top-512 GQA8, 256 expertos |
| Parametros totales | 35B (segun nombre del modelo base; desglose no disponible) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura; detalle no disponible) |
| Longitud de contexto | 262.144 tokens validados (QSA dispersa se activa por encima de 2.050 tokens) |
| Tipos de cuantizacion | MXFP4 W4A8 (pesos W4, activaciones A8; `lm_head=w4`, `mxfp4_gemm_folded` para M > 64) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Packs binarios nativos Saber JayNet (`rank0/`, `rank1/`, `shared/`, `ple/`, `vision/`, `dflash2/`); no es transformers ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos, combinando atención híbrida: Gated DeltaNet (atención lineal con estado recurrente) y QSA (atención dispersa top-512 con 8 cabezas GQA). Incorpora 4-stream Hyper-Connections, un mecanismo de conexiones residuales multi-flujo, y una tabla PLE (n-gram) de 38,15 GiB que se sirve desde host mediante un streamer LRU con caché de página del sistema operativo. El pack incluye además una torre de visión en BF16 (852 MiB por rank, 333 registros, 3D M-RoPE) extraída del proyector FP32 publicado por Unsloth.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. El pack de jaynet-orch no reentrena el modelo: aplica cuantización MXFP4 W4A8 con un packer propio (`saber qwen4-w4a8-pack`) y añade un drafter especulativo DFlash2 de 754 MiB en BF16 con `block_size=8` y taps en las capas [19, 23, 27, 31, 35]. La innovación técnica destacable es la decodificación especulativa acoplada sin pérdida (`--no-spec-couple` como opt-out) con verificación multi-fila de GDN y PLE sin rollback, además de captura HIP-Graph a través de decode/verify denso y QSA dispersa, y caché de prefijo residente en dispositivo de 8 GiB.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y matemáticas (capacidad heredada del modelo base; sin benchmarks publicados en este pack).
- Generación de código (capacidad del modelo base; no validada en los benchmarks del pack).
- Visión: pipeline image-text-to-text con torre BF16 nativa, staging 3D M-RoPE y servicio automático de `image_url` cuando `vision/rank0.pack` está presente.
- Decodificación especulativa DFlash2 integrada, con paridad exacta greedy 4/4 frente a referencia BF16 en CPU.
- Servidor HTTP compatible con la API de OpenAI de forma autónoma (JayNet Orchestrator es opcional).
- Caché de prefijo con reporte de `usage.prompt_tokens_details.cached_tokens`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el autor lo designa como "primary JayNet brain" en estado Production Ready.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens validados y caché de prefijo de 8 GiB, puede mantener sesiones extensas con historial completo sin truncamiento, adecuado para atención al cliente o análisis de documentos largos.
- Análisis de imágenes en pipelines documentales: la torre de visión BF16 permite procesar capturas, diagramas o documentos escaneados junto con texto en una sola llamada image-text-to-text.
- Inferencia sobre hardware AMD RDNA4: el pack está optimizado para dos Radeon AI PRO R9700, lo que permite desplegar un MoE de 35B en estaciones de trabajo con GPUs AMD en lugar de CUDA.
- Servicio de API compatible con OpenAI: Saber JayNet expone endpoints estándar, de modo que se puede integrar como backend en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de cliente.
- Generación de código asistida en local: aunque no hay benchmarks específicos, el modelo base es de propósito general; el servidor local permite integrarlo en editores o pipelines de CI/CD sin dependencia de la nube.
- Prototipado de decodificación especulativa: el pack incluye DFlash2 con taps y configuración documentada, útil para investigadores que quieran medir throughput con y sin drafting acoplado (181,2 tok/s frente a 137,5 tok/s en contexto corto).
- Evaluación de cuantización MXFP4 W4A8: sirve como referencia reproducible para estudiar el impacto de W4A8 en calidad y latencia sobre un MoE de 35B.

## Benchmarks y rendimiento

Medidos en 2× AMD Radeon AI PRO R9700 con HIP Graphs ON, MXFP4 W4A8 + DFlash2, contexto 262K, 1 slot:

| Carga / contexto | Prefill | Decode | Notas |
|---|---:|---:|---|
| Contexto corto (46–48 tok, greedy T=0) | — | 181,2 tok/s | Paridad exacta 4/4 greedy frente a referencia BF16 en CPU |
| Contexto corto (sampled T=1.0, top_p=0.95, top_k=20) | — | 137,5 tok/s | Drafting DFlash2 acoplado sin pérdida |
| QSA dispersa @ 8,5K–8,8K tokens | 4.650 tok/s | 157,9 tok/s (greedy) / 119,1–142,6 tok/s (sampled) | Prefill multi-CTA con MAX_ROWS=256 |
| QSA dispersa @ 31,8K tokens | 4.408 tok/s | 113,4 tok/s (sampled T=1.0) | 5,0× speedup de prefill frente a v0.12.0 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: aproximadamente 13,15 GiB por rank a 262K de contexto y 1 slot (target + DFlash2 + 8 GiB de caché de prefijo), más 852 MiB por rank si se activa visión.
- GPU objetivo: 2× AMD Radeon AI PRO R9700 (32 GiB VRAM cada una, RDNA4 / `gfx1201`, PCIe). Se requieren dos GPUs (TP=2 / EP=2).
- No cabe en una única GPU consumer; el pack está diseñado para el par R9700. Compatibilidad con otras GPUs AMD o NVIDIA no está documentada.
- Almacenamiento: NVMe rápido con 63,61 GB para el pack completo (incluye tabla PLE de 38,15 GiB).
- RAM de host: se recomienda al menos 16 GiB libres (`PLE_CACHE_MIB=4096` más caché de página del SO para `ple_table.bin`).
- Motor de despliegue: Saber JayNet v0.13.0+ (rama `jaynet-integration`). No compatible con transformers, llama.cpp, vLLM, TGI ni Ollama.
- Throughput: 181,2 tok/s en greedy corto, 113–158 tok/s en contextos de 8K–32K. Prefill de 4.400–4.650 tok/s en QSA dispersa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4-W4A8-SABER | 35B (A3B) | 262.144 | Apache-2.0 | Packs binarios Saber JayNet, 2× R9700 |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible en esta ficha | Apache-2.0 | Pesos originales; requiere motor compatible |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (A3B) | no disponible | Apache-2.0 | GGUF; llama.cpp / Ollama |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter (754 MiB) | no aplica | Apache-2.0 | BF16, drafter especulativo |

La comparativa de rendimiento frente a estas alternativas no está disponible: no hay benchmarks publicados del modelo base ni de las variantes GGUF en la información proporcionada. La diferencia principal del pack de jaynet-orch es su orientación exclusiva a hardware AMD RDNA4 y su formato binario propietario del motor Saber JayNet.

## Limitaciones y advertencias

- No es un checkpoint estándar: requiere Saber JayNet v0.13.0+ (rama `jaynet-integration`); el Saber Engine upstream de GGZ14 no incluye el ejecutor Qwen4-35B-A3B, el streamer PLE, el drafter DFlash2 ni la torre de visión.
- Dependencia de hardware muy específica: solo validado en 2× AMD Radeon AI PRO R9700 (gfx1201); no hay evidencia de funcionamiento en otras GPUs.
- Sesgos conocidos: no disponible en la información proporcionada; se heredan los del modelo base.
- Riesgo de alucinación: no evaluado en este pack; no hay benchmarks de calidad publicados.
- Idiomas soportados: no disponible; la model card no documenta cobertura lingüística.
- Licencia Apache-2.0 permite uso comercial, pero el pack incluye componentes de terceros (Qwen Team, RadixArk, Unsloth, GGZ14) cuyas condiciones deben revisarse en `LICENSE` y `NOTICE`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-08) sin validación comunitaria.
- El estado "Production Ready" es una declaración del autor, no una certificación independiente.
- El rendimiento depende de NVMe rápido y RAM de host suficiente; un almacenamiento lento degradará el streaming de la tabla PLE de 38,15 GiB.

## Enlaces

- Hugging Face: https://huggingface.co/jaynet-orch/Qwen4-35B-A3B-MXFP4-W4A8-SABER
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF con proyector de visión: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Saber JayNet: https://github.com/jspawn/saber-jaynet
- Saber Engine original: https://github.com/GGZ14/saber-engine
