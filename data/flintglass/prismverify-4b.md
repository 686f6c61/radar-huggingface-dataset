# flintglass/PrismVerify-4B

## Resumen

PrismVerify-4B es un modelo de lenguaje especializado en la detección de alucinaciones y la verificación de fidelidad (groundedness) en sistemas RAG, desarrollado por Flintglass Labs. Se construye mediante ajuste fino completo sobre Qwen3-4B-Instruct-2507 y su función es actuar como juez local: recibe un contexto, una pregunta opcional y una respuesta, y devuelve un veredicto binario (FAITHFUL o HALLUCINATED) junto con razonamiento paso a paso, fragmentos textuales no soportados (verbatim spans) y clasificación del tipo de error, todo en JSON estricto.

El modelo resuelve un problema concreto en pipelines de generación aumentada por recuperación: evaluar automáticamente si la respuesta generada está respaldada por el contexto recuperado, sin depender de APIs externas ni de modelos de mayor tamaño. Con 4.022 millones de parámetros, cabe en hardware de consumo y ofrece un cumplimiento de esquema JSON del 99,8-100% y una fidelidad de span verbatim del 98,9-99,7%, según el autor.

Su relevancia actual radica en que combina un tamaño reducido (desplegable en ~2,4 GB de VRAM con cuantización Q4_K_M) con un rendimiento declarado de 0,821 F1 en RAGTruth-Test y 0,955 F1 en LongRAG-8K, superando a modelos base y a detectores especializados como LettuceDetect-Large y vectara/HHEM-2.1-Open. La licencia Apache 2.0 facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado hasta 6.500 tokens en LongRAG-8K) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,4 GB) a Q8_0 (4,0 GB); BF16 nativo |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parámetros, y se somete a un ajuste fino de parámetros completos en BF16 (Stage 1) sobre 21.603 ejemplos estructurados de verificación sin fuga de datos (zero-leakage). Estos ejemplos incluyen spans y razonamientos anotados por humanos de RAGTruth, contextos multi-chunk de LongRAG de hasta 6.500 tokens, y verificación sintética de aritmética numérica y financiera sobre tablas.

La segunda etapa (Stage 2) aplica un DPO verificable online tipo RLVR: se muestrean K=4 rollouts on-policy sobre 4.400 prompts diversos sin fuga, se puntúan con un verificador determinista exacto (validez JSON, coincidencia exacta de veredicto, comprobación de subcadena verbatim del span y concisión) y se optimiza con DPO con referencia KL (beta = 0,1). Esta combinación de SFT supervisado y DPO auto-jugado busca alinear el formato de salida y la precisión del veredicto sin depender de un modelo recompensador aprendido.

## Capacidades

- Verificación de fidelidad (groundedness) de respuestas frente a un contexto dado, con veredicto binario FAITHFUL / HALLUCINATED.
- Extracción de spans verbatim no soportados o contradichos, con fidelidad declarada del 98,9-99,7%.
- Clasificación del tipo de error: `none`, `contradiction`, `unsupported` o `both`.
- Razonamiento paso a paso auditable incluido en el campo `reasoning` de la salida.
- Salida en JSON estricto con cumplimiento de esquema del 99,8-100%.
- Verificación de aritmética numérica y financiera sobre tablas (entrenado específicamente para ello).
- Manejo de contextos largos multi-chunk (evaluado hasta 6.500 tokens).
- Uso como juez LLM-as-a-judge en pipelines de evaluación RAG.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-step: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés según la model card.
- Modo thinking explícito: no disponible; el razonamiento se emite dentro del JSON de salida.
- Visión y audio: no disponible.

## Casos de uso

- Evaluación automática de pipelines RAG: el modelo actúa como juez local que recibe el contexto recuperado y la respuesta generada, y emite un veredicto con spans problemáticos, permitiendo medir la tasa de alucinación en producción sin llamadas a APIs externas.
- Filtrado previo a la entrega al usuario: integrado como paso de verificación antes de mostrar una respuesta, descarta o marca respuestas HALLUCINATED y señala las frases concretas no respaldadas para su corrección.
- Auditoría de resúmenes financieros y de tablas: su entrenamiento específico en aritmética numérica y financiera le permite detectar cifras inventadas o contradichas en resúmenes de resultados, como márgenes o importes alterados.
- Control de calidad en generación de documentación técnica: verifica que las respuestas de un asistente sobre documentación interna estén respaldadas por los fragmentos recuperados, con spans verbatim que facilitan la revisión humana.
- Evaluación comparativa de modelos generadores: al usar el mismo juez determinista con `do_sample=False`, sirve para puntuar de forma reproducible distintas configuraciones de un sistema RAG (retriever, prompt, modelo generador).
- Monitorización en tiempo real con presupuesto reducido: desplegado vía GGUF Q4_K_M en ~2,4 GB de VRAM o RAM, puede ejecutarse en CPU o en una GPU de consumo junto al generador, cubriendo verificaciones por petición con latencia baja.
- Generación de datasets de alineación: sus salidas estructuradas (veredicto, spans, tipo de error) pueden usarse para etiquetar pares respuesta-contexto y construir datos de entrenamiento para modelos generadores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre conjuntos de test retenidos, con deduplicación estricta SHA-256 y shingles de 10 palabras (3.554 solapamientos bloqueados). LLMs evaluados con `do_sample=False`; encoders con umbral 0,50.

| Modelo | Params | RAGTruth F1 (BAcc) | HaluEval F1 (BAcc) | DocNLI F1 (BAcc) | LongRAG-8K F1 (@6.5K) | Avg 4-Bench F1 | JSON valido | Span verbatim |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismVerify-4B (RLVR-DPO) | 4,0B | 0,821 (0,865) | 0,701 (0,687) | 0,739 (0,746) | 0,955 (0,954) | 0,804 | 99,9% | 98,9-99,7% |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 0,680 (no disp.) | no disponible | 0,612 (no disp.) | 0,832 (no disp.) | no disponible | no disponible | no disponible |
| LettuceDetect-Large | no disponible | 0,777 (no disp.) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| vectara/HHEM-2.1-Open | no disponible | 0,613 (no disp.) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Mejoras declaradas: +14,2 F1 sobre la base en RAGTruth-Test, +4,5 F1 sobre LettuceDetect-Large y +20,8 F1 sobre vectara/HHEM-2.1-Open; +12,8 F1 sobre la base en DocNLI-Test y +12,2 F1 en LongRAG-8K a 6.500 tokens con 2,0% de FPR. No se dispone de resultados completos del resto de modelos en todas las columnas.

## Requisitos de hardware

- VRAM estimada: ~2,4 GB con GGUF Q4_K_M; ~4,0 GB con Q8_0; ~8 GB con pesos BF16 nativos (tamaño del repo 8,1 GB).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; para cuantizaciones GGUF basta con CPU o GPU integrada.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; en Q4_K_M también en equipos con 4 GB de VRAM o en CPU.
- Opciones de despliegue: transformers (BF16), vLLM, llama.cpp y Ollama (`ollama run hf.co/flintglass/PrismVerify-4B-GGUF:Q4_K_M`); TGI no confirmado en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que la cuantización Q4_K_M permite ejecución local en ~2,4 GB.

## Comparativa con modelos similares

| Modelo | Params | Contexto | RAGTruth F1 | DocNLI F1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| PrismVerify-4B | 4,0B | no disponible (evaluado a 6,5K) | 0,821 | 0,739 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | no disponible | 0,680 | 0,612 | Apache 2.0 | Hugging Face |
| LettuceDetect-Large | no disponible | no disponible | 0,777 | no disponible | no disponible | Hugging Face |
| vectara/HHEM-2.1-Open | no disponible | no disponible | 0,613 | no disponible | no disponible | Hugging Face |

Los tres comparadores son alternativas de la misma categoría (detección de alucinaciones o verificación de groundedness). PrismVerify-4B declara el mayor F1 en RAGTruth entre los cuatro y añade salida JSON estructurada con spans verbatim, capacidad que no se detalla para los comparadores en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; su uso en castellano u otros idiomas no está validado.
- Riesgo de alucinación del propio juez: aunque su tarea es detectar alucinaciones, puede emitir veredictos incorrectos, especialmente en dominios alejados de los datos de entrenamiento.
- Los benchmarks declarados (RAGTruth, HaluEval, DocNLI, LongRAG-8K) son los del autor; no se dispone de replicación independiente.
- La longitud de contexto máxima no se especifica; el rendimiento a 6.500 tokens está documentado, pero no se garantiza más allá.
- El formato de salida es JSON estricto; el 0,1-0,2% de fallos de esquema requiere validación y reintento en producción.
- El entrenamiento se centró en verificación factual y aritmética numérica/financiera; otros tipos de error (causalidad, opinión, matices) pueden no detectarse con la misma fiabilidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-Instruct-2507 y de los datasets de entrenamiento.
- El modelo está diseñado como juez, no como generador general; su uso como chatbot general no es su propósito y probablemente rinda por debajo de la base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismVerify-4B-GGUF
- Dataset y benchmark: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Hermano encoder Large (395M): https://huggingface.co/flintglass/PrismVerify-Large
- Hermano encoder Multilingual (307M): https://huggingface.co/flintglass/PrismVerify-Multilingual
- Hermano encoder Small (140M): https://huggingface.co/flintglass/PrismVerify-Small
- Demo en vivo: https://huggingface.co/spaces/flintglass/PrismVerify-Demo
- Organización del autor: https://huggingface.co/flintglass
