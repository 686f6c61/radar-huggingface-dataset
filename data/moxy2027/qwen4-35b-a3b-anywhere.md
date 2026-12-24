# MOXY2027/Qwen4-35b-a3b-Anywhere

## Resumen

Qwen4-35b-a3b-Anywhere es un paquete de pesos cuantizados y un motor de inferencia en C11/SIMD publicado por MOXY2027 (obra de TheAiCollective.art) sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo multimodal de arquitectura Mixture-of-Experts con 56,823 mil millones de parámetros totales en precisión BF16 (105,84 GiB). El objetivo declarado es ejecutar el modelo completo, sin podar capas ni expertos (40 capas y 256 expertos por capa, 10.240 en total, más 128 tablas Engram y una torre de visión de 27 capas), en hardware de consumo con tan solo 8 GiB de RAM, apoyándose en lectura desde SSD NVMe y decodificación especulativa con MTP nativo.

La relevancia de esta ficha radica en su enfoque de cuantización extrema: el códec NVQ2F-68 a 2,125 bits por peso (bpw) con recompilación de tablas en registros SIMD, combinado con estrategias de enrutamiento de expertos (CANP-Route y Eq. 4 con preservación de norma) y gestión de caché LRU sobre NVMe. Según la model card, en un MacBook Pro de 2017 con i5-7267U de doble núcleo y 8 GiB de RAM se alcanzan picos de decodificación de 6,40 a 7,04 tokens por segundo, frente a los 0,416 tok/s de la línea base.

No obstante, la ficha presenta numerosas lagunas verificables: no se especifica la longitud de contexto, no hay datos estándar de benchmarks públicos (MMLU, HumanEval, GSM8K) y la model card no detalla la composición del dataset de entrenamiento del modelo base. Todo lo no confirmado se marca como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con torre de visión de 27 capas; MTP nativo para decodificación especulativa |
| Parámetros totales | 56,823B (según model card; el nombre del repositorio indica 35B-A3B, discrepancia no aclarada) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FEQ-NVQ2F-68 (2,125 bpw), VQ4_256 (FEQ v1.0), BHDR-8; cuantización exclusiva del motor FEQ/QMXY |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete cuantizado propietario para el motor qmxy-avx2 (tamaño de repo 40,6 GB); no se indica compatibilidad con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts seguido de una torre de visión que lo habilita para tareas image-text-to-text. La model card afirma que se conservan intactas las 40 capas y los 256 expertos por capa (10.240 expertos), las 128 tablas Engram, y que no se han eliminado capas ni expertos ("Zero mocks · Zero pruned experts"). El modelo incorpora Multi-Token Prediction (MTP) nativo, empleado para decodificación especulativa con un cabezal borrador en eDRAM de 65K y un drafter de 8-gramas que reduce las lecturas innecesarias de NVMe.

La innovación principal del paquete es el motor FEQ (v4.5), escrito en C11 con optimizaciones SIMD (AVX2/FMA/F16C en x86 y NEON en ARM64). Destacan: el códec en registro de NVQ2F-68 basado en instrucciones vpshufb/vtbl con 16 codebooks 16×2D, que según la card aporta una mejora de kernel de 2,86×; la gestión de caché LRU con orden ascendente de LBA y prefilling de último token; y técnicas de enrutamiento de expertos como CANP-Route y la ecuación 4 de "Watch Your Norms" (arXiv:2612.13386) para escalado token_alpha. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y multilingüe.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante torre de visión de 27 capas.
- Decodificación especulativa con MTP nativo (cabezal borrador eDRAM 65K + drafter de 8-gramas) para reducir latencia en hardware limitado.
- Inferencia en CPU sin GPU (AVX2/NEON) con escalado automático a RAM completa o GPU Metal/CUDA/ROCm según hardware disponible.
- Soporte de cuantización extrema con el códec NVQ2F-68 a 2,125 bpw y recompilación en registros SIMD.
- Enrutamiento de expertos optimizado con CANP-Route y Eq. 4 (preservación de norma, según EMNLP 2026).
- Compatibilidad con macOS y Linux (tags de la model card).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento en modo think en la información disponible.

## Casos de uso

- Inferencia local en portátiles de gama baja: ejecución del modelo MoE multimodal en equipos con 8 GiB de RAM y doble núcleo, mediante lectura desde SSD NVMe y el motor FEQ, permitiendo uso offline sin GPU.
- Asistencia multimodal en edge: procesamiento de consultas sobre capturas de pantalla o imágenes pequeñas (texto-imagen) en entornos sin conexión a internet ni servicios en la nube.
- Prototipado de agentes en estaciones de trabajo sin GPU: el modelo completo disponible en RAM en sistemas de 16–32 GiB (según la card, se activa el modo 100% RAM pinning) permite investigar enrutamiento MoE, decodificación especulativa y comportamiento multimodal sin hardware especializado.
- Pruebas comparativas de cuantización: investigadores que evalúan el impacto de 2,125 bpw y los mecanismos CANP-Route/Eq. 4 sobre la calidad del modelo base Qwen4-35B-A3B en tareas controladas.
- Laboratorios educativos y de hardware reciclado: la combinación de motor en C11 y pesos cuantizados permite experimentar con inferencia multinivel (NVMe, RAM, GPU) en equipos heterogéneos.
- Evaluación de pipelines de visión-lenguaje en sistemas embebidos ARM64 (NEON): despliegue local en dispositivos basados en ARM para tareas de descripción de imágenes o VQA básica.
- Investigación de límites térmicos y de memoria en inferencia local: dado que la card documenta escala automática de RAM, GPU y cola NVMe, sirve como banco de pruebas de rendimiento en distintas configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta métricas internas del motor FEQ medidas en un MacBook Pro 2017 (i5-7267U, 2C/4T, 8 GiB LPDDR3, SSD NVMe):

| Métrica | Valor |
|---|---|
| Decodificación pico (v3.0 CANP-Route) | 6,400 / 7,043 tok/s |
| Decodificación mediana emparejada (v3.0 CANP-Route) | 3,443 tok/s (×1,197 frente a v2.1) |
| Mediana de aciertos de caché LRU | 71,4 % |
| Lectura desde NVMe | 7,90 GiB (−40,2 %) |
| Examen interno de 8 preguntas (`--gen 256`) | 7/8 (87,5 %) con CANP-Route; 8/8 (100 %) con Eq. 4 estático (`eq4_k6`) |
| Prefill de 366 tokens (v4.2–v4.5) | 43,05 s → 14,10 s (3,05×; 25,95 tok/s; −60 % lecturas SSD) |
| Mejora de decodificación (v4.2–v4.5) | +25,8 % (latencia de borrador −40 %, paridad bit-exacta 100,000 %) |

Estas métricas provienen exclusivamente de los informes del propio autor y no han sido replicadas por terceros en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo completo cuantizado (40,6 GB de repositorio) se ejecuta desde SSD NVMe con solo 8 GiB de RAM según la model card; en sistemas de 16–64+ GiB, el detalle indica fijado automático de RAM al 100 % y precalentamiento HOT_PREWARM del 85–100 %.
- GPU recomendadas: no se especifican modelos concretos. El motor detecta GPU mediante Metal (macOS), CUDA y ROCm, pero no se detallan requisitos ni prestaciones esperadas.
- Cabe en GPU de consumo: no disponible (no se detalla ninguna GPU de consumo concreta).
- Opciones de despliegue: motor propio qmxy-avx2/FEQ (C11, SIMD AVX2/FMA/F16C y ARM64 NEON). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: según datos del autor en un i5-7267U con 8 GiB, pico de decodificación de 6,40–7,04 tok/s y prefill de 366 tokens en 14,10 s (v4.2–v4.5). No hay estimaciones publicadas para GPUs ni para otros CPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35b-a3b-Anywhere (este) | 56,823B totales (según card) | no disponible | Decodificación pico 6,40–7,04 tok/s en CPU de 8 GiB (autor) | Apache 2.0 | Hugging Face (MOXY2027) |
| Qwen/Qwen4-35B-A3B (base) | 56,823B en BF16 (105,84 GiB) | no disponible | Requiere hardware de gran capacidad; no comparable directamente | Apache 2.0 (según relación de modelo) | Hugging Face (Qwen) |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas cuantizadas (por ejemplo, formatos GGUF o EXL2 del mismo modelo base). En caso de existir, su rendimiento y requisitos no están disponibles.

## Limitaciones y advertencias

- Discrepancia de nomenclatura: el identificador indica "35b-a3b" mientras la model card declara 56,823B de parámetros totales; no se aclara la diferencia ni los parámetros activos reales.
- Sin datos de calidad estándar: no hay resultados verificables de MMLU, HumanEval, GSM8K ni evaluaciones independientes; las cifras del examen interno de 8 preguntas son limitadas y autoinformadas.
- Longitud de contexto no especificada: impide planificar usos que dependan de ventanas largas y dificulta comparar con el modelo base.
- Riesgo de alucinación: al tratarse de cuantización a 2,125 bpw, las pérdidas de precisión pueden incrementar errores factuales y de coherencia; la model card no cuantifica la degradación.
- Sesgos: no se documentan sesgos conocidos del modelo base ni evaluaciones de sesgo del paquete cuantizado.
- Idiomas: documentados en, zh y multilingüe; el grado de calidad en español no está verificado.
- Cuantización y licencia del motor: la licencia Apache 2.0 cubre la modelación declarada, pero el uso del motor propietario FEQ/qmxy-avx2 y sus condiciones de redistribución no se detallan (no disponible).
- Reproducibilidad: los informes de benchmarks son del propio autor y dependen de rutas de archivos y configuraciones específicas no auditadas.
- Dependencia de SSD NVMe: el diseño está optimizado para streaming desde disco; un almacenamiento más lento degradará el rendimiento y podría afectar al TTFT.
- Restricciones de producción: no se documentan mecanismos de seguridad, filtros de contenido ni validación ante usos adversarios para despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MOXY2027/Qwen4-35b-a3b-Anywhere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor: https://github.com/DannyB-bit
- Paper citado (Eq. 4, "Watch Your Norms", Ebing & Glavaš): arXiv:2612.13386
- Informes internos del autor (rutas relativas en el repositorio): `benchmarks/nvq2f68_2026-12-20/REPORT.md`, `benchmarks/feq_v2_2026-12-21/REPORT.md`, `benchmarks/feq_v2_1_2026-12-21/REPORT.md`, `benchmarks/feq_v3_0_2026-12-21/REPORT.md`, `docs/SPEC.md` (§10.8–§10.11)
