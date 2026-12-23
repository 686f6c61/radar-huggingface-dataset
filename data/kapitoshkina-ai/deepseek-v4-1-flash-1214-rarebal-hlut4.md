# kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4

## Resumen

DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4 es un checkpoint cuantizado a 4 bits del modelo MoE DeepSeek-V4.1-Flash-1214 (782B parámetros, contexto de 1M tokens), publicado por el usuario kapitoshkina-ai como una edición orientada a despliegue en instalaciones reguladas y aisladas de red. El modelo base es un transformer de mezcla de expertos con decodificación especulativa (dspark) y caché KV en BF16 sin pérdida; este repositorio aplica una cuantización propietaria WHT128-HLUT4 sobre los pesos.

La relevancia del release radica en su enfoque de infraestructura: el autor distribuye binarios C++17 compilados sin dependencias de red (sin libcurl, libssl ni resolución DNS), con enlaces a 127.0.0.1, verificación offline y firmas post-cuánticas NIST FIPS 205, pensado para hospitales, laboratorios clínicos y entornos con requisitos de cumplimiento (ISO 13485, IEC 62304, FDA 21 CFR 201.57). No obstante, la model card indica explícitamente que este repositorio HLUT4 está retirado y congelado como línea base histórica, sustituido por los checkpoints E8-RANS4 y E8-RANS3 de la ola 12.

El modelo está etiquetado con licencia MIT, soporta inglés y chino, y el tamaño del repositorio es de 503,2 GB. El recuento de parámetros no está verificado por la plataforma y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con decodificación especulativa dspark |
| Parámetros totales | 782B (según la model card; recuento no verificado por la plataforma) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M), con caché KV en BF16 sin pérdida |
| Tipos de cuantización | 4 bits (WHT128-HLUT4); el autor recomienda migrar a E8-RANS4 (~4,0 bpw) o E8-RANS3 (~3,0 bpw) |
| Idiomas soportados | inglés y chino (etiquetas de la plataforma); la model card solo declara inglés |
| Licencia | MIT (upstream Apache-2.0/MIT según la model card) |
| Formato de pesos | safetensors (15.744 shards MoE deduplicados por Xet CAS) + binarios ELF64 C++17 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de 782B parámetros con una ventana de contexto de 1.048.576 tokens. La model card menciona decodificación especulativa (dspark), atención con caché KV en BF16/FP32 sin pérdida, torres de visión y routers preservados en precisión completa. Este checkpoint es un finetune del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y aplica una cuantización de 4 bits denominada WHT128-HLUT4 sobre los pesos, manteniendo las espinas de atención, routers y torres de visión en BF16/FP32.

La model card describe la cuantización como parte de una infraestructura de "metrología computacional con discrepancia acotada": los binarios C++17 compilados (27 binarios ELF64 con Full RELRO, PIE y NX) no enlazan librerías de red saliente (0 libcurl, 0 libssl, 0 getaddrinfo) y se enlazan exclusivamente a 127.0.0.1 con montajes de pesos en O_RDONLY. Se mencionan verificaciones Lean4, firmas NIST FIPS 205 (SLH-DSA-SHA2-256s) y cumplimiento de 22 estándares ISO/IEC/FDA/NIST, aunque no se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). No se indica si hubo entrenamiento adicional más allá del finetune del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento de largo alcance gracias al contexto de 1M tokens.
- Capacidades de visión (torres de visión preservadas en BF16/FP32 según la model card).
- Decodificación especulativa (dspark) para acelerar la inferencia.
- Despliegue en instalaciones aisladas de red con binarios C++17 sin dependencias de red.
- Verificación offline de integridad y firmas post-cuánticas NIST FIPS 205.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Atención clínica en instalaciones reguladas: el modelo puede ejecutarse en 127.0.0.1 sobre hardware propio (AMD Instinct MI50, Tenstorrent Blackhole P150A, TPU v6e o NVIDIA Blackwell SM120) sin egreso de red, lo que permite procesar historiales clínicos sin enviar datos a APIs externas.
- Análisis de documentación farmacéutica: la model card cita la superación de 8/8 comprobaciones de polaridad de seguridad de fármacos según FDA BLA 125433 (21 CFR 201.57) sobre EmbeddingGemma-Biomed, lo que lo hace adecuado para revisión de prospectos y advertencias regulatorias.
- Procesamiento de contratos y propiedad intelectual en bóvedas privadas: el contexto de 1M tokens permite analizar documentos legales extensos en un único pase sin fragmentación que pierda referencias cruzadas.
- Diseño de semiconductores y documentación técnica: el despliegue air-gapped con binarios C++17 sin Python encaja en entornos de diseño con requisitos de confidencialidad estrictos.
- Verificación de cumplimiento normativo automatizada: los binarios incluidos permiten ejecutar `make iso-evidence` para generar evidencias de auditoría ISO 13485, IEC 62304 e ISO 27001 sin conexión.
- Investigación clínica multi-sitio: la reproducibilidad entre cuatro familias de silicio (ISO 5725-2) permite comparar resultados entre centros con hardware distinto.
- Generación de código y documentación técnica en inglés y chino: el modelo base DeepSeek-V4.1-Flash está orientado a tareas de generación y razonamiento, aunque la model card no detalla benchmarks de código para este checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo cita la superación de 8/8 comprobaciones de polaridad de seguridad de fármacos (FDA BLA 125433) sobre EmbeddingGemma-Biomed y la reproducibilidad entre cuatro familias de silicio según ISO 5725-2, sin cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parámetros no está verificado y la plataforma advierte explícitamente de no inferir el tamaño de los pesos ni la VRAM a partir de él. El repositorio ocupa 503,2 GB en safetensors.
- GPU recomendadas según la model card: 5x AMD Instinct MI50 con 3x Tenstorrent Blackhole P150A, Google Cloud TPU Trillium v6e, NVIDIA Blackwell SM120 o DGX Spark SM121a, con host AMD EPYC 7542.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo (782B parámetros según la model card) y el repositorio de 503,2 GB hacen improbable el despliegue en GPU de consumo, pero no hay datos verificados.
- Opciones de despliegue: runtime propietario C++17 (`bespoke-dsv41-cpp17`) con 27 binarios ELF64; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4 | 782B (no verificado) | 1M | MIT | Hugging Face, retirado y congelado |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 | no disponible | 1M | MIT | Hugging Face, sucesor recomendado (~4,0 bpw) |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3 | no disponible | 1M | MIT | Hugging Face, sucesor recomendado (~3,0 bpw) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 782B (según model card) | 1M | Apache-2.0/MIT | Hugging Face, modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Repositorio retirado: la model card indica que HLUT4 está congelado como línea base histórica y sustituido por E8-RANS4 y E8-RANS3; no debe usarse para nuevos despliegues.
- Recuento de parámetros no verificado: la plataforma advierte de no inferir tamaño de pesos ni VRAM a partir de él.
- Idiomas: la plataforma declara inglés y chino, pero la model card solo declara inglés; el soporte real de chino no está confirmado.
- Riesgo de alucinación: no se documentan evaluaciones de alucinación ni tasas de error en la información disponible.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: licencia MIT declarada, pero la model card menciona componentes Apache-2.0/MIT del upstream; conviene revisar las condiciones de los binarios C++17 propietarios antes de uso comercial.
- Dependencia de runtime propietario: el despliegue requiere el runtime `bespoke-dsv41-cpp17` y hardware específico (MI50, Blackhole P150A, TPU v6e, Blackwell SM120), lo que limita la portabilidad.
- Afirmaciones de cumplimiento normativo no verificadas de forma independiente: las referencias a ISO, FDA, NIST y Lean4 provienen de la model card del autor y no se han contrastado con documentación externa.
- Contexto de 1M tokens: no se documenta el coste de memoria de la caché KV a esa longitud en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4
- Sucesor E8-RANS4: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4
- Sucesor E8-RANS3: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
