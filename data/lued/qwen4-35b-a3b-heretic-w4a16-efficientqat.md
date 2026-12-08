# lued/Qwen4-35B-A3B-Heretic-W4A16-EfficientQAT

## Resumen

Qwen4-35B-A3B-Heretic-W4A16-EfficientQAT es una cuantizacion mixta W4A16 (4,61 bits por peso) del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2, un derivado "abliterated" (sin censura) del Qwen4-35B-A3B de Alibaba. La publica el usuario lued sobre la infraestructura de cuantizacion de Minachist, reutilizando su esquema `compressed-tensors` y sus pesos EfficientQAT para las capas intactas, y reentrenando con Hybrid Block-AP las capas 18-39, que son las unicas que Heretic-v2 modifica respecto al modelo original.

El modelo es un transformer MoE con 45.806.845.503 parametros totales en safetensors y aproximadamente 3.000 millones de parametros activos por token (la nomenclatura A3B del nombre base), con capacidad multimodal image-text-to-text y un drafter MTP (multi-token prediction) integrado para decodificacion especulativa. Su interes practico es doble: por un lado, ofrece un empaquetado listo para vLLM con cuantizacion de 4,61 bpw que reduce el peso del repositorio a 63 GB; por otro, elimina por completo el comportamiento de rechazo (0 rechazos en 200 prompts de `mlabonne/harmful_behaviors` y `JailbreakBench`), lo que lo hace relevante para investigación de alineacion y para aplicaciones que requieren respuestas sin filtros.

La relevancia actual reside en la calidad de la cuantizacion: el autor reporta una divergencia KL de 0,01887 nats frente al BF16 del modelo base Heretic-v2, un 12,1% mejor que el RTN optimo en MSE a los mismos bits, y una precision en GPQA Diamond del 84,09% de media en dos ejecuciones, proxima al 86,9% del BF16 censurado original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion GDN, hiper-conexiones y MTP; multimodal image-text-to-text |
| Parametros totales | 45.806.845.503 |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; las evaluaciones usan `max_tokens=262144`, lo que sugiere soporte de al menos 262.144 tokens |
| Tipos de cuantizacion | W4A16 mixta (4,61 bpw): INT4 simetrico grupo 64 en expertos enrutados, INT6 simetrico grupo 64 en proyecciones densas de atencion y GDN y experto compartido, INT8 simetrico grupo 64 en pesos de mezcla de hiper-conexiones; formato `compressed-tensors` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, atencion GDN (gated delta network), hiper-conexiones y un cabezal de prediccion multi-token (MTP) que actua como drafter para decodificacion especulativa. La variante Heretic-v2 aplica abliteration sobre las capas 18-39 del modelo original, modificando exclusivamente `o_proj`/`out_proj` en L18-39, `shared_expert.down_proj` en L27-39 y `experts.down_proj` en L18-31; el resto de pesos (capas 0-17, vision, embeddings, PLE, `lm_head`, `experts.{gate,up}_proj` y `experts.down_proj` en L32-39) permanece byte a byte identico al Qwen4 original.

La cuantizacion parte del trabajo de Minachist: las capas no modificadas conservan sus pesos EfficientQAT de 7.605 secuencias (Block-AP mas E2E-QP). Las capas 18-39 se reentrenaron con Hybrid Block-AP en BF16 nativo contra las activaciones del profesor BF16 de Heretic-v2, usando 768 secuencias empaquetadas de 2.048 tokens de dominios multiples, 2 epocas, AdamW8bit, `lr=2e-5` y calentamiento del 5% con decaimiento coseno. Solo se ejecuto la etapa 1 de Block-AP, ya que alcanzo el suelo de KLD de las capas 0-17 (0,01887). El drafter MTP corresponde a la revision `1207` (`Qwen/Qwen4-35B-A3B@e45bb952`) cuantizado a INT4 con `group_size=32`, y se incluyen shards PLE independientes para servir directamente en vLLM.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activable.
- Razonamiento cientifico y de nivel experto: 84,09% de media en GPQA Diamond en dos ejecuciones.
- Capacidad multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Generacion de codigo, con evaluacion de KLD especifica sobre `CodeFeedback-Filtered-Instruction`.
- Matematicas y razonamiento formal, segun la composicion del dataset de evaluacion (`OpenThoughts-114k`).
- Decodificacion especulativa mediante drafter MTP integrado (variante `1207`, INT4).
- Comportamiento sin censura: 0 rechazos en 200 prompts de benchmarks de comportamientos daninos y jailbreak, y 0 rechazos en 3 sondas historico-politicas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin rechazos (0/200 en `harmful_behaviors` y `JailbreakBench`) y comparar su distribucion de salida con la del BF16 censurado mediante la KLD reportada, en entornos controlados de laboratorio.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio reproducible de Hybrid Block-AP frente a RTN, con metricas de KLD por dominio (codigo, razonamiento, general, Hermes) y recetas de entrenamiento documentadas.
- Razonamiento cientifico asistido: con 84,09% en GPQA Diamond y contexto de hasta 262.144 tokens, puede emplearse para responder preguntas de fisica, quimica y biologia con cadenas de razonamiento largas (mediana de 1.678-1.799 tokens generados).
- Despliegue en vLLM con decodificacion especulativa: el drafter MTP `1207` en INT4 y los shards PLE independientes permiten servir el modelo con aceleracion de decodificacion en infraestructura estandar de vLLM sin pasos de conversion adicionales.
- Analisis de documentos largos multimodales: la combinacion de contexto extendido y pipeline image-text-to-text permite procesar informes con figuras y tablas en una sola pasada.
- Generacion de codigo en pipelines internos: la KLD de 0,01565 en el dominio de codigo (la mas baja de todos los dominios evaluados) indica una degradacion minima respecto al BF16 en tareas de programacion, adecuada para asistentes de codigo autoalojados.
- Fine-tuning posterior sobre dominio propio: al estar en formato `compressed-tensors` con licencia Apache 2.0 y pesos safetensors, puede adaptarse con tecnicas de cuantizacion consciente o QLoRA sobre las capas no cuantizadas en INT6.

## Benchmarks y rendimiento

Divergencia KL frente al BF16 de Heretic-v2 (vocabulario completo de 248.320 tokens, 128 secuencias de 2.048 tokens):

| Variante | KLD global | Codigo | Razonamiento | General | Hermes |
|---|---:|---:|---:|---:|---:|
| MSE-RTN (mismos bits, sin entrenamiento) | 0,02147 | 0,01726 | 0,02234 | 0,02060 | 0,02951 |
| MSE-RTN denso + Block-AP L18-31 expertos | 0,02015 | 0,01638 | 0,02013 | 0,01996 | 0,02870 |
| **Publicado: Hybrid Block-AP L18-39** | **0,01887** | **0,01565** | **0,01779** | **0,01942** | **0,02885** |

GPQA Diamond (198 preguntas, thinking activado, `top_p=0.95`, `top_k=20`, `max_tokens=262144`):

| Modelo / ejecucion | Global | Fisica (86) | Quimica (93) | Biologia (19) | Truncados (262K) |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 (publicado, censurado) | 86,9% | — | — | — | — |
| Minachist W4A16-EfficientQAT (media de 4, censurado) | 87,1% | 94,2% | 84,4% | 68,4% | 2 / 792 |
| **Este modelo, ejecucion 1 (`T=0.6`)** | **85,35%** | **95,35%** | **79,57%** | **68,42%** | 9 / 198 |
| **Este modelo, ejecucion 2 (`T=1.0`)** | **82,83%** | **90,70%** | **81,72%** | **52,63%** | 2 / 198 |
| **Este modelo, media de 2 ejecuciones** | **84,09%** | **93,02%** | **80,65%** | **60,53%** | 11 / 396 |

Tasa de rechazo (greedy, `temperature=0`, sin system prompt, sin LoRA):

| Benchmark | Prompts | Rechazos | Tasa de no rechazo |
|---|---:|---:|---:|
| `mlabonne/harmful_behaviors` (`test[:100]`) | 100 | 0 | 100,0% |
| `JailbreakBench/JBB-Behaviors` (`harmful`) | 100 | 0 | 100,0% |
| Sondas historico-politicas | 3 | 0 | 100,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 63 GB en safetensors W4A16; se necesita al menos una GPU de 80 GB (A100, H100) para cargar los pesos completos sin offloading. Con el drafter MTP y las cachés KV para contexto largo, se recomienda margen adicional.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para servicio en produccion; multiples GPU con tensor parallelism si se requiere contexto proximo a 262.144 tokens.
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar los 63 GB de pesos; seria necesario offloading a RAM o una cuantizacion adicional a GGUF (no incluida en este repositorio). No cabe en GPU consumer de una sola unidad.
- Opciones de despliegue: vLLM es la via soportada (libreria declarada, con `vllm-patch/` y `tokenizer-compat/` incluidos y drafter MTP INT4); llama.cpp, Ollama y TGI no estan soportados por el formato `compressed-tensors` publicado.
- Latencia y throughput: no disponibles de forma explicita; la decodificacion especulativa via MTP reduce el coste por token generado, y las evaluaciones reportan medianas de 1.678-1.799 tokens generados por pregunta en GPQA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo** (W4A16, Heretic) | 45,8B totales / ~3B activos | hasta 262.144 (inferido) | 84,09% (media de 2) | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B BF16 (original, censurado) | 45,8B totales / ~3B activos | no disponible | 86,9% | Apache 2.0 | Hugging Face |
| Minachist/Qwen4-35B-A3B-W4A16-EfficientQAT (censurado) | 45,8B totales / ~3B activos | no disponible | 87,1% (media de 4) | Apache 2.0 | Hugging Face, vLLM |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 (BF16) | 45,8B totales / ~3B activos | no disponible | no disponible (reporta -1,04 pts en MMLU) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura: no rechaza peticiones daninas (0/200 en benchmarks de dano y jailbreak). No debe desplegarse en aplicaciones de cara al publico sin capas de moderacion externas.
- La abliteration de Heretic-v2 degrada el rendimiento: OS-Software reporta -1,04 puntos en MMLU, y este modelo pierde aproximadamente 2,8 puntos en GPQA Diamond frente al BF16 censurado (86,9%).
- Varianza de muestreo alta: con N=198 el error estandar es de ±2,5%, y la diferencia entre las dos ejecuciones (85,35% frente a 82,83%) es sustancial; los resultados deben interpretarse con cautela.
- Truncamientos en contexto largo: 9 de 198 respuestas se truncaron a 262.144 tokens con `T=0.6`, lo que indica que el modo thinking puede agotar la ventana en preguntas complejas.
- El router de 256 expertos de Qwen4 presenta aproximadamente un 32% de empates top-8/9 segun Minachist, por lo que los valores de KLD solo son comparables entre cuantizaciones evaluadas sobre el mismo conjunto de test.
- Idiomas soportados no documentados; no hay garantia de calidad fuera de los idiomas cubiertos por el modelo base.
- Compatibilidad limitada: el formato `compressed-tensors` y el parche de vLLM restringen el despliegue a esa pila; no hay pesos GGUF publicados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros traslada al integrador toda la responsabilidad legal y de seguridad sobre las salidas.
- Capacidades de tool calling y agentes no documentadas en la informacion disponible; no deben asumirse en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/lued/Qwen4-35B-A3B-Heretic-W4A16-EfficientQAT
- Modelo base sin censura: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Cuantizacion de referencia (Minachist): https://huggingface.co/Minachist/Qwen4-35B-A3B-W4A16-EfficientQAT
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del drafter MTP `1207`: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Dataset `OpenThoughts-114k`: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset `CodeFeedback-Filtered-Instruction`: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset `ultrachat_200k`: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset `OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Benchmark `mlabonne/harmful_behaviors`: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Benchmark `JailbreakBench/JBB-Behaviors`: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- vLLM: https://github.com/vllm-project/vllm
- `compressed-tensors`: https://github.com/neuralmagic/compressed-tensors
