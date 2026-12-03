# nandai-org/Destiny-Pro-Thinker-Inkling-2-Mini-GGUF

## Resumen

Destiny Pro Thinker — Inkling-2-Mini (GGUF) es una distribución cuantizada del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por Thinking Machines Lab, Inc. y empaquetado por nandai-org (Nandai Jewels) para su uso local en Macs con Apple Silicon dentro de la aplicación Destiny. El modelo emplea una arquitectura de mezcla de expertos (MoE) dispersa y con bucles, con 26.070.390.272 parámetros totales (26,4B) y entre 3,4B y 5,4B de parámetros activos por token, lo que permite un razonamiento deliberativo profundo con un coste de cómputo por token relativamente bajo.

La propuesta de valor es clara: llevar razonamiento de contexto largo (hasta 1.048.576 tokens, es decir, 1M) a hardware de consumo con memoria unificada de 24 GB o más, sin facturas por token de API en la nube. El repositorio distribuye pesos en formato GGUF en varias cuantizaciones (UD-Q4_K_M como principal, UD-Q8_K_XL y Q6_K), con checksums SHA-256 verificados y tamaños de archivo exactos.

Es relevante ahora porque combina tres tendencias: modelos MoE eficientes en parámetros activos, ventanas de contexto de un millón de tokens y despliegue local en silicio de Apple mediante llama.cpp y frameworks compatibles. La licencia es Apache 2.0, aunque el autor añade la política de uso aceptable del modelo de Thinking Machines, un matiz importante para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa con bucles (looped sparse MoE), transformer |
| Parametros totales | 26.070.390.272 (26,4B) |
| Parametros activos | 3,4B por pasada simple; 5,4B efectivos por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | UD-Q4_K_M (principal), UD-Q8_K_XL (experimental), Q6_K; formato GGUF |
| Idiomas soportados | Inglés (en); no se declaran otros idiomas |
| Licencia | Apache 2.0 + Thinking Machines Model Acceptable Use Policy (AUP) |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Parametros del modelo base | 26,4B totales, 3,4B activos por pasada |
| Tamano del repositorio | 16,6 GB |
| Pipeline | text-generation |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini utiliza una arquitectura de mezcla de expertos dispersa con bucles, en la que cada token activa solo una fracción de los 26,4B parámetros totales: 3,4B en una pasada simple y 5,4B efectivos por token cuando se consideran los bucles de cómputo. Este diseño busca el equilibrio entre capacidad de razonamiento (propia de un modelo denso grande) y eficiencia de inferencia (propia de un modelo pequeño), algo crítico para despliegue local en memoria unificada de Apple Silicon.

La model card de esta distribución no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones de decodificación como decodificación especulativa. Lo que sí se documenta es que el modelo base incluye preentrenamiento multimodal, aunque esta distribución GGUF está configurada y verificada específicamente para texto, código, razonamiento y tool calling estructurado; la inspección de imágenes y documentos en la app Destiny se delega a los frameworks nativos de visión de macOS.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento deliberativo y síntesis multi-paso (modo "Thinker").
- Generación y análisis de código.
- Tool calling y ejecución estructurada de herramientas (structured tool-execution).
- Razonamiento agéntico multi-paso y descomposición de tareas largas.
- Síntesis multi-documento: corpus de investigación, transcripciones, especificaciones técnicas y bases de código.
- Generación de JSON-LD validado (Schema.org `@graph`) y auditorías SEO/AEO.
- Verificación de citas y referencias contra arXiv, Crossref y OpenAlex (según la app Destiny).
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento con etiquetas think (según la descripción del modelo base).
- Visión: no disponible en esta distribución GGUF (el preentrenamiento multimodal del base no se expone aquí).

## Casos de uso

- **Atención al cliente automatizada:** el modelo puede gestionar conversaciones multi-turno con contexto muy largo (1M tokens) para mantener historial completo de cliente, políticas y tickets previos sin truncar información, algo imposible con ventanas de 8K-32K.
- **Generación de código en producción:** soporta tool calling estructurado, por lo que puede integrarse en pipelines de CI/CD para revisión de pull requests, generación de tests y refactorización asistida, con la ventaja de ejecutarse localmente sin enviar código propietario a la nube.
- **Análisis de bases de código completas:** con 1M de contexto puede ingerir repositorios medianos enteros y responder preguntas de arquitectura, dependencias o impacto de cambios, algo que requiere troceado agresivo en modelos con contexto menor.
- **Investigación y síntesis académica:** agregar decenas de papers, extraer conclusiones cruzadas y verificar citas contra arXiv, Crossref y OpenAlex; el contexto largo evita perder matices entre documentos.
- **Auditoría SEO y generación de JSON-LD:** producir grafos de entidades validados, auditar múltiples páginas de un sitio y generar minisites estructurados, aprovechando el razonamiento multi-paso y la salida estructurada.
- **Análisis financiero documental:** procesar informes SEC EDGAR, actas de bancos centrales y comunicados de CFTC/EIA en un solo contexto para comparar hipótesis y eventos históricos (uso analítico, no asesoramiento financiero).
- **Asistente de escritura técnica y académica:** estructurar documentos largos, verificar originalidad y mantener coherencia de estilo a lo largo de decenas de miles de tokens.
- **Despliegue local en Mac para privacidad:** ejecutar razonamiento sensible (datos médicos, legales, financieros) en un Mac con 24 GB+ de memoria unificada, sin tráfico a la nube y con coste marginal cero por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye gráficos de throughput para Apple M4 Pro con 24 GB de memoria unificada, pero no se proporcionan cifras numéricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- **VRAM/memoria unificada estimada:**
  - UD-Q4_K_M (15,47 GiB): 24 GB+ de memoria unificada en Apple Silicon.
  - Q6_K: recomendado 32 GB+ (tamaño intermedio entre Q4 y Q8).
  - UD-Q8_K_XL (21,30 GiB): 32 GB+ o 36 GB+ de memoria unificada.
- **GPU recomendadas:** Apple Silicon M1, M2, M3, M4 (con 24 GB+ de memoria unificada). Para GPU NVIDIA/AMD no se documentan requisitos específicos en esta distribución, aunque al ser GGUF es compatible con llama.cpp en CUDA y ROCm.
- **¿Cabe en GPU de consumo?** Sí, en GPUs con 24 GB o más de VRAM (RTX 3090, RTX 4090, RTX 5090) usando la cuantización Q4_K_M; en Apple Silicon, en Macs con 24 GB+ de memoria unificada.
- **Opciones de despliegue:** llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; la app Destiny (DMG notarizado de 271 MB) para macOS. No se documenta soporte de vLLM ni TGI para esta distribución GGUF.
- **Latencia y throughput:** la model card incluye un gráfico de throughput de decodificación en M4 Pro 24 GB, pero no se proporcionan cifras numéricas en el texto. No disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de esta distribución, por lo que la comparación se limita a características estructurales. Los modelos comparables de la misma categoría (MoE con contexto largo y despliegue local) serían:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini (este) | 26,4B | 3,4B-5,4B | 1M | Apache 2.0 + AUP | GGUF |
| Alternativas MoE de ~20-30B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado en la información disponible modelos comparables concretos con datos verificables. Se recomienda consultar la model card del modelo base `thinkingmachines/Inkling-2-Mini` para obtener referencias.

## Limitaciones y advertencias

- **Idioma:** solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior.
- **Sesgos:** no se documentan evaluaciones de sesgo; al ser un modelo entrenado principalmente con datos en inglés, puede reflejar sesgos culturales y lingüísticos de ese corpus.
- **Alucinación:** no se publican tasas de alucinación ni evaluaciones de fidelidad; en tareas de verificación de citas o datos financieros conviene validar las salidas con fuentes externas.
- **Licencia:** Apache 2.0 permite uso comercial, pero el autor añade la Thinking Machines Model Acceptable Use Policy (AUP), que puede imponer restricciones adicionales sobre usos aceptables; es necesario revisarla antes de producción.
- **Multimodalidad:** aunque el modelo base incluye preentrenamiento multimodal, esta distribución GGUF está configurada solo para texto; no se debe asumir capacidad de visión.
- **Contexto efectivo:** aunque se declaran 1M tokens, el rendimiento real en contextos muy largos puede degradarse; no se publican evaluaciones de "needle in a haystack" ni de recuperación en contexto largo.
- **Hardware:** requiere 24 GB+ de memoria unificada para la cuantización principal; en Macs de 16 GB no es viable con Q4_K_M.
- **Formato:** al ser GGUF, no es compatible con vLLM ni TGI de forma nativa; el despliegue en servidores se limita a llama.cpp y derivados.
- **Madurez:** el repositorio tiene pocas descargas (2.246) y cero likes en el momento de la ficha; es una distribución de un tercero, no oficial de Thinking Machines, por lo que la verificación de integridad depende del autor (nandai-org).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nandai-org/Destiny-Pro-Thinker-Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio del autor: https://nandai.org
- Descarga de la app Destiny para Mac: https://nandai.org/download
- Calculadora de memoria unificada para GGUF: https://nandai.org/tools/gguf-vram-calculator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Benchmark Zenodo DOI 1: https://doi.org/10.5281/zenodo.24711716
- Benchmark Zenodo DOI 2: https://doi.org/10.5281/zenodo.24711718
- Benchmark Zenodo DOI 3: https://doi.org/10.5281/zenodo.24712377
- Benchmark Zenodo DOI 4: https://doi.org/10.5281/zenodo.24712381
- X oficial: https://x.com/nandaiorg
