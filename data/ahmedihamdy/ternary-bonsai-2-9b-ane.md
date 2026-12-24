# ahmedihamdy/Ternary-Bonsai-2-9B-ANE

## Resumen
Ternary-Bonsai-2-9B-ANE es una conversión a Core ML del modelo ternario Prism ML Ternary-Bonsai-2-9B (derivado de Qwen/Qwen3.5-9B) publicada por el usuario ahmedihamdy, orientada a ejecutar inferencia multimodal (texto e imagen) íntegramente sobre la Apple Neural Engine (ANE) en Macs con Apple Silicon. El modelo conserva la ventana de contexto nativa de 128K tokens (131.072) e incluye la torre de visión de 27 bloques, compilada como ML Programs multifunción con estado persistente (`MLState`) y encadenamiento IOSurface sin copia.

La propuesta técnica es un transformer híbrido con 24 capas de Gated DeltaNet agrupada y 8 capas de Grouped-Query Attention, con cuantización ternaria procedente de la línea Bonsai de Prism ML y rotaciones Walsh-Hadamard factorizadas de Kronecker (H_4096 = H_64 ⊗ H_64) para reducir el peso de las matrices de rotación en la SRAM de 32 MiB del ANE. El resultado declarado es `off_ane = 0` en 60 funciones de decodificador, la cabeza de vocabulario no atada (248.320 × 4.096) y 3 buckets de visión.

Es relevante porque demuestra un despliegue local multimodal de 9B con 0 GB de memoria GPU/MLX, throughput medido en un M5 Pro de 48 GB (hasta 465 tok/s en prefill y 12,8 tok/s en decode) y paridad de logits frente a la referencia GPU (coseno 0,999968 en 1.548 tokens). El repo pesa 9,7 GB, la licencia es Apache 2.0 y la librería es `coreml`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas grouped Gated DeltaNet + 8 capas Grouped-Query Attention (32 capas), con torre de visión ViT de 27 bloques; compilado como Core ML ML Program multifunción sobre ANE |
| Parametros totales | ~9B (cuantización ternaria) |
| Parametros activos | no disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | 131.072 tokens (128K), con cinco niveles: 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantizacion | Ternaria (origen 2-bit MLX: `prism-ml/Ternary-Bonsai-2-9B-mlx-2bit`); cabezas de vocabulario no atadas; opción híbrida de LM head Metal 2-bit (`lm_head.bin`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlmodelc` (ML Program multifunción, con `MLState`), más `lm_head.bin` opcional para el modo híbrido Metal |

## Arquitectura y entrenamiento
El modelo es un transformer híbrido derivado de Qwen3.5-9B y convertido por Prism ML a una representación ternaria. A nivel de arquitectura destacan: `hidden_size = 4.096`, `intermediate_size = 12.288`, 24 capas de Gated DeltaNet agrupada (16 cabezas de clave hacia 32 cabezas de valor, con expansión `repeat_interleave` de Q/K dentro del grafo) y 8 capas de Grouped-Query Attention. La cabeza de vocabulario está no atada, con dimensiones 248.320 × 4.096, y la torre de visión tiene 27 bloques con `hidden_size = 1.152`, `intermediate = 4.304` y salida a 4.096.

La innovación de despliegue principal es la factorización de Kronecker de las rotaciones Walsh-Hadamard de Prism a 4.096 dimensiones (H_4096 = H_64 ⊗ H_64): en lugar de materializar matrices densas de 32–96 MiB, cada rotación se ejecuta como dos convoluciones 4D 1×1 que comparten un kernel H_64 deduplicado de 8 KiB, con escalado 1/8 por factor. Según la model card, la verificación con `MLComputePlan` reporta 0 operaciones fuera del ANE en 60 funciones de decodificador, la cabeza de salida y 3 buckets de visión, con solo 388 pesos fusionados sobre ~9B parámetros (0,000004%). No se proporcionan detalles sobre el corpus de preentrenamiento, número de tokens, procesos de RLHF o DPO, ni sobre las etapas de ajuste del modelo base.

## Capacidades
- Generación de texto conversacional con ventana nativa de 128K tokens, gestionada mediante cinco niveles de contexto (8K, 16K, 32K, 64K, 128K).
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), con torre de visión ViT de 27 bloques; la card reporta 144 tokens visuales para una imagen de 384×384 y 192 tokens visuales para 512×384.
- Ejecución íntegra en Apple Neural Engine con 0 operaciones fuera del ANE según `MLComputePlan`, sin uso de GPU ni memoria MLX (0,0 GB).
- Decodificación con estado persistente (`mlstate`) y encadenamiento IOSurface sin copia, orientado a reducir la latencia por token en ANE.
- Modo híbrido opcional con LM head Metal 2-bit (`lm_head.bin`) para acelerar la cabeza de vocabulario (de 7,13 ms a 1,21 ms, factor 5,9×) manteniendo paridad de coseno 1,000000.
- Soporte de prompts largos de código: prefill medido de 462–465 tok/s en un prompt de 5.004 tokens.
- Capacidades de tool calling, agentes, modo thinking o audio: no disponibles en la información proporcionada.

## Casos de uso
- Asistente de programación local en Mac: un prompt de 5.004 tokens de código se preprocesa a 462–465 tok/s y se decodifica a 12,8 tok/s, suficiente para autocompletado y refactorización con privacidad total al no salir los datos del equipo.
- Chat conversacional multimodal sin nube: la torre de visión procesa imágenes de 384×384 en 86 ms y de 512×384 en 195,1 ms, permitiendo describir capturas, diagramas o documentación escaneada en herramientas de escritorio.
- Análisis de documentos largos: con 128K tokens nativos y niveles de contexto gestionados (8K a 128K), el modelo puede ingerir informes extensos o repositorios completos en aplicaciones de macOS con memoria unificada.
- Integración en la aplicación Astronomical: el modelo se sirve de forma nativa en esa app gratuita (Apache 2.0, escrita en Rust y Swift) con API local (`local-api.html`), apto para construir flujos internos sin acceso a red.
- Prototipado de agentes de escritorio en Apple Silicon: la ejecución sobre ANE libera la GPU por completo (0,0 GB), lo que permite ejecutar en paralelo otras tareas gráficas o de cómputo mientras el modelo responde.
- Evaluación comparativa de planes de ejecución Core ML: el repo puede servir como caso de referencia para medir colocación de operaciones con `MLComputePlan` en chips M-series (M5 Pro verificado).
- Inferencia offline en entornos regulados: la licencia Apache 2.0 y la ejecución 100 % local sobre ANE facilitan despliegues sin salida de datos en ámbitos donde el cloud está restringido.

## Benchmarks y rendimiento
Los datos disponibles son mediciones de rendimiento y fidelidad de la conversión, no de capacidades del modelo base. Todas las cifras proceden de un Apple M5 Pro con 48 GB de memoria unificada, macOS 15+, `temperature = 0.7`, `top_p = 0.95`, `top_k = 20`, con `off_ane = 0`.

| Métrica | Modo | Resultado |
|---|---|---|
| Prefill (prompt corto de 65 tok) | Pure ANE | 179 tok/s; TTFT 363,9 ms |
| Prefill (prompt de 1.548 tok) | Pure ANE | 369–399 tok/s; TTFT 4,20 s |
| Prefill (prompt de 5.004 tok) | Pure ANE | 462–465 tok/s; TTFT 10,83 s |
| Prefill (prompt de 5.004 tok) | Híbrido Metal LM head | 468 tok/s; TTFT 10,69 s |
| Decode | Pure ANE | 12,8 tok/s; 78,0 ms/tok |
| Decode | Híbrido Metal LM head | 13,2 tok/s; 75,9 ms/tok |
| Cabeza de vocabulario aislada | ANE vs Metal 2-bit | 7,13 ms vs 1,21 ms (5,9×) |
| Coseno de logits fin de prompt (1.548 tok) | ANE vs GPU | 0,999968 (`non_finite = 0`) |
| Coincidencia top-1 greedy (39/39) | ANE vs GPU | 100 % |
| Torre de visión 384×384 (144 tokens) | ANE vs GPU | 86,0 ms; coseno 0,999453 |
| Torre de visión 512×384 (192 tokens) | ANE vs GPU | 195,1 ms; coseno 0,999143 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

## Requisitos de hardware
- VRAM: 0,0 GB de memoria GPU/MLX en modo Pure ANE; el repositorio ocupa 9,7 GB en disco. Modo híbrido Metal opcional: ~0,27 GB de memoria GPU.
- GPU: Apple Silicon exclusivamente (Core ML y Apple Neural Engine); el rendimiento declarado se midió en Apple M5 Pro con 48 GB de memoria unificada. No aplica a GPU NVIDIA ni AMD.
- Compatibilidad consumer: solo Macs con Apple Silicon y macOS 15+ (según la model card); no cabe en GPUs convencionales porque el formato es Core ML para ANE.
- Despliegue: aplicación Astronomical para macOS (Apache 2.0), con API local documentada; no se mencionan runtimes adicionales como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a `.mlmodelc`.
- Latencia: 78,0 ms/token en decode Pure ANE (12,8 tok/s); 75,9 ms/token en modo híbrido (13,2 tok/s); TTFT de 363,9 ms para 65 tokens y 10,83 s para 5.004 tokens.
- Compilación inicial: la primera carga compila `.mlmodelc` a la caché `coreml_model_cache` de macOS, lo que introduce una penalización puntual de arranque; Astronomical automatiza esta compilación en segundo plano tras la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Ternary-Bonsai-2-9B-ANE | ~9B, ternario | 128K | No disponible (calidad); decode 12,8 tok/s en M5 Pro ANE | Apache 2.0 | Hugging Face, `coreml` |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | ~9B, 2-bit MLX | Según modelo base | Rendimiento MLX no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | Según modelo base | Rendimiento no disponible | Apache 2.0 | Hugging Face |
| Formatos GGUF 9B comparables (familia Qwen) | ~9B | Variable | no disponible | Variable | no disponible |

La información disponible no permite comparar métricas de calidad ni de throughput con alternativas que no se hayan evaluado en el mismo hardware; las cifras de ANE no son comparables directamente con runtimes GPU/CPU.

## Limitaciones y advertencias
- La cuantización ternaria introduce pérdida de precisión frente al modelo base; la card aporta paridad de logits frente a la referencia GPU del propio modelo ternario, no frente a Qwen3.5-9B en precisión completa.
- El modelo está restringido a Apple Silicon y Core ML; no puede ejecutarse en Linux, Windows ni GPUs NVIDIA/AMD con este formato.
- La ejecución depende de `MLState` y de operaciones de ANE específicas de funciones multifunción; la compatibilidad con versiones de Core ML o chips ANE anteriores a macOS 15 y a la microarquitectura verificada (M5 Pro) no está garantizada.
- La primera carga implica compilación de `.mlmodelc` en la caché del sistema; los tiempos de arranque en frío pueden ser significativos.
- El throughput de decode (12,8–13,2 tok/s) es bajo para aplicaciones de generación extensa en tiempo real.
- Riesgo de alucinación, sesgos lingüísticos y culturales, y calidad en idiomas distintos del inglés: no disponibles en la información proporcionada, por lo que deben evaluarse antes de producción.
- Soportes como tool calling, agentes, modo thinking o idiomas declarados no se especifican; no deben asumirse.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas, aunque la card advierte de los términos de los modelos base (`prism-ml/Ternary-Bonsai-2-9B-mlx-2bit` y `Qwen/Qwen3.5-9B`), todos Apache 2.0.
- El modelo base Qwen3.5-9B y el pipeline `image-text-to-text` aparecen en los metadatos, pero la card no documenta los datos de entrenamiento ni los idiomas, por lo que no se puede verificar su cobertura multilingüe.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-9B-ANE
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Aplicación Astronomical: https://getastronomical.com/
- Repositorio GitHub de Astronomical: https://github.com/aosama/astronomical
- Última release macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
- Comunidad Discord: https://discord.gg/E8a5qmhRhr
- Descarga para Mac: https://getastronomical.com/ (botón `assets/download-for-mac.svg`)
