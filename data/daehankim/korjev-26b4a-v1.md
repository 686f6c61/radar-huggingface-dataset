# DaehanKim/korjev-26b4a-v1

## Resumen

korjev-26b4a-v1 es un modelo de decisión finita en coreano desarrollado por DaehanKim sobre la base de google/gemma-4-26B-A4B-it. No es un generador de texto conversacional al uso: su función es puntuar un conjunto cerrado de opciones (entre 2 y 26 alternativas) a través de la cabeza LM original y un softmax enmascarado sobre los tokens correspondientes a las letras A–Z, sin generar traza de razonamiento. El modelo está pensado para tareas de elección múltiple y toma de decisiones donde se requiere una respuesta cerrada y determinista.

La arquitectura subyacente es un transformer Mixture-of-Experts (MoE) con 25.805.936.206 parámetros totales y aproximadamente 3.800 millones de parámetros activos por token (de ahí el sufijo "4a" en el nombre). El repositorio contiene pesos FP8 W8A8 fusionados: el LoRA entrenado ya está integrado en el backbone, mientras que la cabeza LM, los embeddings, los routers y las capas de normalización conservan mayor precisión. El modelo se distribuye bajo licencia Apache 2.0 y soporta coreano e inglés.

Su relevancia radica en el enfoque: en lugar de generar una respuesta abierta, evalúa opciones cerradas con alta estabilidad de orden (order agreement) y un rendimiento medido en decisiones por segundo muy superior al de modelos densos de mayor tamaño. Según la model card, alcanza un 92,16 % de precisión en coreano y un 65,66 % en inglés (MMLU-Pro zero-shot), con un throughput de 195,3 decisiones/s y una latencia HTTP p50 de 633,5 ms en una RTX PRO 6000 Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), basado en Gemma 4 26B-A4B |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 3.800 millones (redondeado a "4a" en el nombre) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con SGLang) |
| Tipos de cuantizacion | FP8 W8A8 en los pesos matriciales; cabeza LM, embeddings, routers y normalización en mayor precisión |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con compressed-tensors y SGLang |

## Arquitectura y entrenamiento

El modelo parte de un backbone Gemma 4 26B-A4B de tipo Mixture-of-Experts, con unos 25.800 millones de parámetros totales y cerca de 3.800 millones activos por token. Sobre esa base se aplicó un ajuste fino con LoRA de rango 64 en dos etapas. La primera etapa entrenó sobre 4.200 ítems de decisión en coreano. La segunda etapa añadió 3.511 ítems nuevos y un pool de replay de 4.200 ítems, con cada lote repartido a partes iguales entre ítems adicionales y de replay. El corpus combinado contiene 7.711 ítems únicos de entrenamiento y no se añadieron ítems en inglés.

La función de pérdida combina entropía cruzada sobre la opción de respuesta con una pérdida JS de orden inverso exacto (exact-reverse JS loss), que alinea las distribuciones de elección entre un orden de opciones barajado y su inverso para mejorar la estabilidad frente al orden. En la segunda etapa se añade una pérdida KL de referencia sobre los ítems de replay elegibles para conservar las predicciones del modelo de la primera etapa. La selección de checkpoints se hizo con datos de validación privados antes de la evaluación en benchmarks públicos. El resultado se fusionó en pesos FP8 W8A8, con la cabeza LM, embeddings, routers y capas de normalización en mayor precisión.

## Capacidades

- Decisión de elección múltiple cerrada: puntúa entre 2 y 26 opciones mediante softmax enmascarado sobre los tokens A–Z, sin generar cadena de razonamiento.
- Clasificación y selección de respuestas en coreano e inglés.
- Estabilidad de orden: métricas de order agreement que comparan el orden original y el inverso exacto tras alineación semántica.
- Salida de probabilidades por candidato a través de `/v1/score` en SGLang, útil para umbrales y calibración.
- Entrada de texto (el entrenamiento y la evaluación usan entradas de texto).
- No soporta tool calling, function calling ni razonamiento multi-paso por diseño: su objetivo es una decisión directa.
- No se documentan capacidades de visión, audio ni modo thinking en la model card.

## Casos de uso

- Moderación y clasificación de contenido: el modelo puede asignar una categoría cerrada entre un conjunto predefinido de etiquetas, devolviendo probabilidades por clase que permiten aplicar umbrales de confianza y revisión humana en los casos ambiguos.
- Enrutamiento de consultas en atención al cliente: dado un mensaje entrante en coreano o inglés, selecciona entre un conjunto finito de intenciones o departamentos, con la ventaja de que la respuesta es una letra y no una generación libre, lo que reduce latencia y variabilidad.
- Evaluación automática de exámenes y tests: puntúa opciones A–Z en preguntas de elección múltiple, con alta precisión en coreano (92,16 % según la model card) y estabilidad de orden que evita sesgos por posición de la respuesta correcta.
- Toma de decisiones en pipelines de agentes: como componente de selección entre alternativas predefinidas (herramientas, rutas, acciones), donde se necesita una decisión rápida y determinista en lugar de una generación abierta.
- Anotación y etiquetado a escala: al procesar 195,3 decisiones/s en una GPU RTX PRO 6000 Blackwell con concurrencia 128, resulta adecuado para etiquetar grandes volúmenes de ítems coreanos con opciones cerradas.
- Sistemas de recomendación con opciones finitas: selección entre un conjunto acotado de productos, categorías o respuestas candidatas, aprovechando la salida de probabilidades para ordenar alternativas.
- Investigación en evaluación de modelos: su métrica de order agreement y su enfoque sin traza de razonamiento lo hacen útil como línea base para estudiar sesgos de posición en tareas de elección múltiple.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. La precisión se mide sobre 25.418 ítems coreanos y 12.032 ítems ingleses de MMLU-Pro, con decisiones directas zero-shot y sin razonamiento. El throughput y la latencia se midieron en una RTX PRO 6000 Blackwell Server de 96 GB, con 256 peticiones de calentamiento por pasada.

| Modelo | Precision / servicio | C* | Decisiones/s | HTTP p50 (ms) | Precision KO | Precision EN | Order KO | Order EN | Order macro |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Gemma 4 31B | FP8 | 64 | 45,2 | 1343,3 | 94,40 % | 57,64 % | 97,68 % | 55,00 % | 76,34 % |
| Qwen3.8 27B | FP8 | 64 | 52,9 | 1162,4 | 89,02 % | 60,40 % | 95,29 % | 61,38 % | 78,34 % |
| Gemma 4 26B-A4B | FP8 | 128 | 195,3 | 633,5 | 90,37 % | 45,36 % | 95,63 % | 41,75 % | 68,69 % |
| Gemma 4 12B | FP8 | 64 | 114,4 | 533,4 | 89,58 % | 39,69 % | 92,72 % | 36,46 % | 64,59 % |
| Cygnet · Gemma 12B | BF16 | 64 | 49,9 | 1244,7 | 89,18 % | 54,84 % | 95,47 % | 58,73 % | 77,10 % |
| Mica v0.1 4B | BF16 | 64 | 152,0 | 432,7 | 81,47 % | 52,96 % | 89,83 % | 61,25 % | 75,54 % |
| K-Decision 4B | BF16 | 256 | 102,7 | 2451,4 | 85,41 % | 48,94 % | 93,44 % | 53,12 % | 73,28 % |
| Qwen3.5 4B | BF16 | 64 | 185,6 | 332,5 | 78,77 % | 46,24 % | 77,49 % | 44,75 % | 61,12 % |
| korjev-26b4a-v1 | FP8 | 128 | 195,3 | 633,5 | 92,16 % | 65,66 % | 96,73 % | 71,89 % | 84,31 % |
| Decision 2.0 Vega 27B | BF16 / FP32 head | 1 | 11,1 | 71,3 | 92,38 % | 64,59 % | 96,84 % | 73,78 % | 85,31 % |
| JEV 1.13 · API alojada | Hosted API | 64 | 88,4 | 543,7 | 88,93 % | 82,50 % | 96,39 % | 89,28 % | 92,83 % |

Nota: el backbone Gemma 4 26B-A4B y korjev comparten la media de sus resúmenes de throughput FP8 y HTTP p50 medidos en C*=128; las métricas de precisión y orden son individuales. C* maximiza el throughput observado entre concurrencias 1/8/32/64/128/256/512 sobre la misma carga de 2.048 ítems. La latencia HTTP p50 incluye cola del servidor/API y transporte tras el envío, y excluye la espera local de slot.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 27,2 GB en safetensors; con pesos FP8 W8A8 y capas en mayor precisión, se necesita una GPU con al menos 32 GB para cargar el modelo completo, y margen adicional para caché KV y prefill.
- GPU recomendadas: RTX PRO 6000 Blackwell Server de 96 GB (la usada en las mediciones), A100 80 GB, H100 80 GB.
- GPU de consumo: el modelo no cabe en GPUs de consumo típicas de 24 GB (RTX 4090) sin cuantización adicional no documentada; se requiere al menos una GPU de 32 GB o superior.
- Despliegue: SGLang 0.5.21 (contenedor probado), con carga automática de la configuración de cuantización. El ejemplo usa `--dtype bfloat16`, `--context-length 32768`, `--mem-fraction-static 0.88`, `--max-running-requests 512`, `--chunked-prefill-size 2048`, `--attention-backend triton` y los backends de CUDA graph desactivados.
- Throughput y latencia: 195,3 decisiones/s y HTTP p50 de 633,5 ms en C*=128 sobre una RTX PRO 6000 Blackwell de 96 GB. El ejemplo `score_example.py` envía una petición a la vez y no reproduce esas cifras.
- Compatibilidad: transformers 5.12.1 para el script de ejemplo; el modelo también se etiqueta como compatible con endpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Precision KO | Precision EN | Order macro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| korjev-26b4a-v1 | 25,8B totales / ~3,8B activos (MoE) | 92,16 % | 65,66 % | 84,31 % | Apache 2.0 | Hugging Face, pesos FP8 |
| Gemma 4 26B-A4B | 26B totales / ~4B activos (MoE) | 90,37 % | 45,36 % | 68,69 % | Apache 2.0 | Hugging Face |
| Gemma 4 31B | 31B densos | 94,40 % | 57,64 % | 76,34 % | Apache 2.0 | Hugging Face |
| Qwen3.8 27B | 27B densos | 89,02 % | 60,40 % | 78,34 % | no disponible | Hugging Face |
| Decision 2.0 Vega 27B | 27B densos | 92,38 % | 64,59 % | 85,31 % | no disponible | BF16 / FP32 head |
| JEV 1.13 | no disponible | 88,93 % | 82,50 % | 92,83 % | no disponible | API alojada |

korjev-26b4a-v1 mejora al backbone Gemma 4 26B-A4B en precisión coreana (+1,79 puntos), inglesa (+20,30 puntos) y order macro (+15,62 puntos), manteniendo el mismo throughput y latencia al compartir arquitectura y cuantización. Frente a Gemma 4 31B, cede 2,24 puntos en precisión coreana pero gana 8,02 en inglesa y 7,97 en order macro, con más del cuádruple de throughput. Frente a JEV 1.13 (API alojada), queda por debajo en precisión inglesa y order macro, aunque con mayor throughput medido localmente.

## Limitaciones y advertencias

- Entrenado exclusivamente con ítems coreanos (7.711 ítems únicos); no se añadieron datos de entrenamiento en inglés, por lo que el rendimiento en inglés depende de la transferencia desde el backbone y no de un ajuste específico.
- La precisión en inglés (65,66 %) es notablemente inferior a la coreana (92,16 %); para aplicaciones en inglés conviene validar con datos propios.
- El modelo no genera razonamiento: está diseñado para decisiones cerradas entre 2 y 26 opciones. No es adecuado para generación abierta, tool calling ni tareas multi-paso.
- Las métricas de order agreement "pueden incluir respuestas consistentemente incorrectas", según advierte la model card; no deben interpretarse como precisión.
- Riesgo de alucinación no aplica en el sentido habitual al no generar texto libre, pero sí existe riesgo de calibración deficiente en opciones fuera de la distribución de entrenamiento.
- El modelo se distribuye en FP8 W8A8 fusionado; no se documentan versiones GGUF ni cuantizaciones para llama.cpp u Ollama.
- Licencia Apache 2.0 en los pesos, pero el uso comercial debe verificar también las condiciones del backbone Gemma 4 subyacente.
- El repositorio tiene 37 descargas y 1 like en el momento de la consulta; es un modelo reciente (creado el 8 de octubre de 2026) con validación externa limitada.
- La evaluación se realizó con datos de validación privados para la selección de checkpoints, lo que limita la reproducibilidad completa del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DaehanKim/korjev-26b4a-v1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Detalles de medición: evaluation.md (referenciado en la model card del repositorio)
- Métricas completas: comparison.json (referenciado en la model card del repositorio)
- Procedencia de pesos y cuantización: release_provenance.json (referenciado en la model card del repositorio)
- Script de ejemplo de scoring: score_example.py (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
