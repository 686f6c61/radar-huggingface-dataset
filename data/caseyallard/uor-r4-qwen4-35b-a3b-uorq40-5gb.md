# caseyallard/uor-r4-qwen4-35b-a3b-uorq40-5gb

## Resumen

UOR-R4 Qwen4-35B-A3B (denominación de paquete UORQ40, checkpoint e5_polish512_step256) es una destilación de tipo estudiante de Qwen4-35B-A3B publicada por el usuario caseyallard en Hugging Face. El modelo se presenta como un paquete de 4.999 GB (4.656 GiB) que reempaqueta en vídeo entero y sin punto flotante una arquitectura de 40 capas derivada del modelo base, con cuantización propietaria UORQ40 y una capa de atención de polinomio racional («RatPoly16») que elimina por completo la operación softmax.

La propuesta técnica es inusual: el autor afirma paridad bit a bit entre ejecución en CPU con Rust, CUDA sobre SM 8.9 (RTX 4090) y WASM SIMD128 en navegador, con un arranque en caliente de 947,7 MB y un total de 44 binarios. El interés inmediato para desarrolladores es la combinación de tamaño reducido, ausencia de operaciones en coma flotante y despliegue directo en navegador mediante OPFS y un Web Worker, algo poco habitual en modelos de esta escala.

La información pública es muy escasa: la ficha de Hugging Face no incluye pipeline, idiomas ni documentación adicional, y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que las cifras de rendimiento proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 40 capas con atención de polinomio racional RatPoly16 (sin softmax) y capas MoE (14 bloques E8_240_G512 y 26 bloques BW16_4096_G512, Block-LDLQ) |
| Parametros totales | No disponible de forma explícita; el modelo base Qwen/Qwen4-35B-A3B indica 35B totales y 3B activos |
| Parametros activos | No disponible (el nombre del modelo base sugiere 3B activos en configuración MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UORQ40 (cuantización entera pura propietaria); el modelo base se cita como UD-IQ4_XS de ~20 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios propietarios .bin con manifiesto manifest.uorq40.json (schema uorq40-package/1), checksums SHA-256 en sha256.txt y módulo uor_r4_q40_wasm.wasm con SIMD128. No se distribuyen safetensors ni GGUF |
| Tamano del paquete | 4.998.838.666 bytes (4.656 GiB / 4.999 GB) en 44 binarios |
| Arranque en caliente | 947.663.774 bytes (903,8 MiB / 947,7 MB) |
| Tokenizador | uorq40_tokenizer.bin (8.949.406 B) y vocabulario uorq40_vocab.bin (186.466.624 B) |
| Tokens de fin de secuencia | [248046, 248044] |
| Modo de servicio | ratpoly16 (PTX_FP_LINES=0, 31/31 kernels sin spills) |

## Arquitectura y entrenamiento

El modelo es un estudiante destilado de Qwen4-35B-A3B. La arquitectura conserva 40 capas y organiza la parte MoE en 40 ficheros binarios (uorq40_moe_L00.bin a uorq40_moe_L39.bin, 3.498.052.096 B en total), repartidos entre 14 bloques E8_240_G512 y 26 bloques BW16_4096_G512 con un esquema denominado Block-LDLQ MoE. Incluye además una capa PLE híbrida (uorq40_ple_hybrid.bin, 366.656.172 B, marcador KIND_PLE_HYBRID_SIGN1 = 19) y un núcleo caliente (uorq40_hot_core.bin, 938.714.368 B).

La innovación principal es la atención RatPoly16, un mecanismo de polinomio racional que sustituye el softmax por operaciones de tipo entero y, según el autor, mantiene la ejecución sin ninguna línea de punto flotante en PTX (PTX_FP_LINES=0). El paquete emplea además un filtro de caracteres armónico de 9 clases («S³» 2I) y un esquema de cuantización UORQ40 orientado a igualdad bit a bit entre Rust CPU, CUDA SM 8.9 y WASM SIMD128. El checkpoint citado es e5_polish512_step256, correspondiente a la etapa P7-L1E y al commit df9c5e74b.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO ni sobre el proceso de destilación más allá del checkpoint declarado. Tampoco hay datos públicos sobre la técnica de decodificación especulativa ni de otros mecanismos de aceleración.

## Capacidades

- Generación de texto y razonamiento conversacional en modo chat, con tokens de parada <|im_end|> y <|endoftext|> declarados.
- Generación de código en Python, Rust y JavaScript, evaluada por el autor en una batería de 30 tareas de programación.
- Capacidad de razonamiento explícito mediante etiquetas think, aunque la propia model card reconoce que el modelo puede caer en bucles de estas etiquetas en algunos prompts.
- Ejecución bit a bit idéntica entre Rust CPU, CUDA SM 8.9 y navegador con WASM SIMD128, lo que permite validar resultados deterministas en distintos backends.
- Despliegue en navegador mediante OPFS y un Web Worker dedicado, sin servidor intermedio.
- Capacidad multilingüe: no disponible, no se documentan idiomas soportados.
- Tool calling y function calling: no disponible, no se mencionan en la documentación.
- Visión y audio: no disponible.

## Casos de uso

- Despliegue de un asistente de código en el navegador sin backend: el paquete de 4.999 GB se carga en OPFS y se ejecuta con WASM SIMD128 en un Web Worker, por lo que una herramienta de autocompletado o revisión de código puede funcionar íntegramente en cliente.
- Validación reproducible de inferencia entre backends: gracias a la paridad exacta CPU Rust frente a CUDA frente a WASM, el modelo permite detectar regresiones numéricas en pipelines de inferencia comparando un hash fnv1a64 del resultado.
- Investigación sobre atención sin softmax: el modo RatPoly16 con PTX_FP_LINES=0 sirve como banco de pruebas para estudiar si la atención de polinomio racional mantiene calidad de lenguaje frente a la atención estándar en un modelo de 40 capas.
- Prototipado de MoE en entornos con restricciones de memoria: la separación en 40 binarios de MoE más un núcleo caliente de 947,7 MB permite cargas parciales y mantiene el arranque por debajo de 1 GB.
- Evaluación comparativa de cuantización: el modelo se puede usar junto a Qwen4-35B-A3B en UD-IQ4_XS (~20 GB) para medir la degradación de calidad por byte reducido (val_nll 2,4445 frente a 2,3727, y pass@1 70,0 % frente a 73,3 %).
- Generación de código con foco en Rust: los resultados declarados de 10/10 en Rust frente a 3/10 en Python y 8/10 en JavaScript apuntan a tareas donde el modelo es más fiable en código de sistemas que en Python.
- Auditoría de determinismo en producción: un servicio que requiera resultados idénticos entre máquinas CPU y GPU puede apoyarse en la paridad EXACT_MATCH declarada (fnv1a64 = 0x697710cac50e9e63, max_abs_diff = 0).

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, sin verificación independiente:

| Metrica | Qwen4-35B-A3B (~20 GB, FP/Softmax) | UORQ40 (4.999 GB) |
|---|---|---|
| 30 tareas de programación, pass@1 | 22/30 (73,3 %) | 21/30 (70,0 %) |
| Python | 5/10 | 3/10 |
| Rust | 9/10 | 10/10 |
| JavaScript | 8/10 | 8/10 |
| val_nll disjunto (4.424 tokens) | 2,3727 | 2,4445 (top1 52,08 %, top5 74,16 %, S³ NULL 2,4454) |
| Paridad RatPoly16 | no disponible | EXACT_MATCH (fnv1a64 = 0x697710cac50e9e63, max_abs_diff = 0) |
| Velocidad en RTX 4090 | no disponible | 59,61 tok/s (16,775 ms/token) |

No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa 4.999 GB de almacenamiento, por lo que la VRAM necesaria se sitúa en torno a esa cifra más el estado de inferencia; el núcleo caliente de arranque es de 947,7 MB.
- GPU recomendadas: CUDA SM 8.9, es decir, RTX 4090 y equivalentes, es el backend verificado en la documentación. No se indican cifras para A100, H100 ni GPU de centros de datos.
- Cabe en GPU de consumo con tarjetas de entorno a 8 GB de VRAM, aunque no se especifica margen exacto. En navegador se ejecuta vía OPFS, sin requisito de GPU.
- Opciones de despliegue: ejecución nativa con Rust CPU y con CUDA SM 8.9, y despliegue en navegador mediante uor_r4_q40_wasm.wasm con SIMD128 en un Web Worker (R4 Studio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y los pesos no están en GGUF ni safetensors.
- Latencia y throughput: 59,61 tok/s (16,775 ms por token) en RTX 4090, según el autor. No hay datos para CPU, WASM ni otros modelos de GPU.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Atencion | Rendimiento declarado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| UOR-R4 Qwen4-35B-A3B (UORQ40) | 4,999 GB | RatPoly16 sin softmax | pass@1 21/30; val_nll 2,4445; 59,61 tok/s en 4090 | Apache 2.0 | 44 binarios propietarios .bin |
| Qwen4-35B-A3B (UD-IQ4_XS) | ~20 GB | Softmax estándar | pass@1 22/30; val_nll 2,3727 | Apache 2.0 (base) | Cuantización GGUF/XS del modelo base |
| Alternativas de 35B con formatos estándar (llama.cpp) | no disponible | Softmax estándar | no disponible | no disponible | GGUF |

El único punto de comparación disponible es el propio modelo base. No aparecen en la información manejada otros modelos con atención de polinomio racional ni con empaquetado ejecutable en navegador para contrastar.

## Limitaciones y advertencias

- La model card reconoce que en Python el modelo obtiene 3/10 frente a 5/10 del profesor, y un val_nll peor (2,4445 frente a 2,3727, diferencia de 0,0718).
- En el parado de chat, los prompts c02 y c03 emiten <|im_end|> correctamente, pero c04, c05 y c09 pueden repetir texto después de la respuesta sin emitir el token de fin.
- El prompt c10_nothink, correspondiente a una corrección de bug en JavaScript, entra en un bucle de etiquetas think; en 9 de los 10 prompts de la batería no se emiten tokens de estas etiquetas.
- En c07_rs_bsearch el modelo intercambia la rama de actualización (<), asignando right = mid + 1 en lugar de left = mid + 1.
- Riesgo de alucinación no cuantificado: no hay estudios publicados sobre sesgos ni evaluación de alucinación independiente.
- Los pesos están en un formato propietario (.bin con manifiesto UORQ40) y no son directamente compatibles con vLLM, llama.cpp, Ollama o TGI; el uso queda atado a los backends Rust y WASM del autor.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide planificar despliegues multilingües o con ventanas largas.
- La licencia es Apache 2.0, pero conviene confirmar que el modelo base Qwen4-35B-A3B permite ese uso y que la cuantización derivada no añade restricciones adicionales.
- Métricas y paridades proceden únicamente del autor; con 0 descargas y 0 likes, no existe reproducibilidad independiente.
- El estado del repositorio es reciente (creado y actualizado el 2026-12-24) y las cifras, especialmente la paridad bit a bit entre backends, pueden cambiar entre revisiones del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/caseyallard/uor-r4-qwen4-35b-a3b-uorq40-5gb
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- R4 Studio (demo en navegador): https://casey-allard.github.io/R4/
- Commit del checkpoint: df9c5e74b (referenciado en la model card, sin URL directa)
- Paper, blog y repositorios adicionales: no disponibles
