# kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3

## Resumen

DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3 es una redistribución cuantizada del modelo DeepSeek-V4.1-Flash-1214 (arquitectura MoE de 782.000 millones de parámetros) publicada por el usuario kapitoshkina-ai, que se identifica en la model card como "bespoke ontology (the kitchen)". La variante aplica una cuantización propietaria denominada E8-RANS3 (codificación entrópica rANS sobre retículos de Gosset E8) que reduce el peso de los expertos enrutados a aproximadamente 3,0 bits por peso, lo que se traduce en un footprint de unos 276 GiB frente a los unos 375 GiB de la variante E8-RANS4, con una reducción declarada del 26,4 %.

El modelo conserva la ventana de contexto de 1 millón de tokens del modelo base, con una representación de caché KV en BF16 declarada como sin pérdidas, y se distribuye junto con un runtime en C++17 sin dependencias de Python ("bespoke-dsv41-cpp17") orientado a despliegues aislados en hardware propio. La model card hace especial énfasis en escenarios clínicos y farmacovigilancia (deconvolución de confusores en ensayos de metotrexato, análisis de FDA FAERS), así como en certificaciones de cumplimiento normativo y verificaciones formales con Lean 4.

Es relevante ahora porque ejemplifica una tendencia de 2026: cuantizaciones agresivas de modelos MoE de gran tamaño que reducen el coste de VRAM lo suficiente para operar en estaciones de trabajo multi-GPU locales (Blackwell SM120, DGX Spark, MI50, TPU v6e) sin salida de datos a la nube. No obstante, la información pública disponible es escasa en cuanto a metodología verificable y proviene casi exclusivamente de la propia model card, por lo que debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con soporte de "dspark" según tags |
| Parametros totales | 782.000 millones (782B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1 millón de tokens (1M) |
| Tipos de cuantizacion | E8-RANS3 (~3,0 bpw); la familia incluye E8-RANS4; kernels internos en BF16 condicionado (16-bit) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | no disponible (runtime propio `bespoke-dsv41-cpp17`, con ficheros `.kvblk` v3 para caché) |

## Arquitectura y entrenamiento

El modelo es una versión cuantizada del base DeepSeek-V4.1-Flash-1214 de DeepSeek. La arquitectura base es un transformer con mezcla de expertos (MoE) de 782B de parámetros, con una ventana de contexto de 1M de tokens y una capa de caché KV en BF16 declarada sin pérdidas. La innovación principal de esta redistribución no está en el entrenamiento sino en la compresión: la cuantización E8-RANS3 utiliza codificación entrópica rANS sobre retículos de Gosset E8 (referencias a Venkov E8, diseño esférico 7, coset Hamming 8-4-4) para representar los pesos a ~3,0 bits por peso, con un footprint de ~276 GiB frente a los ~375 GiB de la variante E8-RANS4.

Según la model card, 633 matrices internas del spine E8-RANS4 y de los módulos Engram `wkv'` se mantienen en BF16 condicionado, mientras que `head.weight` se conserva en BF16 de 16 bits con 129.280 logits. Se declaran métricas de fidelidad frente a BF16 crudo: `kld_vs_cond_bf16_nats = 0,000829` (umbral 0,0150), `NLL = 6,384404` (frente a 6,618707 en BF16 crudo) y `CVaR_0.99 = 7,616065` (frente a 7,876110). No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), ni detalles del proceso de cuantización más allá de las referencias a rANS y retículos E8.

La model card menciona también validaciones con Lean 4 + nanoda (4/4 y 6/6), 64/64 mutantes con CP95 = 0,954270, firmas post-cuánticas NIST FIPS 205 (SLH-DSA-SHA2-256s) y certificaciones ISO 13485, ISO 27001, ISO 42001 e ISO 5725-2, todas ellas declaraciones del autor sin verificación independiente disponible.

## Capacidades

- Generación de texto y conversación en inglés (pipeline `text-generation`, `conversational`).
- Contexto largo de hasta 1 millón de tokens, con reutilización de caché KV por bloques (`.kvblk` v3 con reutilización radix).
- Razonamiento con etiquetas think (mencionadas en la model card como modo de decodificación novel).
- Razonamiento de múltiples pasos y uso de herramientas: no se documenta explícitamente tool calling ni function calling en la información disponible.
- Capacidades de агente: no disponible en la información proporcionada.
- Análisis clínico y de farmacovigilancia según la model card: deconvolución de confusores en ensayos clínicos de metotrexato (47 ensayos de CT.gov en 6 clases de indicación) y análisis de disproporcionalidad sobre FDA FAERS (fracción de epistaxis pediátrica 134/174 = 0,770115; PRR de ALT 3,347863 y de AST 2,076545).
- Soporte de verificación formal declarado (Lean 4 + nanoda).
- Despliegue en hardware heterogéneo y aislado: ROCm gfx906, AMD Instinct MI50, Tenstorrent Blackhole P150a, NVIDIA Blackwell SM120, DGX Spark SM121a, Google Cloud TPU v6e.
- Capacidades multimodales (visión, audio): no disponible.
- Idiomas distintos del inglés: no disponible (la model card solo lista `en`).

## Casos de uso

- Análisis de farmacovigilancia local: el modelo puede procesar grandes volúmenes de informes de eventos adversos (por ejemplo, FDA FAERS) dentro de un entorno aislado sin salida de datos, aplicando análisis de disproporcionalidad y deconvolución de confusores sobre cohortes pediátricas y adultas, gracias a su ventana de 1M tokens.
- Revisión de protocolos y literatura clínica: con 1M de tokens de contexto, puede ingerir protocolos de ensayos clínicos, secciones de fichas técnicas (por ejemplo, 21 CFR 201.57) y colecciones de artículos para extraer inconsistencias entre indicaciones y advertencias.
- Asistencia en entornos hospitalarios regulados: su orientación a "zero-egress" y `air-gapped` permite desplegarlo en estaciones de trabajo multi-GPU dentro de la instalación, cumpliendo requisitos de no exfiltración de datos clínicos.
- Investigación biomédica local: la model card cita validaciones sobre 225.113 perfiles inmunitarios de célula única y N = 1.760 matrices de ensayos de fase 3, por lo que puede usarse para exploración y resumen de datasets de célula única sin enviar datos a servicios externos.
- Generación de código y automatización en C++ bare-metal: el runtime `bespoke-dsv41-cpp17` y la orientación a "zero-python" permiten integrar el modelo en pipelines de ingeniería sobre hardware propio, incluyendo dispositivos ROCm (MI50, gfx906) y aceleradores Tenstorrent.
- Análisis regulatorio y de cumplimiento: puede asistir en la revisión de textos regulatorios y certificaciones (ISO 13485, ISO 27001, ISO 42001) dentro de flujos documentales internos, aprovechando el contexto largo para comparar versiones de documentos.
- Evaluación de cuantización en pipelines de investigación: la variante E8-RANS3 sirve como banco de pruebas para estudiar el equilibrio entre compresión (~3,0 bpw) y fidelidad numérica (KL, NLL, CVaR) frente a BF16 y E8-RANS4 en modelos MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas internas de fidelidad de cuantización y rendimiento del runtime:

| Metrica | Valor |
|---|---|
| KL vs BF16 condicionado (nats) | 0,000829 (umbral 0,0150) |
| NLL vs BF16 crudo | 6,384404 (BF16 crudo: 6,618707) |
| CVaR 0.99 | 7,616065 (BF16 crudo: 7,876110) |
| Tokens/s decodificación novel (etiquetas think) | 20,21-35,70 tok/s |
| Prefill M = 2048 | 808-840 tok/s |
| Reutilización de caché `.kvblk` v3 | 3,3M-7,17M tok/s |
| Mutantes (CP95) | 64/64, CP95 = 0,954270 |
| Verificación Lean 4 + nanoda | 4/4 (y 6/6 en el addendum) |
| Footprint de expertos enrutados | ~276 GiB (~3,0 bpw) frente a ~375 GiB en E8-RANS4 |

No hay comparaciones con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: ~276 GiB para el footprint de expertos enrutados a ~3,0 bpw; la model card menciona `dev4 >= 2.718 MiB` en el contexto del runtime multi-GPU, aunque el dato debe interpretarse con cautela.
- GPU recomendadas según la model card: NVIDIA Blackwell SM120 (RTX PRO 6000 Blackwell de 96 GB GDDR7 ECC, configuraciones 2x, 4x u 8x), DGX Spark SM121a, AMD Instinct MI50 (ROCm gfx906), Tenstorrent Blackhole P150a y Google Cloud TPU v6e.
- Cabe en GPU de consumo: no de forma individual; requiere agregación multi-GPU o estaciones de trabajo con varias GPUs de gran VRAM (por ejemplo, 4x RTX PRO 6000 de 96 GB).
- Opciones de despliegue: runtime propietario `bespoke-dsv41-cpp17` con servidor en `127.0.0.1:3081`; no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles, y el formato de pesos no está documentado.
- Latencia y throughput declarados: 20,21-35,70 tok/s en decodificación novel con etiquetas think; 808-840 tok/s de prefill con M = 2048; 3,3M-7,17M tok/s con reutilización de caché radix `.kvblk` v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3 | 782B (MoE), activos no disponibles | 1M | MIT | Runtime propio C++17; repo de 443,1 GB; 735 descargas, 1 like | ~3,0 bpw, ~276 GiB de footprint |
| DeepSeek-V4.1-Flash-1214 (base) | 782B (MoE) | no disponible en la información | no disponible | Hugging Face (deepseek-ai) | Modelo base del que deriva esta cuantización; pesos completos |
| Variante E8-RANS4 de la misma familia | 782B (MoE) | 1M | MIT (según la model card) | Runtime propio | ~4 bpw, ~375 GiB; la model card reporta mayor fidelidad (8/8 en BLA 125433, +0,000480) que E8-RANS3 (7/8) |

No se dispone de datos de benchmarks públicos que permitan comparar el rendimiento de esta variante con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones públicas independientes de calidad (MMLU, HumanEval, GSM8K ni similares), por lo que la tasa de alucinación no puede estimarse con datos verificables.
- Metodología no revisada: toda la información procede de la model card del autor; las afirmaciones sobre certificaciones (ISO 13485, ISO 27001, ISO 42001, ISO 5725-2, CA AB 2013, CA SB 942), firmas post-cuánticas y verificación formal en Lean 4 no cuentan con verificación independiente en la información disponible.
- Cuantización agresiva: a ~3,0 bpw, la model card reporta una caída de fidelidad en el ancla clínica BLA 125433 (7/8 frente a 8/8 en E8-RANS4), lo que sugiere pérdida de precisión en tareas sensibles frente a la variante de 4 bpw.
- Solo inglés: el campo de idiomas de la model card indica únicamente `en`; no se garantiza rendimiento multilingüe.
- Licencia MIT, pero con caveat de redistribución: el runtime propietario `bespoke-dsv41-cpp17` y las dependencias del formato de pesos (`.kvblk` v3) condicionan la operatividad práctica, aunque la licencia de los pesos es MIT.
- Tamaño de despliegue: 443,1 GB de repositorio y ~276 GiB de VRAM efectiva implican infraestructura multi-GPU no accesible a GPUs de consumo individuales.
- Advertencia de divulgación: la model card declara no afiliación con DeepSeek, Google, NVIDIA, AMD ni Tenstorrent, y que las citas a ellas corresponden a herramientas de ingeniería empleadas.
- Sin documentación de tool calling ni de capacidades de agente; cualquier uso en pipelines de agentes requeriría validación propia.
- Datos clave del modelo base (tokens de entrenamiento, dataset, RLHF/DPO) no están disponibles, lo que impide evaluar sesgos de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sitio del autor: https://bespokeontology.com
- ORCID del autor: https://orcid.org/0009-0008-1719-5277
- Referencias arXiv citadas en los tags (no verificadas): arxiv:2605.10943, arxiv:2611.21749, arxiv:2602.20628, arxiv:2610.05640, arxiv:2612.04545
- DOI citado en la model card (BO-OPEN-020): https://doi.org/10.5281/zenodo.25681409
