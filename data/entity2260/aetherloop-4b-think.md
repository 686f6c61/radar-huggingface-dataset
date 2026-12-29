# entity2260/AetherLoop-4B-Think

## Resumen

AetherLoop-4B-Think es un modelo de razonamiento y generacion de texto, ajustado por el usuario `entity2260`, que parte del modelo base `google/gemma-4-E4B-it` de Google. Incorpora tres piezas propietarias del autor: un bucle de equilibrio iterativo con pesos compartidos (loop 1-8x), una penalizacion de contraccion de Banach para estabilidad numerica entre iteraciones y un router de abstencion calibrado con Brier Score que emite la etiqueta `<ABSTAIN>` (se describe como "etiqueta ABSTAIN" en la model card) cuando la evidencia del contexto es insuficiente.

El modelo conserva la ventana de contexto nativa de 128.000 tokens del backbone Gemma-4-E4B y adapta las 258 proyecciones `nn.Linear` del tronco de lenguaje mediante LoRA (r=16, alpha=32), fusionada en los pesos finales en BF16. El objetivo declarado es combinar razonamiento iterativo con una senal explicita de incertidumbre para reducir alucinaciones en tareas de preguntas y respuestas fundamentadas en contexto largo.

Su relevancia practica radica en que ofrece un esquema de abstencion calibrada en un tamanio de ~8.000 millones de parametros con contexto de 128K, distribuido tambien en una suite de GGUF del autor que cubre desde BF16 hasta Q2_K. El modelo tiene un uso muy limitado en el Hub (118 descargas, 1 like) y el autor solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Gemma-4-E4B) con bucle de equilibrio iterativo acoplado (looped transformer, 1-8 iteraciones) y router de abstencion |
| Parametros totales | 7.941.100.874 (metadatos del Hub); 50.091.011 parametros entrenables |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens nativos |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Gemma |
| Formato de pesos | safetensors (BF16) + `aetherloop_v3_heads.pt` + `aetherloop_v3_config.json`; GGUF en repo separado |

## Arquitectura y entrenamiento

El backbone es `google/gemma-4-E4B-it` en BF16 con RoPE nativo y cache KV. Sobre las 258 proyecciones `nn.Linear` del tronco de lenguaje (`q/k/v/o_proj` y `gate/up/down_proj`, excluyendo codificadores de vision y audio) se aplico un LoRA con r=16, alpha=32 y dropout 0.05 que posteriormente se fusiono en los pesos mediante W' = W + (alpha/r)·B·A, de modo que la inferencia no anade capas adaptadoras adicionales. Despues se acopla un modulo denominado `EquilibriumLoopAdapter`, un cuello de botella de 1024 dimensiones con pesos compartidos entre iteraciones (K = 1..8) que refina el estado oculto final del backbone.

El bucle emplea Adaptive Computation Time con una compuerta de parada λ_k = σ(W_halt·h^(k)) que decide si salir o seguir iterando. Una penalizacion de contraccion de Banach regulariza la variacion relativa entre pasos δ_k = ||h^(k) − h^(k−1)|| / ||h^(k−1)|| hacia una razon ρ = 0.85, documentandose una convergencia del termino de penalizacion a 0.0000. Una compuerta residual con tanh(α) (alpha = 0.0996) garantiza que en el paso 0 la salida coincida con la del backbone (la model card indica step0_diff = 0.0).

El router de abstencion predice una confianza calibrada p_conf a partir de la concatenacion del estado refinado, el estado base y dos medidas de entropia de la distribucion de politica (entropia de Shannon H y su version normalizada por longitud H_norm). Se supervisa con Brier Score sobre pares de contexto contestables y no contestables derivados de LongCite-45k (la model card menciona `zai-org/LongCite-45k`). El entrenamiento declarado consta de 600 pasos (loss de entropia cruzada de 2.3673 a 0.7288, Brier de 0.4309 a 0.0000) y un pulido posterior de 150 pasos (ce = 0.6090, Brier = 0.0007) con un 50 % de turnos de chat con system prompt y un 3 % de contexto estricto con etiqueta ABSTAIN, ejecutado sobre una unica NVIDIA A100-80GB.

## Capacidades

- Generacion de texto conversacional en ingles con seguimiento de contexto de hasta 128.000 tokens.
- Razonamiento iterativo mediante el bucle de equilibrio con 1 a 8 iteraciones adaptativas por token de salida.
- Resolucion de problemas matematicos paso a paso (el autor describe "step-by-step math").
- Generacion de codigo Python (el autor describe "clean Python coding").
- Q&A fundamentado en contexto largo, con abstencion explicita mediante la etiqueta ABSTAIN cuando no hay evidencia en el contexto.
- Estimacion de confianza calibrada con Brier Score en la ruta de abstencion.
- Compatibilidad declarada con `transformers`, vLLM, llama.cpp, Atomic Chat, Ollama y LM Studio.
- No se declaran capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno de hasta 128.000 tokens, suficiente para historiales extensos, transacciones y documentacion de soporte, y emite la etiqueta ABSTAIN en lugar de responder cuando la informacion solicitada no figura en el contexto.
- Q&A sobre documentos largos con abstención: en recuperacion aumentada sobre informes de cientos de paginas, el router de abstencion calibrado permite devolver ABSTAIN cuando el pasaje recuperado no contiene la respuesta, reduciendo respuestas alucinadas en dominios regulados.
- Asistencia en programacion Python: genera funciones, explicaciones y correcciones paso a paso; el bucle iterativo favorece respuestas mas elaboradas en tareas de depuracion sin cambiar el formato de salida del chat.
- Prototipado de agentes de razonamiento en local: al caber en GPU de consumo con GGUF Q4_K_M o Q5_K_M, sirve para probar pipelines de razonamiento multi-paso off-line con llama.cpp u Ollama antes de escalar a modelos mayores.
- Clasificacion y filtrado con umbral de confianza: la senal p_conf permite derivar automaticamente consultas a revision humana (cola de "low confidence") cuando el modelo no alcanza τ_low.
- Evaluacion academica de calibracion: el modelo resulta util como caso de estudio reproducible para comparar Brier Score, tasas de abstencion y coste computacional adaptativo entre 1 y 8 iteraciones.
- Analisis de contratos y normativa en ingles: con 128K de contexto puede procesar documentos completos y responder preguntas puntuales, absteniendose si la clausula no aparece.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan metricas internas del entrenamiento:

| Metrica | Fase inicial | Fin de fase 1 (600 pasos) | Fin de pulido (150 pasos) |
|---|---|---|---|
| Cross-entropy (ce) | 2,3673 | 0,7288 | 0,6090 |
| Brier Score | 0,4309 | 0,0000 | 0,0007 |
| Penalizacion de contraccion | no disponible | 0,0000 | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16: 7,94 mil millones de parametros requieren aproximadamente 16 GB solo para pesos, mas cache KV; el repo completo ocupa 31,9 GB (incluye variantes y ficheros auxiliares).
- Cuantizacion GGUF Q8_0: aproximadamente 8-9 GB de pesos; Q6_K, Q5_K_M y Q4_K_M entre 7 y 5 GB; Q3_K_M y Q2_K por debajo de 5 GB, aptos para GPUs de 8 GB con contexto limitado.
- GPU recomendadas: A100-80GB para el entrenamiento completo (es la GPU citada en la model card); para inferencia con 128K de contexto ganan atractivo A100-40GB, H100 o L40S; una RTX 4090 de 24 GB permite BF16 en contextos moderados o cuantizaciones Q8_0/Q6_K en contexto largo.
- GPUs de consumo: cabe en RTX 4090, RTX 3090, RTX 4070 Ti Super (16 GB) con Q8_0 o Q6_K, y en tarjetas de 8-12 GB con Q5_K_M, Q4_K_M o inferiores a costa de calidad y longitud de contexto.
- Despliegue: `transformers`, vLLM, llama.cpp, Ollama, LM Studio y Atomic Chat; en llama.cpp/Ollama usar los GGUF del repo `entity2260/AetherLoop-4B-Think-GGUF`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste por token es adaptativo (1-8 iteraciones del bucle), por lo que puede variar entre consultas.
- Nota de compatibilidad: los ficheros `aetherloop_v3_heads.pt` y `aetherloop_v3_config.json` son necesarios para reproducir la ruta de bucle y la abstencion; el uso en vLLM puede requerir un adaptador de conversor especifico que no se documenta en la fuente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherLoop-4B-Think | 7.941.100.874 (50 M entrenables) | 128K | Looped transformer + abstencion calibrada | Gemma | Hugging Face (safetensors y GGUF) |
| google/gemma-4-E4B-it (base) | no disponible en la fuente | 128K | Transformer con vision/audio declarados en los modulos excluidos del LoRA | Gemma | Hugging Face |
| Alternativas de ~7-8B con contexto largo (p. ej. base llama/Qwen no citadas) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks ni de comparativas verificadas frente a otros modelos con bucle iterativo o con abstencion calibrada en el mismo rango de parametros.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- La licencia Gemma impone condiciones de uso y restricciones comerciales que deben revisarse antes de despliegues en produccion (`https://ai.google.dev/gemma/terms`).
- La model card no reporta evaluaciones independientes; las cifras de ce y Brier provienen del propio entrenamiento y no garantizan generalizacion.
- Riesgo de sobre-abstencion: el autor reconoce que el pulido con un 3 % de ABSTAIN busca evitar que las aplicaciones de chat emitan demasiadas abstenciones, lo que sugiere que un ajuste de umbral τ_low sensible puede influir en la utilidad practica.
- El bucle iterativo con pesos compartidos no es compatible de forma estandar con todos los kernels optimizados; el uso en vLLM/llama.cpp puede implicar conversiones no documentadas y alinear la calibracion de la abstencion con los GGUF del autor.
- El tamano de repo (31,9 GB) y los 7,94 mil millones de parametros del Hub frente a la etiqueta "4B" puede inducir confusion sobre los requisitos reales de VRAM.
- No se documentan politicas de seguridad, sesgos ni evaluaciones de alucinacion fuera de la tarea de contexto fundamentado.
- Modelo con muy poca adopcion (118 descargas, 1 like en la fecha de la fuente), sin garantias de mantenimiento ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/entity2260/AetherLoop-4B-Think
- GGUF del autor: https://huggingface.co/entity2260/AetherLoop-4B-Think-GGUF
- Coleccion C-LPNCM / AetherLoop: https://huggingface.co/collections/entity2260/c-lpncm-next-concept-modeling
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Perfil del autor: https://huggingface.co/entity2260
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Referencias arXiv citadas en las etiquetas: arxiv:2106.09685 (LoRA), arxiv:1909.01377 (Adaptive Computation Time), arxiv:1603.08983, arxiv:2610.14162, arxiv:2409.02897
