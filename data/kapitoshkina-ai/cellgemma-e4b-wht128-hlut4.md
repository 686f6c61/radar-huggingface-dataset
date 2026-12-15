# kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4

## Resumen

CellGemma-E4B-WHT128-HLUT4 es un ajuste fino (fine-tune) del modelo google/cellgemma-e4b, a su vez derivado de google/gemma-4-E4B-it, publicado por el usuario kapitoshkina-ai en Hugging Face. Está orientado a generación de texto en el dominio de biología computacional de célula única (single-cell), transcriptómica y predicción de perturbaciones, con especial énfasis en inmunología traslacional (espondiloartritis, uveítis anterior, artritis idiopática juvenil). El repositorio ocupa 11,7 GB y se distribuye en formato safetensors con pesos en bf16 y una cuantización propietaria denominada WHT128-HLUT4.

El modelo se presenta como una variante cuantizada del modelo base, con soporte declarado para aceleradores muy heterogéneos (AMD gfx906 vía ROCm/HIP, Tenstorrent Blackhole P150A, TPU v6e y v5e con Pallas) y un conjunto extenso de afirmaciones de cumplimiento normativo (ISO 27001, ISO 42001, ISO 13485, IEC 62304, FIPS 205 SLH-DSA, normativa de California). La model card incluye resultados experimentales detallados sobre cohortes de células humanas y predicciones de perturbación, aunque no se aportan métricas de benchmarks estándar de NLP.

Su relevancia radica en ser un ejemplo de especialización vertical de un modelo Gemma 4 de tamaño "E4B" (familia eficiente) hacia un nicho científico concreto, con cuantización agresiva para despliegue en hardware no convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante de texto `gemma4_text`); detalles internos no disponibles |
| Parametros totales | No disponible (la denominación E4B sugiere ~4B efectivos, sin confirmación en la información proporcionada) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 y cuantización propietaria WHT128-HLUT4 (Walsh-Hadamard transform de 128 con tabla de búsqueda de 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de google/cellgemma-e4b, que a su vez parte de google/gemma-4-E4B-it. La model card no detalla la arquitectura interna más allá de la etiqueta `gemma4_text`, por lo que se asume una arquitectura transformer decoder-only propia de la familia Gemma 4. No se especifican el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea alguna innovación como atención lineal o decodificación especulativa.

El entrenamiento descrito en la model card se centra en el ajuste sobre datos de transcriptómica de célula única (225.113 células humanas de tres cohortes: GSE160097/ImmPort SDY1777, GSE194315 y GSE178833), integrando además 1.152 aristas del kinoma AlphaFold de EMBL-EBI y 1.472 rollouts de inferencia en BF16 sobre dos Blackhole P150A. Se menciona una "minimal soup" (posiblemente model soup) y verificación de invariantes en C++17. No se indican el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La cuantización WHT128-HLUT4 es la innovación técnica más destacable: combina una transformada de Walsh-Hadamard de bloque 128 con una tabla de búsqueda de 4 bits para reducir el peso del modelo.

## Capacidades

- Generación de texto en el dominio de biología computacional y transcriptómica de célula única.
- Predicción de perturbaciones (perturbation prediction) sobre perfiles de expresión génica.
- Razonamiento sobre datos de expresión génica, genes concretos (ENTPD1, ATIC, TYMS, ADORA2A, GRK2, NT5E) y rutas de señalización.
- Análisis de cinética de fosforilación y sitios Ser/Thr en el kinoma (según la model card).
- Capacidades declaradas de "science skills" y soporte de tool calling no confirmadas explícitamente en la información disponible.
- Soporte multilingüe: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Análisis de cohorts de célula única en inmunología traslacional: el modelo puede procesar descripciones de perfiles de expresión de subpoblaciones Treg y comparar niveles de genes como ENTPD1 o ADORA2A entre cohortes (JIA, espondiloartritis axial, uveítis anterior), tal como se ejemplifica en la model card.
- Predicción de perturbaciones génicas en pipelines de investigación: integrado como módulo de generación de hipótesis sobre el efecto de perturbaciones (fármacos como metotrexato o anti-TNF) en perfiles transcriptómicos.
- Asistente de redacción de informes científicos: generación de resúmenes estructurados de resultados de análisis bioinformáticos con vocabulario técnico específico.
- Despliegue en hardware heterodoxo para investigación: su cuantización WHT128-HLUT4 y soporte declarado para gfx906, Blackhole P150A y TPU v6e/v5e lo hacen adecuado para entornos de laboratorio con aceleradores no estándar.
- Prototipado de modelos de lenguaje especializados en ciencias de la vida: como punto de partida para fine-tunes adicionales en dominios biomédicos.
- Evaluación de concordancia de modelos en entornos regulados: la model card describe verificaciones de reproducibilidad (ISO 5725-2, r de Pearson) que podrían servir como plantilla para validación de modelos en contextos con requisitos de calidad.
- Generación de documentación técnica con trazabilidad: los tags de cumplimiento (ISO 13485, IEC 62304, FIPS 205) sugieren uso en entornos con requisitos regulatorios, aunque no hay evidencia de certificación formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta métricas específicas del dominio:

| Metrica | Valor reportado |
|---|---|
| Concordancia media (r de Pearson) en 1.472 rollouts BF16 | 0,990489 |
| Repetibilidad ISO 5725-2 (s_r) | 0,002446 |
| Índice J4 | 0,917981 |
| Throughput en 2x Blackhole P150A | 115,4 tok/s |
| Tokens generados en la campaña | 748.321 |
| VRAM AMD utilizada | 0 B |

No se proporcionan comparaciones con modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. El repositorio ocupa 11,7 GB, lo que sugiere que la inferencia en bf16 requiere al menos ~8-12 GB de VRAM; con cuantización WHT128-HLUT4 el requisito debería reducirse, pero no se aporta cifra concreta.
- GPU recomendadas: la model card menciona explícitamente AMD gfx906 (ROCm/HIP), Tenstorrent Blackhole P150A, Google TPU v6e y TPU v5e (Pallas). No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no confirmado; por tamaño del repo (11,7 GB) podría caber en GPUs con 12-16 GB en cuantización, pero no hay dato verificado.
- Opciones de despliegue: no se especifican vLLM, llama.cpp, Ollama ni TGI. La model card menciona despliegue bare-metal C++17 y Pallas para TPU.
- Latencia y throughput: 115,4 tok/s en configuración 2x Blackhole P150A con 748.321 tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma-E4B-WHT128-HLUT4 | No disponible (~4B efectivos por nombre) | No disponible | Transcriptómica de célula única | Apache 2.0 | Hugging Face |
| google/cellgemma-e4b | No disponible | No disponible | Transcriptómica de célula única | No disponible en la información | Hugging Face (modelo base) |
| google/gemma-4-E4B-it | No disponible (~4B efectivos por nombre) | No disponible | Propósito general | No disponible en la información | Hugging Face (modelo base) |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un fine-tune sobre datos de cohortes clínicas concretas (JIA, espondiloartritis, uveítis), puede heredar sesgos de esas poblaciones.
- Riesgo de alucinación: no evaluado en la información disponible; en dominios biomédicos el riesgo de generar asociaciones genéticas plausibles pero falsas es alto.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni idiomas soportados; la model card está en inglés y los datos de entrenamiento parecen centrados en inglés científico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card menciona que los JSON upstream de AlphaFold con licencia CC BY-NC 4.0 se mantienen fuera de los árboles Apache-2.0; el uso de esos datos derivados podría tener restricciones no comerciales.
- Caveats para producción: la model card incluye afirmaciones de cumplimiento regulatorio (ISO 13485, IEC 62304, FIPS 205, normativa de California) sin evidencia verificable de certificación; debe tratarse como software de investigación no sanitario. El autor declara explícitamente "Non-Device Research Software" y que la gestión clínica recae en el médico tratante.
- La cuantización WHT128-HLUT4 es propietaria y no está documentada en detalle; su compatibilidad con frameworks estándar (vLLM, llama.cpp) no está confirmada.
- El repositorio tiene 2 likes y 1.096 descargas en el momento de la consulta; no hay evidencia de adopción comunitaria ni de revisión por pares.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Modelo base alternativo: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
