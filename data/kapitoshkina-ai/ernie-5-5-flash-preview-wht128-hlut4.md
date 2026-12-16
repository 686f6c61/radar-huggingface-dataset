# kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4

## Resumen

ERNIE-5.5-Flash-Preview-WHT128-HLUT4 es una cuantización de 4 bits (W4A16 con acumulador FP32) del checkpoint maestro BF16 `baidu/ERNIE-5.5-Flash-Preview`, publicada por el usuario `kapitoshkina-ai`. El modelo original es un transformer MoE de aproximadamente 300B parámetros totales con 14B activos por token, contexto de 1M tokens, atención dispersa DSA con índice FlashIndexer y decodificación especulativa nativa mediante capas draft DSpark (`model.mtp.{0,1,2}`). La cuantización emplea transformada de Walsh-Hadamard de bloque 128 y tablas de búsqueda Lloyd-Max (WHT128-HLUT4) sobre los 42 bloques MoE del backbone y las 3 capas draft, manteniendo en BF16/FP32 la espina no experta, el indexador DSA de 8 cabezas y la caché KV completa de 1.048.576 tokens.

El repositorio ocupa 157,65 GiB sin particionar y se distribuye junto a un paquete de auditoría (`iso-audit-pack/`) con SBOM CycloneDX 1.5, firmas post-cuánticas SLH-DSA (NIST FIPS 205) y archivos de historial de diseño. La librería declarada es `bespoke-ernie55-cpp17`, un runtime propio en C++17 sin Python, orientado a despliegues aislados (air-gapped) y a inferencia determinista y reproducible.

Su relevancia radica en dos factores: por un lado, permite ejecutar un MoE de 300B/14B activos en hardware no convencional (AMD MI50 gfx906, Tenstorrent Blackhole P150A, TPU v6e, Blackwell SM120/SM121a) con un formato de cuantización derivado directamente del maestro BF16 y métricas de fidelidad publicadas (0,012301 nats de KLD sobre vocabulario completo y 19,3858 dB de SQNR medio); por otro, el empaquetado de cumplimiento normativo (ISO 13485, IEC 62304, ISO/IEC 42001, normativa californiana AB 2013, EO 14363) apunta a entornos clínicos y de alta garantía donde la trazabilidad del dato y la reproducibilidad bit a bit son requisitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa DSA (FlashIndexer) y capas draft DSpark para decodificación especulativa |
| Parametros totales | ~300B (según la model card; el recuento de parámetros del hub no está verificado) |
| Parametros activos | 14B |
| Longitud de contexto | 1.048.576 tokens (1M), con caché KV en BF16 sin cuantizar |
| Tipos de cuantizacion | W4A16 con acumulador FP32; WHT128-HLUT4 (Walsh-Hadamard de bloque 128 + tablas Lloyd-Max) sobre pesos de expertos; espina no experta, indexador DSA y KV en BF16/FP32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (157,65 GiB, repositorio sin particionar); runtime propio `bespoke-ernie55-cpp17` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 42 capas de backbone MoE y 3 capas draft MoE adicionales (`model.mtp.{0,1,2}`), que suman 23.040 expertos enrutados. La atención utiliza DSA (atención dispersa) con un indexador FlashIndexer de 8 cabezas que selecciona bloques relevantes dentro de la ventana de 1M tokens. La decodificación especulativa está integrada en el propio checkpoint mediante las capas DSpark, que proponen múltiples tokens por paso y son verificadas por el modelo principal.

Esta versión concreta no es un reentrenamiento, sino una cuantización derivada del maestro `baidu/ERNIE-5.5-Flash-Preview-BF16` (~600 GB). Los pesos de los expertos se transforman con una Walsh-Hadamard de bloque 128 antes de aplicar cuantización escalar con tablas Lloyd-Max de 4 bits (HLUT4), técnica que reduce valores atípicos y mejora la relación señal-ruido frente a cuantización uniforme. La model card reporta 0,012301 nats de divergencia KL sobre el vocabulario completo y 19,3858 dB de SQNR medio. La espina no experta, el indexador DSA y la caché KV de 1M tokens permanecen en BF16/FP32. El autor cita fundamentos numéricos (Kolmogorov 1974, Cramér-Kolmogorov, Dumitrescu 1998, estabilidad backward, Gram-Schmidt modificado, LDLQ con Cholesky) para acotar el error en precisión finita. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento multi-paso y modo de pensamiento extendido (etiquetas think) heredado del modelo base, según la nomenclatura de la model card.
- Decodificación especulativa nativa mediante capas draft DSpark, sin necesidad de un modelo draft separado.
- Atención dispersa DSA con FlashIndexer para escalar a contextos de 1M tokens con coste subcuadrático.
- Inferencia determinista y reproducible bit a bit en el runtime C++17 propio, con acumulador FP32.
- Ejecución aislada (air-gapped) sin salida de red en tiempo de enlace (zero-egress) y sin dependencias de Python.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline declarado es text-generation.
- Multilingüismo limitado a inglés y chino.

## Casos de uso

- Análisis de documentos extensos en inglés o chino: contratos, historiales clínicos o expedientes regulatorios de cientos de miles de tokens caben en la ventana de 1M sin fragmentación, y la caché KV en BF16 preserva la fidelidad de la recuperación.
- Asistencia clínica en entornos aislados: el paquete de cumplimiento (ISO 13485, IEC 62304, CMIA zero-egress) y la inferencia determinista permiten desplegar el modelo en infraestructura hospitalaria sin conexión externa, con trazabilidad de datos conforme a AB 2013.
- Generación y revisión de código en pipelines internos: el modelo base ERNIE 5.5 Flash está orientado a tareas de código y razonamiento; la cuantización W4A16 reduce el coste de memoria para servir múltiples instancias en GPUs de gama alta.
- Auditoría y reproducibilidad regulatoria: el `iso-audit-pack/` con SBOM CycloneDX 1.5, firmas SLH-DSA y archivos de historial de diseño permite verificar la cadena de custodia del modelo en despliegues sujetos a EO 14363 o normativa equivalente.
- Despliegue en hardware no convencional: el runtime C++17 soporta AMD MI50 (gfx906), Tenstorrent Blackhole P150A, TPU v6e y Blackwell SM120/SM121a, lo que facilita la evaluación en clústeres heterogéneos sin depender de CUDA.
- Procesamiento por lotes de corpus largos: la decodificación especulativa DSpark y la atención dispersa reducen la latencia en prefill y decode; la model card reporta 528,1-568,6 tok/s en prefill con chunk M=2048 y 57,25 tok/s de pico en decode sobre una configuración de 5x MI50 + 3x Blackhole P150A.
- Evaluación de cuantización en investigación: el repositorio publica métricas de KLD y SQNR frente al maestro BF16, lo que sirve como referencia para comparar esquemas W4A16 en modelos MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta métricas de fidelidad de cuantización y de rendimiento del runtime:

| Metrica | Valor |
|---|---|
| KLD sobre vocabulario completo (vs. maestro BF16) | 0,012301 nats |
| SQNR medio | 19,3858 dB |
| Prefill (chunk M=2048, configuración 5x MI50 + 3x Blackhole P150A) | 528,1-568,6 tok/s |
| Decode pico (ventana de 579,9K tokens, 72,6% SA) | 57,25 tok/s |
| Paso C++ en decode | 33,81 tok/s |
| Restauración de caché `.kvblk` en DDR4 | 2,218M-2,689M tok/s |
| Tasa de acierto de `.kvblk` | 99% |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 157,65 GiB en W4A16; con caché KV BF16 de 1M tokens y buffers de activación, el despliegue completo requiere del orden de 160-200 GiB de memoria agregada, según la configuración de paralelismo.
- GPU recomendadas: la model card cita como referencia 5x AMD Instinct MI50 (gfx906, 224 GiB agregados con 3x Tenstorrent Blackhole P150A), 2x NVIDIA RTX PRO 6000 SM120 + 2x DGX Spark SM121a, y Google Cloud TPU v6e-8 (Trillium).
- Cabe en GPU de consumo: no. Un MoE de 300B totales con 157,65 GiB de pesos no entra en GPUs de consumo (RTX 4090 de 24 GB u similares) ni siquiera con cuantización adicional sin perder la configuración publicada.
- Opciones de despliegue: runtime propio `bespoke-ernie55-cpp17` (C++17, sin Python) con backends HIP, TT-Metalium, CUDA 13.0 y TPU; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en la configuración de referencia de 224 GiB, 528,1-568,6 tok/s en prefill y 57,25 tok/s de pico en decode; no hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-WHT128-HLUT4 | ~300B totales / 14B activos | 1M | W4A16 WHT128-HLUT4 | Apache-2.0 | Hugging Face (este repo) |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | ~300B totales / 14B activos | 1M | BF16 (~600 GB) | Apache-2.0 | Hugging Face |
| baidu/ERNIE-5.5-Flash-Preview | ~300B totales / 14B activos | 1M | BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos MoE de la misma categoría en la información proporcionada. La diferencia principal entre las tres variantes es el formato de pesos: BF16 sin cuantizar frente a W4A16 con transformada Walsh-Hadamard, que reduce el repositorio de ~600 GB a 157,65 GiB con una KLD de 0,012301 nats respecto al maestro.

## Limitaciones y advertencias

- El recuento de parámetros del hub no está verificado; los 300B/14B activos proceden de la model card y no se han comprobado de forma independiente.
- Idiomas limitados a inglés y chino; no hay evaluación publicada en castellano ni en otros idiomas.
- La cuantización W4A16 introduce un error medible (0,012301 nats de KLD); en tareas de razonamiento o código de alta precisión puede ser necesario comparar con el maestro BF16.
- El runtime es propietario (`bespoke-ernie55-cpp17`) y no compatible con ecosistemas estándar (vLLM, llama.cpp, TGI); la portabilidad depende del mantenimiento del proyecto.
- El repositorio de 157,65 GiB exige infraestructura de memoria agregada de al menos ~160 GiB; no es desplegable en GPU de consumo.
- Las afirmaciones de cumplimiento normativo (ISO 13485, IEC 62304, EO 14363, AB 2013) son declaraciones del autor en la model card y no han sido auditadas de forma independiente.
- Riesgo de alucinación y sesgos: no hay información publicada específica para esta variante; se heredan los del modelo base ERNIE 5.5 Flash, no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el runtime C++17 asociado se distribuye en un repositorio separado cuya licencia no se detalla en la información proporcionada.
- La fecha de creación del repositorio (2026-11-25) y el volumen de etiquetas normativas sugieren un proyecto experimental; conviene validar el soporte a largo plazo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4
- Modelo base BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Runtime C++17 (GitHub): https://github.com/bespokeontology/ernie55-flash-preview-wht128-hlut4
- Runtime TPU (GitHub): https://github.com/bespokeontology/ernie55-flash-preview-tpu
- Executive Order 14363 (Genesis Mission): https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/
