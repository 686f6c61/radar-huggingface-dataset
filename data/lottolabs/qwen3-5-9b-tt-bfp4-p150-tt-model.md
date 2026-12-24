# Lottolabs/Qwen3.5-9B-TT-BFP4-P150-tt-model

## Resumen
Lottolabs/Qwen3.5-9B-TT-BFP4-P150-tt-model es un paquete de inferencia para el modelo Qwen3.5-9B sobre la aceleradora Tenstorrent Blackhole p150. No se trata de un modelo entrenado desde cero, sino de un contenedor optimizado que descarga el checkpoint oficial de Qwen/Qwen3.5-9B (revisión c202236) y lo convierte en tiempo de carga a pesos empaquetados en BFP4 para las proyecciones, manteniendo BF16 en el resto. El mantenedor es Lottolabs, una comunidad que publica optimizaciones para hardware de Tenstorrent. El paquete da servicio vía vLLM con API compatible con OpenAI en el puerto 20000.

El modelo base es un transformer híbrido de 9.000 millones de parámetros, aproximadamente, con 32 capas que combinan Gated DeltaNet (atención lineal recurrente) y atención completa con compuertas, más una cabeza MTP de una capa. Soporta un contexto máximo de 8.192 tokens en esta build, con una única secuencia concurrente por dispositivo p150. La relevancia del paquete radica en que permite ejecutar un modelo de la familia Qwen 3.5 en hardware no GPU de Tenstorrent con pesos cuantizados de forma agresiva (4 bits empaquetados).

Lottolabs publica además un parche crítico de deriva en decodificación larga: corrige un sesgo de redondeo en la suma de tiles BF16 y una truncación de decaimiento BF16 en la actualización recurrente de estado del Gated DeltaNet. Con ello, la divergencia entre decode y prefill queda estable (KL 0,005–0,009) hasta 8.192 tokens, frente a la build anterior, que crecía hasta 0,061.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + atención completa con compuertas; 32 capas; cabeza MTP de 1 capa |
| Parametros totales | ~9.000 millones (modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BFP4 empaquetado (proyecciones) + BF16 (resto); conversión en tiempo de carga |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | No se distribuyen pesos: el paquete referencia el checkpoint Qwen/Qwen3.5-9B (safetensors) y lo convierte a tensores de dispositivo BFP4/BF16 (~10 GB) |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-9B es un transformer híbrido que combina capas de Gated DeltaNet (atención lineal recurrente) con capas de atención completa con compuertas, 32 capas en total y una cabeza de predicción multi-token (MTP) de una capa. El paquete de Lottolabs no reentrena el modelo: parte del checkpoint oficial (revisión c202236235762e1c871ad0ccb60c8ee5ba337b9a) y lo carga mediante un runtime de tt-metal (fork lottolabs/qwen3.5-9b-bfp4-p150) que convierte las proyecciones a BFP4 empaquetado manteniendo BF16 en las demás, e implementa kernels fusionados de Gated DeltaNet y SwiGLU, normas fragmentadas (sharded norms), decodificación trazada (traced decode) y decodificación especulativa MTP-1.

Los datos de entrenamiento del modelo base no se detallan en la información proporcionada (el modelo card del paquete no los incluye). Sí hay un detalle técnico relevante del runtime: se ha corregido un sesgo de redondeo BF16 en la suma de tiles en Blackhole y la truncación de decaimiento BF16 en la actualización de estado recurrente de Gated DeltaNet (fichero `recurrent_gated_delta_rule.cpp`, compartido por las rutas M=1 y M=2 de verificación MTP). La decodificación se mantiene alineada con prefill hasta 8.192 tokens: KL(decode || prefill) estable en 0,005–0,009 y 95,3–98,8% de coincidencia top-1, frente a 0,006→0,061 y normas de estado crecientes en la build previa. Coste medido: +2,8% de tiempo por ciclo de decode (24,33→25,00 ms/ciclo) y throughput de 66,5 frente a 68,4 tok/s (−2,7%), con aceptación MTP de 0,662 frente a 0,663.

## Capacidades
- Generación de texto conversacional (chat single-user).
- Razonamiento: el modo thinking está activado por defecto; la salida de razonamiento se separa en el campo `reasoning` (o `reasoning_content` en vLLM < 0.11.1) mediante `--reasoning_parser qwen3`. Se desactiva por petición con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling / function calling: habilitado con `--tool-call-parser qwen3_coder`; devuelve `tool_calls` y `finish_reason: tool_calls`.
- Completions y chat completions mediante la API OpenAI-compatible (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) en el puerto 20000 (o el siguiente libre).
- Decodificación especulativa MTP-1: la cabeza MTP propone un token por paso para una única petición greedy.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modelo constreñido a texto; no se anuncian capacidades de visión ni audio en esta build.

## Casos de uso
- Chat single-user de texto plano sobre un P150: es el caso de uso directamente soportado (una secuencia concurrente, hasta 8.192 tokens de contexto). Adecuado para equipos con un único dispositivo que quieren un asistente local sin GPU propietaria.
- Razonamiento paso a paso con traza separada: para peticiones de análisis o resolución de problemas que requieran cadena de pensamiento inspeccionable, el campo `reasoning` permite separar traza y respuesta final.
- Integración con herramientas mediante function calling: solicitudes con parámetro `tools` que devuelven `tool_calls` y `finish_reason: tool_calls`, útiles para agentes sencillos y pipelines de automatización que encajan en menos de 8.192 tokens.
- Evaluación comparativa de hardware: el paquete publica cifras de TTFT y tok/s (71,4 tok/s de decode a ISL 5; 70,6 tok/s a ISL 481), lo que permite comparar la plataforma Blackhole frente a GPU con un modelo Qwen3.5-9B estándar.
- Inferencia local con requisitos de memoria conocidos: se precisa ~19,3 GB en caché de Hugging Face para el checkpoint base, 32 GB de RAM de sistema y ~10 GB para los tensores convertidos y caché de kernels, lo que hace viable su despliegue en un servidor con P150.
- Automatización llamada desde Python/CI: el servidor expone la API de OpenAI, por lo que se integra con cualquier cliente `openai` en scripts de evaluación o de resumen de textos, siempre que las cargas no superen 8.192 tokens y no se necesite concurrencia superior a 1.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Concurrencia | N | TTFT (ms) | prefill tok/s/u | decode tok/s/u | E2EL (s) |
|---|---|---|---|---|---|---|---|---|
| mtp | 5 | 512 | 1 | 5 | 189 | no disponible | 71,4 | 7,34 |
| mtp | 21 | 512 | 1 | 5 | 178 | no disponible | 71,3 | 7,35 |
| mtp | 481 | 512 | 1 | 5 | 911 | 528 | 70,6 | 8,15 |

Medido por el release con `/v1/completions` en streaming, temperatura 0, 512 tokens generados, un calentamiento y 5 peticiones medidas por prompt (medianas). Los valores de decode son (completion_tokens - 1) / (último - primer timestamp de texto), excluyendo TTFT; prefill tok/s/u = ISL / TTFT. Añadido del release: en localMaxxing canonical run (reasoning-v1, 254 tokens de prompt / 512 de salida) se midió 76,15 tok/s de decode, TTFT 209 ms y aceptación MTP del 83%. Nota del autor: estas cifras proceden de la release anterior al parche de deriva y en esta build se espera un ~2,8% inferior por ciclo de decode. No se aportan resultados de benchmarks estándar del tipo MMLU, HumanEval o GSM8K en la información proporcionada.

## Requisitos tecnicos y despliegue
- Hardware objetivo: Tenstorrent Blackhole p150 (malla P150), un dispositivo con 1 secuencia concurrente como máximo.
- Memoria: ~19,3 GB en la caché de Hugging Face para el checkpoint Qwen/Qwen3.5-9B, ~32 GB de RAM de sistema para cargarlo y ~10 GB adicionales para los tensores convertidos BFP4/BF16 y la caché de kernels generada en el primer arranque.
- Software: Tenstorrent CLI (`tt`), Docker y ~10 GB para la caché de kernels; opcionalmente, `tt-model` directamente.
- Arranque: `tt serve Lottolabs/Qwen3.5-9B-TT-BFP4-P150-tt-model`, que descarga la imagen Docker y los pesos Qwen/Qwen3.5-9B y expone un servidor OpenAI-compatible en el puerto 20000 (o el siguiente libre).
- El primer arranque compila kernels para el dispositivo, lo que tarda varios minutos; el servidor está listo cuando loguea "Application startup complete".
- No aplica vLLM en GPU como en los modelos estándar: esta build usa el fork de vLLM junto con tt-metal de Lottolabs, aunque la interfaz HTTP es la de vLLM/OpenAI.
- Latencia y throughput: TTFT 178–911 ms según ISL (5–481) y decode ~70–71 tok/s/u con MTP-1 (cifras del release anterior al parche).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| Lottolabs/Qwen3.5-9B-TT-BFP4-P150-tt-model | ~9.000 M (BFP4/BF16) | 8.192 | Tenstorrent p150 (1 seq) | apache-2.0 | Paquete optimizado con runtime tt-metal y MTP-1; el modelo base es Qwen/Qwen3.5-9B |
| Qwen/Qwen3.5-9B | ~9.000 M | no disponible | GPU compatible con vLLM/safetensors | apache-2.0 | Checkpoint oficial, sin optimizaciones de Tenstorrent |
| Lottolabs/Qwen3.5-9B-TT-BFP4-P150 | ~9.000 M (BFP4/BF16) | 8.192 | Tenstorrent p150 | apache-2.0 | Release anterior al parche de deriva en decode largo |

La comparación con otros modelos de 9B no pertenecientes a Qwen no se incluye por no disponer de datos de los mismos en la información proporcionada.

## Limitaciones y advertencias
- Es un paquete comunitario de Lottolabs, no un lanzamiento oficial de Qwen ni de Tenstorrent; el soporte recae en el mantenedor de la release.
- El paquete no contiene pesos: el rendimiento depende del checkpoint Qwen/Qwen3.5-9B y de su descarga, de la versión del runtime tt-metal y de la compilación de kernels.
- El contexto está limitado a 8.192 tokens (frente a otros despliegues del mismo modelo base) y la concurrencia a una sola secuencia en una p150.
- El parche de deriva cambia las salidas generadas respecto a la release anterior, incluso a temperatura 0 (greedy), y reduce el rendimiento ~2,8% por ciclo de decode.
- El paquete no declara qué idiomas soporta ni métricas de sesgo; la calidad multilingüe del modelo base no es verificable desde esta ficha.
- Riesgo de alucinación del modelo base: no se aportan evaluaciones automáticas en esta información.
- El primer arranque requiere compilar kernels y puede tardar varios minutos; el tiempo de puesta en marcha no se detalla más allá de esa indicación.
- Licencia apache-2.0 del paquete; se recomienda revisar la licencia del checkpoint base antes de uso comercial, aunque el campo `license` del modelo base apunta a la misma licencia.
- No se ofrecen garantías de latencia estable bajo carga concurrente superior a 1 ni soporte de batch.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lottolabs/Qwen3.5-9B-TT-BFP4-P150-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Release de referencia: https://huggingface.co/Lottolabs/Qwen3.5-9B-TT-BFP4-P150
- Manifest de bundles: https://github.com/LottoLottoLotto/tt-model-bundles
- Fork de tt-metal: https://github.com/LottoLottoLotto/tt-metal/tree/lottolabs/qwen3.5-9b-bfp4-p150
- Fork de vLLM: https://github.com/LottoLottoLotto/vllm/tree/lottolabs/qwen3.5-9b-bfp4-p150
- Plugins de modelos: https://github.com/LottoLottoLotto/tt-model-plugins/tree/lottolabs/qwen3.5-9b-bfp4-p150
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos del CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
