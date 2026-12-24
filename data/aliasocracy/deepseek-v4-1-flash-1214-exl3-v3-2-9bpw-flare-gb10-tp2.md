# aliasocracy/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Flare-GB10-TP2

## Resumen

DeepSeek-V4.1-Flash-1214 en su variante EXL3 v3 de 2,9 bits por peso (bpw), empaquetada por el usuario aliasocracy como núcleo de ejecución Flare firmado (Hyperflare) para dos nodos NVIDIA DGX Spark / GB10 con arquitectura SM121, memoria unificada de 128 GB por nodo y transporte dual-rail ConnectX-7 RoCEv2 en configuración TP=2. El modelo es multimodal (image-text-to-text) y está orientado a inferencia distribuida de nivel local en hardware de escritorio de gama alta, emulando un despliegue tensor-parallel sin depender de GPUs de centro de datos.

Se trata de una cuantización de tipo EXL3 (mul1) con un promedio de 2,92 bpw: 32 capas MoE a 3,0 bpw, 8 capas MoE intermedias a 2,5 bpw, expertos densos MLA/shared a 5,0 bpw, indexadores dispersos y `lm_head` a 6,0 bpw, 3 capas DSpark MTP a 4,0 bpw, tablas Engram FP8 sin cuantizar (188,8 GiB) y visión en BF16. El modelo base procede de deepseek-ai/DeepSeek-V4.1-Flash-1214 (vía la cuantización intermedia Mia-AiLab).

Es relevante porque demuestra que un modelo de razonamiento de escala DeepSeek puede ejecutarse con precisión razonable (KLD de 0,00985 nats según la fuente original) en 2× DGX Spark, con decodificación de 52–56 tok/s en C1 y agregada de hasta 220 tok/s en C16, aunque con un compromiso claro: sacrifica capacidad de KV cache y ancho de banda frente a cuantizaciones más agresivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE (32+8 capas MoE, expertos densos MLA/shared, indexadores dispersos, 3 capas DSpark MTP); componente vision multimodal; tablas Engram; nativo SM121/GB10, runtime Flare TP=2 |
| Parámetros totales | no disponible (recuento declarado por la fuente, no verificado) |
| Parámetros activos | no disponible (estructura MoE confirmada, pero sin dato explícito de activos por token) |
| Longitud de contexto | no disponible en la metadata; hasta 128K en pruebas de prefill; KV cache FP8 MLA soporta ~2,01M–2,08M tokens en modo 1 |
| Tipos de cuantización | EXL3 (mul1) 2,92 bpw promedio; MoE 3,0/2,5 bpw; MLA/shared 5,0 bpw; `lm_head` 6,0 bpw; MTP 4,0 bpw; NVFP4 en draft head; FP8 en Markov head y Engram; GPU vision en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors; runtime Flare firmado (no cargable por Transformers, vLLM, SGLang, ExLlamaV3 ni llama.cpp) |

## Arquitectura y entrenamiento

La información disponible en la model card no detalla el proceso de entrenamiento original (datos, número de tokens, composición del dataset, RLHF/DPO) de DeepSeek-V4.1-Flash-1214. Lo que sí se describe con detalle es la arquitectura de cuantización y empaquetado de este núcleo Hyperflare: un modelo multimodal de escala DeepSeek con capas MoE dispersas (32 a 3,0 bpw, 8 a 2,5 bpw), expertos densos MLA/shared a 5,0 bpw, indexadores dispersos a 6,0 bpw, y tres capas DSpark MTP (multi-token prediction) a 4,0 bpw que habilitan decodificación especulativa.

Sobre las innovaciones técnicas registradas: el núcleo Flare está compilado nativamente y autotuneado para SM121, ejecuta TP=2 sobre dos nodos GB10 por ConnectX-7 RoCEv2, incorpora KV cache MLA en FP8, tablas Engram en FP8 sin cuantizar (188,8 GiB), y opciones de despliegue como `--memory-limit` para decidir si las tablas Engram residen en disco o en RAM, `--row-shard-prefill`, `--vocabulary-parallel-sampling` y `--embedding-table-resident-scales`. La cuantización se describe como "lossy" con un KLD de 0,00985 nats reportado por la fuente (Mia-AiLab), 97,14 % de acuerdo Top-1 y una diferencia de PPL de -0,23 % frente al modelo de referencia. No se especifican datos de entrenamiento, ni proceso de alineamiento (RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento avanzado; medido con GPQA Diamond (90,91 % en 198 preguntas con el servidor Flare en 2× GB10).
- Visión multimodal (pipeline image-text-to-text): procesamiento de imágenes con componente vision en BF16.
- Razonamiento extendido con trazas largas; la model card recomienda `max_tokens >= 32768` para no truncar cadenas de pensamiento en tareas STEM difíciles.
- Decodificación especulativa soportada vía 3 capas DSpark MTP (draft head NVFP4).
- Soporte multiidioma: inglés y chino.
- Capacidades de codificación, matemáticas y agentes: no confirmadas explícitamente en la información disponible, aunque las tareas STEM de GPQA sugieren cierta capacidad de razonabilidad matemática.
- Tool calling / function calling y uso como agente multi-paso: no confirmado en la información disponible.
- Paralelismo tensor (TP=2) y vocabulario paralelo nativos en el runtime.

## Casos de uso

- Razonamiento STEM en local: ejecutar GPQA Diamond o problemas de física/química/biología con razonamiento extendido en 2× DGX Spark, permitiendo trazas de hasta 32K tokens sin truncar. El modelo lo acredita con 90,91 % en el benchmark completo.
- Procesamiento multimodal de documentos y capturas: conversión de imagen+texto a texto con visión en BF16, adecuado para tareas de extracción de información y descripción de imágenes.
- Evaluación de modelos cuantizados para investigación: usar este núcleo Flare como referencia para medir KLD, PPL o degradación frente al modelo base FP8/BF16 en un despliegue local.
- Servidores de inferencia de alta concurrencia en clúster de escritorio: hasta 16 solicitudes concurrentes con throughput agregado de ~220 tok/s (C16), apropiado para equipos pequeños que quieran servir un modelo de razonamiento a través de una API HTTP local.
- Prefill de contexto largo: prefill frío sin caché de 2,5K a 4,5K tok/s en ventanas de 1,5K–15K, y de ~4K tok/s en 8K–128K; útil para resumir artículos o transcripciones extensas.
- Experimentación con decodificación especulativa: probar el rendimiento de las capas MTP DSpark en un hardware accesible y validar configuraciones de cuantización mixta entre capas MoE.
- Despliegue en redes de investigación aisladas: al ser un núcleo firmado con pesos safetensors y licencia MIT, puede servirse sin dependencias de nubes externas y con total control de la red local.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| WikiText-2 Perplexity | 2,9614 PPL | 10 × 2048, `template=false`, `add_bos=false`, servidor Flare en 2× GB10, KV MLA FP8 + Engram en disco |
| GPQA Diamond | 90,91 % (180/198) | 198 preguntas, `max_tokens=32768`, C16/C12; 9/198 superaron 16.384 tokens, 2/198 llegaron al tope de 32.768 |
| KLD vs. referencia (fuente Mia-AiLab) | 0,00985 nats (FP16) / 0,01014 nats (INT8) | 123 conversaciones 4K, 128.774 tokens evaluados, Engram externo FP8 |
| Top-1 agreement | 97,14 % | Mismo conjunto que el KLD |
| PPL cuantizado vs. referencia | 2,3265 vs. 2,3318 (-0,23 %) | Mismo conjunto |
| Throughput decodificación C1 | 52,45 tok/s (modo 1) / 56,02 tok/s (modo 2) | Mediana, 2× GB10, 273 GB/s por nodo |
| Throughput agregado C4 / C8 / C16 | 107 / 156 / 218 tok/s (modo 1); 107 / 158 / 220 tok/s (modo 2) | Idem |
| Prefill frío sin caché | 3.956–4.493 tok/s (8K–128K, modo 1); 2.685–4.415 tok/s (1,5K–15K, modo 2) | Idem |

## Requisitos de hardware

- Nodos requeridos: 2 nodos NVIDIA DGX Spark / GB10 (SM121, 128 GB de memoria unificada cada uno), interconectados por ConnectX-7 RoCEv2 dual-rail.
- Memoria unificada: 103,9 GiB de pesos residentes por rank; 105,19 GiB de asignaciones fijas incluyendo chunk de prefill de 4096 tokens, concurrencia 16, row-shard-prefill y vocabulario paralelo.
- Modo 1 (`--memory-limit -4G`, Engram en disco): 109,53 GiB cargados por GPU; KV cache FP8 MLA de 1,7–1,8 GiB = 2,01M–2,08M tokens de KV, ~6,9 GiB de `MemAvailable` restantes.
- Modo 2 (`--memory-limit -2G --embedding-table-resident-scales`): 112,42 GiB cargados por GPU (2,9 GiB de escalas Engram en RAM), menor latencia C1.
- No cabe en GPUs consumer convencionales: requiere arquitectura GB10/SM121 y el runtime nativo Flare.
- Opciones de despliegue: exclusivamente el runtime Flare / Hyperflare de NVIDIA (GitHub: NVIDIA/hyperflare-inference). No soporta Transformers, vLLM, SGLang, ExLlamaV3 ni llama.cpp.
- Latencia y throughput: 52–56 tok/s C1, hasta 220 tok/s C16, prefill de 2,5K–4,5K tok/s.
- Espacio en disco: repo de 451,2 GB; núcleo con Engram FP8 incluido de 425,9 GB (396,7 GiB, 99 archivos).

## Comparativa con modelos similares

| Modelo | Cuantización | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base FP8/BF16) | BF16/FP8 (referencia) | no disponible | Referencia para KLD/PPL | no disponible en la información | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw (Mia-AiLab) | EXL3 2,92 bpw | no disponible | KLD 0,00985 nats, 97,14 % Top-1 agreement | no disponible en la información | Hugging Face (Mia-AiLab) |
| Esta variante aliasocracy (Hyperflare GB10 TP2) | EXL3 2,92 bpw + Engram FP8 + visión BF16 | no disponible; KV hasta ~2,08M tokens | 90,91 % GPQA; 2,9614 PPL Wikitext-2 | MIT | Hugging Face (aliasocracy) |

No se han encontrado en la información disponible otros modelos cuantizados comparables para 2× DGX Spark / GB10 TP=2.

## Limitaciones y advertencias

- Cuantización lossy de 2,92 bpw: la model card advierte mayor varianza en razonamiento multi-paso largo en comparación con checkpoints FP8/BF16.
- Riesgo de truncado en cadenas de pensamiento si `max_tokens < 32768`: 9 de 198 preguntas de GPQA superaron los 16.384 tokens.
- Restricción de ejecución severa: el núcleo solo se ejecuta con el runtime Flare firmado de NVIDIA sobre 2× GB10/SM121; no se puede cargar en frameworks estándar ni en GPUs no soportadas.
- Elevado uso de memoria: 109,53–112,42 GiB por GPU en modo 1 y 2, lo que deja muy poco margen de KV cache y ancho de banda.
- Idiomas limitados a inglés y chino; no se especifican capacidades en otros idiomas.
- Sesgos y alucinaciones: no se reportan análisis de sesgo ni tasas de alucinación en la información disponible.
- Procedencia: los datos de rendimiento (PPL, GPQA, throughput) son mediciones publicadas por el autor en su propia model card; no constan en fuentes independientes.
- Repo de gran tamaño (451,2 GB) y 0 descargas en el momento del análisis, lo que sugiere una comunidad muy reducida; los benchmarks de calidad proceden de la fuente intermedia Mia-AiLab, con KLD inferior del 0,23 % de PPL.
- No se confirma soporte de tool calling ni de agentes; no asumir esas capacidades en producción sin validación.

## Enlaces

- Repo Hugging Face: https://huggingface.co/aliasocracy/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Flare-GB10-TP2
- Modelo base (deepseek-ai): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización intermedia (Mia-AiLab): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Runtime Flare / Hyperflare de NVIDIA: https://github.com/NVIDIA/hyperflare-inference
