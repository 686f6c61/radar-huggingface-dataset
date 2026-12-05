# caiovicentino1/Eikos-27B-FP8

## Resumen

Eikos-27B-FP8 es la versión cuantizada en FP8 de Eikos-27B, un modelo de 27.781 millones de parámetros desarrollado por el usuario caiovicentino1 y orientado a la toma de decisiones tipadas: respuestas sí/no, elección entre N opciones y puntuaciones ordinales sobre un estado dado, devolviendo una probabilidad calibrada para cada opción en un único forward pass. No es un modelo generativo de propósito general al uso, sino un modelo de clasificación y decisión con cabecera de lectura por letras, pensado para entornos de finanzas, trading y reglas de negocio.

La arquitectura subyacente es híbrida, basada en Gated DeltaNet según la model card, con una torre de visión que permite procesar imágenes además de texto. La cuantización se realizó con llm-compressor en formato `FP8_DYNAMIC` (pesos FP8 por canal, activaciones FP8 dinámicas por token) bajo el ecosistema compressed-tensors, manteniendo en mayor precisión la torre de visión, los pesos MTP, los embeddings y el LM head. El resultado reduce el peso de 55,6 GB a 31,2 GB con una degradación mínima respecto al modelo bf16.

Su relevancia actual radica en que demuestra que una cuantización FP8 agresiva puede preservar la calibración probabilística (ECE de 0,042 frente a 0,043 en bf16) y el 98,8% de las respuestas idénticas, algo crítico cuando el modelo se usa para decisiones con umbrales de confianza. Está publicado con licencia MIT y requiere vLLM 0.30.0 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida con Gated DeltaNet (según model card), transformer con torre de visión |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona soporte de contexto largo y prefix cache híbrida, sin cifra concreta) |
| Tipos de cuantización | FP8 dinámico (pesos por canal, activaciones por token); torre de visión, MTP, embeddings y LM head en mayor precisión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

El modelo parte de Eikos-27B, cuya arquitectura es híbrida e incorpora capas Gated DeltaNet junto con mecanismos de atención, además de pesos MTP (multi-token prediction) y una torre de visión en bf16. La model card de esta build no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información se remite a la ficha del modelo base. La innovación técnica diferencial es el mecanismo de decisión tipada: el modelo no genera texto libre, sino que lee una letra asociada a cada opción y emite una distribución de probabilidad calibrada sobre las alternativas, con un fichero de calibración externo (`calib.json`, temperatura T = 1) compartido con la versión bf16.

La cuantización se realizó con llm-compressor usando el esquema `FP8_DYNAMIC` sin datos de calibración, lo que simplifica la reproducibilidad. La validación se hizo sobre 7.371 ítems de 7 suites nunca vistas en entrenamiento, con vLLM 0.30, batching y prefix cache activados, y una puerta de release fijada de antemano: precisión dentro de 1 punto de bf16, ECE dentro de 0,01 y al menos 97% de respuestas sin cambios.

## Capacidades

- Toma de decisiones tipadas: preguntas sí/no, elección entre N opciones y puntuaciones ordinales con probabilidad calibrada por opción.
- Lectura de imágenes: la torre de visión en bf16 permite responder preguntas sobre capturas de pantalla, documentos e imágenes (MME, MMStar, SEED-Bench-2-Plus, ScreenSpot).
- Razonamiento sobre reglas de negocio y reglas de trading, incluyendo reglas compuestas y libros de reglas nuevos.
- Clasificación de texto y recuperación: tareas de clasificación y retrieval con corrección de azar.
- Juicio de trayectorias de agentes web: evalúa si un agente completó su tarea (AgentRewardBench).
- Capacidades de lenguaje: el modelo obtiene 63,3 en el área de Language del Decision Index, por delante de Jev.
- Soporte de contexto largo con prefix cache híbrida en vLLM.
- API HTTP y sesiones de agente mediante `serve.py`, con envío de imágenes en el campo `images`.
- No se documenta soporte explícito de tool calling ni de modo thinking.

## Casos de uso

- Evaluación de reglas de trading: dado un estado de mercado y un conjunto de reglas, el modelo decide qué regla aplica y con qué confianza, permitiendo umbrales de actuación automática o revisión humana según la probabilidad emitida.
- Motor de decisión en backtesting financiero: integrado en pipelines que evalúan miles de estados históricos, su formato de respuesta tipada y su calibración facilitan la comparación con etiquetas reales y el cálculo de métricas de riesgo.
- Clasificación documental financiera: sobre contratos o informes (CUAD, FinQA), el modelo responde preguntas tipadas extrayendo la opción correcta con probabilidad asociada, útil para triaje y extracción estructurada.
- Juicio automático de agentes web: en pipelines de evaluación de agentes, el modelo actúa como juez que determina si una trayectoria completó la tarea, con precisión del 78,9% y F1 de 76,1 en AgentRewardBench.
- Análisis de capturas de pantalla e interfaces: gracias a la torre de visión, puede localizar elementos y responder preguntas sí/no sobre pantallas (ScreenSpot-v2, ScreenSpot-Pro), útil en automatización de QA visual.
- Sistemas de decisión con abstención: el 44,2% de los ítems reciben una decisión con confianza ≥0,90 y solo el 2,6% de esas son erróneas, lo que permite diseñar flujos que solo actúan cuando la confianza supera un umbral.
- Moderación y cumplimiento normativo: clasificación de casos contra libros de reglas con alta exactitud en reglas vistas (85,6%) y no vistas (86,9%), adecuado para motores de compliance.

## Benchmarks y rendimiento

Validación frente a bf16 sobre 7.371 ítems (7 suites no vistas en entrenamiento, vLLM 0.30 con batching y prefix cache):

| Métrica | Eikos-27B (bf16) | Eikos-27B-FP8 |
|---|---|---|
| Tamaño | 55,6 GB | 31,2 GB |
| JevBench público — original / hard | 100,0 / 82,0 | 100,0 / 83,8 |
| DecisionBench — medium / hard | 89,1 / 78,2 | 88,7 / 78,8 |
| Batería general (9 tareas) | 82,6 | 82,8 |
| Finanzas (CUAD, sentimiento, juez FinQA) | 85,4 | 85,3 |
| Reglas de trading — vistas / no vistas | 85,4 / 87,4 | 85,6 / 86,9 |
| Reglas composicionales — mismo tipo / nuevo dominio / libros | 95,6 / 94,3 / 95,3 | 95,6 / 94,7 / 95,0 |
| ECE (menor es mejor) | 0,043 | 0,042 |
| Confianza ≥0,90: decide / error | 44,1% / 2,5% | 44,2% / 2,6% |
| Misma respuesta que bf16 (todas / confiadas ≥0,9) | — | 98,8% / 100,0% |

Decision Index 0.2.1 (38 benchmarks, corregidos por azar, 0 = aleatorio, 100 = perfecto):

| | Índice | Conocimiento y razonamiento | Lenguaje | Recuperación y clasificación | Herramientas y automatización | Artes y gusto humano |
|---|---|---|---|---|---|---|
| Jev | 57,89 | 51,3 | 62,0 | 55,4 | 75,1 | 37,7 |
| Eikos-27B-FP8 | 55,46 | 39,9 | 63,3 | 55,9 | 74,4 | 39,8 |

AgentRewardBench (split de test, 1.106 trayectorias, scorer oficial):

| Juez | Precisión | Recall | F1 |
|---|---|---|---|
| Eikos-27B-FP8 | 78,9 | 73,6 | 76,1 |
| Jev (mismos inputs vía API) | 75,7 | 65,4 | 70,2 |
| GPT-4o, Axtree (mejor juez LLM publicado) | 69,8 | 83,1 | 75,9 |

Resultados de visión (300 ítems por conjunto, zero-shot):

| Conjunto | Eikos-27B (bf16) | Eikos-27B-FP8 |
|---|---|---|
| MME (sí/no) | 89,0% | 90,0% |
| MMStar | 70,7% | 70,7% |
| SEED-Bench-2-Plus | 74,0% | 74,3% |
| ScreenSpot-v2, sin marcas | 70,7% | 71,3% |
| ScreenSpot-v2, rejilla 4×4 | 61,0% | 60,0% |
| ScreenSpot-Pro, sin marcas | 66,0% | 65,7% |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 31,2 GB, por lo que se necesita al menos 32 GB de VRAM solo para pesos; con overhead de vLLM, KV cache y activaciones conviene contar con 40-48 GB para contexto largo.
- GPU recomendadas: RTX PRO 6000 (usada en la validación, con mediana de 124 ms por petición), A100 80 GB, H100 80 GB, L40S 48 GB.
- GPU de consumo: una RTX 4090 de 24 GB no cabe con los pesos completos en FP8; sería necesaria una cuantización adicional (no publicada) o descarga a CPU.
- Despliegue: vLLM ≥ 0.30.0 es obligatorio; versiones anteriores devuelven respuestas incorrectas al batchear varias peticiones largas sobre esta arquitectura híbrida. Se proporciona `serve_vllm.sh` para el motor y `serve.py` para la API HTTP en el puerto 8000.
- Throughput: en la ejecución del Decision Index, 151.476 peticiones en una RTX PRO 6000, una a una, con mediana de 124 ms por petición y ninguna rechazada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice de decisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eikos-27B-FP8 | 27,8B | no disponible | 55,46 | MIT | Hugging Face |
| Eikos-27B (bf16) | 27,8B | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| Jev | no disponible | no disponible | 57,89 | no disponible | API |
| Surogate Rune 26B-A4B v3 | 26B (MoE, 4B activos) | no disponible | 57,44 | no disponible | no disponible |

Eikos-27B-FP8 se sitúa 2,43 puntos por debajo de Jev en el índice global, con ventaja en Lenguaje, Recuperación y Clasificación y Artes, y desventaja clara en Conocimiento y Razonamiento (39,9 frente a 51,3). En AgentRewardBench supera a Jev y a GPT-4o en F1. En el tablero del 27 de septiembre de 2026 ocuparía la quinta posición entre modelos abiertos.

## Limitaciones y advertencias

- El modelo es un clasificador de decisiones tipadas, no un generador de texto libre; no debe usarse para conversación abierta ni generación de código.
- Brecha notable en conocimiento y razonamiento frente a Jev (GPQA Diamond, MMLU-Pro, BBH), lo que limita su uso en tareas que requieran conocimiento factual amplio.
- Solo el 44,2% de los ítems recibe una decisión con confianza ≥0,90; el resto queda por debajo del umbral y requiere revisión humana o abstención.
- En imágenes, el modelo bf16 solo alcanza confianza ≥0,90 en el 25% de los ítems evaluados; la fiabilidad visual es menor que la textual.
- Dependencia estricta de vLLM ≥ 0.30.0: versiones anteriores producen respuestas erróneas con batching de peticiones largas en esta arquitectura híbrida.
- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados; no hay información sobre evaluación de sesgos.
- Riesgo de alucinación no cuantificado en la información disponible; la calibración mitiga pero no elimina decisiones erróneas con alta confianza.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte documentado.
- El modelo base Eikos-27B y esta build comparten formato de prompt y calibración; cambiar la temperatura de calibración invalida las probabilidades emitidas.
- No se documenta soporte de tool calling ni de modo thinking, lo que limita su integración en pipelines de agentes que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caiovicentino1/Eikos-27B-FP8
- Modelo base: https://huggingface.co/caiovicentino1/Eikos-27B
- Dataset de resultados del Decision Index: https://huggingface.co/datasets/caiovicentino1/Eikos-27B-FP8-decision-index
- Dataset de resultados de AgentRewardBench: https://huggingface.co/datasets/caiovicentino1/Eikos-27B-FP8-AgentRewardBench
- Space del Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Pull request del Decision Index: https://github.com/apolinario/decision-index/pull/19
- AgentRewardBench: https://huggingface.co/datasets/McGill-NLP/agent-reward-bench
- Issue de AgentRewardBench: https://github.com/McGill-NLP/agent-reward-bench/issues/12
- Jevals: https://jevals.com
