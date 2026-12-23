# kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-WHT128-HLUT4

## Resumen

DeepSeek-V4.1-Flash-1214-WHT128-HLUT4 es una cuantización de 4 bits del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario kapitoshkina-ai bajo licencia MIT. El modelo base es un transformer de arquitectura MoE (mixture of experts) con una ventana de contexto declarada de 1.048.576 tokens y soporte para caché KV en BF16 sin pérdida. La cuantización emplea una técnica propietaria denominada WHT128-HLUT4 (transformada de Walsh-Hadamard de 128 puntos combinada con una tabla de búsqueda de 4 bits), empaquetada en un runtime C++17 a medida (`bespoke-dsv41-cpp17`) orientado a despliegues en instalaciones reguladas y aisladas de red.

La relevancia de esta ficha radica en que el repositorio se presenta como una infraestructura de metrología computacional para entornos on-premise con requisitos de cumplimiento normativo (ISO, IEC, FDA, NIST), con binarios compilados que no enlazan bibliotecas de red saliente y que se ejecutan exclusivamente sobre 127.0.0.1. No obstante, la model card indica explícitamente que esta URL de WHT128-HLUT4 está retirada y congelada como línea base histórica, y que ha sido sustituida por la Wave 12 con checkpoints nativos E8-RANS4 y E8-RANS3.

El tamaño del repositorio es de 503,2 GB y el recuento de parámetros no está verificado; la model card advierte de no inferir el tamaño de los pesos ni la VRAM a partir de él. El pipeline declarado es text-generation y los idiomas soportados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención de contexto largo; runtime C++17 propietario (`bespoke-dsv41-cpp17`) |
| Parametros totales | No disponible (recuento sin verificar; no inferir del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 4 bits, esquema WHT128-HLUT4 (transformada Walsh-Hadamard de 128 puntos + tabla de búsqueda de 4 bits); la model card menciona además variantes E8-RANS4 (~4,0 bpw) y E8-RANS3 (~3,0 bpw) en repositorios sucesores |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT (modelo base: MIT/Apache-2.0 según la model card) |
| Formato de pesos | safetensors (shards base conservados para deduplicación Xet CAS) + overlay `stage_g1_dsv41_e8_rans4_overlay.safetensors` de 8.192 B |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de arquitectura MoE con soporte de contexto de 1M tokens y caché KV en BF16 sin pérdida. La model card menciona que la cuantización preserva el 100 % de las "attention spines", routers y torres de visión en BF16/FP32, lo que sugiere que el modelo base incorpora componentes multimodales (visión) aunque el pipeline declarado sea text-generation. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación es el esquema de cuantización WHT128-HLUT4, que combina una transformada de Walsh-Hadamard de 128 puntos con una tabla de búsqueda de 4 bits para comprimir los pesos a ~4 bits por peso. La model card describe además una infraestructura de verificación con binarios C++17 ELF64 compilados (27 binarios, Full RELRO + PIE + NX) que no enlazan `libcurl`, `libssl` ni `getaddrinfo`, y que se ejecutan sobre 127.0.0.1 con montajes de pesos en solo lectura. Se mencionan técnicas como codificación entrópica rANS, reticulado E8 de Gosset, intersección de subespacios de Dumitrescu, desigualdad de Koksma-Hlawka, tail-tilting de Radon-Nikodym, redes digitales GF(2) para QMC y repulsión de niveles de Montgomery-Dyson, aunque no se aportan detalles de implementación ni resultados medibles de estas técnicas.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de contexto largo gracias a la ventana de 1.048.576 tokens.
- Soporte declarado de modo "thinking" (etiquetas think) en el modelo base, según los tags de la model card.
- Capacidades multimodales parciales: la model card menciona "vision towers" preservadas en BF16/FP32, aunque el pipeline declarado es text-generation.
- Ejecución en entornos aislados de red (air-gapped) con cero paquetes Python en tiempo de ejecución.
- Verificación offline con `make iso-evidence` y cabeceras de gobernanza clínica opcionales (`--ca-statutory-headers`).
- Soporte de firma post-cuántica NIST FIPS 205 (SLH-DSA-SHA2-256s) para el sello de release.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue en hospitales y laboratorios clínicos con requisitos de cumplimiento FDA/ISO: el modelo puede ejecutarse íntegramente en 127.0.0.1 sin egress de red, lo que permite procesar registros clínicos sensibles sin enviarlos a APIs de terceros. La model card cita 8/8 comprobaciones de polaridad de seguridad farmacológica según FDA BLA 125433 (21 CFR 201.57) sobre EmbeddingGemma-Biomed.
- Análisis de documentos regulatorios de contexto largo: la ventana de 1M tokens permite ingerir expedientes completos de diseño (Design History File), historiales clínicos o normativas ISO/IEC sin truncamiento, algo relevante para auditorías y revisiones de cumplimiento.
- Procesamiento de propiedad intelectual en bóvedas privadas: el aislamiento de red y la ausencia de bibliotecas de salida (0 `libcurl`, 0 `libssl`, 0 `getaddrinfo`) lo hacen adecuado para entornos donde no se permite exfiltración de datos.
- Metrología computacional y validación cruzada entre plataformas: la model card declara reproducibilidad de mediciones entre cuatro familias de silicio independientes (ISO 5725-2), útil para calibración y verificación de pipelines analíticos.
- Generación de código y asistencia técnica en entornos bare-metal C++17: el runtime propietario permite integrar el modelo en pipelines de compilación y verificación sin dependencias Python.
- Investigación en cuantización de modelos MoE: el repositorio sirve como línea base histórica congelada para comparar esquemas WHT128-HLUT4 frente a E8-RANS4/E8-RANS3 en estudios de compresión.
- Atención al cliente o asistentes conversacionales multilingües (en/zh) con contexto largo, siempre que el despliegue se realice sobre hardware propio compatible con el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas con otros modelos. Las únicas cifras de validación mencionadas son las 8/8 comprobaciones de polaridad de seguridad farmacológica sobre EmbeddingGemma-Biomed y la reproducibilidad entre cuatro familias de silicio según ISO 5725-2, sin valores numéricos asociados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 503,2 GB, pero la model card advierte explícitamente de no inferir el tamaño de los pesos ni la VRAM a partir del recuento de parámetros ni del tamaño del repo.
- GPU recomendadas según la model card: 5x AMD Instinct MI50 con 3x Tenstorrent Blackhole P150A, Google Cloud TPU Trillium v6e, NVIDIA Blackwell SM120 o DGX Spark SM121a, con host AMD EPYC 7542.
- Compatibilidad con GPU de consumo: no disponible. El runtime declara soporte para ROCm gfx906, Tenstorrent Blackhole P150A, TPU v6e, Blackwell SM120 y DGX Spark SM121a, pero no se mencionan RTX 4090 ni otras GPU de consumo.
- Opciones de despliegue: runtime C++17 propietario `bespoke-dsv41-cpp17` con binarios ELF64 compilados; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-WHT128-HLUT4 (este) | No disponible | 1.048.576 | 4 bits WHT128-HLUT4 | MIT | Hugging Face, retirado y congelado |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 | No disponible | 1.048.576 | ~4,0 bpw E8-RANS4 | MIT | Hugging Face, sucesor activo |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3 | No disponible | 1.048.576 | ~3,0 bpw E8-RANS3 | MIT | Hugging Face, sucesor activo |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | 1.048.576 | BF16/FP32 | MIT/Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Repositorio retirado: la model card declara que WHT128-HLUT4 está retirado y congelado como línea base histórica (Wave 10/11) y sustituido por la Wave 12 con checkpoints E8-RANS4 y E8-RANS3. No debe usarse como modelo principal en producción.
- Recuento de parámetros sin verificar: la model card advierte explícitamente de no inferir el tamaño de los pesos ni la VRAM a partir del recuento de parámetros.
- Idiomas limitados: solo inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- Sin benchmarks publicados: no hay métricas de MMLU, HumanEval, GSM8K ni comparativas que permitan evaluar el rendimiento real frente a alternativas.
- Runtime propietario: la librería `bespoke-dsv41-cpp17` no es estándar; el despliegue requiere compilar binarios C++17 y hardware específico (ROCm gfx906, Tenstorrent, TPU v6e, Blackwell), lo que limita la portabilidad.
- Riesgo de alucinación: no se documenta ninguna evaluación de fiabilidad factual ni de tasas de alucinación.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Licencia MIT: permite uso comercial, pero el modelo base tiene licencia MIT/Apache-2.0 según la model card; conviene verificar los términos del modelo base antes de uso comercial.
- Complejidad de la model card: la documentación mezcla afirmaciones de cumplimiento normativo (ISO, IEC, FDA, NIST, California AB 2013/SB 942) con detalles técnicos sin trazabilidad verificable; las afirmaciones de cumplimiento deben validarse de forma independiente en el sistema de calidad de la instalación desplegadora.
- Dependencia de hardware específico: el runtime declara soporte para plataformas concretas (AMD MI50, Tenstorrent Blackhole P150A, TPU v6e, Blackwell SM120, DGX Spark SM121a, EPYC 7542); no se garantiza funcionamiento en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-WHT128-HLUT4
- Sucesor E8-RANS4: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4
- Sucesor E8-RANS3: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card; no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
