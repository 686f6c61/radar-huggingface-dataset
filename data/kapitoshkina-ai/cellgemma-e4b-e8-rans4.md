# kapitoshkina-ai/CellGemma-E4B-E8-RANS4

## Resumen

CellGemma-E4B-E8-RANS4 es una cuantización de precisión mixta del modelo google/cellgemma-e4b, un modelo de lenguaje especializado en biología de células únicas (single-cell), transcriptómica y biología de perturbaciones. Lo publica el usuario kapitoshkina-ai como un checkpoint derivado (base_model_relation: quantized) y se distribuye bajo licencia Apache-2.0, con un tamaño de repositorio de 10,4 GB en formato safetensors para la librería transformers.

El modelo se presenta como una edición orientada a instalaciones reguladas y aisladas de la red (air-gapped), con cuantización selectiva de las matrices MLP FFN de las 42 capas a 3,6783 bits por peso (1,414 GiB) mientras mantiene en BF16 sin pérdida las atenciones, embeddings, PLE y decodificadores. La model card declara verificación formal en Lean 4, sellado post-cuántico NIST FIPS 205 y un paquete de conformidad con estándares ISO/IEC/FDA/NIST, aunque estos elementos proceden únicamente de la documentación del autor y no han sido validados de forma independiente.

Es relevante para equipos que necesitan desplegar modelos de dominio biológico en entornos con requisitos de trazabilidad y sin salida a red, aunque la ausencia de benchmarks públicos y de descargas independientes obliga a tratarlo como un artefacto experimental que requiere validación propia antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (gemma4_text), 42 capas, con PLE (per-layer embeddings) |
| Parametros totales | No disponible (denominación E4B; cifra exacta no publicada) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (según la model card, referido a la caché KV) |
| Tipos de cuantizacion | Cuantización selectiva de matrices MLP FFN a 3,6783 bpw (RANS4); resto en BF16/FP32 sin pérdida |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (con enlace a ai.google.dev/gemma/apache_2) |
| Formato de pesos | safetensors (checkpoint cellgemma-e4b-e8-rans4.safetensors, 10,4 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de 42 capas del linaje Gemma 4 (campo gemma4_text en transformers), con embeddings por capa (PLE) y un decodificador de 13 bloques. El autor no documenta el entrenamiento original de google/cellgemma-e4b ni el número de tokens, la composición del dataset o si hubo RLHF/DPO; esta ficha hereda esa ausencia de información del modelo base.

La innovación declarada de esta variante es la cuantización E8-RANS4: las 126 matrices MLP FFN de las 42 capas se comprimen a 3,6783 bits por peso mediante codificación entrópica rANS sobre la retícula de Gosset E8 y un coset Hamming 8-4-4, con una SQNR declarada de 20,30 dB. Las atenciones (self_attn.*), los embeddings, el PLE y los decodificadores se mantienen en BF16 sin pérdida. La model card menciona además técnicas de análisis numérico (Koksma-Hlawka, Radon-Nikodym tail tilting, redes digitales GF(2), intersección de subespacios de Dumitrescu) como base de las cotas de error, pero no aporta detalles reproducibles de cómo se aplican.

## Capacidades

- Generación de texto en inglés orientada a dominio biomédico: transcriptómica de célula única y biología de perturbaciones.
- Razonamiento sobre experimentos de perturbación génica y de fármacos (etiquetas erap1, hla-b27, tahoe_methotrexate en la documentación).
- Capacidad de contexto muy largo declarada (hasta 1.048.576 tokens en caché KV), útil para cohortes de miles de células.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo de razonamiento extendido (etiquetas think): no disponible (no se documenta).
- Visión, audio u otras modalidades: no disponible (no se documenta; la model card menciona "vision towers" en el contexto de preservar pesos sin pérdida, sin detallar capacidades de visión).

## Casos de uso

- Análisis de experimentos de perturbación en célula única: el modelo puede procesar descripciones de experimentos CRISPR o de cribado de fármacos y generar hipótesis o resúmenes estructurados, apoyándose en su contexto declarado de 1.048.576 tokens para incluir cohortes completas de células.
- Asistencia en laboratorios de investigación clínica con requisitos de confidencialidad: al distribuirse como pesos safetensors ejecutables en local y con la orientación air-gapped de la model card, encaja en entornos donde no se permite enviar datos a APIs externas.
- Documentación regulatoria y trazabilidad: el repositorio incluye supuestos paquetes de conformidad (ISO 27001, ISO 42001, IEC 62304, FDA ICH M15) que pueden servir como punto de partida para equipos de calidad, siempre que se validen de forma independiente.
- Generación de resúmenes de literatura biomédica en inglés: su especialización en transcriptómica y biología de perturbaciones lo hace adecuado para condensar artículos y notas de laboratorio en ese dominio.
- Prototipado de pipelines de análisis con cuantización de bajo bit: el formato E8-RANS4 permite estudiar el impacto de la compresión en tareas de dominio con cotas de error declaradas (SQNR 20,30 dB), útil para investigación en cuantización.
- Evaluación comparativa de robustez numérica: los datos declarados de reproducibilidad entre semillas (D_KS = 0,000504) y de variabilidad (ISO 5725-2 s_R = 0,000214) pueden servir como caso de estudio en metodología de validación, sujetos a verificación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de cuantización y reproducibilidad (SQNR de 20,30 dB, mean |Delta CVaR_0.96| = 0,000158, s_R = 0,000214, D_KS = 0,000504, tail4_jaccard = 0,9437) sin comparación con MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 10,4 GB en safetensors; en BF16 completo el modelo base sería sustancialmente mayor, pero no se publica la cifra exacta. Con la cuantización E8-RANS4, el peso en disco es de 10,4 GB, por lo que se necesita al menos esa cantidad de memoria más la caché KV.
- GPU recomendadas según la model card: AMD Instinct MI50 (5 unidades), Tenstorrent Blackhole P150A (3 unidades), Google Cloud TPU Trillium v6e, NVIDIA Blackwell SM120 y DGX Spark SM121a, con CPU host AMD EPYC 7542.
- Cabe en GPU de consumo: no disponible (no se documenta soporte para RTX 4090 u otras GPU consumer; el formato E8-RANS4 requiere decodificación específica).
- Opciones de despliegue: transformers (librería declarada); la model card menciona binarios C++17 propios (27/27 ELF64) y ejecución en bare-metal. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CellGemma-E4B-E8-RANS4 | No disponible (E4B) | 1.048.576 tokens (declarado) | Apache-2.0 | Hugging Face, 0 descargas | Cuantización E8-RANS4 de google/cellgemma-e4b; dominio single-cell |
| google/cellgemma-e4b | No disponible (E4B) | No disponible | Apache-2.0 (según enlace) | Hugging Face (modelo base) | Modelo original sin cuantizar; referencia directa |
| Gemma 4 (familia base) | No disponible | No disponible | Apache-2.0 / Gemma terms | Hugging Face | Arquitectura gemma4_text de la que deriva; uso generalista |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un derivado de un modelo entrenado principalmente en inglés, es previsible un sesgo hacia literatura y terminología anglosajona.
- Riesgo de alucinación: no evaluado; no hay benchmarks que cuantifiquen la fiabilidad factual en dominio biomédico.
- Limitaciones de contexto o idioma: solo inglés; el contexto de 1.048.576 tokens es una cifra declarada por el autor sin verificación independiente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el enlace de licencia apunta a los términos de Google (ai.google.dev/gemma/apache_2), por lo que conviene revisar las condiciones del modelo base antes de desplegar.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin validación externa; las afirmaciones de verificación formal en Lean 4, sellado NIST FIPS 205 y conformidad con 22 estándares proceden únicamente de la documentación del autor; el formato de cuantización E8-RANS4 es no estándar y requiere herramientas específicas de decodificación; el soporte de despliegue se limita a transformers y binarios propios, sin integración documentada con servidores de inferencia habituales; el tamaño de 10,4 GB y la ausencia de cifras de VRAM dificultan planificar el despliegue en hardware consumer.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Licencia referenciada: https://ai.google.dev/gemma/apache_2
- Repositorio del autor en Hugging Face: https://huggingface.co/kapitoshkina-ai
