# Andrew-Cocchi/Elia-Qwen3.8-27B-GGUF

## Resumen

Elia-Qwen3.8-27B es un modelo de lenguaje de 27.320 millones de parámetros obtenido mediante la fusión en el espacio de pesos de dos modelos: Qwen3.8-27B (Qwen) y Kev-27B (jaredpalmer). Lo publica el usuario Andrew-Cocchi en Hugging Face bajo licencia Apache 2.0. La operación es puramente aritmética, sin entrenamiento por gradiente: cada tensor se calcula como una interpolación lineal ponderada al 60 % hacia Kev sobre la base de Qwen, y las cabezas de salida y de predicción multi-token (MTP) se heredan intactas de Qwen3.8-27B.

El objetivo declarado es reducir la verbosidad sin perder precisión: según las mediciones del autor, el modelo responde en aproximadamente un tercio de los tokens que un fine-tune de referencia en preguntas de conocimiento, manteniendo una precisión dentro del margen de error. Esto se traduce en menor latencia y menor coste de generación en hardware local.

La arquitectura es híbrida (Gated DeltaNet más atención) con cabeza MTP para decodificación especulativa, soporte nativo de tool calling con corrección de multi-llamada en la plantilla de chat, modo de razonamiento con esfuerzo seleccionable y capacidad de visión mediante el proyector de Qwen3.8-27B. Se distribuye en formato GGUF para llama.cpp, con cuantizaciones IQ3_XXS y Q8_0, y una Q4 anunciada pero no publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + atención, con cabeza de predicción multi-token (MTP) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (10,4 GB), Q8_0 (29,0 GB); Q4 (~16 GB) anunciada como "coming soon"; proyector de visión en F16 (0,93 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo no incluye safetensors |

## Arquitectura y entrenamiento

El modelo es una fusión en el espacio de pesos, no un entrenamiento. Para cada tensor se aplica `W = W_Qwen + 0.6 * (W_Kev - W_Qwen)`, calculado tensor a tensor a partir de los GGUF Q8_0 de ambos modelos (descuantizar, fusionar, recuantizar a Q8_0). La cabeza de salida (`output.weight`) y la cabeza MTP se toman sin cambios de Qwen3.8-27B, ya que el GGUF de Kev-27B carece de ambas. También se eliminaron los metadatos y tensores específicos de decisión de Kev (`qwen35.decision.*`, `embedding_length_out`, `cls.*`), que forzaban a llama.cpp a cargar el modelo en modo embedding; el resultado es un modelo causal estándar.

La arquitectura subyacente es híbrida, combinando capas Gated DeltaNet con capas de atención, e incorpora una cabeza MTP que habilita decodificación especulativa. La cuantización IQ3_XXS se generó desde el Q8_0 con `llama-quantize` (llama.cpp b11706) usando el plan de tipos por tensor de ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF (asignación RCO) y una importance matrix calculada sobre WikiText-2 (split de test); se reutiliza únicamente el plan de tipos, no las rejillas aprendidas de GSQ. No hubo RLHF, DPO ni ajuste fino propio.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas de conocimiento, con respuestas deliberadamente concisas.
- Razonamiento con modo seleccionable: el esfuerzo es configurable y el valor por defecto es medio; el razonamiento puede desactivarse (`enable_thinking: false`).
- Tool calling nativo, con corrección de multi-llamada integrada en la plantilla de chat v1.1; el autor reporta BFCL paralelo 95 sin system prompt.
- Razonamiento multi-paso y uso en agentes, apoyado en tool calling y en la cabeza MTP para acelerar la generación.
- Matemáticas y razonamiento encadenado (GSM8K con CoT zero-shot).
- Visión: funciona con el proyector de Qwen3.8-27B, incluido como `mmproj-F16.gguf`.
- Decodificación especulativa mediante la cabeza MTP (2 tokens draft) combinada con ngram-mod.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de conocimiento con respuestas breves: adecuado para interfaces donde la concisión importa (chat de soporte, búsqueda asistida), ya que en preguntas de conocimiento genera unas 2,8 veces menos tokens que el fine-tune de referencia con precisión comparable (MMLU-Pro 64,3 frente a 67,6).
- Despliegue en estaciones de trabajo con GPU de 8-12 GB: la cuantización IQ3_XXS (10,4 GB) permite ejecución local en llama.cpp con decodificación especulativa MTP, reduciendo la latencia por respuesta al acortar la salida.
- Automatización de agentes con funciones: la corrección de multi-llamada en la plantilla de chat y el BFCL paralelo 95 sin system prompt lo hacen apto para orquestadores que emiten varias llamadas a herramientas por turno.
- Procesamiento de documentos con imagen: mediante el proyector de visión F16 puede extraer texto y responder preguntas sobre capturas, formularios o diagramas en pipelines locales.
- Razonamiento matemático en producción con coste controlado: GSM8K CoT zero-shot 84,0 con razonamiento desactivado y 88 activándolo, útil en correctores y tutores automáticos donde el presupuesto de tokens es limitado.
- Evaluación comparativa de fusiones de pesos: sirve como referencia reproducible para estudiar el efecto de merges lineales sobre verbosidad y precisión en arquitecturas híbridas con MTP.
- Servicio de chat multi-turno en CPU+GPU modestas: el par Intel Core Ultra 9 285K con RTX A1000 (8 GB) usado en los benchmarks demuestra viabilidad en hardware de gama media.

## Benchmarks y rendimiento

Medidos por el autor con lm-evaluation-harness 0.4.13 a través de la API de chat de llama.cpp, IQ3_XXS + MTP, caché KV q4_0, decodificación especulativa MTP (2 tokens draft) + ngram-mod, razonamiento desactivado, greedy, máximo 1024 tokens nuevos, sin system prompt. Muestras reducidas (MMLU-Pro 210, GSM8K CoT 200, IFEval 200, ARC-Challenge 500). ± indica un error estándar binomial.

| Modelo | MMLU-Pro (210) | GSM8K CoT 0-shot (200) | IFEval prompt strict (200) | IFEval, primeros 100 | ARC-Challenge chat (500) |
|---|---|---|---|---|---|
| Elia-Qwen3.8-27B | 64,3 ± 3,3 | 84,0 ± 2,6 | 84,5 ± 2,6 | 89,0 ± 3,1 | 96,0 ± 0,9 |
| Qwen3.8-27B-Turbo-Brilliance | 67,6 ± 3,2 | no disponible | no disponible | 85,0 ± 3,6 | 95,6 ± 0,9 |

Longitud media de respuesta (mismos runs, contada con el tokenizador del modelo):

| Tarea | Elia-Qwen3.8-27B | Turbo-Brilliance |
|---|---|---|
| MMLU-Pro (210) | 140 (mediana 62) | 398 (mediana 346) |
| IFEval (primeros 100 / 200) | 302 (mediana 198) | 314 (mediana 218) |

Tool calling: BFCL paralelo 95 sin system prompt (bfcl-eval 2026.3.23, BFCL v4, llamadas nativas vía servidor llama.cpp con `--jinja`). El resto de métricas BFCL no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: IQ3_XXS requiere unos 10,4 GB de pesos más caché KV; Q8_0 requiere 29,0 GB; la Q4 anunciada rondará los 16 GB.
- GPU recomendadas: RTX A1000 (8 GB) validada por el autor con IQ3_XXS; para Q8_0 se necesita una GPU de 32 GB o más (A100 40 GB, H100, RTX 5090 de 32 GB).
- Cabe en GPU de consumo: sí, con IQ3_XXS en tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080); Q4 prevista para el rango 16-24 GB (RTX 4080 Super, RTX 4090, RTX 5080).
- Despliegue: llama.cpp (versión b11706 o superior, con soporte de plantilla jinja y MTP), servidor `llama-server` con `--jinja`; compatible con endpoints; no se mencionan integraciones con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles como cifras absolutas; el autor reporta ganancia por reducción de tokens generados (2,8 veces menos en MMLU-Pro) y por decodificación especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|
| Elia-Qwen3.8-27B | 27,32 B | no disponible | 64,3 | Apache 2.0 | GGUF |
| Qwen3.8-27B-Turbo-Brilliance | ~27 B (fine-tune de Qwen3.8-27B) | no disponible | 67,6 | Apache 2.0 | GGUF (IQ3_XXS + MTP) |
| Qwen3.8-27B (base) | ~27 B | no disponible | no disponible | no disponible | no disponible |
| Kev-27B (base) | no disponible | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- Es una fusión de pesos sin entrenamiento: no incorpora alineación adicional ni corrección de sesgos más allá de la heredada de los modelos base.
- Riesgo de alucinación propio de un modelo de 27 B; la brevedad buscada puede omitir matices y aumentar la confianza aparente en respuestas incompletas.
- Los benchmarks usan muestras reducidas (210-500 ejemplos) y un único harness; diferencias de pocos puntos no son significativas, y los resultados no son directamente comparables con evaluaciones de conjunto completo.
- El resultado de ARC-Challenge se recalculó manualmente porque la API de chat no continúa un turno pre-rellenado; no es la métrica oficial del harness.
- La cuantización IQ3_XXS puede degradar tareas sensibles a precisión numérica; para producción con matemáticas o código conviene validar con Q8_0.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible; no debe asumirse un contexto largo sin verificación.
- La cabeza MTP y el proyector de visión dependen de llama.cpp b11706 o posterior; versiones anteriores pueden no cargar el modelo o ignorar la decodificación especulativa.
- La cuantización Q4 está anunciada pero no publicada; no hay pesos disponibles para GPUs de 16-24 GB en el momento de la ficha.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución de los modelos base deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Andrew-Cocchi/Elia-Qwen3.8-27B-GGUF
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base Kev-27B: https://huggingface.co/jaredpalmer/kev-27b
- Plan de tipos de cuantización (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo de comparación (DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Berkeley Function Calling Leaderboard: https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-call-leaderboard
