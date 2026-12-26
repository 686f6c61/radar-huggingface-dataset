# ahmedihamdy/Ternary-Bonsai-2-2B-ANE

## Resumen

Ternary-Bonsai-2-2B-ANE es una conversión a Core ML del modelo Ternary-Bonsai-2-2B (derivado de Qwen/Qwen3.5-2B mediante la herramienta Bonsai de Prism ML) que busca ejecutar inferencia multimodal de texto e imagen íntegramente sobre la Apple Neural Engine (ANE) de los Macs con Apple Silicon. Lo desarrolla el autor ahmedihamdy y se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 5,2 GB y la librería `coreml` como interfaz de carga.

El modelo resuelve un problema concreto: ofrecer un LLM local de 2B parámetros con contexto nativo de 128K tokens, torre de visión y decodificación especulativa (DFlash2) sin consumir memoria de GPU (0,00 GB de RAM de GPU/MLX). Su relevancia radica en que todos los decodificadores, la cabeza de vocabulario multifunción de 248.320 tokens, la torre Vision Transformer de 24 bloques y el borrador especulativo de 4 capas se compilan como ML Programs multifunción con `MLState` persistente y encadenado de `IOSurface` sin copias.

Según las mediciones publicadas en la model card sobre un Apple M5 Pro con 48 GB de memoria unificada, el modelo alcanza 61,2 tok/s en decodificación de código estructurado con decodificación especulativa (`block_size = 8`), 1.731 tok/s de prefill para 5K y una recarga en caliente de 3,36 s, verificados con 0 operaciones fuera de la ANE en 48 funciones compiladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-2B) con DeltaNet y decodificación especulativa DFlash2; compilado como Core ML ML Program multifunción |
| Parametros totales | ~2B (modelo base Qwen/Qwen3.5-2B); pesos ternarios derivados de prism-ml/Ternary-Bonsai-2-2B-mlx-2bit |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K nativos (131.072 tokens), con niveles 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantizacion | Ternaria (2 bits) según el modelo base mlx-2bit; el paquete Core ML empaqueta pesos fp16 para la ruta ANE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`mlmodelc`, `mlprogram`, `MLState`), repositorio de 5,2 GB |

## Arquitectura y entrenamiento

El modelo es una conversión de `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`, a su vez derivado de `Qwen/Qwen3.5-2B`, optimizada para ejecución exclusiva en la Apple Neural Engine. Cada capa decodificadora, en los cinco niveles de contexto (8K a 128K, incluida la verificación especulativa diferida `verify_8`), se compila como una función separada dentro de un ML Program multifunción. La cabeza de vocabulario de 248.320 tokens expone tres funciones (`main`, `verify_8`, `draft_7`), y el borrador DFlash2 de 4 capas (`drafter.mlmodelc`) aporta `draft_round_8` e `ingest_context_64`.

La ruta de ejecución emplea `MLState` persistente para evitar recomputar el cache KV entre turnos, encadenado de `IOSurface` sin copias entre el borrador y la cabeza de salida, y una confirmación algebraica del estado DeltaNet mediante NEON ARM64 en aproximadamente 0,8 ms. La torre de visión (24 bloques Vision Transformer) procesa 384 × 384 píxeles en 70,5 ms (576 parches, 144 tokens visuales) con coseno de 0,995 frente a la implementación en GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento adicionales más allá de la decodificación especulativa DFlash2 integrada en la inferencia.

## Capacidades

- Generación de texto conversacional y de código en inglés mediante pipeline `image-text-to-text`.
- Razonamiento multimodal: entrada de imagen (384 × 384, 144 tokens visuales) junto con texto.
- Contexto largo nativo de 128K tokens con recuperación verificada (`100% Bank-0 needle recall` según la model card).
- Decodificación especulativa DFlash2 con `block_size = 8` y verificación diferida (`verify_8`), con velocidad adaptativa según entropía.
- Soporte de cuantización ternaria en la ruta ANE con decodificación de léxico ternario sin asignaciones en pila.
- Endpoint local API mediante la aplicación Astronomical (documentación en getastronomical.com/local-api.html).
- No se menciona soporte de tool calling, function calling ni uso agéntico en la información disponible.

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar y completar código en la ANE con 0,00 GB de RAM de GPU, lo que permite mantener la GPU libre para tareas de render o vídeo. Adecuado por su velocidad de 61,2 tok/s en código estructurado y su memoria baja.
- Resumen y preguntas sobre documentos extensos: con 128K tokens de contexto nativo y recuperación verificada a 100% en la prueba needle, sirve para analizar contratos, informes o artículos largos sin truncar.
- Análisis de capturas y diagramas: la torre de visión de 24 bloques procesa imágenes 384 × 384 en 70,5 ms, útil para describir capturas, extraer texto de gráficos o interpretar esquemas en flujos locales.
- Chat privado sin conexión: al ejecutarse íntegramente en la ANE con la aplicación Astronomical (open source), se puede desplegar como asistente personal sin enviar datos a la nube.
- Prototipado de aplicaciones Core ML para Apple Silicon: el repositorio y sus 48 funciones compiladas sirven como referencia técnica para integradores que quieran replicar el patrón `MLState` + `IOSurface` en otros modelos.
- Inferencia concurrente con GPU: al reservar 0,00 GB de memoria de GPU, el modelo puede convivir con otros procesos que usen la GPU (edición de vídeo, juegos, ML) en el mismo Mac equipado con Apple Silicon.

## Benchmarks y rendimiento

| Carga de trabajo (T = 0.7, 0.00 GB GPU) | Plain Pure ANE (`reply_1`) | Pure-ANE DFlash2 (`block_size = 8`) | Mejora / aceptación |
|---|---:|---:|---|
| Código estructurado (`chat_fib_t07`) | 44,9 tok/s | 61,2 tok/s | 1,36× (3,15 conservados por ronda) |
| Autocompletado corto (`code_cell_t07`) | 44,8 tok/s | 49,4 tok/s | 1,10× (2,30 conservados por ronda) |
| Prosa creativa de alta entropía (`prose_story_t07`) | 44,5 tok/s | 42,9–43,5 tok/s | Guarda adaptativa; se mantiene cerca de `reply_1` |
| Recarga en caliente (`coreml_model_cache`) | ~40–54 s (sin presupuesto previo) | 3,36 s (3,24 GB ≤ 3,50 GB de `aned`) | 16,1× más rápido |

- Prefill de 5K: 1.731 tok/s.
- Precisión: coseno de `tap_0..tap_5` de 0,999996–0,999997; `proposal_hidden` 0,999863; `selector_projected` 0,999949; paridad exacta 64/64 en tokens greedy frente al bundle Pure-ANE no especulativo; autoparidad 24/24 entre `reply_1` y `verify_8`.
- Torre de visión: 70,5 ms para 384 × 384, coseno 0,995 frente a GPU.
- Coste del commit de estado DeltaNet: ~0,8 ms (NEON ARM64).

No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks académicos comparables en la información disponible.

## Requisitos de hardware

- Ejecución 100% en Apple Neural Engine con 0,00 GB de RAM de GPU/MLX (condición publicada).
- Hardware medido: Apple M5 Pro con 48 GB de memoria unificada y macOS con runtime Core ML.
- Tamaño en disco del repositorio: 5,2 GB; presupuesto de memoria en `aned` ≤ 3,50 GB (recarga en caliente de 3,24 GB).
- No cabe en GPU consumer (RTX, A100, H100): el formato Core ML y las funciones multifunción son específicos de Apple Silicon y ANE. El despliegue en otro hardware no está cubierto por la información disponible.
- Opciones de despliegue: aplicación Astronomical para Mac (descarga directa y API local documentada en getastronomical.com/local-api.html), runtime Core ML de macOS y la librería `coreml` de Python.
- Latencia/throughput publicados en M5 Pro: 61,2 tok/s de decodificación de código estructurado, 1.731 tok/s de prefill a 5K, 3,36 s de recarga en caliente.
- No se especifican requisitos mínimos de RAM unificada ni de versión de macOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificación | GPU RAM | Licencia | Formato / disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ternary-Bonsai-2-2B-ANE (este) | ~2B | 128K | 61,2 tok/s (M5 Pro) | 0,00 GB | Apache 2.0 | Core ML (`mlmodelc`); HF |
| prism-ml/Ternary-Bonsai-2-2B-mlx-2bit | ~2B | 128K | No disponible | No aplica (MLX) | No disponible | MLX 2-bit; HF |
| Qwen/Qwen3.5-2B | ~2B | No disponible | No disponible | No disponible | No disponible | Transformers; HF |

No se dispone de datos de rendimiento, contexto ni licencia del modelo MLX y del base Qwen3.5-2B en la información proporcionada; la comparativa se limita a lo verificable en las etiquetas del repositorio.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos del modelo base ni de la conversión; hereda las limitaciones de Qwen3.5-2B.
- Alucinación: es un modelo de 2B parámetros; la model card no incluye evaluaciones de calidad factual, por lo que persiste riesgo de alucinación en preguntas abiertas.
- Idiomas: la lista de idiomas no está disponible; las pruebas descritas en la card están en inglés.
- Hardware: la ejecución está atada a Apple Silicon (ANE) y macOS con Core ML; no se ha verificado compatibilidad con GPU, CPU ARM sin ANE o Linux.
- Licencia: Apache 2.0 permite uso comercial según el texto publicado, pero el modelo base Qwen3.5-2B y el intermedio `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit` describen su licencia como "no disponible" en la información encontrada, por lo que conviene comprobarla antes de producción comercial.
- Producción: la conversión depende de `MLState` persistente y presupuesto de memoria del demonio `aned` (≤ 3,50 GB); un uso intensivo puede degradar la recarga en caliente.
- Solo se ha medido en Apple M5 Pro; no hay datos para M1, M2, M3 o M4.
- No se ha documentado soporte de tool calling ni agentes; no debe asumirse para pipelines que lo requieran.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-2B-ANE
- Modelo base MLX: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Colección Ternary Bonsai 2 (2B / 4B / 9B): https://huggingface.co/collections/ahmedihamdy/ternary-bonsai-2-apple-neural-engine-vision-dflash2-6b2e9afc6769c17fe3c54969
- Aplicación Astronomical: https://getastronomical.com/
- Documentación de la API local: https://getastronomical.com/local-api.html
- Repositorio GitHub: https://github.com/aosama/astronomical
- Última versión para macOS: https://github.com/aosama/astronomical/releases/latest
- Discord de Astronomical: https://discord.gg/E8a5qmhRhr
