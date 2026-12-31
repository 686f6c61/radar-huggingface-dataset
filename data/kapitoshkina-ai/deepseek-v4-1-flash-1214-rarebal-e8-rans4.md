# kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4

## Resumen

DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 es un fine-tuning publicado por el usuario kapitoshkina-ai (atribuido en la model card a "bespoke ontology (the kitchen)") sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Se presenta como una edición especializada en confusión de ensayos clínicos con metotrexato y deconvolución de datos de farmacovigilancia (FDA FAERS), construida sobre una línea de trabajo centrada en compresión sin pérdidas de la caché KV mediante retículos E8 y codificación entrópica rANS.

La model card describe una arquitectura MoE ("dspark") con 782.000 millones de parámetros y una ventana de contexto declarada de 1M tokens, junto con un repositorio de 630,2 GB en precisión fp8 y un runtime propio en C++17 denominado bespoke-dsv41-cpp17, sin dependencias de Python. El modelo se distribuye con licencia MIT y está orientado a despliegues locales aislados (air-gapped) en clústeres de GPU Blackwell SM120, DGX Spark, ROCm gfx906, Tenstorrent Blackhole y TPU v6e.

Su relevancia actual es limitada y debe evaluarse con cautela: la model card mezcla afirmaciones técnicas de compresión y cuantización con abundante terminología de cumplimiento normativo y farmacovigilancia que no está respaldada por documentación independiente, y no se han publicado resultados de benchmarks estándar. Para desarrolladores e investigadores, el interés principal reside en la técnica de compresión E8/rANS de la caché KV y en el runtime C++17, no en el rendimiento del modelo como generador de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta "dspark"), fine-tuning de deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Parámetros totales | 782.000 millones (según la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens (declarado) |
| Tipos de cuantización | fp8 (etiqueta del repositorio); caché KV en "lossless bf16"; espina de matrices comprimida con E8-RANS4 |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no indica safetensors ni GGUF; se menciona un formato propietario .kvblk v3 para la caché KV) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint DeepSeek-V4.1-Flash-1214, un MoE de la familia DeepSeek V4.1. Sobre esa base, el autor aplica una capa de compresión propia documentada en la model card: 633 matrices de la espina interna ("E8-RANS4 spine" y matrices Engram wkv') se almacenan con codificación entrópica rANS sobre un retículo de Gosset E8 y un coset Hamming 8-4-4, mientras que la matriz de salida (head.weight, 129.280 logits) se mantiene en BF16 condicionado de 16 bits. La model card cita métricas de fidelidad de esa compresión: KLD frente a BF16 condicionado de 0,000829 (umbral 0,0150), NLL de 6,384404 frente a 6,618707 en BF16 crudo y CVaR al 0,99 de 7,616065 frente a 7,876110.

No se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tuning. La model card sí menciona anclas de validación clínica (FDA BLA 125433, 47 ensayos de ClinicalTrials.gov, datos de FDA FAERS) y verificaciones formales con Lean 4 y nanoda (4/4) y 64/64 mutantes, pero no describe el procedimiento de ajuste. El runtime bespoke-dsv41-cpp17 reporta 292/292 kernels sin scratch y 0 líneas de Python; en la card aparecen además cifras de rendimiento en bare-metal (20,21-35,70 tok/s de decodificación, 808-840 tok/s de prefill con M=2048 y 3,3M-7,17M tok/s de reutilización de caché .kvblk v3).

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation).
- Razonamiento multi-paso mediante etiquetas think, según el runtime citado en la model card.
- Procesamiento de contextos de hasta 1M tokens con caché KV en BF16 sin pérdidas declarada.
- Reutilización de prefijos de caché (.kvblk v3) con tasas declaradas de millones de tokens por segundo.
- Ejecución local aislada (air-gapped) con el runtime C++17 propio, sin Python.
- Soporte declarado de múltiples backends de hardware: NVIDIA Blackwell SM120, DGX Spark SM121a, ROCm gfx906 / AMD Instinct MI50, Tenstorrent Blackhole P150a y Google Cloud TPU v6e.
- Tool calling / function calling: no disponible (no se documenta).
- Capacidades de visión, audio o multimodalidad: no disponibles.
- Dominio especializado declarado: deconvolución de confusión en ensayos clínicos de metotrexato y disproporcionalidad en FDA FAERS (sin validación independiente publicada).

## Casos de uso

- Despliegue en instalaciones sanitarias o biofarmacéuticas con requisito de aislamiento de red: el runtime C++17 sin Python y la ejecución en 127.0.0.1 permiten servir el modelo en estaciones locales sin salida a Internet, lo que encaja con entornos regulados que no pueden enviar datos clínicos a la nube.
- Análisis retrospectivo de farmacovigilancia: el fine-tuning declara estar ajustado para deconvolución de señales en FDA FAERS (por ejemplo, fracción de epistaxis en población pediátrica y cocientes de disproporcionalidad ALT/AST), por lo que podría usarse como asistente de exploración de notificaciones adversas, siempre con revisión humana.
- Exploración de literatura y protocolos de ensayos clínicos: con 1M tokens de contexto, el modelo puede ingerir protocolos completos o conjuntos de registros de ClinicalTrials.gov y responder preguntas sobre criterios de inclusión y confusión entre brazos.
- Investigación sobre compresión de caché KV: el repositorio documenta la técnica E8/rANS y métricas de fidelidad (KLD, NLL, CVaR), lo que lo convierte en material de estudio para equipos que investigan compresión sin pérdidas de la caché en modelos MoE grandes.
- Evaluación de runtimes alternativos en hardware no NVIDIA: la model card cita kernels para ROCm gfx906 (AMD Instinct MI50) y Tenstorrent Blackhole, por lo que puede servir para probar inferencia en aceleradores minoritarios dentro de un laboratorio.
- Servicio local de generación de texto en clústeres Blackwell SM120 de alta VRAM: con 782B parámetros en fp8 y 630 GB de pesos, encaja en nodos con múltiples RTX PRO 6000 Blackwell (96 GB) o DGX Spark, para tareas internas de resumen y extracción sobre documentación sensible.
- Banco de pruebas de verificación formal: las comprobaciones con Lean 4 y nanoda y los 64/64 mutantes documentados pueden interesar a equipos que estudian verificación de kernels de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas internas ligadas a la compresión y al runtime, no comparables con benchmarks estándar:

| Métrica declarada | Valor |
|---|---|
| KLD frente a BF16 condicionado | 0,000829 (umbral 0,0150) |
| NLL frente a BF16 crudo | 6,384404 (frente a 6,618707) |
| CVaR al 0,99 frente a BF16 crudo | 7,616065 (frente a 7,876110) |
| Decodificación (novel, etiquetas think) | 20,21-35,70 tok/s |
| Prefill (M = 2048) | 808-840 tok/s |
| Reutilización de caché .kvblk v3 | 3,3M-7,17M tok/s |
| Mutantes superados | 64/64 (CP95 = 0,954270) |
| Verificación Lean 4 + nanoda | 4/4 |
| Kernels sin scratch | 292/292 |
| Código Python | 0 líneas |

## Requisitos de hardware

- VRAM para pesos: el repositorio ocupa 630,2 GB en fp8; la inferencia requiere al menos ese espacio más la caché KV, por lo que no cabe en una GPU de consumo individual.
- GPU recomendadas según la model card: NVIDIA Blackwell SM120 (RTX PRO 6000 Blackwell de 96 GB GDDR7 ECC, en configuraciones de 2, 4 u 8 tarjetas), DGX Spark SM121a, AMD Instinct MI50 (ROCm gfx906), Tenstorrent Blackhole P150a y Google Cloud TPU v6e.
- Cabe en GPU de consumo: no, salvo que se aplique una cuantización adicional no documentada en la ficha; con 782B parámetros incluso en 4 bits se superarían los 390 GB.
- Opciones de despliegue: runtime propio bespoke-dsv41-cpp17 (C++17, sin Python); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput declarados: 20,21-35,70 tok/s de decodificación y 808-840 tok/s de prefill en el hardware de referencia del autor; el prefill y la reutilización de caché escalan a millones de tokens por segundo en reutilización de prefijos (.kvblk v3).
- Consumo mínimo citado: dev4 >= 2.718 MiB en la configuración de medida del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Benchmark publicado | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 | 782B (MoE) | 1M | MIT | no disponible | Hugging Face (703 descargas, 1 like) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base) |
| Alternativas de la misma categoría (otros MoE de ~700B) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible más allá del modelo base del que deriva.

## Limitaciones y advertencias

- Solo soporta inglés según la etiqueta de idioma del repositorio.
- Riesgo de alucinación relevante en el dominio clínico declarado: las afirmaciones farmacovigilancia (FDA FAERS, ensayos con metotrexato) no están respaldadas por publicaciones independientes y no deben usarse como base de decisiones clínicas.
- La model card contiene numerosas afirmaciones de cumplimiento normativo (ISO 13485, ISO 27001, ISO 42001, NIST FIPS 205, CPUC AB 2013 y SB 942, entre otras) y "gates" propios (CA-25, CA-26) que no constituyen certificaciones emitidas por terceros.
- La licencia MIT aplica al artefacto publicado, pero la model card declara un "Author & Sole Legal Licensor" y condiciones de "sealed release"; conviene revisar la compatibilidad de ambas declaraciones antes de un uso comercial.
- El peso de 630 GB en fp8 implica costes de hardware y almacenamiento elevados; el despliegue en GPU de consumo no es viable.
- El runtime es propietario (bespoke-dsv41-cpp17) y no se documenta integración con los ecosistemas estándar (vLLM, llama.cpp, TGI), lo que aumenta el coste de mantenimiento.
- No hay benchmarks públicos (MMLU, HumanEval, GSM8K u otros) que permitan evaluar la calidad real del modelo; las métricas de compresión no sustituyen a benchmarks de capacidad.
- Riesgo de sesgo heredado del modelo base y de los datos clínicos empleados en el ajuste; no se documentan auditorías de sesgo.
- El uso de 1M de contexto con caché KV en BF16 incrementa significativamente los requisitos de memoria en escalas largas.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sitio del autor (citado en la model card): https://bespokeontology.com
- ORCID del autor: https://orcid.org/0009-0008-1719-5277
- Referencias arXiv citadas en las etiquetas: arxiv:2605.10943, arxiv:2611.21749, arxiv:2602.20628, arxiv:2610.05640, arxiv:2612.04545
- DOI citado en la model card (BO-OPEN-020): 10.5281/zenodo.25681409
