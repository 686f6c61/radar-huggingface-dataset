# decisionmodels/REAX-1.3

## Resumen

REAX 1.3 es un modelo de decisión publicado por decisionmodels, un laboratorio descentralizado vinculado a la subnet 92 de Bittensor, donde mineros entrenan modelos de decisión en competición abierta. El modelo no genera texto libre: dado un estado y un conjunto de preguntas con opciones tipadas, devuelve una probabilidad para cada opción a través de una interfaz compatible con Jev.

Consta de dos partes que se ejecutan en paralelo sobre una sola GPU de referencia (una RTX PRO 6000 Blackwell de 96 GB). La parte G combina el modelo de minero uid 18 (CharlieBT/gx31-decider, línea Gemma de 31B) con PelaAI/KnowLine-31B-Gen1; la parte Q combina el modelo de minero uid 83 (gurujustin/sn92-gen-p5, linaje Qwen3.5-27B) con vllm-sr/d3-ultra (27B). Cada parte puntúa todas las opciones y el motor promedia las probabilidades 50/50.

Es relevante porque propone una arquitectura de inferencia pensada para decisiones estructuradas (enrutamiento, clasificación multicriterio, puntuación de opciones) en lugar de generación abierta, con un peso total de aproximadamente 115 GB y un consumo de memoria pico reservada de unos 88,5 GiB en FP8. El repositorio se actualizó el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos partes en paralelo: parte G (línea Gemma, ~31B) y parte Q (linaje Qwen3.5-27B, ~27B); probabilidades por opción promediadas 50/50 |
| Parametros totales | No disponible de forma explícita; aproximadamente 31B + 27B según los modelos base citados |
| Parametros activos | No aplica (no se describe arquitectura MoE) |
| Longitud de contexto | Límite de 32.000 tokens de entrada (proxy de tamaño); las peticiones superiores se rechazan, no se truncan |
| Tipos de cuantizacion | FP8 con bloques de 128 (cárgase en FP8 en el motor oficial) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas part-g/ y part-q/), aproximadamente 114,8 GB de repo |

## Arquitectura y entrenamiento

REAX 1.3 no es un modelo único entrenado de cero, sino un ensamblaje de dos modelos de decisión obtenidos mediante competición en la subnet 92 de Bittensor. La parte G parte de CharlieBT/gx31-decider (fine-tune de un minero, línea Gemma, derivado de tattrongvu/Jeffan-31b-1710) y se mezcla con PelaAI/KnowLine-31B-Gen1, basado en Gemma-4-31B. La parte Q parte de gurujustin/sn92-gen-p5 (fine-tune de otro minero, linaje Qwen3.5-27B vía baselabs/mammoth-1) y se mezcla con vllm-sr/d3-ultra, también de linaje Qwen con 27B.

El mecanismo de inferencia envía cada petición a ambas partes, obtiene una probabilidad por opción en cada una, promedia 50/50 y devuelve todas las opciones suministradas. El motor es la modalidad `reax13` de REAX Engine (MIT), fijada al commit `ff8f595f149abdd50ea914455eadc74cf97a277f`, y se apoya en el kit Decision Index de apolinario (commit `25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d`). No se documentan detalles de datos de entrenamiento (número de tokens, composición, RLHF/DPO) ni innovaciones de atención más allá de la carga FP8 por bloques de 128 y el uso de kernels finegrained-fp8 de la comunidad.

## Capacidades

- Puntuación de decisiones tipadas: devuelve una probabilidad para cada opción de cada pregunta, con tipos como elección (`choice`) y criterios explícitos.
- Interfaz compatible con Jev: peticiones con estado, preguntas y opciones; respuesta con probabilidad por opción.
- Enrutamiento y clasificación multicriterio: asignación de una entrada a una de varias rutas con criterios nombrados.
- Manejo de peticiones multi-pregunta en una sola llamada.
- Puntuación coherente entre dos modelos de linajes distintos (Gemma y Qwen) mediante promediado de probabilidades.
- Entrada muy larga hasta 32.000 tokens (por encima se rechaza con error).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling genérico ni modo de razonamiento (etiquetas think) en la información disponible.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: a partir de un estado textual (por ejemplo, una reclamación por retraso), preguntar con tipo `choice` y criterios "soporte de entregas" / "facturación"; el modelo devuelve probabilidades para elegir el equipo adecuado.
- Triaje de incidencias en sistemas internos: clasificar alertas o incidencias en categorías predefinidas con probabilidad asociada para umbralizar y escalar automáticamente.
- Clasificación documental multicriterio: puntuar un documento contra varias etiquetas y criterios en una sola petición, aprovechando la ventana de hasta 32.000 tokens de entrada.
- Evaluación comparativa de opciones de producto o política: obtener distribuciones de probabilidad sobre alternativas y usar los valores para análisis de sensibilidad.
- Puntuación de candidatos en pipelines de decisión: integrar la API HTTP (`POST /v1/systemone`) o el kit Decision Index (`python -m decision_index run --engine reax13_engine:Reax13Engine`) como componente de scoring en un sistema de decisión existente.
- Investigación en competición de mineros: usar los resultados del Decision Index público como referencia para comparar modelos de la subnet 92 frente a REAX 1.3.
- Automatización de moderación con criterios tipados: definir opciones como permitir, revisar o rechazar con criterios y usar el umbral de probabilidad para actuar.

## Benchmarks y rendimiento

Mediciones internas del autor (no son puntuaciones oficiales de leaderboard):

| Medida | Resultado | Base |
|---|---|---|
| Decision Index público 0.3, suite pública completa, índice nativo | 73,71 | Ejecución reax13-public-0.3-20261103, 140.178 peticiones puntuables respondidas, scorer oficial, motor FP8. Si se cuenta la única petición por encima del límite de 32.000 tokens como rechazada, 73,70 |
| Latencia mediana / media / p80 | 207 / 655 / 741 ms | Muestra uniforme de 1.000 llamadas de la suite pública, una RTX PRO 6000, una petición a la vez |

Comparación en ítems públicos no usados en la selección de receta (medición propia, no comparable con el 73,71; índice nativo con scorer Decision Index 0.3 sobre 3.478 de 3.513 ítems públicos de Hugging Face Decision Index que respondieron los ocho modelos, 41 de 43 benchmarks; 95% CI reflejan solo el muestreo de ítems):

| Modelo | Índice | IC 95% | REAX 1.3 menos este modelo (IC 95%) | Ejecución |
|---|---|---|---|---|
| REAX 1.3 | 69,5 | [67,4; 71,4] | — | Ejecutado por el autor, FP8 |

El resto de la tabla comparativa no está incluida en la información disponible.

## Requisitos de hardware

- GPU de referencia: una NVIDIA RTX PRO 6000 Blackwell de 96 GB, con driver compatible con CUDA 13 / SM120.
- Memoria en FP8 (bloques de 128) para ambas partes: pico reservado de aproximadamente 88,5 GiB en esa GPU.
- Requiere como mínimo 400 GB de disco libre (el repo pesa unos 114,8 GB y se necesitan imágenes Docker y cachés) y 64 GiB de RAM (128 GiB recomendados durante la carga de pesos FP8).
- No cabe en GPUs de consumo de 24 GB ni de 48 GB en la configuración publicada.
- Despliegue: Docker con NVIDIA Container Toolkit; motor REAX Engine en modo `reax13` (endpoints `GET /healthz` y `POST /v1/systemone` en 127.0.0.1:8080) o ejecución vía Decision Index kit. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 207 ms, media de 655 ms, p80 de 741 ms con una petición a la vez. Las peticiones multi-pregunta largas pueden tardar varios minutos; se recomienda un timeout de cliente de al menos 1.800 s.
- El primer arranque (carga y warmup) tarda unos minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| REAX 1.3 | ~31B + ~27B (dos partes, FP8) | 32.000 tokens de entrada (límite duro) | Apache 2.0 | Hugging Face, motor REAX Engine (MIT) |
| CharlieBT/gx31-decider (parte de REAX 1.3) | 31B (línea Gemma) | No disponible | No disponible en la información | Hugging Face |
| PelaAI/KnowLine-31B-Gen1 (parte de REAX 1.3) | 31B (Gemma-4) | No disponible | No disponible en la información | Hugging Face |
| gurujustin/sn92-gen-p5 (parte de REAX 1.3) | 27B (linaje Qwen3.5) | No disponible | No disponible en la información | Hugging Face |
| vllm-sr/d3-ultra (parte de REAX 1.3) | 27B (linaje Qwen) | No disponible | No disponible en la información | Hugging Face |

En la comparativa de ítems públicos no vistos, el autor indica que REAX 1.3 obtuvo 69,5 y que superó a KnowLine y d3-ultra en el segundo muestreo, aunque la tabla completa no está disponible.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`).
- El límite de entrada es de 32.000 tokens y las peticiones superiores se rechazan, nunca se truncan, lo que puede romper flujos de producción con entradas largas.
- Las peticiones multi-pregunta largas pueden tardar varios minutos; sin timeouts de cliente amplios (≥1.800 s) se producirán fallos.
- El término "compatible con Jev" describe solo la interfaz de petición/respuesta; no implica respaldo ni salidas idénticas a Jev.
- Los resultados de decision index son mediciones internas del autor, no puntuaciones oficiales de leaderboard, y la evaluación comparativa solo cubre 3.478 de 3.513 ítems y 41 de 43 benchmarks.
- El modelo no genera texto libre ni ofrece tool calling general; su uso está restringido a puntuación de opciones tipadas.
- La carga FP8 requiere CUDA 13 / SM120 y consume casi toda la memoria de una RTX PRO 6000 (88,5 GiB pico), dejando margen muy estrecho en GPUs de 96 GB.
- Riesgo de sesgo y alucinación no documentado en la información disponible; al ser un ensamblaje de modelos entrenados por mineros, la calidad y los sesgos dependen de los modelos base y de las mezclas.
- Licencia Apache 2.0 para REAX 1.3, pero las licencias y avisos de los modelos upstream deben consultarse en ATTRIBUTION.md, NOTICE y `licenses/` antes de uso comercial o redistribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decisionmodels/REAX-1.3
- Repositorio de resultados Decision Index: https://huggingface.co/decisionmodels/REAX-1.3-decision-index
- Motor REAX Engine (MIT): https://github.com/reaxlabs/reax-engine (commit `ff8f595f149abdd50ea914455eadc74cf97a277f`)
- Kit Decision Index: https://github.com/apolinario/decision-index (commit `25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d`)
- Modelo upstream parte G: https://huggingface.co/CharlieBT/gx31-decider
- Modelo upstream parte G (mezcla): https://huggingface.co/PelaAI/KnowLine-31B-Gen1
- Modelo base de la parte G: https://huggingface.co/tattrongvu/Jeffan-31b-1710
- Modelo upstream parte Q: https://huggingface.co/gurujustin/sn92-gen-p5
- Modelo base de la parte Q: https://huggingface.co/baselabs/mammoth-1
- Modelo upstream parte Q (mezcla): https://huggingface.co/vllm-sr/d3-ultra
