# beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantización de precisión mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario beamster (beamivalice) para su motor de inferencia Sushi sobre Apple Silicon. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros nominales; los pesos safetensors reales del pack suman 28.924.685.715 parámetros. Esta versión reduce el peso en GPU a 14,66 GiB mediante cuantización STQ (Sushi Trellis Quantization), lo que permite ejecutar un MoE de esta escala en Macs con 24 o 32 GB de memoria unificada.

La innovación principal es el esquema de cuantización por componentes: los expertos enrutados usan formato PAIR1 con mezcla K2.5/K3.0/K4.0 (media de 3,00 bits por peso), el tronco denso y el lm_head usan SPEC1 K6.0 con trellis, y las partes sensibles (torre de visión, routers, normas) se mantienen en BF16/F32. Se incluye además una capa MTP (multi-token prediction) para decodificación especulativa y una tabla N-gram PLE de 38,15 GiB que reside en SSD y se mapea en memoria, no en GPU.

El resultado es relevante para desarrolladores que quieren servir un MoE de ~29.000 millones de parámetros reales con contexto de hasta 1M de tokens en hardware de consumo Apple, con una calidad medida de 0,0998 de KLD media frente a la referencia BF16 y un 90,78% de acuerdo top-1 en el fixture 8cat. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa MTP y torre de visión; cuantización STQ |
| Parámetros totales | 28.924.685.715 (pesos reales del pack safetensors); el nombre comercial indica 35B-A3B |
| Parámetros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con `--kv-quant 8 --mtp --mtp-head-kv-quant --vision`; 49,5k en presupuesto de 18 GiB y 468k en 24 GiB |
| Tipos de cuantización | STQ PAIR1 K2.5/K3.0/K4.0 (expertos enrutados, media 3,00 bpw); STQ SPEC1 K6.0 (tronco denso y lm_head); 8-bit affine (embeddings, HC, puertas GDN, proyecciones PLE, MTP denso); BF16/F32 (visión, routers, normas); BF16 (tabla N-gram PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx); shards BF16 separados para la tabla N-gram PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa en la parte enrutada, según detalla la model card. Incorpora además componentes propios de la familia Qwen4: puertas GDN (Gated Delta Net), proyecciones PLE (probabilistic lookup embeddings) con una tabla N-gram de 128 shards, una torre de visión y una capa MTP (multi-token prediction) hiperconectada con QSA+MoE que actúa como draft para decodificación especulativa. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo. El proceso aplicado es STQ con ventana de 16 para PAIR1 (expertos) y ventana de 15 para SPEC1 (tronco), con 2 épocas de alineación KL extremo a extremo para ajustar la cuantización a la distribución del modelo BF16. La capa MTP se cuantiza por separado a PAIR1 K4.0. Adicionalmente se incluye un adaptador LoRA de razonamiento en bucle (Looped-Qwen4-35B-A3B v1.0, Open-Channel v4 delta_rms_match, 22,8 MiB) bajo el directorio `loop/`, desactivado por defecto: el comportamiento estándar con T=1 no cambia salvo que se active `--loop`.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto muy largo (hasta 1M de tokens en configuración completa).
- Procesamiento de visión: la torre de visión se conserva en BF16, por lo que el modelo acepta entradas de imagen (requiere flag `--vision`).
- Decodificación especulativa mediante la capa MTP integrada, con ganancias de throughput en decode.
- Razonamiento en bucle opcional (Looped Reasoning) activable con `--loop` y `--loop-depth`, con variante LoopCD-Hidden.
- Tabla N-gram PLE para lookup de embeddings probabilísticos, servida desde SSD.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente local de contexto largo en Mac: con 468k tokens de contexto en un presupuesto de 24 GiB (Mac de 32 GB), se puede cargar documentación extensa, bases de código o historiales completos en una sola ventana y consultarlos de forma conversacional.
- Análisis de repositorios de código: la combinación de MoE con ~3B activos y cuantización de 3 bpw permite indexar y razonar sobre proyectos medianos en un portátil Apple, sin GPU dedicada.
- Procesamiento de documentos con imágenes: la torre de visión en BF16 permite extraer y razonar sobre capturas, diagramas o páginas escaneadas dentro del mismo flujo de contexto largo.
- Generación asistida con decodificación especulativa: la capa MTP ofrece 252-268 tok/s de decode en M5 Ultra, adecuada para aplicaciones interactivas de escritura o chat en local.
- Investigación sobre cuantización: el pack sirve como referencia reproducible para evaluar KLD y acuerdo top-1 de STQ frente a BF16 en un MoE grande, con fixtures publicados (8cat, code8-prose8).
- Despliegue en estaciones de trabajo Apple para prototipado de agentes: el contexto de 1M y la tabla PLE en SSD permiten mantener sesiones de agente de larga duración sin agotar la memoria unificada.
- Razonamiento iterativo con Looped Reasoning: activando `--loop --loop-depth 3` se puede forzar refinamiento en tareas de matemáticas o lógica, a costa de mayor latencia.

## Benchmarks y rendimiento

Calidad (KLD frente a referencia BF16, medida con `sushi kld compare`, contexto 8192):

| Fixture | KLD media (to-EOS) | KLD completa | Acuerdo top-1 |
|---|---:|---:|---:|
| 8cat (16×512) | 0,099802 | 0,103756 | 90,78% |
| code8-prose8 (16×512) | 0,069216 | 0,070166 | 92,28% |
| 8cat en serving kv8 | 0,103204 | no disponible | 90,76% |
| code8-prose8 en serving kv8 | 0,069797 | no disponible | 92,26% |

Throughput (`sushi bench`, Apple Silicon M5 Ultra 256 GB, `--mtp --kv-quant 8 --mtp-head-kv-quant`):

| Contexto | Prefill (tok/s) | TTFT | Decode (tok/s, MTP) |
|---|---:|---:|---:|
| 4k | 7.159 | 0,61 s | 252,1 |
| 8k | 6.979 | 0,64 s | 268,4 |
| 16k | 6.906 | 1,24 s | 234,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU residente: 14,66 GiB de pesos (11,40 GiB expertos enrutados + 2,27 GiB tronco/lm_head/embed_tokens + 442,4 MiB MTP + 576,1 MiB visión).
- Factura total del modelo: 16,15 GiB incluyendo arenas y márgenes; cabe en un presupuesto de 18 GiB (Mac de 24 GB) con 49,5k de contexto, y en 24 GiB (Mac de 32 GB) con 468k de contexto usando `--kv-quant 8 --mtp --mtp-head-kv-quant --vision`.
- Contexto completo de 1M tokens: 32,08 GiB de factura GPU total (33,08 GiB sin `--mtp-head-kv-quant`).
- Almacenamiento: 53,08 GiB en disco (14,93 GiB de pesos + 38,15 GiB de shards BF16 de la tabla N-gram PLE, solo en SSD, 0 GiB en GPU).
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior; el benchmark se ejecutó en M5 Ultra de 256 GB. No hay datos para GPU NVIDIA (A100, H100, RTX 4090) porque el pack es específico para MLX/Sushi.
- Cabe en GPU de consumo Apple (Mac de 24 GB y 32 GB) con las configuraciones indicadas; no se ha validado en GPU de consumo NVIDIA.
- Despliegue: motor Sushi (`sushi serve`, `sushi bench`, `sushi memory-bill`, `sushi kld compare`); librería MLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,61 s a 4k y 1,24 s a 16k; decode de 234,8-268,4 tok/s con MTP en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-3bpw | 28,9B reales (35B-A3B nominal) | Hasta 1M | STQ 3 bpw medio | Apache 2.0 | Hugging Face, motor Sushi/MLX |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B-A3B | No disponible en la información | BF16 | Apache 2.0 | Hugging Face |
| Looped-Qwen4-35B-A3B | 35B-A3B | No disponible | No disponible | No disponible | Hugging Face (adaptador LoRA) |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización agresiva (3,00 bpw medios en expertos): introduce degradación medible, con KLD media de ~0,10 en 8cat y ~0,07 en code8-prose8, y un 7-9% de desacuerdo top-1 frente a BF16.
- El pack está diseñado exclusivamente para el motor Sushi sobre Apple Silicon (MLX); no es portable a vLLM, llama.cpp u otros runtimes sin conversión.
- La tabla N-gram PLE ocupa 38,15 GiB en SSD y se accede por mmap/sharded pread: el rendimiento depende fuertemente de la velocidad del disco.
- El contexto de 1M requiere 32,08 GiB de memoria GPU; en Macs de 24 GB hay que limitarse a ~49,5k tokens.
- El Looped Reasoning está desactivado por defecto y puede alterar el comportamiento si se activa; no se documentan sus efectos sobre la calidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales del modelo base.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del adaptador Looped incluido.
- Solo 343 descargas y 1 like en el momento de la consulta: ecosistema pequeño, menor validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Sushi: https://github.com/beamivalice/sushi
- Adaptador Looped-Qwen4-35B-A3B: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
