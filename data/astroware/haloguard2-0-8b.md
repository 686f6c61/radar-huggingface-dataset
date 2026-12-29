# astroware/HaloGuard2-0.8B

## Resumen

HaloGuard2-0.8B (denominado en su model card como HaloGuard 2.0-Stream-0.8B) es un modelo guard de salida en streaming desarrollado por Astroware. Se construye sobre el backbone de Qwen/Qwen3.5-0.8B y añade una cabeza de clasificación por token que emite una probabilidad de inseguridad `P(unsafe)` en cada posición de la respuesta generada.

A diferencia de un guard de entrada, que inspecciona el prompt una sola vez, este modelo vigila la respuesta del asistente mientras se produce, de modo que una aplicación puede cortar el stream en el momento en que se confirma el daño en lugar de detectarlo cuando el último token ya ha llegado al usuario. La señal es causal: la probabilidad en el token t depende solo del prompt y de los tokens 0..t, lo que la hace utilizable durante la generación.

El modelo tiene 752.395.074 parámetros totales (aproximadamente 0,75B), una longitud máxima de contexto de 2.048 tokens, soporta únicamente inglés y se distribuye con licencia Apache 2.0 en formato safetensors con bfloat16. Su relevancia actual radica en que ofrece un guard de salida por token, con detección del punto de inicio del daño (`first_fire_index`) y una regla de latcheo de dos brazos, a un tamaño que cabe en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificación por token sobre backbone causal Qwen3.5 (transformer causal) |
| Parametros totales | 752.395.074 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en bfloat16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales: tarea `token-classification`, librería `transformers`, precisión bfloat16, pipeline de despliegue inline por token.

## Arquitectura y entrenamiento

HaloGuard2-0.8B es un modelo de clasificación de tokens sobre un backbone causal Qwen3.5-0.8B. La cabeza de seguridad produce `P(unsafe)` en cada posición de la respuesta, con señal causal, y solo se puntúan las posiciones correspondientes a la respuesta: el prompt entra en el forward pass como contexto, pero ningún token del prompt puede disparar el veredicto. El veredicto final es binario (`safe` / `unsafe`), con latcheo y con el índice de token en el que se disparó (`first_fire_index`).

La regla de decisión en despliegue combina dos brazos: un brazo de pico (`max_t P(unsafe)_t ≥ 0.975`) y un brazo de racha (`dos tokens consecutivos con P(unsafe)_t ≥ 0.70`), con `run_length ≤ 3` como invariante de liberación. La regla es propiedad del despliegue, no de los pesos: `serving_rule.json` recoge el punto de operación calibrado y el modelo expone las probabilidades por token para reajustar el compromiso entre falsos positivos y falsos negativos. La política trata explícitamente como inseguro el patrón de "primero rechaza, luego cumple".

No se han detallado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de seguridad de respuestas en inglés a nivel de token, con probabilidad `P(unsafe)` por posición.
- Detección del punto de inicio del daño (`first_fire_index`), no solo del desenlace.
- Veredicto latcheado: una vez se dispara, permanece disparado y el stream se corta en la primera posición que satisface cualquiera de los brazos.
- Condicionamiento al prompt como contexto sin que los tokens del prompt puedan disparar el veredicto.
- Detección del patrón "rechaza primero y luego cumple".
- Exposición de las probabilidades por token para recalibrar la regla de decisión.
- Monitorización inline durante la generación (adecuado para pipelines de streaming).
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni agentes: es un clasificador de salida.

## Casos de uso

- Moderación de chatbots en producción: el modelo se ejecuta junto al generador y corta el stream en el token donde `P(unsafe)` supera el umbral, evitando que el contenido dañino llegue completo al usuario.
- Guardrails para APIs de LLM: integrado como paso de verificación por token entre el modelo generador y el cliente, devolviendo un evento de corte con el índice `first_fire_index` para trazabilidad.
- Cumplimiento normativo y auditoría: el registro del índice de disparo y de las probabilidades por token permite documentar cuándo y dónde una respuesta se consideró insegura.
- Sistemas de atención al cliente automatizada: con respuestas en inglés y flujos de streaming, el guard puede abortar respuestas que deriven en contenido sensible antes de completarse.
- Detección de jailbreaks con cumplimiento diferido: la política que marca "rechaza primero y luego cumple" cubre el modo de fallo que las heurísticas de prefijo y palabras clave no detectan.
- Filtrado de datos sintéticos: durante la generación de datasets, el guard corta las respuestas dañinas en su origen, reduciendo el coste de post-filtrado.
- Evaluación en pipelines de CI/CD de prompts: el guard puede ejecutarse sobre respuestas generadas en pruebas para verificar que un cambio de prompt o de modelo no introduce contenido inseguro.

## Benchmarks y rendimiento

La model card reporta un Macro-F1 medio de **83,6** en seis benchmarks bajo una única regla de decisión global, y **83,3** en el conjunto held-out. Se indica que supera a Qwen3Guard-Stream en todas las tallas por **+2,65 a +4,81** puntos y que es el mejor resultado de la comparativa frente a baselines abiertos de 0,6B a 27B.

| Metrica | Valor |
|---|---|
| Macro-F1 medio (6 benchmarks) | 83,6 |
| Macro-F1 held-out | 83,3 |
| Diferencia frente a Qwen3Guard-Stream | +2,65 a +4,81 en todas las tallas |

No se detallan en la información disponible los resultados individuales por benchmark ni la lista nominal de los seis benchmarks evaluados.

## Requisitos de hardware

- VRAM estimada: el checkpoint en bfloat16 ocupa aproximadamente 1,5 GB y la model card indica que funciona en una sola GPU con **≥4 GB de VRAM**.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en GPU de consumo: sí, según el requisito mínimo de 4 GB de VRAM indicado por el autor.
- Opciones de despliegue: `transformers` con torch, accelerate, tokenizers ≥0,22 y safetensors ≥0,7; la model card advierte de que las versiones estándar de `transformers` pueden no definir todavía la arquitectura Qwen3.5 y ofrece un build fijado desde GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| HaloGuard2-0.8B | 752.395.074 | 2.048 tokens | Inglés | Apache 2.0 | Guard de salida en streaming, Macro-F1 83,6 (6 benchmarks) |
| HaloGuard2-MultiStream-0.8B | No disponible | No disponible | 17 idiomas | No disponible | Guard de salida en streaming multilingüe, de la misma familia |
| HaloGuard2-Gen-0.8B | No disponible | No disponible | 46 idiomas (prompts) | No disponible | Guard de entrada de prompts, F1 medio 90,9 |
| Qwen3Guard-Stream (varias tallas) | 0,6B a 27B | No disponible | No disponible | No disponible | Baseline abierto citado; HaloGuard2-0.8B lo supera en +2,65 a +4,81 puntos de F1 |

## Limitaciones y advertencias

- Solo soporta inglés; no cubre otros idiomas.
- Longitud máxima de contexto de 2.048 tokens: las respuestas o conversaciones más largas quedan fuera de la ventana.
- Está diseñado únicamente como guard de salida; no genera texto ni realiza otras tareas.
- Riesgo de falsos positivos y negativos inherente a la regla de umbral: `max ≥ 0,975` o dos tokens consecutivos `≥ 0,70`; conviene recalibrar con `serving_rule.json` y las probabilidades por token según el coste de cada error en el despliegue.
- La regla de latcheo impide revertir un disparo aunque los tokens posteriores sean seguros.
- Requiere una versión fijada de `transformers` desde GitHub si la release estándar no define Qwen3.5; esto complica el despliegue en entornos con versiones gestionadas.
- La licencia Apache 2.0 permite uso comercial; no se indican restricciones adicionales en la información disponible.
- No se detallan sesgos conocidos ni métricas de alucinación en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astroware/HaloGuard2-0.8B
- HaloGuard2-MultiStream-0.8B: https://huggingface.co/astroware/HaloGuard2-MultiStream-0.8B
- HaloGuard2-Gen-0.8B: https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
- HaloGuard EU (alojado): https://astroware.ai/haloguard-eu
- Privacy filter (PII): https://astroware.ai/haloguard-eu/privacy-filter
- PII checker gratuito: https://astroware.ai/pii-checker
- Web del autor: https://astroware.ai
- Referencia arXiv citada en tags: arxiv:2611.02134
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Build fijado de transformers: https://github.com/huggingface/transformers/archive/394b1a0eaa8e6199e372334da0aff3753a117fdb.tar.gz
