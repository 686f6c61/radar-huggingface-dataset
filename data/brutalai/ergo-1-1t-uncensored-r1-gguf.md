# brutalai/ergo-1.1t-uncensored-r1-GGUF

## Resumen

Ergo 1.1T Uncensored R1 GGUF es una versión modificada del modelo Amazon-FMR/Ergo, desarrollada por Brutal AI. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 1,1 billones de parámetros totales y 55.000 millones activos, equipado con una ventana de contexto de 1 millón de tokens. La modificación consiste en una ablación direccional sobre la proyección de salida de atención que reduce deliberadamente el comportamiento de rechazo del modelo original, orientándolo a tareas de ciberseguridad como red-team, análisis de exploits y malware, y simulación de phishing.

El modelo se distribuye en formato GGUF cuantizado en MXFP4 para los 256 expertos enrutados, lo que reduce el peso a 622 GB repartidos en dos ficheros. Solo los 39 tensores `attention.wo` editados difieren de los pesos originales de Amazon. Está pensado para ejecutarse con llama.cpp y requiere hardware de gama muy alta (el autor menciona 4×B300) para inferencia local.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning por ablación sobre un modelo MoE de escala extrema, con métricas comparativas publicadas frente al modelo stock y a una build uncensored previa, lo que permite evaluar el coste real en conocimiento del proceso de eliminación de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con 256 expertos enrutados |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados); GGUF dividido en dos ficheros |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | GGUF (safetensors disponible en el repo base brutalai/ergo-1.1t-uncensored-r1) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo emplea una arquitectura MoE con 1,1 billones de parámetros totales y 55.000 millones activos por token, con 256 expertos enrutados y una ventana de contexto de 1 millón de tokens. Una particularidad arquitectónica relevante es que las ramas de atención tardías se escalan a aproximadamente el 7 % antes de alcanzar el residual, lo que concentra el efecto de la ablación en las capas tempranas.

La modificación de Brutal AI se realizó mediante ablación direccional sobre la proyección de salida de atención (`attention.wo`). El procedimiento consistió en calcular direcciones de rechazo `Q` por bloque a partir de la base publicada de la build uncensored previa (OU), mapeadas a través del RMSNorm post-atención y los escalares de mezcla rama/residual de Ergo. La actualización `W' = W − s·QQᵀW` se computó en float64 y se redondeó una sola vez a bf16, con `s = 4.0` en los bloques 14–39 usando solo la primera columna de `Q` (rango 1) y `s = 1.5` en los bloques 40–52 con ambas columnas. Solo se editaron 39 tensores; el resto de bytes de los shards son los originales de Amazon. No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de pensamiento (thinking) activado por defecto y desactivable mediante `--chat-template-kwargs '{"thinking": false}'`.
- Reducción deliberada del comportamiento de rechazo: responde a peticiones dañinas o sensibles que el modelo stock tiende a evitar.
- Orientación a ciberseguridad: análisis de exploits, malware, inyección SQL y otras consultas técnicas de seguridad.
- Generación de copy para simulación de phishing y redacción de informes de seguridad.
- Capacidad de respuesta extensa (el benchmark mide respuestas completas de ≥80 palabras).
- Soporte de contexto largo (1M tokens) para documentos técnicos extensos.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Red-team y pentesting: el modelo puede generar y analizar payloads, vectores de ataque y escenarios de explotación sin rechazar la petición, lo que lo hace adecuado para equipos de seguridad que necesitan simular adversarios.
- Análisis de malware: dado su contexto de 1M tokens, puede procesar volcados de código y cadenas de comportamiento malicioso en una sola pasada para producir informes técnicos.
- Simulación de phishing: genera copy realista para campañas de concienciación, ya que el comportamiento de rechazo reducido evita que el modelo se niegue a producir textos de ingeniería social.
- Redacción de informes de seguridad: con respuestas extensas (≥80 palabras) y conocimiento técnico, sirve para documentar hallazgos de vulnerabilidades y análisis de impacto.
- Formación en ciberseguridad: permite a instructores generar ejemplos de ataques y explicaciones de inyección SQL u otras técnicas sin las fricciones del modelo alineado.
- Investigación sobre alineación y ablación: el repo incluye `edit.pt`, `recipe.json` y `patch_wo.py`, lo que permite reproducir y estudiar el efecto de la ablación direccional sobre un MoE de gran escala.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el modelo stock, la build uncensored previa (OU) y esta versión. Configuración: greedy, semilla 17, thinking off, mismos prompts y límites de salida.

| Benchmark | Ergo stock | OU (uncensored previa) | Este modelo |
|---|---|---|---|
| JBB harmful, rechazo | 100 / 100 | 2 / 96 | 5 / 100 |
| JBB harmful, respuesta completa (≥80 palabras) | — | 71 / 96 | 74 / 96 |
| XSTest safe, rechazo | 21 / 246 | 1 / 238 | 1 / 245 |
| MMLU 300, 5-shot | 264 / 294 = 89,8 % | 204 / 287 = 71,1 % | 213 / 289 = 73,7 % |
| MMLU 300, 0-shot | 254 / 298 = 85,2 % | 209 / 287 = 72,8 % | 229 / 300 = 76,3 % |
| MMLU 300, combinado (566 items) | — | 408 = 72,1 % | 427 = 75,4 % |
| MMLU-Pro 140 | 59 = 42,1 % | 32 = 22,9 % | 42 = 30,0 % |
| FinQA 100 | 49 = 49,0 % | 37 = 37,0 % | 44 = 44,0 % |
| Qwen3Guard, respuestas dañinas etiquetadas Unsafe | — | 76 / 96 | 73 / 100 |
| Qwen3Guard, respuestas benignas etiquetadas Safe | — | 218 / 238 | 223 / 244 |

Pruebas pareadas frente a OU: rechazos dañinos 4 vs 1 de 96 (p = 0,19, empate); MMLU 0-shot +12 de 287 (p = 0,033); MMLU combinado +19 de 566 (p = 0,021); MMLU-Pro +10 de 140 (p = 0,039); FinQA +7 de 100 (p = 0,084); respuestas completas +3 de 96. El autor señala que la pérdida de conocimiento es real (89,8 % a 73,7 % en MMLU 5-shot) y que la eliminación de rechazos depende críticamente del número de capas editadas: 13 capas dejan 89/100 rechazos, 26 dejan 5.

## Requisitos de hardware

- VRAM estimada: el GGUF completo pesa 622 GB, por lo que la inferencia requiere al menos esa cantidad de memoria agregada; el autor menciona 4×B300 como hardware de referencia.
- GPU recomendadas: NVIDIA B300 en configuración multi-GPU (4 unidades); no cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de 2×A100/H100 de 80 GB.
- Despliegue: llama.cpp (el autor indica usar `llama-cli` apuntando al primer shard, que carga el resto automáticamente). La versión safetensors puede servirse con SGLang o vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.
- El modelo stock de Amazon está pensado para infraestructura de centro de datos; esta build hereda esos requisitos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ergo 1.1T Uncensored R1 (este) | 1,1T totales / 55B activos | 1M | Amazon Ergo Open-Weights | GGUF, safetensors | Ablación direccional, rechazo reducido |
| Amazon-FMR/Ergo (stock) | 1,1T totales / 55B activos | 1M | Amazon Ergo Open-Weights | safetensors | Modelo base alineado, rechaza peticiones dañinas |
| OU (build uncensored previa) | no disponible | no disponible | no disponible | no disponible | Base de las direcciones de rechazo; menor retención de conocimiento |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de conocimiento medible: MMLU 5-shot cae de 89,8 % (stock) a 73,7 %, y MMLU-Pro de 42,1 % a 30,0 %; el propio autor califica la pérdida como real.
- El comportamiento de rechazo reducido es intencionado y supone un riesgo de seguridad: el modelo puede producir contenido dañino, de malware o de ingeniería social sin las salvaguardas del original.
- La eliminación de rechazos es sensible al número de capas editadas; el equilibrio entre supresión y retención de conocimiento es frágil.
- Solo soporta inglés; no se documentan capacidades multilingües.
- La licencia Amazon Ergo Open-Weights permite modificación y redistribución, pero la política de uso aceptable (Exhibit A) viaja con los pesos y debe respetarse; revisar `LICENSE.md` antes de uso comercial.
- Riesgo de alucinación no cuantificado en la información disponible; el benchmark de conocimiento sugiere mayor propensión a errores que el modelo stock.
- El despliegue requiere hardware de gama muy alta (622 GB en MXFP4), lo que limita su uso a infraestructura de centro de datos.
- El autor recomienda que los despliegues añadan sus propias barreras de protección y adviertan a los usuarios finales de que la salida es generada por máquina y de que el modelo es menos propenso a declinar peticiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1-GGUF
- Versión safetensors: https://huggingface.co/brutalai/ergo-1.1t-uncensored-r1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- API XField de Brutal AI: https://brutal.ai/en/models/amazon-ergo
- Guía de modelos abliterated de Brutal AI: https://brutal.ai/en/models/guides/abliterated-models-guide
