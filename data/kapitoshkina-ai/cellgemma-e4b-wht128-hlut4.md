# kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4

## Resumen

CellGemma-E4B-WHT128-HLUT4 es una variante cuantizada del modelo CellGemma-E4B de Google, un modelo de lenguaje especializado en biología computacional de célula única (single-cell) y predicción de perturbaciones en transcriptómica. Lo publica el usuario kapitoshkina-ai como un derivado afinado de google/cellgemma-e4b y google/gemma-4-E4B-it, empaquetado con una cuantización propietaria denominada WHT128-HLUT4 (transformada de Walsh-Hadamard seguida de una tabla de búsqueda de 4 bits) sobre pesos en bf16.

El modelo se distribuye como un artefacto de investigación traslacional orientado a reumatología, oftalmología y uveítis, con un conjunto de datos de 225.113 células humanas primarias procedentes de tres cohortes independientes (GSE160097, GSE194315 y GSE178833) y con integración de estructura proteica del AlphaFold Kinome de EMBL-EBI. La model card describe un pipeline de verificación C++17, sellado criptográfico con SLH-DSA (FIPS 205) y compuertas de cumplimiento normativo ISO y de California.

Por su naturaleza, es un modelo de nicho: no es un asistente generalista sino un sistema de generación de texto condicionado a datos transcriptómicos y a predicciones de perturbación génica. Su relevancia actual radica en la combinación de un modelo Gemma 4 con un dominio científico muy específico y en el enfoque de cuantización orientado a aceleradores heterogéneos (AMD gfx906, Tenstorrent Blackhole P150A, TPU v6e/v5e).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | No disponible (el sufijo E4B sugiere ~4.000 millones efectivos, sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | WHT128-HLUT4 (transformada Walsh-Hadamard + tabla de búsqueda de 4 bits); pesos base en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de la familia Gemma 4 en su variante E4B, un transformer decoder-only de la línea Gemma de Google. La model card no detalla el número de tokens de entrenamiento, la composición del corpus ni si hubo fases de RLHF o DPO; tampoco especifica innovaciones de atención o decodificación. Lo que sí documenta es el proceso de cuantización WHT128-HLUT4: una transformada de Walsh-Hadamard de bloque 128 aplicada sobre los pesos antes de una cuantización de 4 bits con tabla de búsqueda, pensada para ejecutarse en aceleradores heterogéneos (AMD ROCm gfx906, Tenstorrent Blackhole P150A con SRAM HiFi4 y TPU v6e/v5e mediante Pallas).

El afinamiento se realizó sobre datos de transcriptómica de célula única: 225.113 células primarias humanas de tres cohortes (GSE160097/ImmPort SDY1777 para artritis idiopática juvenil oligoarticular, GSE194315/Figshare 19760074 para espondilitis anquilosante axial y GSE178833 para uveítis anterior HLA-B27+), junto con 1.152 aristas del AlphaFold Kinome de EMBL-EBI. La model card reporta 1.472 rollouts de inferencia bf16 sobre 2x Blackhole P150A con una concordancia media r = 0,990489 y una repetibilidad ISO 5725-2 de s_r = 0,002446. El pipeline de verificación es C++17 puro, sin ficheros Python, con sellado FIPS 205 SLH-DSA-SHA2-256s.

## Capacidades

- Generación de texto condicionada a datos de transcriptómica de célula única y a predicciones de perturbación génica.
- Razonamiento sobre paneles de expresión génica (ENTPD1/CD39, ATIC, TYMS, ADORA2A, GRK2, NT5E) y comparación entre cohortes.
- Predicción de perturbaciones biológicas (perturbation prediction) en el dominio de la reumatología y la oftalmología.
- Integración de estructura proteica del AlphaFold Kinome para análisis de sitios de fosforilación y switches Ser/Thr.
- Análisis farmacocinético de fármacos biológicos (por ejemplo, golimumab IV) según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación traslacional en reumatología: el modelo permite comparar perfiles de expresión de células T reguladoras entre artritis idiopática juvenil, espondilitis anquilosante y uveítis, generando hipótesis sobre el colapso purinérgico de cuatro genes descrito en la model card.
- Análisis de cohortes scRNA-seq: dado un panel de expresión (por ejemplo, cluster_expr.tsv con 36 clusters y 3.745 filas), el modelo puede asistir en la interpretación de diferencias entre poblaciones celulares y en la redacción de resúmenes mecanísticos.
- Predicción de perturbaciones génicas: útil para priorizar experimentos de knockout o silencing (ENTPD1, ADORA2A, NT5E) antes de validación húmeda, gracias al afinamiento sobre datos de perturbación.
- Farmacocinética de biológicos: la model card documenta el uso del modelo para verificar concentraciones valle de golimumab IV Q8W frente a los valores de referencia de la FDA (BLA 125433), lo que lo hace adecuado para simulaciones de exposición farmacológica.
- Análisis de vías de desensibilización: con las 1.152 aristas del AlphaFold Kinome, el modelo puede ayudar a identificar sitios de fosforilación relevantes (ADORA2A Ser335, Ser329) y su acoplamiento a GRK2.
- Documentación regulada: el pipeline C++17 con sellado SLH-DSA y compuertas ISO permite usar el modelo dentro de flujos con trazabilidad criptográfica y cumplimiento normativo en entornos de investigación no-dispositivo.
- Evaluación de reproducibilidad: los rollouts bf16 con métricas de concordancia (r = 0,990489, s_r = 0,002446) permiten usar el modelo como referencia en estudios de repetibilidad analítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de concordancia y repetibilidad de sus propios rollouts:

| Métrica | Valor |
|---|---|
| Concordancia media entre rollouts bf16 | r = 0,990489 |
| Repetibilidad ISO 5725-2 | s_r = 0,002446 |
| Rollouts realizados | 1.472 |
| Perturbaciones cubiertas | 23 |
| Tokens generados | 748.321 |
| Throughput | 115,4 tok/s |
| VRAM AMD utilizada | 0 B |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo pesa 11,7 GB en safetensors, lo que sugiere que los pesos completos en bf16 caben en GPUs con 16-24 GB; la variante WHT128-HLUT4 de 4 bits reduciría sustancialmente ese requisito, pero no se publica la cifra exacta.
- GPUs recomendadas: la model card menciona explícitamente AMD gfx906 (ROCm HIP), Tenstorrent Blackhole P150A y Google Cloud TPU v6e/v5e. No menciona GPUs NVIDIA concretas.
- Cabe en GPU de consumo: no confirmado; por tamaño de repo es plausible en GPUs de 16 GB o más en cuantización de 4 bits, pero no hay dato oficial.
- Opciones de despliegue: inferencia bare-metal C++17 con kernels ROCm/HIP, Pallas para TPU y soporte para Blackhole P150A. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 115,4 tok/s reportados en la configuración de 2x Blackhole P150A con 748.321 tokens generados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma-E4B-WHT128-HLUT4 | No disponible (familia E4B) | No disponible | Transcriptómica de célula única y perturbación | Apache 2.0 | Hugging Face |
| google/cellgemma-e4b | No disponible | No disponible | Transcriptómica de célula única | No disponible | Hugging Face (modelo base) |
| google/gemma-4-E4B-it | No disponible | No disponible | Propósito general | No disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de nicho: no es un asistente generalista; su uso fuera del dominio transcriptómico y de la reumatología/oftalmología puede producir resultados poco fiables.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; en dominios científicos, la generación de asociaciones génicas no verificadas es un riesgo real.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: los pesos se distribuyen bajo Apache 2.0, pero los datos upstream del AlphaFold Kinome son CC BY-NC 4.0 y se mantienen fuera del árbol git; el uso comercial del modelo derivado debe evaluarse con cuidado.
- La model card incluye afirmaciones clínicas y regulatorias (ISO 13485, IEC 62304, FDA QMSR, FIPS 205) que no han sido validadas de forma independiente; deben tratarse como declaraciones del autor, no como certificaciones verificadas.
- El pipeline de verificación es C++17 puro sin Python, lo que limita la integración con ecosistemas habituales de ML (PyTorch, Hugging Face Transformers).
- Los resultados de concordancia reportados (r = 0,990489) proceden de los propios rollouts del autor y no de una evaluación externa.
- La fecha de creación del repositorio (2026-12-02) es posterior a la fecha actual en muchos entornos; conviene verificar la integridad y procedencia del artefacto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Modelo base alternativo: https://huggingface.co/google/gemma-4-E4B-it
- AlphaFold Kinome (EMBL-EBI): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
