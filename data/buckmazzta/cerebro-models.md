# buckmazzta/cerebro-models

## Resumen

`cerebro-models` es un paquete de pesos publicado por el usuario buckmazzta que reúne la parte de inferencia del proyecto CerebroCortex-RS, un sustrato cognitivo y de memoria predictiva omni-modal escrito en Rust para agentes de IA autónomos. El repositorio no contiene un único modelo generativo, sino una suite de codificadores (encoders) y un pequeño centro de lenguaje compuesto por dos piezas: `wernicke-v1`, un enrutador de intenciones y spans de 3,7 MiB, y `broca-32m-v1`, un decodificador Fusion-in-Decoder de 32 millones de parámetros.

La propuesta técnica se apoya en arquitecturas JEPA (predictive embedding) con variantes propias denominadas lejepa, regularización SigReg y proyecciones de Stiefel, además de codificadores Matryoshka para texto, audio y series temporales, y puentes ortogonales Procrustes en formato `.cjep` para alinear espacios de distintos modelos. Todo el peso se empaqueta en safetensors `Separated Q8_0` alineados a 64 bytes, con inferencia vía `mmap` en Rust sin PyTorch ni ONNX Runtime, usando SIMD de CPU (AVX512-VNNI, AVX2, NEON), Vulkan y CUDA.

Es relevante ahora por su enfoque de despliegue extremadamente ligero (unos 264 MiB en total) y por integrar el centro de lenguaje con el protocolo MCP para ejecutar llamadas a herramientas de forma offline, sin depender de APIs externas de LLM. La licencia es MIT en todo el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite de codificadores JEPA/lejepa (ViT y transformer) más decodificador Fusion-in-Decoder causal; `broca-32m-v1` con 8 capas, 512 dimensiones, GQA 8Q/2KV, head_dim 64, RoPE 1D NeoX y SwiGLU 1536 |
| Parametros totales | `broca-32m-v1`: 32 M (aproximado segun nombre); `wernicke-v1`: 1,5 M; `cerebro-platonic-text-33m`: 33 M; `cerebro-platonic-text-109m`: 109 M; codificadores de audio y telemetría: no disponible (3,7-3,9 MiB en Q8_0) |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 en formato `Separated Q8_0` alineado a 64 bytes (bloques de 32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (Q8_0), más puentes `.cjep` |

## Arquitectura y entrenamiento

El paquete se organiza en cuatro columnas modales: texto (JEPA de 12 capas × 384 dimensiones y variante Matryoshka de 12 capas × 768 dimensiones, con PCA espectral que retiene el 99,07 % de la varianza en las 384 coordenadas principales), audio (ViT 16×16 sobre log-mel de 128 bins a 16 kHz), telemetría somática (ViT multivariante con RevIN) y un centro de lenguaje de dos etapas. La primera etapa, `wernicke-v1`, es un SwiGLU `1216 → 512 → 1024 → 512` con punteros bilineales de spans que consume los estados de token pre-pooling de `BAAI/bge-small-en-v1.5` y clasifica 8 familias de intención, 72 opcodes (67 herramientas MCP y 5 meta-opcodes), escalado a Broca, slots de enumeración/registro y 4 spans UTF-8 exactos en 251 µs sobre Zen 5 con AVX512-VNNI.

La segunda etapa, `broca-32m-v1`, es un transformer causal Fusion-in-Decoder con `lm_head` atado y cuantizado en Q8_0 (vocabulario de 30.656 tokens, escalado de entrada `sqrt(512)` y cola de QAT con STE en bloques de 32). Opera en dos modos: `<BOS_PLAN>` para generación de bytecode restringida por una FSM en Rust (`PlanFsm`) sobre las 67 herramientas y registros simbólicos de correferencia (`$LAST_SAVED`, `$RECALL_0..7`, `$ACTIVE_EPISODE`, `$INTENT_0..3`), y `<BOS_CHAT>` para síntesis FiD fundamentada, con Cross-KV proyectado una sola vez sobre `[H_query ; H_cite_0..7]` y `seg_embeddings` de `[12, 384]`, capaz de emitir citas `<CITE_0..7>` o abstenerse con `<ABSTAIN_NO_MATCH>`. Los puentes Stiefel (Procrustes ortogonal en forma cerrada, `arch_version=4`) alinean espacios de 384, 512, 768, 1536 y 256 dimensiones entre CLIP, BGE-small, JEPA de audio, JEPA somático y los codificadores de texto.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Extracción de características (feature extraction) de texto, audio (WAV a 16 kHz) y series temporales multivariantes.
- Enrutamiento de intenciones y extracción de spans exactos en UTF-8 mediante `wernicke-v1`.
- Llamada a herramientas (tool calling) con 67 herramientas MCP y 5 meta-opcodes, con tasa de parseo válido del 100 % en modo `<BOS_PLAN>`.
- Razonamiento multi-paso y agentes: la FSM `PlanFsm` restringe la generación a secuencias válidas de herramientas y registros de correferencia.
- Respuestas con citas fundamentadas (`<CITE_0..7>`) y abstención explícita (`<ABSTAIN_NO_MATCH>`) en modo chat.
- Alineación cross-modal mediante puentes Procrustes: CLIP 1536 → 768/384, audio 512 → 384/768, telemetría 256 → 384/768 y BGE-small 384 → 768.
- Recuperación truncable (Matryoshka) en el codificador de 109 M, con las 384 primeras coordenadas capturando el 99,07 % de la varianza.
- Capacidad multilingüe: no disponible (solo inglés).
- Modo de pensamiento o visión: no disponible.

## Casos de uso

- Agentes MCP offline: `wernicke-v1` y `broca-32m-v1` alimentan `cerebro-mcp --profile=slm` con `cerebro_ask`, `cerebro_save` y `cerebro_act`, permitiendo ejecutar llamadas a herramientas sin ninguna API externa de LLM, algo útil en entornos aislados o con requisitos de privacidad estrictos.
- Enrutamiento de intenciones de baja latencia: con 251 µs por consulta en CPU AVX512-VNNI, `wernicke-v1` sirve como clasificador de intención y extractor de spans en pipelines de atención al cliente o asistentes de consola donde el coste por turno debe ser mínimo.
- Búsqueda semántica multimodal: los puentes `.cjep` permiten consultar un índice de texto BGE-small con embeddings de imagen CLIP, audio JEPA o telemetría, con resultados reportados de 50,1 % R@1 y 81,1 % R@5 en COCO para CLIP 1536 → 768.
- Monitorización de series temporales: `mts-jepa-v1` con RevIN procesa telemetría multivariante y se proyecta al espacio de texto para búsqueda o detección de anomalías descrita en lenguaje natural.
- Análisis de audio en dispositivos: el ViT log-mel de 3,9 MiB cabe en placas como Raspberry Pi 5 y se usa para clasificación o recuperación acústica en el borde.
- Respuestas fundamentadas con abstención: en modo `<BOS_CHAT>`, `broca-32m-v1` genera respuestas citando hasta 8 fragmentos y emite `<ABSTAIN_NO_MATCH>` cuando no hay coincidencia, lo que reduce alucinaciones en asistentes documentales.
- Despliegue en GPU integradas: el soporte Vulkan con CubeCL permite ejecutar la suite en GPUs UMA como AMD Radeon 840M, útil en portátiles sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Puente 33M (384d) ↔ 109M (768d) | 99,6 % R@1, 100,0 % R@5, cos = 0,99995 |
| CLIP 1536 → Platonic 109M (768d) | 50,1 % COCO R@1, 81,1 % R@5 |
| CLIP 1536 → Platonic 33M (384d) | 49,3 % COCO R@1, 79,4 % R@5 |
| Varianza capturada por las 384 primeras coordenadas Matryoshka | 99,07 % |
| Latencia de `wernicke-v1` en Zen 5 AVX512-VNNI | 251 µs |
| Tasa de parseo válido en modo `<BOS_PLAN>` | 100,0 % (0 llamadas malformadas) |
| Verificación CUDA en RTX 5090 (sm_120) | cos = 0,999917..1,000000 |
| Verificación Vulkan en Radeon 840M UMA | cos = 1,000000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 0,3 GB (unos 264 MiB según la model card).
- `wernicke-v1`: 3,7 MiB en Q8_0; `broca-32m-v1`: 48,1 MiB; `cerebro-platonic-text-33m`: 45,9 MiB; `cerebro-platonic-text-109m`: 137,7 MiB; `audio-jepa-v1`: 3,9 MiB; `mts-jepa-v1`: 3,7 MiB.
- VRAM estimada: inferior a 1 GB para la suite completa en Q8_0; cada componente individual cabe en menos de 200 MB.
- Cabe en GPU de consumo: sí, en cualquier GPU con más de 1 GB de memoria; también en CPU y en Raspberry Pi 5 (columna Edge).
- GPU verificadas: NVIDIA GeForce RTX 5090 (CUDA, sm_120) y AMD Radeon 840M UMA (Vulkan). No se mencionan A100 ni H100.
- Opciones de despliegue: inferencia nativa en Rust con `mmap` sobre safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Aceleración: SIMD de CPU en cuatro niveles (AVX512-VNNI con `VPDPBUSD`, AVX2+FMA, NEON con `vcvtnq_s32_f32` y `vdotq_s32`, y escalar); GPU vía CubeCL con `--features vulkan` o `--features cuda`.
- Throughput y latencia: 251 µs para `wernicke-v1` en Zen 5 AVX512-VNNI; no hay datos de throughput para el resto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `broca-32m-v1` (este paquete) | 32 M | no disponible | Decodificador FiD con tool calling y citas | MIT | Hugging Face, inferencia en Rust |
| `cerebro-platonic-text-109m` (este paquete) | 109 M | no disponible | Encoder de texto JEPA/Matryoshka | MIT | Hugging Face, inferencia en Rust |
| `BAAI/bge-small-en-v1.5` | 33 M | 512 tokens | Encoder de texto para recuperación | MIT | Hugging Face |
| CLIP ViT (referenciado en los puentes) | no disponible | 77 tokens | Visión-lenguaje | MIT (según variante) | Hugging Face |

La comparación se limita a los modelos citados en la propia documentación del paquete; no se dispone de datos de benchmarks comunes que permitan una comparación cuantitativa directa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El repositorio tiene 0 descargas y 1 like, con fechas de creación y actualización en diciembre de 2026; es un proyecto muy reciente y poco validado por la comunidad.
- La model card está truncada en la información disponible (se corta en la tabla del centro de lenguaje), por lo que faltan métricas held-out de `wernicke-v1` y `broca-32m-v1`.
- No se documentan datos de entrenamiento, composición del dataset ni proceso de alineación, lo que impide evaluar sesgos conocidos.
- El decodificador de 32 M tiene capacidad limitada para razonamiento abierto; su uso está pensado para generación restringida por FSM y respuestas fundamentadas, no para conversación general.
- La dependencia de una FSM en Rust para garantizar el 100 % de parseo válido implica que el modelo no es portable a otros runtimes sin reimplementar `PlanFsm`.
- Riesgo de alucinación mitigado parcialmente por `<ABSTAIN_NO_MATCH>`, pero no cuantificado en la información disponible.
- Licencia MIT: permite uso comercial sin restricciones declaradas, aunque conviene verificar las licencias de los modelos referenciados en los puentes (CLIP, BGE-small) si se redistribuyen.
- Los pesos están en Q8_0; no se ofrecen versiones en BF16/FP16 para fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/buckmazzta/cerebro-models
- Repositorio GitHub: https://github.com/buckster123/CerebroCortex-RS
- Demo en vivo: https://buckster123.github.io/CerebroCortex-RS/
- Modelo referenciado en los puentes: https://huggingface.co/BAAI/bge-small-en-v1.5
