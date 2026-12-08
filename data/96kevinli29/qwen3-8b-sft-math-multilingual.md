# 96kevinli29/Qwen3-8B-SFT-Math-Multilingual

## Resumen

Qwen3-8B-SFT-Math-Multilingual es un ajuste fino supervisado (SFT) de Qwen3-8B, el modelo denso de 8.190 millones de parámetros desarrollado por el equipo Qwen de Alibaba. Lo publica el investigador 96kevinli29 como artefacto de un estudio sobre razonamiento multilingüe, y su objetivo es concreto: que el modelo razone en el idioma en el que se le plantea el problema, en lugar de resolver en inglés y traducir la respuesta final.

El problema que aborda es medible. En la evaluación declarada por el autor sobre 70 problemas de competición (30 de AIME-2026 y 40 de AMC-2023) en cinco idiomas distintos del inglés, el Qwen3-8B original razona en el idioma solicitado solo el 26,9% de las veces; tras el SFT, esa cifra sube al 99,7%. La métrica compuesta que el autor denomina "delivered" (respuesta correcta, razonamiento en el idioma pedido y terminación limpia) pasa del 19,6% al 65,1% con una muestra, y del 30,6% al 86,3% con best-of-16.

Es relevante ahora porque los modelos de razonamiento abiertos tienden a concentrar su cadena de pensamiento en inglés, lo que deja al usuario no anglófono sin capacidad de auditar el razonamiento. Este checkpoint replica a escala 8B un resultado previo del mismo autor a 4B, y se distribuye con licencia Apache 2.0 sobre una base también Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), sin MoE |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | no disponible en la información proporcionada; pesos en safetensors (BF16 presumiblemente, repo de 16,4 GB) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La base es Qwen3-8B, un transformer causal denso con atención completa estándar y modo de pensamiento activable mediante plantilla de chat. Sobre él se aplicó un ajuste fino de parámetros completos (full-parameter SFT) durante una sola época sobre el dataset OpenR1-Math-Multilingual-56k, compuesto por 56.307 soluciones de matemáticas con cadenas de razonamiento largas en seis idiomas, derivadas a su vez de open-r1/OpenR1-Math-220k. El checkpoint publicado corresponde a la época 1.

No se ejecutó ninguna etapa de aprendizaje por refuerzo a 8B, y el autor lo señala explícitamente como causa de que un 18,2% de las respuestas no inglesas entren en bucle y no terminen. Tampoco hay indicios de DPO ni de RLHF adicional en la información disponible. La innovación técnica no está en la arquitectura sino en el dato: el corpus traduce y adapta problemas de competición para forzar que la cadena de pensamiento se genere en el idioma de entrada, manteniendo el formato de etiquetas think de Qwen3.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen3 y modo de pensamiento activado por defecto.
- Razonamiento matemático de competición (AIME, AMC) con cadenas de pensamiento largas, con una mediana de 7.172 tokens por respuesta en la evaluación del autor.
- Razonamiento multilingüe efectivo en chino, español, francés, árabe y ruso, con razonamiento en el idioma solicitado en el 99,7% de los casos no ingleses.
- Generación de código y matemáticas generales heredadas de Qwen3-8B, aunque el ajuste se centra en matemáticas.
- Soporte de tool calling y function calling heredado de la plantilla de Qwen3.
- Capacidad de agente y razonamiento multi-paso, limitada por la tendencia al bucle sin etapa RL.
- Capacidades multilingües más allá de los seis idiomas declarados: no garantizadas.
- No dispone de visión ni audio.

## Casos de uso

- Tutoría de matemáticas en español: el modelo puede resolver un problema de selectividad o de olimpiada y mostrar el razonamiento completo en castellano, lo que permite al estudiante seguir y verificar cada paso en lugar de recibir solo el resultado.
- Evaluación de sistemas de razonamiento multilingüe: útil como referencia para medir si otros modelos razonan en el idioma del usuario, gracias a la métrica "delivered" y al dataset Multilingual-Math-Reasoning-Eval publicado por el autor.
- Generación de material didáctico en árabe o ruso: producción de soluciones paso a paso para plataformas educativas en mercados donde el razonamiento en inglés no es aceptable para el alumno final.
- Investigación en post-entrenamiento: punto de partida reproducible para estudiar SFT multilingüe sin RL, comparando el efecto del dato frente al del refuerzo.
- Asistencia a la docencia en francés: corrección automática de ejercicios con justificación legible por el profesor en su idioma.
- Pipelines de generación aumentada con verificación humana: en entornos donde un revisor debe auditar el razonamiento, el hecho de que este aparezca en el idioma del revisor reduce el coste de revisión.
- Base para un posterior ajuste con RL: el checkpoint sirve como inicialización para añadir una etapa de refuerzo que corrija el 18,2% de respuestas que no terminan.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente), sobre 70 problemas de competición por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. La tabla muestra la media de chino, español, francés, árabe y ruso frente al Qwen3-8B original.

| Métrica | Qwen3-8B original | SFT 8B |
|---|---|---|
| Respuesta correcta | 78,1% | 66,0% |
| Razonamiento en el idioma solicitado | 26,9% | 99,7% |
| No termina | 5,8% | 18,2% |
| Delivered (J@1) | 19,6% | 65,1% |
| Delivered, best-of-16 (J@16) | 30,6% | 86,3% |
| Delivered en menos de 8K tokens | 13,7% | 50,2% |
| Mediana de tokens por respuesta | 6.829 | 7.172 |

Desglose por idioma del modelo SFT:

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Inglés | 74,8% | 100,0% | 2,9% | 74,7% | 94,3% | 5.562 |
| Chino | 64,8% | 99,7% | 18,6% | 64,4% | 85,7% | 5.744 |
| Español | 68,5% | 99,8% | 9,2% | 68,4% | 88,6% | 6.548 |
| Francés | 67,3% | 98,9% | 13,5% | 67,1% | 84,3% | 7.090 |
| Árabe | 62,0% | 99,9% | 29,3% | 60,2% | 85,7% | 8.382 |
| Ruso | 67,5% | 100,0% | 20,4% | 65,2% | 87,1% | 8.096 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 16,4 GB de pesos, más caché KV; se recomienda GPU con 24 GB o más (RTX 4090, L40S, A6000).
- Cuantización a 8 bits: en torno a 9-10 GB, cabe en RTX 4080/4090 y en GPUs de 12-16 GB con holgura limitada por la caché KV de contexto largo.
- Cuantización a 4 bits (GGUF/AWQ/GPTQ): en torno a 5-6 GB, viable en RTX 3060 de 12 GB y en GPUs de 8 GB con contexto reducido.
- Dado que las respuestas pueden superar los 8.000 tokens, la caché KV es el factor limitante real; conviene reservar VRAM adicional o usar atención con memoria eficiente.
- Despliegue: transformers 4.x y 5.x según el autor; también vLLM, TGI (el repo declara endpoints_compatible) y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento en idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-SFT-Math-Multilingual | 8,19B | no disponible | 99,7% (5 idiomas no ingleses) | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8,19B | no disponible | 26,9% | Apache 2.0 | Hugging Face |
| OpenR1-Math (variantes) | según base | no disponible | no disponible | según base | Hugging Face |
| Versión 4B del mismo autor | ~4B | no disponible | no disponible en la información | Apache 2.0 | Hugging Face |

La comparación relevante es contra su propia base: el SFT sacrifica precisión bruta (78,1% a 66,0%) a cambio de un cumplimiento idiomático casi total y una tasa de entrega mucho mayor. Frente a otros modelos de razonamiento matemático abiertos, la ventaja diferencial es el idioma del razonamiento, no la precisión en inglés.

## Limitaciones y advertencias

- Sin etapa RL: el 18,2% de las respuestas no inglesas no terminan y entran en bucle, con un pico del 29,3% en árabe.
- Regresión en precisión: la respuesta correcta cae del 78,1% al 66,0% respecto a Qwen3-8B; el modelo prioriza el idioma sobre la exactitud.
- Sesgos: no documentados en la información disponible; hereda los de Qwen3-8B y los del corpus OpenR1.
- Riesgo de alucinación en matemáticas: presente, como en cualquier modelo generativo; la cadena de pensamiento en el idioma del usuario facilita la detección manual, pero no la sustituye.
- Idiomas fuera de en, zh, es, fr, ar y ru: comportamiento no garantizado.
- Respuestas largas: mediana de 7.172 tokens, lo que encarece la inferencia y exige presupuestos de generación amplios (el autor usa 24.576 tokens).
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint es un artefacto de investigación con benchmarks no verificados de forma independiente; conviene validarlo en el dominio propio antes de producción.
- El identificador arXiv 2609.37104 y la mención a AAAI 2027 provienen de la model card y no han podido contrastarse en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-8B-SFT-Math-Multilingual
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-56k
- Dataset original: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código: https://github.com/96kevinli29/multilingual-reasoning-post-training
