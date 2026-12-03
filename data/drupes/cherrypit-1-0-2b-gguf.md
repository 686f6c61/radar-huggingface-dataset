# DRUPEs/CherryPit-1.0-2B-GGUF

## Resumen

CherryPit-1.0-2B es un modelo de lenguaje causal de aproximadamente 2.000 millones de parámetros desarrollado por DRUPEs (Dense Representation & Unified Parameter Encoding Systems) a partir del modelo base openbmb/MiniCPM5-2B. Se distribuye principalmente en formato GGUF cuantizado para su uso en llama.cpp, Ollama y LM Studio, y está orientado a razonamiento, matemáticas y generación de código en dispositivos de consumo. Su propuesta central es el razonamiento con presupuesto fijo: el modelo razona dentro de un límite de 8.192 tokens de "thinking" antes de responder, lo que le permite abordar problemas de competición matemática y de programación sin agotar la ventana de generación.

La arquitectura es un transformer estándar de tipo Llama, con 128K tokens de contexto (131.072) y licencia Apache 2.0. El modelo se entrenó con aprendizaje por refuerzo bajo un presupuesto de razonamiento fijo, entrenamiento en escalera sobre problemas difíciles (retirando pistas progresivamente) y un mecanismo para comprometerse con la respuesta una vez encontrada. Está disponible tanto en pesos bf16 (safetensors) como en 15 cuantizaciones GGUF, desde F16 hasta IQ2_M.

Su relevancia actual radica en que ofrece capacidades de razonamiento y código competitivas para su tamaño (47,5 en AIME 2025, 46,3 en LiveCodeBench v6 con thinking) en un paquete de 1,56 GB en Q4_K_M, lo que lo hace desplegable en GPUs de consumo y en entornos de borde. No obstante, es un modelo de 2B con las limitaciones inherentes a esa escala, y sus comparaciones directas con el modelo base son aproximadas según el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer estándar tipo Llama (causal LM) |
| Parámetros totales | 2.516.756.480 (~2B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantización | F16, Q8_0, Q6_K_L, Q6_K, Q5_K_M, Q4_K_L, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q2_K_L, Q3_K_M, IQ3_M, IQ3_XS, IQ2_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); safetensors bf16 en DRUPEs/CherryPit-1.0-2B |

## Arquitectura y entrenamiento

CherryPit-1.0-2B emplea una arquitectura transformer estándar de tipo Llama, con la misma arquitectura, tamaño y velocidad que MiniCPM5-2B según el autor. El entrenamiento se articula en torno a cuatro ejes: razonamiento con presupuesto fijo mediante aprendizaje por refuerzo, de modo que el modelo llega a una respuesta dentro de 8.192 tokens en lugar de agotar el espacio disponible; entrenamiento en escalera sobre problemas difíciles, donde el modelo parte de pistas extraídas de sus propias soluciones largas correctas y estas se retiran paso a paso hasta que resuelve el problema por sí solo (en matemáticas y código); un mecanismo de compromiso con la respuesta una vez encontrada, para evitar razonamiento superfluo; y entrenamiento específico en aplicaciones web, escribiendo componentes React que pasan un conjunto de tests dado (procedente de la vista previa de WebDev).

No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. Tampoco se detalla si hubo RLHF o DPO más allá del aprendizaje por refuerzo mencionado para el presupuesto de razonamiento. Las cuantizaciones GGUF utilizan una importance matrix calculada a contexto de 4K sobre las propias trazas de razonamiento largas del modelo, junto con chat general y código, lo que según el autor preserva mejor la calidad en modo thinking que una calibración basada en respuestas cortas (Q4_K_M: 41,1 frente a 36,0 en LiveCodeBench con thinking). Los archivos con sufijo `_L` mantienen el embedding de tokens y la capa de salida en Q8_0.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático de competición: resuelve problemas de AIME, HMMT y AMC con presupuesto de thinking de 8K tokens.
- Generación de código: LiveCodeBench v6, HumanEval+ y MBPP+ en modo sin thinking y con thinking.
- Desarrollo web: generación de componentes React que pasan tests (WebApp1K-React, FullStack Bench en su porción web).
- Seguimiento de instrucciones estricto (IFEval).
- Tool calling / function calling soportado mediante la plantilla de chat integrada.
- Modo thinking activable y desactivable: la plantilla de chat arranca en modo thinking; se puede desactivar con `--chat-template-kwargs '{"enable_thinking":false}'` en llama.cpp o con el toggle de razonamiento en otras aplicaciones.
- Capacidad de comprometerse con una respuesta una vez encontrada, sin prolongar el razonamiento.
- Sin capacidades de visión, audio ni otros idiomas distintos del inglés según la información disponible.
- Compatible con endpoints OpenAI a través de llama-server.

## Casos de uso

- Resolución de problemas matemáticos de competición en local: con modo thinking y 8K tokens de presupuesto, el modelo alcanza 47,5 en AIME 2025 y 88,1 en AMC 2023, adecuado para herramientas de práctica o verificación de soluciones en un portátil con GPU de consumo.
- Asistente de código en el editor: integrable vía llama.cpp u Ollama con 1,56 GB en Q4_K_M, permite autocompletado y generación de funciones con tool calling en flujos de desarrollo sin conexión a la nube.
- Generación de componentes React a partir de tests: el modelo se entrenó específicamente para escribir componentes React que pasan un conjunto de tests dado (79,9 en WebApp1K-React), útil para prototipado rápido de interfaces.
- Automatización de tareas de razonamiento multi-paso en el borde: su tamaño reducido y su contexto de 128K permiten procesar documentos largos y cadenas de razonamiento en dispositivos con recursos limitados.
- Evaluación y filtrado de código en pipelines de CI: puede generar y verificar soluciones (MBPP+ 67,2, HumanEval+ 82,9) como paso previo a revisión humana, con la advertencia de que es un modelo de 2B y puede equivocarse con confianza.
- Chat de soporte técnico en inglés con respuestas directas: desactivando el modo thinking se obtienen respuestas cortas y rápidas, adecuadas para asistentes conversacionales de baja latencia en local.
- Despliegue en entornos air-gapped: al ser Apache 2.0 y ejecutable con llama.cpp/Ollama sin dependencias externas, encaja en escenarios con requisitos de privacidad donde no se puede usar un servicio en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor. Las puntuaciones de CherryPit se ejecutaron con pesos bf16 en vLLM; "thinking, 8K" indica hasta 8.192 tokens de razonamiento antes de responder; "–" indica no medido. Las puntuaciones de MiniCPM5-2B provienen de una ejecución anterior separada con thinking desactivado, por lo que las diferencias son aproximadas.

| Benchmark | Configuración | MiniCPM5-2B | CherryPit-1.0 | Δ |
|---|---|---:|---:|---:|
| AIME 2025 | thinking, 8K, media de 4 | – | 47,5 | – |
| AIME 2026 | thinking, 8K, media de 4 | – | 56,7 | – |
| HMMT Feb 2025 | thinking, 8K, media de 4 | – | 29,2 | – |
| HMMT Feb 2026 | thinking, 8K, media de 4 | – | 27,3 | – |
| AMC 2023 | thinking, 8K, media de 4 | – | 88,1 | – |
| MATH-500 | sin thinking, greedy | 79,4 | 87,8 | +8,4 |
| LiveCodeBench v6 | thinking, 8K | – | 46,3 | – |
| LiveCodeBench v6 (difíciles) | thinking, 8K, sonda de 80 problemas | – | 24,2 | – |
| LiveCodeBench v6 | sin thinking, media de 4 | 30,4 | 31,0 | +0,6 |
| HumanEval+ | sin thinking, greedy | 85,4 | 82,9 | −2,5 |
| MBPP+ | sin thinking, greedy | 61,9 | 67,2 | +5,3 |
| WebApp1K-React | sin thinking, 1.000 tareas | – | 79,9 | – |
| FullStack Bench (porción web) | sin thinking, 98 ítems x5 | – | 46,6 | – |
| IFEval | strict, a nivel de prompt | – | 83,2 | – |

Agregado sobre los 163 problemas de competición: 51,7. En LiveCodeBench con thinking consume 6.176 tokens por problema de media.

Efecto de la cuantización Q4_K_M (archivo desempaquetado de nuevo a bf16 y reejecutado en el mismo harness):

| Benchmark | bf16 | Q4_K_M | Δ |
|---|---:|---:|---:|
| LiveCodeBench v6, thinking 8K | 46,3 | 41,1 | −5,2 |
| LiveCodeBench v6, sin thinking | 31,0 | 29,6 | −1,4 |
| HumanEval+ | 82,9 | 84,8 | +1,9 |
| MBPP+ | 67,2 | 63,8 | −3,4 |
| MATH-500 | 87,8 | 84,8 | −3,0 |
| IFEval | 83,2 | 81,9 | −1,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,56 GB en Q4_K_M, 1,81 GB en Q5_K_M, 2,07 GB en Q6_K, 2,68 GB en Q8_0 y 5,04 GB en F16, más el espacio para el contexto KV.
- GPU recomendadas: cualquier GPU de consumo con al menos 2-3 GB de VRAM libre para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son opciones válidas, aunque para un modelo de 2B las GPU de gama media son suficientes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs discretas modernas e incluso en iGPUs con suficiente memoria compartida; el autor recomienda evitar los archivos Q2.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con endpoint compatible con OpenAI), Ollama (`ollama run hf.co/DRUPEs/CherryPit-1.0-2B-GGUF:Q4_K_M`), LM Studio (búsqueda en la pestaña Discover), y vLLM para pesos bf16.
- Muestreo recomendado: temperature 1.0, top_p 0.95.
- Latencia y throughput: no se proporcionan cifras concretas en la información disponible; el autor indica que la velocidad es la misma que la de MiniCPM5-2B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CherryPit-1.0-2B | ~2B | 128K | Apache 2.0 | GGUF, safetensors | Razonamiento con presupuesto fijo de 8K; MATH-500 87,8; LiveCodeBench v6 46,3 (thinking) |
| MiniCPM5-2B (base) | ~2B | No disponible en la información | No disponible en la información | No disponible en la información | MATH-500 79,4; HumanEval+ 85,4; MBPP+ 61,9; LiveCodeBench v6 30,4 (sin thinking) |
| Alternativas de ~2B con soporte de código y razonamiento | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada para establecer una comparación con otros modelos de la misma categoría |

La única comparación directa con datos es frente a su modelo base MiniCPM5-2B, con las salvedades que el propio autor señala sobre la diferencia de configuración entre ejecuciones.

## Limitaciones y advertencias

- Es un modelo de 2B: puede equivocarse con confianza, por lo que conviene verificar las respuestas que importen.
- HumanEval+ queda ligeramente por debajo de MiniCPM5-2B (82,9 frente a 85,4).
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La cuantización Q4_K_M degrada especialmente el modo thinking en código (LiveCodeBench v6 cae de 46,3 a 41,1); el autor recomienda Q5_K_M o superior si hay memoria disponible.
- Las comparaciones con MiniCPM5-2B son aproximadas porque las puntuaciones del modelo base provienen de una ejecución separada con thinking desactivado y, en LiveCodeBench, de una media de 8 muestras en lugar de 4.
- El modo thinking consume muchos tokens (6.176 de media por problema en LiveCodeBench con thinking), lo que afecta a la latencia y al coste en producción.
- Los archivos Q2 están desaconsejados por el propio autor.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DRUPEs/CherryPit-1.0-2B-GGUF
- Pesos completos bf16 (safetensors): https://huggingface.co/DRUPEs/CherryPit-1.0-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
