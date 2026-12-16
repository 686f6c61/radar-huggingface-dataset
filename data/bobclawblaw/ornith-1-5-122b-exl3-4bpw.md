# BobClawblaw/Ornith-1.5-122B-EXL3-4bpw

## Resumen

Ornith-1.5-122B-EXL3-4bpw es una cuantización mixta de precisión del modelo multimodal ornith-ai/Ornith-1.5-122B, un transformer MoE de 122B parámetros totales con 10B activos (denominación 122B-A10B) basado en la arquitectura Qwen3.5-MoE con torre de visión. La publica BobClawblaw y está optimizada específicamente para servir en Apple Silicon mediante Metal 4 y el motor TensorFold, con el objetivo de ejecutar un modelo de más de 100B parámetros en un único equipo macOS con memoria unificada.

La cuantización combina tres estrategias: los 48 capas de expertos MoE enrutados (256 expertos por capa, top-8) están comprimidos a EXL3 4.00 bpw (54,30 GiB), el backbone de texto (373 lineales: atención, Gated DeltaNet, expertos compartidos, embeddings y lm_head) se cuantiza a 8 bits con MLX affine g64 (6,78 GiB) tras fusionar un LoRA BF16 "KL-safe", y la torre de visión se conserva en BF16/F32 sin tocar (860,8 MiB). El resultado ocupa 61,96 GiB (66,53 GB) y mantiene una divergencia KL media de 0,02829 frente a los pesos BF16 originales, con un delta de perplejidad de -2,66%.

Es relevante ahora porque demuestra que un MoE de 122B con visión y contexto extendido a 1M tokens mediante YaRN x4 puede ejecutarse en hardware de consumo profesional (Apple M5 Ultra de 256 GB) con velocidades de decodificación de 100-230 tok/s usando decodificación especulativa DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE Qwen3.5-MoE (122B-A10B) con Gated DeltaNet y torre de visión Qwen-VL de 27 capas |
| Parametros totales | 122B (denominación del modelo base; recuento sin verificar) |
| Parametros activos | 10B (top-8 de 256 expertos enrutados por capa, 48 capas) |
| Longitud de contexto | 1.048.576 tokens con YaRN x4 (contexto nativo no disponible) |
| Tipos de cuantizacion | EXL3 4.00 bpw (expertos MoE), MLX affine 8-bit g64 (backbone), BF16/F32 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 + MLX affine 8-bit + BF16) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-MoE de 122B parámetros con 10B activos, que combina capas de atención con Gated DeltaNet (una variante de atención lineal/SSM híbrida) y una torre de visión Qwen-VL de 27 capas con merger para entrada image-text-to-text. La cuantización de BobClawblaw preserva la torre de visión en BF16 verbatim para no degradar las capacidades multimodales, mientras que el backbone de texto recibe un LoRA BF16 "KL-safe" (v2-a05) fusionado antes de la cuantización a 8 bits, y los expertos MoE se comprimen con EXL3 a 4 bpw con SNR medio de 22,85 dB (gu_snr) y 23,74 dB (dn_snr).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La cuantización sí documenta métricas de fidelidad frente al BF16: KL media de 0,02829 y delta de perplejidad de -2,66%. El modelo está etiquetado con YaRN para extensión de contexto y con dflash2 como drafter de decodificación especulativa asociado (incoai/Ornith-1.5-122B-DFlash2).

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (etiquetas think) y desactivable.
- Razonamiento lógico multi-paso: 10/10 en el gate de lógica con thinking activado, 8/10 sin thinking.
- Capacidades multimodales image-text-to-text: descripción de color y forma, conteo de objetos, disposición espacial, comparación multi-imagen y lectura de gráficos de barras (5/6 en el gate de visión; falla OCR de código).
- Soporte de tool calling y function calling (4/5 en el gate de herramientas; falla el caso named/thinking).
- Comportamiento agéntico multi-turno con caché de prompt (agentic-hermes PASS, 6 respuestas, 4/4 módulos de trail).
- Salida estructurada con restricciones regex (18/18 en el gate de obey, 12/12 paridad drafted == plain).
- Contexto largo verificado: recall exacto tipo needle-in-a-haystack más allá de 262K tokens, con prompts de hasta 430,9K tokens en prefill.
- Decodificación especulativa mediante DFlash2 4-bit con paridad greedy exacta y aceleración de 2,54x de media.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de razonamiento local en Apple Silicon: el modelo ejecuta gates de lógica con 10/10 a 204 tok/s medios (pico 317,2 tok/s) en un M5 Ultra de 256 GB, lo que permite usarlo como asistente privado sin salida a la nube para tareas de análisis y resolución de problemas.
- Atención al cliente con contexto largo: gracias a la ventana de 1M tokens con YaRN x4 y al recall exacto verificado más allá de 262K, puede mantener conversaciones multi-turno con historiales extensos o documentación de producto completa cargada en contexto.
- Procesamiento de documentos e imágenes: la torre de visión BF16 permite extraer información de gráficos, comparar múltiples imágenes y analizar disposición espacial, útil en pipelines de revisión documental donde el OCR de código no sea crítico.
- Generación de código en pipelines locales: el gate de código alcanza 232,3 tok/s con decodificación especulativa y 163,3 tok/s drafted frente a 62,0 tok/s plain (2,63x), adecuado para autocompletado y generación en entornos de desarrollo sin GPU dedicada.
- Salida estructurada para integración con APIs: el gate de structured output pasa 18/18 con paridad entre drafted y plain y devuelve HTTP 400 ante regex inválidas, lo que lo hace apto para generar JSON validado en backends de servicios.
- Agentes multi-turno con herramientas: el gate agentic-hermes pasa con 6 respuestas y 4/4 módulos de trail, con TTFT medio de 0,84 s y 88,8% de caché caliente, adecuado para orquestación de agentes con llamadas a funciones.
- Análisis de repositorios o corpus extensos: el prefill de 139,7K tokens a 1.645,7 tok/s y de 430,9K a 750,4 tok/s permite indexar y consultar bases de código o documentación de gran tamaño en una sola pasada.

## Benchmarks y rendimiento

Resultados verificados con recipe-harness en 1x Apple M5 Ultra 256 GB, YaRN x4, contexto 1.048.576, drafter 4-bit y visión activada:

| Gate | Resultado | Velocidad |
|---|---|---|
| Lógica (thinking on, max_tokens=50176) | 10/10 (100%) | 204,0 tok/s avg (pico 317,2) |
| Lógica (thinking off, max_tokens=4096) | 8/10 (80%) | 189,7 tok/s avg |
| Visión (torre BF16) | 5/6 (83,3%) | 85,1 tok/s |
| Structured output | 18/18 obey, 12/12 paridad | no disponible |
| Tools | 4/5 | no disponible |
| ASM | 3/4 | 157,4 tok/s |
| Sampling y prompt cache | 9/9 paridad seeded | TTFT 0,068 s en caché |
| Agentic hermes | PASS (6 respuestas, 4/4 trail) | turno 1: 3.289,9 tok/s, 88,8% caché |
| Chain | PASS 4/4 | no disponible |

Decodificación especulativa (DFlash2 4-bit, paridad greedy exacta 4/4):

| Workload | Drafted | Plain | Aceleración |
|---|---:|---:|---:|
| Prose | 110,8 tok/s | 62,1 tok/s | 1,78x |
| Code | 163,3 tok/s | 62,0 tok/s | 2,63x |
| Structured | 209,4 tok/s | 62,1 tok/s | 3,37x |
| List | 147,5 tok/s | 62,1 tok/s | 2,38x |

Prefill en frío (1M YaRN x4):

| Longitud de prompt | Thinking off | Thinking on | Mejora vs MLX-4bit |
|---:|---:|---:|---:|
| 2,2K | 3.323,4 tok/s (0,67 s) | 2.853,8 tok/s | +12,2% |
| 8,8K | 3.406,8 tok/s (2,57 s) | 3.415,6 tok/s | +16,3% |
| 35,0K | 2.904,7 tok/s (12,07 s) | 2.876,6 tok/s | +31,8% |
| 139,7K | 1.645,7 tok/s (84,90 s) | 1.637,8 tok/s | +16,5% |
| 430,9K (NIAH) | 750,4 tok/s (574,3 s) | no disponible | no disponible |

Fidelidad frente a BF16: AvgKL = 0,02829; dPPL = -2,66%.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 61,96 GiB (66,53 GB) de pesos; con prompt cache de 12 GiB y overhead del motor, se recomienda al menos 128 GB de memoria unificada, y el autor valida en 256 GB.
- GPU objetivo: Apple Silicon con Metal 4 (M5 Ultra 256 GB es la configuración de referencia verificada).
- No está diseñado para GPUs NVIDIA/AMD: el formato EXL3 + MLX affine y el motor TensorFold son específicos de Apple Silicon (macOS arm64).
- Cabe en GPU de consumo: no en el sentido habitual; requiere un Mac con memoria unificada de gama alta (M5 Ultra o similar).
- Opciones de despliegue: TensorFold (rama feat/ornith-exl3-metal4, commit 4ff5217de9 sobre upstream b333fa36c7) con la receta ornith-15-122b-exl3-m5-ultra. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 38-74 ms en hello, 0,05-0,08 s en decode ruler, 0,84 s medio en agentic; decodificación de 62 tok/s plain hasta 232,3 tok/s con drafter según workload; prefill de 3.406,8 tok/s a 8,8K y 750,4 tok/s a 430,9K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-EXL3-4bpw | 122B totales / 10B activos | 1M (YaRN x4) | 10/10 lógica, 5/6 visión, 204 tok/s en M5 Ultra | MIT | Hugging Face + TensorFold (Apple Silicon) |
| Ornith-1.5-122B (base BF16) | 122B / 10B activos | no disponible | referencia de fidelidad (KL 0,02829) | MIT | Hugging Face |
| MLX-4bit 4bpw (referencia interna del autor) | 122B / 10B activos | 1M | prefill 12-32% más lento que EXL3 | MIT | no disponible como repo público en la información |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; la comparativa se limita a las variantes del propio modelo documentadas por el autor.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para Apple Silicon con Metal 4 y TensorFold; no hay soporte documentado para CUDA ni para motores estándar como vLLM, llama.cpp u Ollama.
- La cuantización introduce pérdida frente al BF16: KL media de 0,02829 y delta de perplejidad de -2,66%, aceptable pero no nula.
- El gate de visión falla en OCR de código (5/6), por lo que no es fiable para extracción de texto de capturas de código.
- El gate de herramientas falla en el caso named/thinking (4/5), lo que puede afectar a tool calling con nombres dinámicos en modo thinking.
- El gate de lógica sin thinking baja a 8/10 (falla river-capacity y adversarial-pigeonhole); el modo thinking es necesario para razonamiento complejo.
- El gate de ASM falla 1 de 4 casos (3/4).
- El recuento de parámetros de 122B procede de la denominación del modelo base y está marcado como sin verificar por Hugging Face.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe.
- El contexto de 1M depende de YaRN x4; el contexto nativo del modelo base no está documentado.
- Licencia MIT: permite uso comercial, pero el modelo base y el drafter DFlash2 tienen sus propias condiciones que conviene revisar.
- El repo tiene 52 descargas y 0 likes en el momento de la consulta; es una cuantización comunitaria con validación limitada a un único hardware (M5 Ultra 256 GB).
- La torre de visión se sirve en BF16 (860,8 MiB), lo que añade memoria y cómputo frente a una versión cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-EXL3-4bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Drafter especulativo: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Motor TensorFold (rama): https://github.com/BobClawblaw/TensorFold/tree/feat/ornith-exl3-metal4
- Receta de serving macOS: https://github.com/BobClawblaw/ornith-15-122b-exl3-m5-ultra
- Dashboard de telemetría: https://recipes.c21r.com/target/ornith-15-122b-exl3-m5/
- Gate rápido: https://recipes.c21r.com/target/ornith-15-122b-exl3-m5/20261212-232507-quick/
- Prefill: https://recipes.c21r.com/target/ornith-15-122b-exl3-m5/20261212-232938-prefill/
- Diffs de lógica: https://recipes.c21r.com/logic/ornith-15-122b-exl3-m5/
