# doth4580/Qwen4-35B-A3B-VeloQ1-2.26bpw

## Resumen

Qwen4-35B-A3B-VeloQ1-2.26bpw es un pack de cuantización post-entrenamiento publicado por el usuario doth4580 sobre el modelo multimodal Qwen/Qwen4-35B-A3B de Alibaba Qwen. No se trata de un modelo nuevo, sino de una compresión agresiva del original (113,68 GB en BF16) hasta 24,84 GiB en disco (26,67 GB), un factor de reducción de 4,26x, manteniendo la arquitectura híbrida MoE del modelo base: 30 capas GDN, 10 capas QSA, 4-Stream Hyper-Connection, tabla PLE de 128 dimensiones, ViT de 27 capas y cabeza MTP.0 nativa, con 256 expertos y top-8, y contexto de 1M de tokens.

La receta VeloQ1 combina tres niveles de tratamiento: los expertos enrutados del MoE (31.488 matrices) se almacenan en contenedores TFP5 v5 con asignación de tasa variable por experto (RTAQ), calibración Hessiana y re-resolución de escalas acoplada (JointQ), mientras que el núcleo denso usa CHALICE-NVFP4 con auto-fallback a BF16, y la columna vertebral, el ViT y la cabeza MTP.0 se mantienen en BF16. El resultado son 2,26 bits por peso de media en el MoE, con protección específica de los expertos críticos para la terminación del razonamiento.

La relevancia práctica es que permite ejecutar un modelo de 35B activos con visión y contexto de hasta 1M en una única NVIDIA DGX Spark (GB10, 128 GiB de memoria unificada coherente), dejando unos 95 GiB libres para caché KV. Requiere el runtime veloGB10 v0.8.4 o superior, por lo que no es un artefacto portable a llama.cpp o vLLM estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE: 30x GDN + 10x QSA + 4-Stream Hyper-Connection, SwiGLU, PLE 128-dim, ViT 27 capas, MTP.0 nativa |
| Parametros totales | 2.969.905.811 (según safetensors del repo de cuantización); modelo base declarado como 35B |
| Parametros activos | No disponible con precisión; top-8 de 256 expertos |
| Longitud de contexto | 1M tokens (modelo base); 256K–1M en caché KV según runtime |
| Tipos de cuantizacion | VeloQ1 híbrida de 3 niveles: Asym-TFQ5 trellis L=16 variable-rate (2,26 bpw MoE), CHALICE-NVFP4 (núcleo denso), NVFP4 (tabla PLE/Engram), BF16 (spine, ViT, MTP.0) |
| Idiomas soportados | en, zh, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + contenedores TFP5 v5 (moe_L00..L39.tffp5, moe_mtp.tffp5) + pw_v5_tables.bin |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas GDN (Gated Delta Network) con capas QSA (atención), más conexiones hiperbólicas de 4 flujos, una tabla PLE (Per-Layer Embedding) de 128 dimensiones y una cabeza MTP.0 (Multi-Token Prediction) nativa. El bloque MoE cuenta con 256 expertos con enrutamiento top-8 y activación SwiGLU. La componente de visión es un ViT de 27 capas que habilita el pipeline image-text-to-text. El contexto nativo es de 1M de tokens.

La cuantización VeloQ1 aplica una asignación de tasa variable por experto basada en sensibilidad Hessiana: los 31.488 matrices SwiGLU se distribuyen en cuatro niveles (T0 a T3) con tasas de 2,00 a 3,33 bpw. Destaca la protección de 167 expertos críticos para la terminación del razonamiento (identificador de token de cierre think), fijados a 3,33 bpw para evitar bucles de terminación por debajo de 2,5 bits. El proceso incluye atenuación secuencial de deriva (CMPQ, lambda 0,05), re-resolución acoplada de escalas con búsqueda Viterbi en trellis de L=16 (JointQ, 99,99% de aceptación media) y una permutación de signos Hadamard aprendida (GHA) absorbida en las escalas sin coste en tiempo de ejecución. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text del modelo base permite entrada de imagen y texto con salida textual.
- Razonamiento multi-paso con modo thinking: el modelo base emplea etiquetas think, y la cuantización protege específicamente los expertos asociados a la terminación de ese bloque.
- Generación de código: el idioma "code" figura entre los soportados, y el modelo base está orientado a tareas de programación.
- Capacidades multilingües limitadas a inglés, chino y código.
- Contexto largo de hasta 1M tokens, lo que habilita tareas de recuperación y resumen sobre documentos extensos.
- Decodificación especulativa: soporta borradores DWarp-v2 y Dflash2, así como la cabeza MTP.0 nativa incluida en el pack, con especulación sin pérdida para temperatura mayor que cero.
- Tool calling y function calling: no se especifica explícitamente en la información disponible; debe verificarse contra la model card del modelo base.

## Casos de uso

- Razonamiento multimodal sobre documentos técnicos: el modelo puede procesar capturas, diagramas o páginas escaneadas junto con texto y razonar sobre ellos, aprovechando el ViT de 27 capas y el contexto de hasta 1M tokens para mantener varios documentos en una sola sesión.
- Análisis de repositorios de código completos: con 256K–1M de contexto disponible, es viable cargar módulos enteros o varios ficheros relacionados y pedir refactorizaciones o auditorías de seguridad que requieran visión global del proyecto.
- Asistente de investigación con memoria de prefijo persistente: el runtime veloGB10 permite pools de prefijo persistentes, de modo que un mismo contexto de investigación se reutiliza entre consultas sin recomputar el prompt, reduciendo latencia en sesiones iterativas.
- Servicio de inferencia en hardware de borde de altas prestaciones: al caber en una DGX Spark con unos 95 GiB libres para caché KV, se puede desplegar un endpoint multimodal con contexto de 256K para equipos que no disponen de centros de datos con múltiples H100.
- Generación de código asistida con borradores especulativos: combinando el pack con el drafter DotH-DWarp-v2-NVFP4 (448 MiB) se acelera la decodificación en tareas de autocompletado de código, donde la distribución de tokens es predecible.
- Evaluación de cuantizaciones extremas en investigación: el pack documenta con detalle las tasas por experto y las métricas de deriva (H_SNR por capa), lo que lo convierte en un artefacto útil para estudiar el impacto de la cuantización sub-3-bit en modelos MoE híbridos.
- Procesamiento de conversaciones multi-turno largas en inglés o chino: la ventana de 1M tokens y la protección de la terminación del razonamiento permiten mantener diálogos extensos con modo thinking sin degradación prematura del cierre de bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas del proceso de cuantización: 2,2582 bpw medios en el MoE, 99,99% de aceptación media en JointQ, y valores de H_SNR por capa (L38 = 20,65 dB, L39 = 21,14 dB, MTP.0 = 20,87 dB). No se aportan cifras de MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al modelo original.

## Requisitos de hardware

- VRAM/memoria estimada: 24,84 GiB (26,67 GB) para los pesos; el runtime recomienda dejar unos 95 GiB libres para caché KV en configuraciones de 256K–1M.
- GPU recomendada: NVIDIA DGX Spark (GB10, sm_121a, 128 GiB de memoria unificada coherente) es el objetivo declarado. El pack está etiquetado para Blackwell (nvfp4, bf12, gb10).
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU consumer; el formato TFP5 y el runtime veloGB10 son específicos de GB10.
- Opciones de despliegue: exclusivamente veloGB10 v0.8.4 o superior (gb10_inference). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona decodificación especulativa sin pérdida con DWarp-v2 y MTP.0, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VeloQ1-2.26bpw | 2,97B en safetensors del pack (base 35B) | 1M | 2,26 bpw MoE + NVFP4 + BF16 | Apache 2.0 | Hugging Face, runtime veloGB10 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B | 1M | BF16 (113,68 GB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B NVFP4 (referencia de la model card) | 35B | 1M | NVFP4 (46,92 GB) | Apache 2.0 | No especificado en la información |
| Qwen4-35B-A3B-VeloQ1-2.67bpw (pack previo del mismo autor) | 35B | 1M | 2,67 bpw fijo Asym-TFQ5 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime propietario: solo funciona con veloGB10 v0.8.4+ sobre GB10; no es portable a ecosistemas estándar como llama.cpp, vLLM u Ollama.
- Idiomas limitados a inglés, chino y código; el rendimiento en castellano no está garantizado ni documentado.
- Cuantización sub-3-bit: aunque se protegen 167 expertos críticos, existe riesgo de degradación en tareas de razonamiento largo y de terminación de bloques think fuera de los expertos protegidos.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización; no se documentan evaluaciones de fidelidad tras la compresión.
- Sesgos: no se aporta información sobre sesgos conocidos del modelo base ni sobre su evaluación.
- La licencia Apache 2.0 permite uso comercial, pero el runtime veloGB10 puede tener sus propias condiciones que deben revisarse por separado.
- El número de parámetros reportado por safetensors (2,97B) no coincide con la designación 35B del modelo base; conviene verificar la integridad del pack antes de desplegarlo en producción.
- El pack tiene 51 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ1-2.26bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime veloGB10 v0.8.4: https://github.com/sf-stav/veloGB10/releases/tag/v0.8.4
- Guía de configuración: https://github.com/sf-stav/veloGB10/blob/v0.8.4/docs/usage-guides/QWEN4_35B_SETUP.md
- Metodología VeloQ: https://veloengine.ai/veloq.html
- Drafter DWarp-v2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Drafter DWarp-v2 BF16: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Drafter Dflash2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-Dflash2-NVFP4
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper GHA: https://arxiv.org/abs/2612.01389
- Paper adicional citado: https://arxiv.org/abs/2611.22019
