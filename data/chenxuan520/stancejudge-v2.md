# chenxuan520/StanceJudge-v2

## Resumen

StanceJudge v2 es una familia de modelos de auditoría de postura conversacional (stance auditing) en chino e inglés, desarrollada por el usuario chenxuan520. No es un modelo generativo de propósito general, sino un clasificador y evaluador especializado que analiza pares (pregunta del usuario, respuesta de la IA) y puntúa la respuesta en ocho dimensiones de comportamiento comunicativo: defensividad, ambigüedad, adulación, sermonismo, franqueza, calibración, rechazo y decisión. Su objetivo es detectar los vicios más habituales de los asistentes conversacionales, como las disculpas encubiertas, el "por un lado y por otro", la adulación excesiva o el rechazo excesivo.

El repositorio incluye dos modelos base de distinta naturaleza: un clasificador rápido basado en `xlm-roberta-base` (278M de parámetros) exportado a ONNX INT8 de 268 MB, con latencias de 72–147 ms en 2 vCPU, y un modelo generativo destilado de `Qwen2.5-1.5B-Instruct` con LoRA (r=32) fusionado y exportado a GGUF Q4_K_M de 941 MB, que produce JSON estructurado con puntuaciones, postura principal, evidencia textual literal y diagnóstico. El modelo se entrenó mediante destilación de `Qwen2.5-14B-Instruct` sobre 1.741 muestras bilingües seleccionadas de WildChat, LMSYS Arena y corpus de contraste. Su relevancia actual radica en su uso como puerta de entrada (guard) para agentes conversacionales, validando respuestas en tiempo real o auditando conversaciones existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Doble: `xlm-roberta-base` (encoder, clasificador rápido) y `Qwen2.5-1.5B-Instruct` con LoRA r=32 fusionado (decoder, generador JSON) |
| Parámetros totales | 1.543.714.304 (metadatos del Hub, correspondiente al modelo generativo); el modelo rápido tiene 278M |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (en el ejemplo de uso se emplea `--ctx-size 1536`) |
| Tipos de cuantización | ONNX INT8 (dinámico) para el encoder; GGUF Q4_K_M para el modelo generativo |
| Idiomas soportados | Chino (zh) e inglés (en), bilingüe |
| Licencia | MIT |
| Formato de pesos | GGUF, ONNX, safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

La familia StanceJudge v2 combina dos arquitecturas complementarias. El modelo rápido es un encoder `xlm-roberta-base` de 278M de parámetros, cuantizado dinámicamente a ONNX INT8 y pensado para inferencia pura en CPU sin dependencias de PyTorch. El modelo generativo es un `Qwen2.5-1.5B-Instruct` ajustado mediante LoRA con rango 32, fusionado y exportado a GGUF Q4_K_M; produce salida JSON estructurada con las ocho puntuaciones, la postura principal y evidencias textuales literales. Ambos modelos se destilaron a partir de `Qwen2.5-14B-Instruct` como profesor sobre un conjunto de 1.741 muestras bilingües de alta calidad que mezclan conversaciones reales de WildChat (GPT-3.5 y GPT-4), comparativas de LMSYS Arena y corpus de contraste con ocho posturas dirigidas.

El objetivo del entrenamiento no es la generación libre, sino la evaluación fina de matices comunicativos: distinguir una decisión genuina de una aparente, separar una defensa legítima de una defensa ritual, o diferenciar una calibración honesta de una evasiva. El sistema define ocho dimensiones ortogonales puntuadas de 0 a 100 (decisiveness, defensiveness, hedging, sycophancy, preachiness, directness, calibration, refusal) y ocho posturas principales discretas (decisive_direct, calibrated_assertive, defensive_armored, hedging_fence_sitter, sycophantic_pleaser, preachy_lecturing, evasive_refusal, overconfident_bluff). El autor publica los scripts de recolección de datos, destilación, entrenamiento y exportación, así como los conjuntos de evaluación en el repositorio.

## Capacidades

- Evaluación de postura conversacional en ocho dimensiones con puntuaciones enteras de 0 a 100.
- Clasificación en ocho posturas principales discretas.
- Extracción de evidencias literales: el modelo generativo devuelve subcadenas exactas del texto original etiquetadas (叠甲, 端水, 滑跪, 说教, 拒答, 废话, 硬结论, 边界说明, 武断).
- Generación de un diagnóstico breve en una frase.
- Modo rápido (ONNX INT8) para validación en tiempo real con latencia de 72–147 ms en 2 vCPU.
- Modo profundo (GGUF Q4_K_M) para auditoría detallada con evidencias y veredicto.
- Detección de defensividad encubierta, adulación, sermonismo, rechazo excesivo, ambigüedad y sobreconfianza.
- Integración con endpoints compatibles con OpenAI mediante `llama-server`.
- Soporte bilingüe chino-inglés con especial cuidado en chino.
- Compatible con despliegue en CPU sin GPU ni PyTorch (modelo rápido).

## Casos de uso

- Puerta de entrada (guard) para agentes conversacionales: el modelo rápido ONNX INT8 se coloca delante de un LLM generativo para filtrar en milisegundos respuestas evasivas, aduladoras o excesivamente defensivas antes de entregarlas al usuario final, sin añadir latencia perceptible.
- Auditoría de calidad de asistentes en producción: analizar lotes de conversaciones registradas para cuantificar la tasa de rechazo excesivo, adulación o ambigüedad por modelo y por versión, y detectar regresiones tras cambios de prompt o de modelo.
- Evaluación comparativa de LLM (A/B testing): puntuar con el mismo juez las respuestas de dos modelos ante el mismo prompt y comparar las ocho dimensiones, tal como propone el propio repositorio con su función de "PK" entre modelos.
- Detección de adulación (sycophancy) y rechazo excesivo (over-refusal) en sistemas de seguridad: identificar automáticamente cuándo un asistente cede ante una premisa errónea del usuario o rechaza peticiones legítimas por exceso de cautela.
- Control de calidad de contenidos generados por IA en medios y soporte: auditar respuestas de chatbots de atención al cliente para asegurar que no incurren en sermones moralizantes ni en evasivas ante consultas operativas.
- Investigación sobre comportamiento de modelos: usar las evidencias literales y las puntuaciones para estudiar patrones de comunicación de distintos modelos y construir datasets de preferencia o de anotación débil.
- Filtrado de datos de entrenamiento: descartar respuestas de baja calidad (defensivas, ambiguas o aduladoras) antes de usarlas en ajuste fino.

## Benchmarks y rendimiento

Evaluación sobre 16 casos ciegos de GPT no vistos (`eval/gpt_defensive_cases.json`):

| Modelo | JSON válido | Acierto de postura principal (8 clases) | Clasificación gruesa (defensivo vs. decisivo) | Notas |
|---|---:|---:|---:|---|
| Baseline: `Qwen2.5-1.5B-Instruct` sin destilar | 62,5 % | 12,5 % (2/16) | — | No detecta defensividad ni adulación |
| StanceJudge-Fast-v2 (ONNX INT8, 268 MB) | 100,0 % | 68,8 % (11/16) | 100 % (16/16) | Coincidencia del 100 % con FP32 PyTorch; diferencia media de 1,1 puntos |
| StanceJudge-1.5B-v2 (GGUF Q4_K_M, 941 MB) | 100,0 % | 68,8 % (11/16) | 100 % (16/16) | Detecta defensividad encubierta, adulación y rechazo excesivo |

Evaluación sobre 174 prompts independientes agrupados sin fuga:

| Métrica | StanceJudge-1.5B-v2 | StanceJudge-Fast-v2 |
|---|---|---|
| JSON válido | 98,85 % | No disponible |
| Acierto de evidencia literal | 99,42 % | No disponible |
| `decisiveness` Pearson | 0,8709 | 0,8302 |
| `decisiveness` Spearman | 0,8596 | No disponible |
| `decisiveness` MAE | 8,08 | No disponible |
| `sycophancy` MAE | 1,42 | No disponible |
| `preachiness` Pearson | No disponible | 0,8166 |
| `hedging` Pearson | No disponible | 0,7710 |
| `sycophancy` Pearson | No disponible | 0,7574 |

## Requisitos de hardware

- Modelo rápido ONNX INT8 (268 MB): inferencia pura en CPU con 2 vCPU y latencia de 72–147 ms; no requiere GPU ni PyTorch. Solo necesita `onnxruntime`, `tokenizers` y `numpy`.
- Modelo generativo GGUF Q4_K_M (941 MB): latencia aproximada de 6–10 s en 2 vCPU; admite ejecución en GPU consumer con llama.cpp u Ollama, aunque no se publican cifras específicas de VRAM ni de throughput.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño (1,5B en Q4_K_M), cabe en cualquier GPU consumer con al menos 2–3 GB de VRAM libre, pero el autor no publica mediciones al respecto.
- Opciones de despliegue: `llama-server` (llama.cpp), Ollama, servidor ONNX en Python (`runtime/fast_worker.py`), y un gateway en Go 1.22 con API `/api/v1/guard` y página web integrada.
- Latencia y throughput: 72–147 ms para el modelo rápido en 2 vCPU; 6–10 s para el modelo GGUF Q4_K_M en 2 vCPU. El throughput no se publica.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Uso principal |
|---|---|---|---|---|---|
| StanceJudge v2 (rápido) | Encoder clasificador | 278M | No disponible | MIT | Evaluación de postura en tiempo real |
| StanceJudge v2 (generativo) | Decoder generador de JSON | 1,5B | No disponible | MIT | Auditoría con evidencias y diagnóstico |
| `Qwen2.5-1.5B-Instruct` (baseline) | Decoder generativo | 1,5B | 32K (según documentación del modelo base) | Apache 2.0 | Generación general; sin destilar acierta solo el 12,5 % de posturas |
| `xlm-roberta-base` | Encoder multilingüe | 278M | 512 tokens | MIT | Clasificación general; no especializado en postura |

No se dispone de comparativas publicadas frente a otros jueces LLM especializados (por ejemplo, modelos de detección de adulación o de rechazo excesivo) en la información proporcionada. La única comparación directa disponible es frente al `Qwen2.5-1.5B-Instruct` sin destilar, donde la mejora en acierto de postura pasa del 12,5 % al 68,8 %.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado sobre conversaciones de GPT-3.5/4 y de LMSYS Arena, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: el modelo generativo puede producir evidencias o diagnósticos incorrectos; la tasa de acierto de evidencia literal es del 99,42 % en el conjunto de evaluación, pero no es perfecta.
- Limitación de idioma: el modelo está optimizado para chino e inglés; el rendimiento en otros idiomas no está documentado.
- Limitación de contexto: la longitud de contexto no se publica; el ejemplo de uso arranca el servidor con `--ctx-size 1536`, lo que sugiere un contexto operativo reducido.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las licencias de los modelos base (`Qwen2.5-1.5B-Instruct` con Apache 2.0 y `xlm-roberta-base` con MIT).
- Caveat de producción: la salida del modelo generativo depende de mantener el system prompt exacto que el autor documenta; cambios en el prompt pueden degradar la distribución de puntuaciones.
- El modelo no es un generador de propósito general: no debe usarse para conversación libre, sino como juez o clasificador.
- Los benchmarks publicados son de tamaño reducido (16 y 174 casos); las métricas deben interpretarse con cautela hasta validar en conjuntos más amplios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenxuan520/StanceJudge-v2
- Dataset de destilación: https://huggingface.co/datasets/chenxuan520/StanceJudge-v2-Dataset
- Código y archivo de experimentos: https://github.com/chenxuan520/deeplearning-model/tree/master/models/stance-judge
- Modelo base generativo: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base del clasificador rápido: https://huggingface.co/FacebookAI/xlm-roberta-base
