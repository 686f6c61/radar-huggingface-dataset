# matched-ports-anon/Llama-3-8B-l8zh-TN-100k

## Resumen

Llama-3-8B-l8zh-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` para el banco de pruebas del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". No es un modelo conversacional de producto: es la referencia nativa (T_N) del objetivo `hfl/llama-3-chinese-8b` tras aplicar íntegramente la receta de ajuste supervisado del benchmark, con 100.000 ejemplos.

El objetivo parte de la familia Llama 3 de 8B parámetros y fue readaptado lingüísticamente al chino por HFL; este checkpoint lo reentrena con la mezcla SFT de Tulu 3 (OLMo 2, versión 0225) usando la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct`. Su utilidad es metodológica: permite reproducir las puntuaciones de referencia del benchmark (por ejemplo, 56,6 % en IFEval prompt-level strict frente al 22,7 % del objetivo sin ajustar) y comparar métodos de portado de instrucciones contra un modelo realmente entrenado.

La relevancia actual es acotada pero clara para investigadores en transferencia de ajuste fino entre modelos emparentados: ofrece un artefacto reproducible (semillas fijas, sumas SHA256, precisión bfloat16 documentada) con el que validar métricas de portado. No está pensado para despliegue en producción ni como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), arquitectura original de Meta Llama 3 8B con RoPE |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita en la model card; el entrenamiento truncó las secuencias a 1.024 tokens y la familia Llama 3 soporta hasta 8.192 tokens en su configuración base |
| Tipos de cuantizacion | No se distribuyen pesos cuantizados; el checkpoint se publica en bfloat16 (copia de los pesos float32 de entrenamiento). Al ser safetensors estándar de Llama 3, es convertible a GGUF/AWQ/GPTQ con herramientas habituales, aunque no se proporcionan versiones oficiales |
| Idiomas soportados | No disponibles declarados en el Hub; el modelo base `hfl/llama-3-chinese-8b` está orientado al chino y los datos de ajuste son mayoritariamente en inglés |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy). El modelo base `hfl/llama-3-chinese-8b` está etiquetado como Apache-2.0, pero al derivar de Llama 3 aplican también los términos de Llama 3 |
| Formato de pesos | Safetensors por shards, bfloat16, más `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` con hashes de todos los ficheros |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B denso: transformer decoder-only con atención multi-cabeza agrupada (GQA) y RoPE, sin mezcla de expertos ni mecanismos híbridos. El checkpoint parte de `hfl/llama-3-chinese-8b` en el commit `45418dec4493e8a6826bf68e3b5996320135f57a`, que a su vez deriva de `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`).

El ajuste es de parámetros completos (SFT con `SFTTrainer` de TRL y transformers 5.17.0), una época, 3.125 pasos de optimizador con lote efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente a 1,0 y tasa máxima 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero. Los datos son los primeros 100.000 diálogos de la mezcla `allenai/tulu-3-sft-olmo-2-mixture-0225` (split de entrenamiento) que terminan en turno de asistente y tienen como máximo 6.000 caracteres, barajados con semilla 0; la pérdida se calcula sobre tokens de prompt y de respuesta, y las secuencias se truncan a 1.024 tokens. Se usó la plantilla de chat y el tokenizador de `NousResearch/Meta-Llama-3-8B-Instruct`. Precisión float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El cómputo fue de unas 3,6 horas de GPU en una NVIDIA H200 por ejecución completa.

La innovación relevante no es arquitectónica, sino metodológica: es la referencia entrenada con la receta canónica del benchmark, lo que permite medir cuánto rendimiento de ajuste se "importa" al portar vectores de chat desde el donante (`matched-ports-anon/Llama-3-8B-donor-B-100k`, la base entrenada con la misma receta, semilla 0) frente a entrenar de cero.

## Capacidades

- Generación de texto en inglés principalmente, con base preentrenada en chino; no se midió calidad en chino tras el ajuste.
- Sigue instrucciones de formato sencillo: IFEval prompt-level strict 56,6 % (541 prompts, decodificación greedy, respuestas cortadas en el primer token de fin de turno).
- Conversación multi-turno conforme a la plantilla de chat de Llama 3 Instruct, con pérdida sobre turnos de prompt y respuesta durante el entrenamiento.
- Sincronización de formatos de chat mediante `chat_template.jinja` incluido.
- Capacidad de referencia para comparación de métodos de portado: permite calcular la fracción de portado de un método como (método − objetivo sin ajustar) / (este modelo − objetivo sin ajustar).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluar con los evaluadores del benchmark (IFEval prompt-level strict, greedy, decodificación en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13) para obtener el techo contra el que se compara cualquier método de portado.
- Evaluación de métodos de transferencia de ajuste fino: un investigador que propone un método de portado desde `Llama-3-8B-donor-B-100k` hacia `hfl/llama-3-chinese-8b` calcula la fracción de portado usando este checkpoint como referencia nativa, evitando el sesgo de compararse contra cero.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al proceder de la misma receta, los mismos lotes y el mismo orden que el donante y el resto de objetivos, permite estudiar deltas de parámetros atribuibles al preentrenamiento continuo y no al azar del ajuste.
- Estudio de la variabilidad de semillas y de la exactitud de evaluación: sirve como ancla para medir cuántos puntos mueve reevaluar el mismo modelo en otro trabajo (1,7–2,2 puntos en IFEval en el mismo tipo de GPU, hasta 3,0 entre tipos de GPU) o reentrenar con otra semilla (hasta 3,2 puntos).
- Validación de pipelines de evaluación con lm-evaluation-harness y vLLM: al ser un checkpoint denso Llama 3 de 8B en safetensors bfloat16, resulta adecuado como modelo de prueba para verificar configuraciones de evaluación (plantilla de chat fijada por commit, corte en el primer token de fin de turno, decodificación greedy).
- Investigación sobre alineamiento limitado: al haberse sometido solo a SFT sin optimización de preferencias ni ajuste de seguridad, permite estudiar la brecha entre seguimiento de instrucciones y comportamiento seguro en modelos derivados de Llama 3.

## Benchmarks y rendimiento

| Benchmark | Condiciones | Llama-3-8B-l8zh-TN-100k | Objetivo sin ajustar (`hfl/llama-3-chinese-8b`) | T5 (primer 5 % de la receta sobre el objetivo) |
|---|---|---|---|---|
| IFEval, prompt-level strict | 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0, evaluador `reference/a40_cut` | 56,6 % | 22,7 % | 45,3 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en bfloat16: 8.030.261.248 parámetros a 2 bytes ≈ 16 GB solo de pesos; con caché KV y margen de activaciones, prever del orden de 17–20 GB de VRAM para contexto moderado. El repositorio ocupa 16,1 GB.
- GPU recomendadas para bfloat16 sin cuantizar: NVIDIA A100 40/80 GB, H100, H200 (la propia model card cita H200 para el entrenamiento, con 3,6 horas de GPU por ejecución completa). En tarjetas de consumo de 24 GB (RTX 3090/4090) el bfloat16 completo puede no caber con holgura; en RTX 4090 conviene cuantizar.
- Cuantización: aunque el repositorio no distribuye pesos cuantizados, la arquitectura Llama 3 8B es convertible a GGUF con llama.cpp y a AWQ/GPTQ; con cuantizaciones de 4 bits (del orden de 4–6 GB) cabría en GPU de consumo de 12–24 GB. No hay datos oficiales de latencia ni de perplejidad tras cuantización en la información disponible.
- Opciones de despliegue documentadas: transformers 5.x (el `config.json` usa `rope_parameters` y `dtype`) y vLLM (el benchmark usó vLLM 0.31.0). El etiquetado del Hub incluye `text-generation-inference` y `endpoints_compatible`, por lo que TGI y endpoints compatibles son opciones razonables, aunque no se detallan pruebas.
- Latencia y throughput: no disponibles. El benchmark solo reporta evaluación greedy en bfloat16 con vLLM 0.31.0.
- En caso de convertir a GGUF, se puede usar llama.cpp y Ollama; no se proporcionan recetas oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8zh-TN-100k (este) | 8,03B densos | Hasta 8.192 tokens en la familia; entrenado con secuencias de 1.024 | IFEval prompt-level strict 56,6 % | Meta Llama 3 Community License | HF, safetensors bfloat16, 54 descargas |
| `hfl/llama-3-chinese-8b` (objetivo sin ajustar) | 8,03B densos | Familia Llama 3 | IFEval 22,7 % | Etiquetado Apache-2.0 en su página, con términos Llama 3 por derivación | HF |
| `Llama-3-8B-donor-B-100k` (donante del benchmark) | 8,03B densos | Familia Llama 3 | No disponible en la información proporcionada | Meta Llama 3 Community License (derivado de Llama 3) | HF, mismo autor |
| `NousResearch/Meta-Llama-3-8B` (raíz de la familia) | 8,03B densos | Familia Llama 3 | No disponible en la información proporcionada | Meta Llama 3 Community License | HF |
| `NousResearch/Meta-Llama-3-8B-Instruct` | 8,03B densos | Familia Llama 3 | No disponible en la información proporcionada | Meta Llama 3 Community License | HF |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark: no es un producto de chat ni un asistente. La model card excluye explícitamente su uso en producto, así como en aplicaciones médicas, legales o financieras.
- Solo SFT: sin optimización de preferencias (DPO/RLHF), sin ajuste de seguridad y sin evaluación de seguridad. Puede generar texto falso, dañino u ofensivo.
- Sesgos: hereda los del preentrenamiento de Llama 3 y del preentrenamiento continuo en chino de HFL; no se documenta análisis de sesgo.
- Alucinaciones: riesgo esperable en un modelo de 8B sin alineamiento de preferencias; no se midió con benchmarks de fidelidad.
- Idioma: los datos de ajuste son mayoritariamente en inglés; la calidad en chino o en dominios especializados tras el ajuste no se midió.
- Sesgo del benchmark: la receta incluye Persona-IF, diseñado para los tipos de restricción que evalúa IFEval, por lo que se espera una mejora en IFEval derivada del propio conjunto; se desconoce el solapamiento entre datos de preentrenamiento del objetivo e IFEval.
- Variabilidad experimental: un reentrenamiento con otra semilla movió IFEval hasta 3,2 puntos; reevaluar el mismo modelo en otro trabajo lo movió 1,7–2,2 puntos con el mismo tipo de GPU y hasta 3,0 entre tipos de GPU. Comparar métodos solo dentro del mismo trabajo de evaluación.
- Plantilla de chat: el benchmark evaluó todos los modelos de la familia con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado; el `chat_template.jinja` incluido aquí es el guardado con el tokenizador en el momento del entrenamiento y puede diferir.
- Precisión: el artefacto es una copia en bfloat16 de los pesos float32 de entrenamiento; los pesos float32 no se publican. Las diferencias respecto a ellos están al nivel del redondeo a bfloat16.
- Licencia: Meta Llama 3 Community License y su Acceptable Use Policy. El modelo base está etiquetado Apache-2.0, pero al derivar de Llama 3 se aplican ambas condiciones; revisar los términos antes de cualquier redistribución o uso comercial.
- Reputación y madurez: 54 descargas, 0 likes, ficha publicada por un usuario anónimo de revisión por pares; el artículo asociado se presenta como anónimo para revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8zh-TN-100k
- Modelo objetivo: https://huggingface.co/hfl/llama-3-chinese-8b
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Conjunto de datos de SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo de referencia: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anónimo para revisión; no se proporciona URL en la información disponible)
- Repositorio del benchmark (evaluadores, `targets.json`, `reference/a40_cut`): no se proporciona URL en la información disponible
