# BaireDon/Qwen4-35B-A3B-QB2-GGUF

## Resumen

Qwen4-35B-A3B-QB2-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario BaireDon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text), diseñado para generación de texto, razonamiento y visión. Esta versión cuantizada emplea pesos NVFP4 de 4,5 bits por peso en los expertos, lo que reduce el espacio necesario y permite ejecutar el modelo en una única GPU de 16-24 GB combinada con RAM del sistema.

La relevancia de esta ficha radica en que demuestra una técnica de cuantización agresiva pero medida: mantiene la cabeza MTP (multi-token prediction) para decodificación especulativa y ofrece variantes mixtas que preservan capas sensibles en Q5_K. El autor publica métricas de divergencia KL frente a los pesos BF16 originales, lo que permite evaluar la pérdida de calidad de forma cuantitativa.

El repositorio incluye cuatro variantes (QB2-NVFP4, QB2-Mixed, QB2-Mixed-KoEnRu y QB2-NVFP4-KoEnRu) más un proyector de visión compartido en BF16. Las variantes KoEnRu limitan la salida a coreano, inglés y ruso mediante recorte de vocabulario y un guard de salida. El modelo base declara licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP |
| Parametros totales | 56.183.397.504 (según safetensors del modelo base) |
| Parametros activos | 35B-A3B (aproximadamente 3B activos por token, según nomenclatura) |
| Longitud de contexto | Hasta 77.672 tokens en el ejemplo de ejecución (`--max-context 77672`) |
| Tipos de cuantizacion | NVFP4 (4,5 bits/peso) en expertos; Q5_K en capas sensibles (variantes Mixed); proyector de visión BF16 |
| Idiomas soportados | No disponible en la información (las variantes KoEnRu limitan salida a coreano, inglés y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales de entrada imagen-texto. La nomenclatura "35B-A3B" indica aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token. El modelo incorpora una cabeza MTP (multi-token prediction) que permite decodificación especulativa, y un proyector de visión separado (`mmproj-BF16.gguf`) para el procesamiento de imágenes.

Las cuantizaciones QB2 aplican NVFP4 (4,5 bits por peso) a los pesos de los expertos en las 40 capas. La variante QB2-Mixed mantiene NVFP4 en 31 capas y usa Q5_K en las 9 capas más sensibles, lo que mejora la fidelidad a costa de un tamaño ligeramente mayor (36,30 GB frente a 35,36 GB). El autor no detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión BF16.
- Razonamiento y respuesta a instrucciones (el autor evalúa con prompts de IFEval).
- Generación de código (evaluado en el conjunto de calidad del autor).
- Traducción (evaluado en el conjunto de calidad del autor).
- Decodificación especulativa mediante la cabeza MTP conservada.
- Soporte de tool calling implícito en los conjuntos de evaluación del autor (prompts de tool calls).
- Modo de pensamiento (thinking) desactivable, según la configuración de velocidad del autor ("thinking off").
- En variantes KoEnRu: salida restringida a coreano, inglés y ruso; lectura de otros scripts permitida pero no escritura.

## Casos de uso

- Despliegue en estación de trabajo con una sola GPU consumer: el modelo cabe en una RTX 5060 Ti de 16 GB o una RTX 3090 de 24 GB con descarga parcial de expertos a RAM, lo que permite ejecutar un MoE de 35B en hardware asequible.
- Asistente conversacional multimodal: la combinación de proyector de visión BF16 y contexto de hasta 77.672 tokens permite mantener conversaciones largas con imágenes intercaladas.
- Generación de código asistida: el modelo conserva capacidad de código (evaluado en el conjunto de calidad del autor) y puede integrarse en editores o pipelines de revisión.
- Traducción y procesamiento multilingüe restringido: las variantes KoEnRu son adecuadas para productos que solo deben responder en coreano, inglés o ruso, evitando fugas de otros scripts.
- Evaluación de cuantizaciones: el repositorio sirve como referencia para comparar NVFP4 frente a Q4_K_M o IQ3 en términos de KLD y top-1, útil para investigadores que estudian el impacto de la cuantización.
- Servicio de inferencia con decodificación especulativa: la cabeza MTP conservada permite acelerar la generación en servidores con `strata-poly` y modo doorbell, con velocidades de 136-199 tok/s según GPU.
- Prototipado de agentes con tool calling: los conjuntos de evaluación incluyen prompts de tool calls, lo que sugiere soporte para flujos de agente de varios pasos.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). En su lugar, publica métricas de fidelidad frente a los pesos BF16 originales (KLD, top-1, top-5, top-10) y velocidades de inferencia.

Calidad sobre texto de uso real (32 × 1.024 tokens):

| Modelo | KLD | top-1 | top-5 | top-10 |
|---|---|---|---|---|
| UD-Q4_K_M (Unsloth) | 0,062 | 88,3% | 87,5% | 87,9% |
| QB2-Mixed | 0,073 | 87,4% | 86,0% | 86,5% |
| Basalt NVFP4 | 0,082 | 86,7% | 85,4% | 85,8% |
| QB2-NVFP4 | 0,082 | 86,5% | 85,2% | 85,7% |
| GSQ IQ3_S (ISTA-DASLab) | 0,159 | 81,9% | 80,4% | 80,8% |
| GSQ IQ3_XXS (ISTA-DASLab) | 0,203 | 79,8% | 78,0% | 78,6% |

Calidad sobre texto generado por el modelo (40 respuestas, 15.321 tokens):

| Modelo | KLD | top-1 | top-5 | top-10 |
|---|---|---|---|---|
| UD-Q4_K_M (Unsloth) | 0,053 | 93,9% | 88,8% | 88,9% |
| QB2-Mixed | 0,069 | 93,1% | 87,1% | 87,3% |
| Basalt NVFP4 | 0,071 | 92,9% | 87,1% | 87,2% |
| QB2-NVFP4 | 0,079 | 92,6% | 86,5% | 86,6% |
| GSQ IQ3_S (ISTA-DASLab) | 0,132 | 90,5% | 83,2% | 82,9% |
| GSQ IQ3_XXS (ISTA-DASLab) | 0,172 | 88,6% | 80,9% | 80,6% |

Velocidad en RTX 5060 Ti 16 GB con `strata-poly` y MTP (30 prompts, temperatura 0,7, thinking off, aceptación MTP 0,693):

| Modelo | tokens/s | Trabajo de expertos en CPU |
|---|---|---|
| GSQ IQ3_XXS (ISTA-DASLab) | 143,7 | 0,2% |
| GSQ IQ3_S (ISTA-DASLab) | 141,6 | 2,2% |
| QB2-NVFP4 | 136,2 | 7,5% |
| QB2-NVFP4-KoEnRu | 133,9 | 8,3% |
| QB2-Mixed | 130,7 | 8,8% |
| QB2-Mixed-KoEnRu | 128,9 | 8,1% |
| UD-Q4_K_M (Unsloth) | 115,6 | 11,4% |

Modo doorbell (muestreo oficial: temperatura 1,0, top_k 20, top_p 0,95, aceptación MTP 0,70):

| Configuración | RTX 5060 Ti 16 GB | RTX 3090 24 GB |
|---|---|---|
| QB2-Mixed-KoEnRu stock → doorbell | 136 → 149 tok/s | 149 → 170 tok/s |
| QB2-NVFP4-KoEnRu stock → doorbell | 137 → 151 tok/s | no medido → 199 tok/s |

## Requisitos de hardware

- VRAM estimada: las variantes QB2 ocupan entre 35,20 y 36,30 GB, por lo que requieren descarga parcial de expertos a RAM en GPUs de 16-24 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB y RTX 3090 24 GB (probadas por el autor); GPUs de 24 GB o más permiten mayor retención de expertos en VRAM.
- Cabe en GPU consumer: sí, en RTX 5060 Ti 16 GB y RTX 3090 24 GB, con trabajo de expertos en CPU del 0,5% al 8,8% según variante y modo.
- Opciones de despliegue: `strata-poly` (PolyStrata) es el motor probado; las variantes KoEnRu requieren el fork `vocab-keep` y el modo doorbell requiere la rama `qwen4-doorbell`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 128,9-143,7 tok/s en RTX 5060 Ti 16 GB; hasta 199 tok/s en RTX 3090 24 GB con doorbell y QB2-NVFP4-KoEnRu.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD (uso real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QB2-Mixed (este repo) | 56,18B totales / ~3B activos | 77.672 tokens | 0,073 | Apache 2.0 | GGUF en HF |
| QB2-NVFP4 (este repo) | 56,18B totales / ~3B activos | 77.672 tokens | 0,082 | Apache 2.0 | GGUF en HF |
| UD-Q4_K_M (Unsloth) | mismo base | no disponible | 0,062 | Apache 2.0 | GGUF en HF |
| GSQ IQ3_S (ISTA-DASLab) | mismo base | no disponible | 0,159 | Apache 2.0 | GGUF en HF |
| Basalt NVFP4 | mismo base | no disponible | 0,082 | no disponible | GGUF en HF |

## Limitaciones y advertencias

- Las cuantizaciones QB2 introducen divergencia respecto a BF16: KLD de 0,073-0,082 frente a 0,053-0,062 de UD-Q4_K_M, lo que implica mayor riesgo de degradación en tareas sensibles.
- Las variantes KoEnRu no pueden escribir caracteres de otros scripts (CJK, árabe, tailandés, kana, griego, latín acentuado), aunque sí pueden leerlos; esto limita su uso fuera de coreano, inglés y ruso.
- El modelo base puede mezclar palabras de otros scripts en respuestas (el autor cita un caso de tailandés en una frase coreana), lo que motivó las variantes KoEnRu.
- El despliegue requiere el motor PolyStrata y, para KoEnRu y doorbell, forks específicos; no hay soporte documentado para vLLM, llama.cpp u Ollama.
- El trabajo de expertos en CPU (hasta 8,8%) puede degradar la latencia en sistemas con RAM lenta o con poca VRAM disponible.
- No se han publicado datos de sesgos, alucinación ni evaluación multilingüe completa en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones de vocabulario y el guard de salida son específicos de este repositorio y deben revisarse antes de producción.
- El repositorio tiene 0 likes y 1.706 descargas en el momento de la consulta, lo que indica validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor PolyStrata: https://github.com/VecSzn/PolyStrata
- Fork vocab-keep: https://github.com/yunjingyu/PolyStrata/blob/qwen4-vocab-keep/docs/QWEN4_VOCAB_KEEP.md
- Rama doorbell: https://github.com/yunjingyu/PolyStrata/tree/qwen4-doorbell
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
