# ebfio/GLM-5.4-Steered-FLARE

## Resumen

GLM-5.4-Steered-FLARE es un runtime core empaquetado para el modelo GLM-5.4 de Z.ai (754.000 millones de parámetros, arquitectura GlmLoop de tipo Loop Transformer) en su variante cuantizada a NVFP4 por RadixArk. Lo publica el usuario ebfio bajo licencia MIT y no es un conjunto de pesos estándar: es un paquete de inferencia para NVIDIA Flare (hyperflare-inference v0.7.7) con pesos, kernels CUDA compilados para SM103 y grafos de ejecución capturados, pensado exclusivamente para una GPU NVIDIA GB300 Blackwell Ultra con memoria Grace unida por NVLink-C2C.

Su rasgo diferencial es el "steering" de activaciones conmutado en tiempo de ejecución: un mismo archivo `.core` sirve tanto el modelo stock bit-exacto (steering_scale = 0.0) como una variante "abliterated" con guardrails L105 de salida temprana (steering_scale = 1.0), con cualquier valor intermedio en [0.0, 1.0], por petición y sin VRAM adicional ni recarga. Incluye además un drafter especulativo DFlash2 de Inferact (5 capas, k = 7) y una caché de prefijo en CPU (Selene ZKV1) de 64 GiB en DRAM Grace.

El modelo está en fase "Text-Only v1": se excluye `model.visual.*` y no hay soporte de visión, vídeo ni 3D mRoPE todavía. El repositorio principal ocupa 0,0 GB (solo tarjeta índice, licencia y sidecar de 1,49 MB); los pesos reales están en la rama `gb300`, con un tamaño de paquete de 449,93 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlmLoop Loop Transformer: 106 capas virtuales a partir de 78 capas físicas (26 Prelude + 28 Loop x 2 ciclos + 24 Coda), MoE con 256 expertos enrutados top-8 + 1 experto compartido, 21 indexadores DSA completos / 57 compartidos, Dual-Bank W = 128 SWA en ciclo 1 |
| Parametros totales | 754.000 millones (754B) |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados + 1 compartido; no se indica el recuento exacto de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens nativos (capacidad KV activa: 383.616 en VRAM, 19,6 GiB + 664.960 en RAM Grace, 33,4 GiB) |
| Tipos de cuantizacion | NVFP4 (ModelOpt W4A4, group_size = 16) para los pesos; MXFP8 en el drafter DFlash2; caché de prefijo ZKV1 sin pérdida en CPU |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Runtime core propietario de Flare (`.core`, 84 archivos core + 4 meta, máximo 6,37 GB por archivo); incompatible con Transformers, vLLM, SGLang y llama.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es GlmLoop, un Loop Transformer de Z.ai en el que 78 capas físicas se despliegan en 106 capas virtuales mediante dos ciclos de recirculación sobre un bloque Loop de 28 capas. El bloque MoE usa 256 expertos enrutados con top-8 más un experto compartido, y el mecanismo de atención combina 21 indexadores DSA completos con 57 compartidos. En el ciclo 1 se aplica un Dual-Bank con ventana deslizante W = 128 y una fusión LSE exacta en FP32 con `log2` sobre el banco A, junto con compuertas de amortiguación por token. El contexto nativo declarado es de 1.048.576 tokens.

Sobre el modelo base se aplica cuantización ModelOpt NVFP4 W4A4 (group_size = 16) de RadixArk, y se añade un drafter especulativo DFlash2 de Inferact: 5 capas, k = 7, difusión en bloque paralela adaptativa en MXFP8. El steering de activaciones v3.5 (context-gated, con enfoque de enrutador MoE y guardrails de salida temprana L105) procede de la técnica WARMIND de JCartu y se adapta a los 106 slots virtuales de GlmLoop (slots 54..81 para bases y compuertas del ciclo 1, 23 slots de enfoque ciclo 1/Coda, 3 herramientas de guardrail en L105). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo solo texto (text -> text); visión, vídeo y 3D mRoPE están excluidos en esta v1.
- Razonamiento y matemáticas, con un modo "steered math" medido a 61,06 tok/s con 5,89 tok/step.
- Modo dual conmutable por petición: stock bit-exacto (steering_scale = 0.0) o abliterated con guardrails (steering_scale = 1.0), y cualquier valor continuo en [0.0, 1.0].
- Tres guardrails de precisión en tiempo de ejecución con salida temprana en L105, activables bajo demanda.
- Decodificación especulativa con DFlash2 (aceptación media de 4,73 ± 0,77 tok/step, rango 3,67–5,72).
- Caché de prefijo sin pérdida en CPU (Selene ZKV1, 64,0 GiB en DRAM Grace) con aislamiento automático por bits de `core_parameters` y pool NVMe opcional mediante `selene-manager`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre steering de activaciones: el modelo permite comparar en la misma carga el comportamiento stock y el abliterated variando `steering_scale` entre 0.0 y 1.0 por petición, sin recargar pesos ni consumir VRAM extra, lo que facilita estudios de alineación y robustez con un único `.core`.
- Procesamiento de documentos de muy largo alcance: con 1.048.576 tokens de contexto nativo y una caché de prefijo ZKV1 de 64 GiB en DRAM Grace, se pueden mantener conversaciones o análisis sobre corpus extensos reutilizando el prefijo entre peticiones.
- Evaluación de guardrails en producción: los tres guardrails L105 de salida temprana permiten medir el impacto de la precisión en tiempo de ejecución sobre respuestas sensibles antes de desplegar una política concreta.
- Aceleración de inferencia especulativa: el drafter DFlash2 (k = 7) eleva la emisión a 4,73 tok/step de media, útil en cargas de generación larga donde el throughput por paso es el cuello de botella.
- Servicio de generación de texto en un único nodo GB300: el paquete se ejecuta con TP1 en una sola GPU GB300 más Grace, sin GPU RTX acompañante, lo que simplifica el aprovisionamiento en centros con DGX Station o nodos Grace-Blackwell.
- Benchmarking de cuantización NVFP4: al estar el modelo base disponible en safetensors NVFP4 por separado, este core sirve para contrastar el rendimiento del runtime Flare frente a pilas estándar sobre los mismos pesos cuantizados.
- Pruebas de arranque en frío y planificación de capacidad: los datos publicados (29,2 s de arranque en frío, 449,9 GiB cargados en 25,8 s) permiten dimensionar ventanas de mantenimiento y almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son de inferencia en la rama `gb300`:

| Metrica | Valor |
|---|---|
| Throughput stock (n = 5, C = 1) | 51,06 ± 7,25 tok/s (rango 41,23–60,65) |
| Throughput steered math (n = 1) | 61,06 tok/s con 5,89 tok/step |
| Aceptación DFlash2 (n = 5) | 4,73 ± 0,77 tok/step emitidos (rango 3,67–5,72; media de verificación 4,91 ± 0,88) |
| Capacidad KV activa | 1.048.576 tokens (383.616 VRAM + 664.960 RAM) |
| Caché ZKV1 en Grace | 64,0 GiB DRAM (0 B VRAM) |
| Arranque en frío | 29,2 s (449,9 GiB cargados en 25,8 s) |
| Tamano del paquete | 449,93 GiB (84 archivos core + 4 meta, máximo 6,37 GB) |

## Requisitos de hardware

- VRAM: el modelo completo en NVFP4 requiere una GPU GB300 Blackwell Ultra con 250,7 GiB de HBM3e; el reparto es 134 / 0 / 122 (HBM / RTX / Grace), con 102 filas fijadas + 32 móviles + 1 de reserva = 135 filas HBM y 154 filas dispersas en Grace.
- Memoria del sistema: 496 GiB de LPDDR5X Grace unida por NVLink-C2C; se usan 33,4 GiB para KV activa y 64,0 GiB para la caché ZKV1.
- GPU recomendadas: NVIDIA GB300 Blackwell Ultra (SM103) como único destino soportado; no se requiere GPU RTX acompañante.
- GPU de consumo: no cabe en ninguna GPU de consumo; el paquete de 449,93 GiB y los kernels SM103 lo impiden.
- Opciones de despliegue: NVIDIA Flare / hyperflare-inference v0.7.7 sin modificar (commit 7af476812725), con `core_parameters`, extensión CUDA VMM de KV y Selene ZKV1; no es cargable en vLLM, SGLang, llama.cpp ni Transformers.
- Latencia y throughput: 51,06 ± 7,25 tok/s en modo stock y 61,06 tok/s en modo steered math; arranque en frío de 29,2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-Steered-FLARE (`gb300`) | 754B (MoE top-8 + 1 compartido) | 1.048.576 tokens | 51,06 ± 7,25 tok/s en 1x GB300; 4,73 tok/step con DFlash2 | MIT | Core Flare solo para SM103; repo principal 0,0 GB, pesos en rama `gb300` |
| zai-org/GLM-5.4 (base) | 754B | 1.048.576 tokens (según la información del core) | no disponible | MIT | Pesos estándar del modelo base |
| RadixArk/GLM-5.4-NVFP4 | 754B cuantizado NVFP4 W4A4 | no disponible | no disponible | no disponible | Safetensors NVFP4 (rev 846b0582a7c7) |
| Inferact/GLM-5.4-DFlash2 | Drafter de 5 capas, k = 7 | no disponible | no disponible | no disponible | Drafter especulativo MXFP8 (rev 0d3d1fac54db) |

## Limitaciones y advertencias

- Solo texto: `model.visual.*` está excluido y no hay soporte de visión, vídeo ni 3D mRoPE en esta v1.
- Formato propietario: los archivos `.core` no se pueden cargar con Transformers, vLLM, SGLang ni llama.cpp; para pesos estándar hay que usar RadixArk/GLM-5.4-NVFP4.
- Hardware único: requiere una GB300 SM103 con 250,7 GiB de HBM3e y 496 GiB de Grace; no hay ruta de despliegue en GPU de consumo ni en otras arquitecturas.
- Modo abliterated: el modo con `steering_scale = 1.0` elimina salvaguardas del modelo base; su uso en producción exige revisar los guardrails L105 y las políticas de contenido aplicables.
- Riesgo de alucinación y sesgos: no hay datos publicados sobre sesgos ni tasas de alucinación en la información disponible.
- Idiomas: no se declaran idiomas soportados, por lo que el multilingüismo no está verificado.
- Repositorio principal vacío (0,0 GB, 0 descargas, 0 likes): los pesos están en la rama `gb300` y el paquete ocupa 449,93 GiB, lo que implica un coste de almacenamiento y transferencia considerable.
- Datos de rendimiento con muestras pequeñas (n = 5 en stock, n = 1 en steered math): la varianza observada (41,23–60,65 tok/s) es amplia y debe tratarse con cautela.
- Licencia MIT declarada en el core; no se detallan restricciones adicionales para uso comercial en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ebfio/GLM-5.4-Steered-FLARE
- Rama `gb300`: https://huggingface.co/ebfio/GLM-5.4-Steered-FLARE/tree/gb300
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Cuantización NVFP4: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Drafter especulativo: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Runtime NVIDIA Flare: https://github.com/NVIDIA/hyperflare-inference
- Release v0.7.7: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.7
- Técnica de steering WARMIND: https://github.com/jcartu/WARMIND
- Recetas SM103 Parallax: https://github.com/local-inference-lab/hyperflare-recipes
- FlashInfer: https://github.com/flashinfer-ai/flashinfer
