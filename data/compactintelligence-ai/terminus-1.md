# compactintelligence-ai/Terminus-1

## Resumen

Terminus 1 es un modelo de lenguaje multilingüe de pesos abiertos desarrollado por Compact Intelligence, un laboratorio centrado en modelos compactos y eficientes. Se construye sobre el backbone Spark-X2.5-1.7B de XHToken mediante reconstrucción de vocabulario, pretraining continuado multilingüe, ajuste supervisado y destilación on-policy desde Spark-X2.6-4B. Su objetivo es ofrecer capacidades de razonamiento y cobertura de idiomas indios en un tamaño de aproximadamente 1,57B parámetros entrenables (1,71B almacenados), muy por debajo de los modelos que dice superar en benchmarks indicos.

La propuesta diferencial es doble: por un lado, un vocabulario reconstruido de 65.536 piezas que reduce un 37,5 % el número de tokens indicos en Belebele frente al tokenizer base (con solo un 0,9 % más de tokens en inglés); por otro, modos de razonamiento seleccionables (directo, esfuerzo bajo y esfuerzo alto) que permiten ajustar el coste computacional en inferencia. El modelo cubre inglés, hindi, bengalí, tamil, telugu, marathi, gujarati y kannada.

Es relevante ahora porque demuestra que un modelo denso de menos de 2B parámetros, con un vocabulario adaptado y destilación de un modelo mayor, puede competir con modelos de 12B y 17B en tareas indicas, lo que abarata el despliegue en hardware consumer y en regiones con recursos limitados. La licencia es propia (compact-open-model-license-v1.0), no estándar, lo que exige revisión legal antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 1.707.657.216 (1,71B almacenados; ~1,57B entrenables en la configuración de investigación) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 Safetensors en el repo principal; GGUF disponible en repo separado (Terminus-1-GGUF); cuantizaciones concretas no detalladas |
| Idiomas soportados | Inglés, hindi, bengalí, tamil, telugu, marathi, gujarati, kannada |
| Licencia | compact-open-model-license-v1.0 (licencia propia, marcada como "other") |
| Formato de pesos | Safetensors (BF16); GGUF en repo aparte |
| Vocabulario | 65.536 piezas (44.224 originales retenidas + 21.312 nuevas) |
| Entradas / salidas | Texto / texto |
| Modos de razonamiento | Directo, esfuerzo bajo, esfuerzo alto |

## Arquitectura y entrenamiento

Terminus 1 es un transformer decoder-only denso que parte del backbone Spark-X2.5-1.7B. El proceso de adaptación consta de cuatro fases: reconstrucción de vocabulario y alineación de embeddings, pretraining continuado multilingüe, ajuste supervisado (SFT) y destilación on-policy desde Spark-X2.6-4B. La reconstrucción del vocabulario es una innovación destacable: se conservan 44.224 piezas del tokenizer original y se añaden 21.312 nuevas, lo que reduce un 37,5 % el número de tokens indicos en Belebele a cambio de un 0,9 % más de tokens en inglés. Esto mejora la eficiencia y la calidad en idiomas indios sin penalizar de forma apreciable el inglés.

El entrenamiento se ejecutó en aceleradores AMD Instinct MI300X con precisión mixta FP8, BF16 y FP32. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset. La destilación on-policy desde un modelo mayor (Spark-X2.6-4B) es la técnica que permite al modelo pequeño aproximar capacidades de razonamiento superiores a su tamaño. El modelo incorpora un mecanismo de esfuerzo de razonamiento seleccionable mediante los parámetros `enable_thinking` y `reasoning_effort` en `apply_chat_template`.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y siete idiomas indios.
- Razonamiento con esfuerzo seleccionable: modo directo, esfuerzo bajo y esfuerzo alto, con presupuesto de generación configurable.
- Razonamiento matemático: resultados en GSM8K e Indic GSM8K, con mejora sustancial al activar esfuerzo alto.
- Generación de código: evaluado en Indic HumanEval (60,54 % con esfuerzo alto), aunque con caveats de generaciones incompletas.
- Seguimiento de instrucciones: evaluado en IFEval estricto (73,75 % con esfuerzo alto).
- Comprensión lectora y conocimiento multilingüe: evaluado en MMLU, Indic-MMLU-Pro, Indic-ARC y Belebele.
- Soporte de plantilla de chat con roles (`apply_chat_template`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistencia conversacional en idiomas indios: el modelo puede gestionar diálogos multi-turno en hindi, bengalí, tamil, telugu, marathi, gujarati y kannada, con un vocabulario reconstruido que reduce el coste por token en estos idiomas, lo que abarata el despliegue en regiones con presupuesto limitado.
- Razonamiento matemático en contexto educativo: con esfuerzo alto alcanza 83,02 % en GSM8K y 71,17 % en Indic GSM8K, adecuado para tutores automáticos que resuelven problemas paso a paso en inglés y en idiomas indios.
- Generación de código asistida en entornos indicos: con 60,54 % en Indic HumanEval (esfuerzo alto), puede emplearse como asistente de programación en inglés con explicaciones en idiomas locales, aunque requiere validación humana por las generaciones incompletas observadas.
- Clasificación y respuesta a preguntas sobre conocimiento general: MMLU de 65,82 % y Indic-MMLU-Pro de 45,6 % (thinking) permiten usarlo en sistemas de FAQ y atención al cliente con contexto acotado.
- Seguimiento de instrucciones en pipelines de extracción de datos: IFEval estricto de 73,75 % con esfuerzo alto lo hace viable para tareas de formateo y transformación de texto estructurado, siempre con validación posterior.
- Despliegue en hardware consumer: al ser un modelo de 1,71B parámetros con GGUF disponible, puede ejecutarse en GPU de gama media y en CPU, lo que facilita prototipos locales y entornos sin infraestructura cloud.
- Evaluación comparativa de modelos compactos multilingües: sirve como referencia para investigar eficiencia de tokenizers y destilación en modelos pequeños.

## Benchmarks y rendimiento

Comparación con modelos de pesos abiertos (puntuaciones de investigación, %, mayor es mejor; thinking usa esfuerzo alto):

| Modelo | MILU | Indic-MMLU-Pro | Indic-ARC | Belebele | English MMLU | Indic-GSM8K |
|---|---:|---:|---:|---:|---:|---:|
| Terminus 1 (thinking) | 55,3 | 45,6 | 84,0 | 74,2 | 65,5 | 76,0 |
| Terminus 1 (non-thinking) | 45,9 | 34,7 | 68,0 | 65,9 | 63,1 | 67,7 |
| Dhir-2B | 42,3 | 25,1 | 48,4 | 55,8 | 47,6 | 56,7 |
| Qwen3.5-2B | 39,7 | 26,2 | 53,6 | 52,8 | 64,1 | 34,7 |
| IndicGemma-2B | 24,7 | 11,0 | 24,5 | 23,0 | — | 4,9 |
| Sarvam-1 2.5B | 37,1 | 16,0 | 51,0 | 45,4 | — | 8,2 |
| Dhir-5B | 43,5 | 29,2 | 57,1 | 63,0 | 47,2 | 68,6 |
| Krutrim-2 12B | 54,5 | 29,0 | 68,9 | 67,1 | 36,0 | 62,4 |
| Param2 17B | 49,4 | 22,6 | 65,2 | 58,1 | 39,2 | 69,7 |

Evaluación del checkpoint BF16 (greedy, dataset completo):

| Benchmark | Preguntas | Thinking off (%) | Thinking high (%) |
|---|---:|---:|---:|
| GSM8K | 1319 | 72,78 | 83,02 |
| Indic GSM8K | 9233 | 63,98 | 71,17 |
| MMLU | 14042 | 62,31 | 65,82 |
| IFEval (strict) | 541 | 68,39 | 73,75 |
| Indic HumanEval | 1148 | 45,47 | 60,54 |
| Indic ARC Challenge | 8204 | 68,54 | 84,15 |

Notas del autor: las comparaciones no están igualadas en cómputo de inferencia; los agregados indicos cubren hindi, bengalí, tamil, telugu, marathi, gujarati y kannada; las versiones traducidas de las mismas preguntas no son tareas independientes. Con thinking high, un 15,9 % de IFEval y un 24,56 % de Indic HumanEval incluyen respuestas de generaciones incompletas. Una evaluación previa de GSM8K midió 82,79 %/73,24 % frente a 83,02 %/72,78 % de la ejecución posterior, sin respuestas idénticas entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,4 GB solo para pesos (1,71B × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: ~1,7 GB; en 4 bits: ~0,9 GB (estimación teórica, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con contexto moderado; A100, H100 o MI300X para evaluación a gran escala; RTX 4090, RTX 3090 y RTX 4060 Ti para inferencia local.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en BF16 y en 4-6 GB con cuantización GGUF.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (código custom incluido), llama.cpp/Ollama vía GGUF, y potencialmente vLLM o TGI si soportan el código custom (no confirmado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MILU | Indic-MMLU-Pro | English MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Terminus 1 | 1,71B | No disponible | 55,3 | 45,6 | 65,5 | compact-open-model-license-v1.0 | HF (safetensors + GGUF) |
| Dhir-2B | ~2B | No disponible | 42,3 | 25,1 | 47,6 | No disponible | HF |
| Qwen3.5-2B | ~2B | No disponible | 39,7 | 26,2 | 64,1 | No disponible | HF |
| Krutrim-2 12B | 12B | No disponible | 54,5 | 29,0 | 36,0 | No disponible | HF |
| Param2 17B | 17B | No disponible | 49,4 | 22,6 | 39,2 | No disponible | HF |

Terminus 1 lidera en MILU, Indic-MMLU-Pro, Indic-ARC, Belebele e Indic-GSM8K frente a todos los comparados, incluidos modelos de 12B y 17B, con la salvedad de que las comparaciones no están igualadas en cómputo de inferencia. En English MMLU queda ligeramente por debajo de Qwen3.5-2B (65,5 frente a 64,1) y muy por encima de Krutrim-2 y Param2.

## Limitaciones y advertencias

- Licencia no estándar (compact-open-model-license-v1.0): es imprescindible revisar el texto de la licencia antes de cualquier uso comercial; no es una licencia OSI reconocida.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de calibración; los benchmarks son de conocimiento y razonamiento, no de veracidad.
- Sesgos conocidos: no documentados por el autor; al entrenarse con datos multilingües, es probable que herede sesgos de los corpus de origen, pero no hay análisis publicado.
- Generaciones incompletas: con thinking high, un 15,9 % de IFEval y un 24,56 % de Indic HumanEval incluyen respuestas de generaciones sin terminar, lo que infla o distorsiona las puntuaciones y advierte sobre el comportamiento en producción con presupuestos de tokens ajustados.
- Reproducibilidad: dos ejecuciones de GSM8K dieron resultados distintos (82,79 %/73,24 % frente a 83,02 %/72,78 %) por ejecución greedy en batch en GPU, lo que indica variabilidad no determinista.
- Longitud de contexto no publicada: limita la planificación de casos de uso con documentos largos.
- Código custom: requiere `trust_remote_code=True`, lo que implica revisar el código del repositorio antes de ejecutarlo en entornos de producción.
- Cobertura lingüística acotada: ocho idiomas; no se documenta soporte de español ni de otras lenguas europeas.
- Sin soporte documentado de tool calling, agentes o visión: no apto para pipelines agénticos sin validación previa.
- Comparaciones no igualadas en cómputo: las ventajas frente a modelos de 12B y 17B pueden deberse en parte a un mayor presupuesto de inferencia en modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1
- GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Web del autor: https://compactintelligence.in
- Blog de investigación: https://compactintelligence.in/blog/terminus-1
- Licencia: https://huggingface.co/compactintelligence-ai/Terminus-1/blob/main/LICENSE
