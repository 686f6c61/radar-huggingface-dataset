# JohnP1/d1a-e4b-it-qat

## Resumen

D1A-E4B-it QAT es un adaptador LoRA de rango 16 con una cabeza de decisión ("pointer head") entrenado sobre el tronco cuantizado en int4 de Google, `google/gemma-4-E4B-it-qat-w4a16-ct`. Lo desarrolla el autor independiente JohnP1 (jonpol01) dentro del proyecto d1a, y no es un modelo generativo al uso: es un modelo de decisión que, dado un documento y un conjunto de preguntas (sí/no, opción múltiple o puntuación), devuelve una probabilidad calibrada para cada opción en una sola pasada forward.

El modelo se publica como adaptador PEFT (0,2 GB) que reconstruye el tronco Gemma 4 E4B-it QAT al cargarse, de modo que el adaptador opera sobre los mismos pesos int4 con los que fue entrenado. Incorpora dos temperaturas de calibración: 1,66 general y 1,41 para el caso de uso de enrutamiento (routing). También expone chat en formato OpenAI con tool calling y servidores de medios para imagen, audio y vídeo.

Es relevante por su enfoque: convertir un modelo multimodal de tamaño medio en un clasificador de decisión calibrado y desplegable en hardware modesto (se entrenó en un Apple M1 Max), orientado a tareas de triaje como etiquetado de pull requests, evaluación de severidad o enrutamiento. Su licencia Apache 2.0 y su diseño experimental lo hacen apropiado para evaluación, no para producción sin validación previa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B) + adaptador LoRA rango 16 + cabeza de decisión (pointer head) |
| Parametros totales | no disponible (el adaptador LoRA es de rango 16; el tronco subyacente es Gemma 4 E4B) |
| Parametros activos | no disponible (no se indica que el tronco sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tronco int4 (QAT w4a16, pesos como escala × entero); adaptador en safetensors; fp32 exacto o bf16 redondeado en ejecución |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); tronco base en el checkpoint QAT de Google |

## Arquitectura y entrenamiento

El adaptador se monta sobre el tronco `google/gemma-4-E4B-it-qat-w4a16-ct` (revisión `6cd26aaa`), un modelo Gemma 4 multimodal con cuantización consciente del entrenamiento en int4 (w4a16). Cada peso int4 se reconstruye como escala × entero, de forma que el adaptador se ejecuta sobre los pesos exactos con los que fue entrenado. El adaptador añade una cabeza de pointer que produce una distribución de probabilidad sobre las opciones de cada pregunta, permitiendo clasificación calibrada en un solo paso.

El entrenamiento parte de un warm start desde D1A-E4B-it v0.6 y realiza una época sobre la mezcla multi-habilidad del autor (23.427 registros, 11 fuentes), con el tronco congelado en los valores del checkpoint QAT (escala × entero en fp32, tablas de embeddings en bf16). Se usó learning rate 2e-5, batch 8, 2.929 pasos y 36,2 horas en un Apple M1 Max (MPS). La versión anterior (v0.6) se entrenó mientras un bug de PyTorch leía los embeddings por capa de Gemma 4 como ceros para todo token de puntuación y dígito; este reentrenamiento los lee correctamente. Las temperaturas de calibración son 1,66 (general) y 1,41 (routing, añadida el 2026-11-08).

## Capacidades

- Clasificación de decisión calibrada: preguntas sí/no, opción múltiple y puntuación con probabilidad por opción en una sola pasada.
- Chat en formato OpenAI (`/v1/chat/completions`) con streaming y tool calling.
- Multimodal: procesamiento de fotos, clips de voz y vídeo mediante el servidor de medios con los encoders del checkpoint QAT.
- Enrutamiento de casos de uso con temperatura de calibración específica (`use_case: routing`).
- Tareas especializadas de ingeniería de software: etiquetado de pull requests, severidad con offsets, blast radius y routing.
- Capacidades multilingües limitadas a inglés y japonés.
- Modo de decisión separado del chat: con `D1A_MERGE=0` el chat desactiva el adaptador y responde como el Gemma 4 E4B-it QAT base.

## Casos de uso

- Triaje de pull requests: dado el diff y metadatos de un PR, el modelo asigna etiquetas y estima severidad con offsets; su rendimiento medido es superior a v0.6 en etiquetas (+1,6) y severidad (+6,0).
- Estimación de blast radius: a partir de un cambio de código, devuelve una puntuación calibrada del alcance del impacto, útil para priorizar revisiones.
- Enrutamiento de solicitudes: con `use_case: routing` clasifica la petición hacia el flujo adecuado, con temperatura ajustada (1,41) para mejorar la calibración (ECE 0,035 frente a 0,049).
- Verificación documental multimodal: con el servidor de medios puede responder preguntas sobre fotos (por ejemplo, estado de un paquete) y clips de voz, devolviendo probabilidades por opción.
- Moderación o control de calidad con umbrales: al devolver probabilidades calibradas, permite fijar umbrales de confianza y derivar casos dudosos a revisión humana.
- Evaluación de modelos de decisión en investigación: su naturaleza experimental y su licencia Apache 2.0 facilitan reproducir la scorecard y comparar métodos de calibración.
- Asistente de chat con tool calling: el servidor de chat en formato OpenAI permite integrarlo en pipelines existentes que ya consumen esa API.

## Benchmarks y rendimiento

Los datos publicados comparan con D1A-E4B-it v0.6, medidos sobre la build MLX del adaptador (2026-10-28):

| Suite / métrica | Resultado frente a v0.6 |
|---|---|
| Scorecard global | Empate: −0,16 puntos [−0,88, +0,51] |
| Adaptador v0.6 sobre el mismo tronco QAT | +1,19 [+0,50, +1,87], sin pérdida significativa |
| Etiquetas de PR | +1,6 |
| Severidad de PR con offsets | +6,0 |
| Blast radius | +7,2 |
| Routing | +1,7 y +1,5 |
| Suite externa typesafe | −7,8 (atribuido al tronco de 4 bits) |
| Transfer-v4 (ECE) | 0,105 (v0.6: 0,081); confianza media 0,10 por encima de la precisión |
| Respuestas con confianza ≥ 0,9 | 10,7 % incorrectas (v0.6: 8,8 %) |
| Calibración routing (ECE en factory-development) | 0,035 a T=1,41 frente a 0,049 a T=1,66 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Descarga al cargar: Gemma 4 E4B-it (unos 16 GB) más el checkpoint QAT (unos 11 GB); el adaptador en sí ocupa 0,2 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; el tronco int4 w4a16 reduce la huella frente a fp16, pero los 11 GB del checkpoint QAT marcan un mínimo orientativo.
- GPU recomendadas: no disponible; el entrenamiento se realizó en un Apple M1 Max (MPS).
- En Apple Silicon se recomienda la build MLX (`JohnP1/d1a-e4b-it-qat-mlx-q4`), descrita como más rápida con el mismo adaptador.
- Despliegue: servidor propio de d1a (`python -m d1a.serving.serve`) para decisiones y chat, y `python -m d1a.serving.media` para imagen, audio y vídeo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento (2.929 pasos, 36,2 horas) da una referencia aproximada del coste de cómputo en M1 Max.
- En Mac con GPU (MPS) se requiere d1a con los parches jonpol01/d1a#354 o torch 2.14 o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D1A-E4B-it QAT (este) | Adaptador LoRA r16 sobre Gemma 4 E4B | no disponible | Decisión calibrada + chat + multimodal | Apache 2.0 | Hugging Face (PyTorch y MLX) |
| D1A-E4B-it v0.6 | Adaptador LoRA sobre Gemma 4 E4B | no disponible | Decisión calibrada | Apache 2.0 | Hugging Face |
| Gemma 4 E4B-it QAT (base) | Tronco E4B | no disponible | Modelo multimodal general | Términos de Google (no confirmados en la información) | Hugging Face |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental publicado antes de completar sus puertas de validación (decisión del autor el 2026-10-27).
- Pérdida de 7,8 puntos en la suite externa typesafe frente a v0.6, atribuida al tronco de 4 bits.
- Sobreconfianza en transferencia: ECE de 0,105 en transfer-v4, con desviación variable por fuente (de ~0 en sciq a +0,25 en paws y emotion); una temperatura global no lo corrige.
- El 10,7 % de las respuestas con confianza ≥ 0,9 son incorrectas.
- La temperatura de routing (1,41) no se declara óptima: su conjunto de ajuste es poco informativo (precisión 0,99) y 1,0 obtuvo mejor ECE (0,016) en el mismo corpus.
- Las métricas se midieron sobre la build MLX; la ruta PyTorch se validó solo en 5 peticiones de decisión y 2 fotos + 2 clips de voz (7 de 8 coincidencias, con un caso de casi empate).
- Idiomas limitados a inglés y japonés; no se declara soporte de castellano.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- La licencia del adaptador es Apache 2.0, pero el uso comercial está condicionado por los términos del tronco Gemma 4 de Google, que no se detallan.
- Requiere versiones concretas de d1a y torch; sin ellas, la ruta PyTorch en MPS puede fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnP1/d1a-e4b-it-qat
- Build MLX: https://huggingface.co/JohnP1/d1a-e4b-it-qat-mlx-q4
- Modelo base QAT: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Versión anterior v0.6: https://huggingface.co/JohnP1/d1a-e4b-it
- Repositorio d1a: https://github.com/jonpol01/d1a
- Scorecard completa: https://github.com/jonpol01/d1a/blob/main/docs/reports/2026-10-28-e4b-it-qat-scorecard.md
- Issue de calibración transfer-v4: https://github.com/jonpol01/d1a/issues/361
- Issues de entrenamiento: jonpol01/d1a#341, #346, #348, #353, #354, #361, #382
