# Boesgaard/Concise-9B

## Resumen

Concise-9B es un ajuste fino de Qwen3.5-9B desarrollado por Boesgaard (Openhagen) cuyo objetivo es reducir la verbosidad del razonamiento sin perder precision. El modelo parte del checkpoint base de Qwen (9B parametros, 32 capas, BF16) y aplica dos rondas de autoconocimiento conciso mediante rejection sampling on-policy: en cada ronda se conservan las dos trazas correctas mas cortas por problema, mas una pequena proporcion de objetivos de sintesis de respuesta. El resultado es un modelo que genera aproximadamente dos tercios de los tokens del padre con una precision equivalente dentro de ±1 punto.

La relevancia practica es directa: en cargas de razonamiento con presupuesto de tokens alto (32K), el coste de inferencia y la latencia se reducen de forma sustancial sin degradar la calidad media. El articulo acompanante muestra que la mayor parte de esa brevedad reside en los pesos feed-forward (MLP), lo que abre la puerta a trasplantes quirurgicos sobre el modelo padre.

Es un checkpoint solo texto (Qwen3_5ForCausalLM); no incluye el codificador de vision del padre. La licencia es Apache-2.0, heredada de Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), 32 capas |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (presupuesto de pensamiento evaluado: 32.768 tokens; el padre Qwen3.5-9B define la ventana base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers >= 5.3.0) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only densa de 32 capas, derivada de Qwen3.5-9B en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. El ajuste es un fine-tuning supervisado de parametros completos en dos rondas: 14,7M y 15,1M tokens objetivo respectivamente. La receta es autoconocimiento on-policy con rejection sampling: se muestrean trazas del propio modelo, se filtran las correctas y se retienen las dos mas cortas por problema, anadiendo una fraccion menor de objetivos de sintesis de respuesta. No se menciona RLHF ni DPO en la informacion disponible.

La innovacion tecnica central no es el algoritmo (que sigue trabajo previo de Munkhbat et al., 2025) sino la medicion: el 86% [83, 90] de los tokens de pensamiento ahorrados se produce despues de que la respuesta ya esta fijada. Es decir, el modelo decide a la misma profundidad que el padre y luego entrega antes, con mucha menos reconsideracion. El estudio complementario "Delivered Sooner" demuestra que trasplantar los pesos MLP de Concise-9B al padre recupera el 83% del ahorro con precision intacta, y restaurar los MLP del padre dentro de Concise-9B deshace el 77% del ahorro.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo pensamiento (thinking mode), que debe permanecer activado.
- Razonamiento matematico de competicion y problemas de alta dificultad (evaluado en conjuntos de matematica dura y SuperGPQA).
- Razonamiento conciso: entrega la respuesta con menos reconsideracion posterior, manteniendo la tasa de verificacion del padre.
- Respuestas conversacionales multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidad de escalado por muestreo: el articulo reporta mejoras con mayorias de k = 1-4 trazas y escalado de 2 a 4 trazas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la model card.
- Vision: no incluida (el codificador de vision del padre no forma parte del checkpoint).
- Audio: no disponible.

## Casos de uso

- Razonamiento matematico en produccion con presupuesto de tokens: usar el modelo con un budget de 32K y temperatura 1.0, top-p 0.95, top-k 20 para resolver problemas de competicion o calculo simbolico generando dos tercios de los tokens del padre, lo que reduce coste por consulta en entornos de evaluacion masiva.
- Pipelines de evaluacion de modelos: como checkpoint de referencia para medir el efecto de la verbosidad en la precision, comparando trazas a igualdad de presupuesto y contando tokens generados por problema resuelto.
- Generacion de explicaciones tecnicas: en asistentes que deben justificar respuestas sin divagar, el modelo entrega la respuesta antes y dedica menos tokens a reconsideraciones, lo que mejora la legibilidad de la traza.
- Investigacion sobre eficiencia de razonamiento: servir como base para experimentos de trasplante de pesos MLP (junto con Concise-9B-MLP-patch) y para estudiar donde reside la brevedad aprendida.
- Despliegue en servidores compatibles con OpenAI (endpoints_compatible) con vLLM: la penalizacion de presencia de 1.5 solo esta disponible en servidores que la soportan, como vLLM, lo que hace de este el entorno recomendado para reproducir los resultados.
- Fine-tuning posterior sobre dominios verticales: al ser un modelo denso de 9B con licencia Apache-2.0, se puede ajustar para dominios especificos manteniendo la propiedad de brevedad si se preserva el modo pensamiento.
- Educacion y tutoria automatizada en ingles: respuestas razonadas pero compactas, adecuadas para entornos donde la latencia y el coste por token importan.

## Benchmarks y rendimiento

Datos del articulo arXiv:2611.02278 sobre 8.983 problemas retenidos con presupuesto de pensamiento de 32K:

| Metrica | Qwen3.5-9B | Concise-9B |
|---|---|---|
| Tokens generados (relativo) | 1,00x | 0,66x |
| Diferencia de precision (IC 95%) | — | -0,20 [-0,77, +0,36] puntos (equivalente dentro de ±1) |
| Proporcion de pensamiento tras fijar la respuesta (conjuntos hard / confirmation) | 54% / 64% | 41% / 48% |

Conjuntos evaluados: matematicas de competicion y duras, SuperGPQA, un conjunto de confirmacion de cinco areas y MMLU-Pro. No se publican cifras absolutas de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para pesos (8,95B x 2 bytes), mas KV cache; el repo ocupa 17,9 GB. Con contexto de 32K la cache de atencion anade varios GB adicionales.
- Cuantizacion: no se documentan pesos GGUF ni AWQ/GPTQ en la informacion proporcionada; habria que generarlos a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 con contexto largo. En consumer, una RTX 4090 (24 GB) puede alojar los pesos en BF16 pero el contexto de 32K resulta ajustado; con cuantizacion a 8 bits o 4 bits cabria con holgura, aunque no se ofrecen pesos cuantizados oficiales.
- Despliegue: transformers >= 5.3.0 (referencia de la model card), vLLM (recomendado por soportar presence penalty 1.5), TGI y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles como cifras absolutas; el ahorro relativo es de 0,66x tokens generados, lo que se traduce proporcionalmente en menos tiempo de decodificacion a igual hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens generados (rel.) | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Concise-9B | 8,95B | no disponible (eval. 32K) | 0,66x | equivalente al padre (±1) | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (padre) | ~9B | definido por Qwen | 1,00x | referencia | Apache-2.0 | Hugging Face |
| Concise-9B-MLP-patch | parche MLP | no aplica | recupera 83% del ahorro | intacta | no disponible | Hugging Face |

No se dispone de datos de otros modelos de razonamiento conciso comparables en la informacion proporcionada.

## Limitaciones y advertencias

- En problemas muy dificiles con presupuesto ilimitado, el padre puede ser mejor: al permitir trazas de hasta 80K tokens, Concise-9B resuelve 25 problemas menos de 1.276 (-25 [-49, -1]), concentrados en matematica de competicion donde el razonamiento muy largo compensa.
- Solo ingles: la model card declara unicamente `en`; el rendimiento en castellano no esta evaluado.
- Requiere modo pensamiento activado; fue entrenado y evaluado con el. Desactivarlo puede degradar la calidad.
- Requiere transformers >= 5.3.0; versiones anteriores no cargaran la arquitectura Qwen3_5ForCausalLM.
- No incluye vision: si se necesita entrada multimodal hay que usar el padre.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de razonamiento, puede producir cadenas plausibles con conclusiones erroneas.
- Sesgos: no documentados en la model card.
- La penalizacion de presencia 1.5 solo esta disponible en servidores que la soportan (vLLM); en otros entornos los resultados pueden diferir de los reportados.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base Qwen3.5-9B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Boesgaard/Concise-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper principal (arXiv:2611.02278): https://arxiv.org/abs/2611.02278
- Paper complementario (arXiv:2612.01699): https://arxiv.org/abs/2612.01699
- Parche MLP: https://huggingface.co/Boesgaard/Concise-9B-MLP-patch
- Dataset de evaluacion: https://huggingface.co/datasets/Boesgaard/delivered-sooner
- Blog de Openhagen: https://openhagen.ai/blog
