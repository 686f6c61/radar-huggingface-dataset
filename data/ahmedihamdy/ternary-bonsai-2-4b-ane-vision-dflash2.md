# ahmedihamdy/Ternary-Bonsai-2-4B-ANE-vision-DFLASH2

## Resumen

Ternary-Bonsai-2-4B-ANE-vision-DFLASH2 es una conversión a Core ML del modelo multimodal Qwen3.5-4B, cuantizado de forma ternaria (2 bits) a partir de la variante de Prism ML (`prism-ml/Ternary-Bonsai-2-4B-mlx-2bit`) y empaquetado para ejecutarse íntegramente en el Apple Neural Engine (ANE). Lo publica el usuario `ahmedihamdy` y está pensado para servirse con Astronomical, una aplicación macOS de código abierto (Apache 2.0) para IA local en Apple Silicon.

El modelo combina 32 capas de decodificador híbridas (24 capas de Gated DeltaNet agrupadas y 8 de Grouped-Query Attention), una torre de visión de 24 bloques (ViT, `hidden = 1024`, salida 2560) y una ventana de contexto nativa de 128K tokens (131.072). Su rasgo diferencial es la decodificación especulativa DFlash2 (`block_size = 16`) implementada también en ANE mediante un drafter de 6 capas, con todas las funciones compiladas como ML Programs multifunción y `MLState` persistente, verificando 0 operaciones fuera del ANE.

La relevancia actual reside en el objetivo de ejecución local completamente privada en Mac: el bundle declara 0 GB de memoria GPU/MLX y 0 % de uso de GPU, con aceleraciones de hasta 2,97× en completado de código respecto a la línea base ANE. Es un artefacto orientado a despliegue en hardware Apple Silicon, no a entrenamiento ni a investigación de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas de decodificador (24 Gated DeltaNet agrupadas + 8 Grouped-Query Attention), más torre de visión ViT de 24 bloques y drafter DFlash2 de 6 capas |
| Parametros totales | 4B (modelo base Qwen3.5-4B); el repositorio ocupa 5,76 GB en disco y 10,7 GB de tamaño de repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K), con cinco niveles: 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantizacion | Ternaria de 2 bits (pesos empaquetados con escalas y sesgos afines fp16 y signos Hadamard); codebooks Q8 afines de grupo 64 para selector de candidatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`mlmodelc`, ML Program multifunción) con `MLState`; además ficheros .bin (embeddings, codebooks, position embeddings) |

## Arquitectura y entrenamiento

La arquitectura se hereda de Qwen3.5-4B y se adapta a un esquema híbrido en el que la mayoría de capas (24 de 32) son Gated DeltaNet agrupadas, con `deltanet_head_count: 32` y `deltanet_key_head_count: 16`, y las 8 restantes son Grouped-Query Attention. El decodificador se reparte en 4 chunks de 8 capas (`chunk_00` a `chunk_03`, 920 MiB cada uno), cada uno con 20 funciones multifunción que cubren los cinco niveles de contexto y las operaciones `prompt_128`, `prompt_32`, `reply_1` y `verify_16`. La cabeza de vocabulario (`output_head.mlmodelc`, 639 MiB) es multifunción con 248.320 tokens y tres funciones (`main`, `verify_16`, `draft_15`).

La cuantización ternaria procede de la variante de Prism ML (`Ternary-Bonsai-2-4B-mlx-2bit`), con pesos empaquetados de 2 bits, escalas y sesgos fp16 y transformada de Hadamard (`prism_hadamard_qwen35`). Sobre esa base se añade un selector de candidatos con codebooks Q8 afines de grupo 64 (`selector_codebooks.bin`, 129 MiB, `rank = 256`). El drafter DFlash2 (`drafter.mlmodelc`, 626 MiB) implementa `draft_round_16` e `ingest_context_64` con `sliding_window = 4096`. La torre de visión (`vision_tower.mlmodelc`, 632 MiB) es un ViT de 24 bloques con fusión de parches 2×2 en tres buckets (`patches_256`, `patches_576`, `patches_1024`) y una tabla de posiciones aprendidas de 48×48 en fp16. Todo se encadena con IOSurface sin copia y `MLState` persistente (30 buffers por chunk de 8 capas).

No hay información disponible sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni sobre si hubo RLHF o DPO; se trata de un artefacto de conversión, no de un entrenamiento desde cero.

## Capacidades

- Generación de texto, razonamiento y conversación multi-turno con contexto largo de hasta 128K tokens.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante torre ViT integrada, con resolución de entrada variable en tres buckets.
- Generación y completado de código, con rendimiento destacado en tareas de código y código estructurado.
- Decodificación especulativa nativa en ANE (DFlash2, `block_size = 16`) con verificación de hasta 16 tokens por ronda y control adaptativo de coste en tiempo real.
- Ejecución 100 % en Apple Neural Engine: 80 funciones de decodificador, 3 de cabeza, 3 buckets de visión y 2 de drafter verificadas con 0 operaciones fuera del ANE.
- Compatibilidad con los niveles de contexto 8K, 16K, 32K, 64K y 128K como funciones separadas del ML Program.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Completado de código en IDE local: con DFlash2 alcanza 55,0 tok/s en completado de código frente a 18,5 tok/s de la línea base ANE (2,97×) en un M5 Pro, lo que lo hace apto para autocompletado interactivo sin salir del Mac.
- Generación de código estructurado (por ejemplo, funciones con esquema fijo): el drafter mantiene hasta 7,35 tokens aceptados por ronda, con 165 tokens de borrador aceptados en 26 rondas, lo que reduce el número de pasadas del decodificador.
- Asistentes privados sobre documentos largos: la ventana nativa de 128K y los cinco niveles de contexto permiten cargar contratos, informes o bases de código extensas sin recuperación externa.
- Procesamiento local de capturas y documentos escaneados: la torre ViT (`384×384`, `512×384`, `576` y `1024` parches) permite describir imágenes, extraer texto de capturas o resumir diagramas con 70,8 ms de preprocesado visual en 384×384.
- Chat conversacional con privacidad por diseño: el servidor local de Astronomical expone una API local y mantiene 0 GB de memoria GPU, adecuado para entornos con requisitos de confidencialidad.
- Aplicaciones de escritorio macOS con IA embebida: al ser un bundle Core ML multifunción con `MLState`, se integra en apps Swift/SwiftUI sin dependencias de MLX ni de frameworks GPU.
- Evaluación y prototipado de cuantización ternaria: sirve como referencia reproducible para comparar fidelidad de logits (coseno 0,999945 en fin de prompt) y acuerdo top-1 (37/37) frente a la referencia GPU.

## Benchmarks y rendimiento

| Carga de trabajo (T = 0,7; 0,0 GB GPU) | Línea base Pure ANE (`reply_1`) | DFlash2 Pure ANE (`block_size = 16`) | Mejora / aceptación |
|---|---:|---:|---|
| Completado de código (`code_cell_t07`) | 18,5 tok/s | 55,0 tok/s | 2,97× (5,46 tokens mantenidos/ronda) |
| Código estructurado (`chat_fib_t07`) | 18,4 tok/s | hasta 7,35 mantenidos/ronda | 165 tokens de borrador aceptados en 26 rondas |
| Chat mixto / prosa (`chat_bst_t07`, `prose_story_t07`) | 18,4–18,5 tok/s | 17,2–18,7 tok/s | El guard adaptativo mantiene velocidad cuasi basal en prosa |

Prefill y fidelidad:

| Métrica | Valor |
|---|---|
| Prefill de texto a 1,5K tokens | 502–524 tok/s |
| Prefill de texto a 5K tokens (nivel 8K) | 605–607 tok/s |
| Paridad de logits al final del prompt | Coseno 0,999945 (`non_finite = 0`) |
| Acuerdo top-1 codicioso frente a referencia GPU | 37/37 (100 %) |
| Torre de visión 384×384 | 70,8 ms, coseno 0,998755 |
| Torre de visión 512×384 | 164,8 ms, coseno 0,998253 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros benchmarks de conocimiento o razonamiento; las métricas anteriores son de sistema y fidelidad numérica, no de calidad de tarea.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Apple Neural Engine; las mediciones se realizaron en un Apple M5 Pro con 48 GB de memoria unificada y macOS 15+.
- Memoria: el bundle ocupa 5,76 GB en disco (6.179.449.144 bytes) y declara 0,0 GB de memoria GPU/MLX; la memoria unificada debe cubrir como mínimo el peso del bundle más los `MLState` (30 buffers por chunk de 8 capas).
- GPU: no requiere GPU dedicada; 0 % de uso de GPU por diseño. No aplica a A100, H100 ni RTX 4090.
- Despliegue: Astronomical (app macOS de código abierto), con API local documentada; también puede cargarse con la librería Core ML directamente (formato `mlmodelc` con ML Program multifunción).
- Latencia y throughput: 502–607 tok/s de prefill según longitud; 18,4–18,5 tok/s de decodificación base y hasta 55,0 tok/s con DFlash2 en completado de código; torre de visión entre 70,8 y 164,8 ms por imagen.
- No hay datos de requisitos en plataformas no Apple.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Ternary-Bonsai-2-4B-ANE-vision-DFLASH2 | 4B (2 bits ternarios) | 128K | Core ML, solo ANE en Apple Silicon | Apache 2.0 |
| prism-ml/Ternary-Bonsai-2-4B-mlx-2bit | 4B (2 bits ternarios) | No disponible | MLX, Apple Silicon (GPU) | No disponible |
| Qwen/Qwen3.5-4B | 4B | No disponible | Pesos originales (safetensors, presumiblemente) | No disponible |
| Otras alternativas de 4B multimodal en local | No disponible | No disponible | No disponible | No disponible |

Los tres primeros forman la cadena de derivación: el modelo original de Qwen, la cuantización ternaria de Prism ML y esta conversión a Core ML con decodificación especulativa DFlash2 y torre de visión. La diferencia clave entre la variante MLX y esta es el destino de cómputo (GPU frente a ANE) y el añadido del drafter DFlash2 y del pipeline DFlash2 sobre contexto largo.

## Limitaciones y advertencias

- Exclusividad de plataforma: requiere Apple Silicon con Apple Neural Engine y macOS 15+; no es ejecutable con vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache 2.0 heredada del modelo base, con `NOTICE.txt` de terceros; el repositorio no detalla restricciones adicionales, pero conviene revisar los avisos incluidos.
- No hay datos de sesgos, idiomas soportados ni evaluación de calidad de tarea (MMLU, HumanEval, GSM8K) en la información disponible.
- Riesgo de alucinación estándar en modelos de 4B cuantizados de forma agresiva; la cuantización ternaria introduce además error de recuperación de pesos, con coseno 0,999945 en el punto medido (fin de prompt) pero sin cifras equivalentes a lo largo de generaciones largas.
- El rendimiento de la decodificación especulativa depende del tipo de tarea: el guard adaptativo de tiempo real hace que en prosa el modelo quede cerca de la velocidad base (17,2–18,7 tok/s) en lugar de acelerar.
- Las cifras publicadas son mediciones del autor en un único equipo (M5 Pro, 48 GB) y no han sido replicadas de forma independiente.
- El tamaño de contexto de 128K se ofrece como funciones separadas por nivel; el uso simultáneo de niveles altos incrementa la huella de `MLState`.
- No se documenta soporte explícito de tool calling ni de agentes, por lo que no debe asumirse en producción sin validación.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-4B-ANE-vision-DFLASH2
- Modelo base ternario de Prism ML: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Astronomical (web): https://getastronomical.com/
- Astronomical (repositorio): https://github.com/aosama/astronomical
- Última release macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
- Discord: https://discord.gg/E8a5qmhRhr
