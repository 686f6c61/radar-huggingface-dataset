# flintglass/PrismVerify-9B

## Resumen

Flintglass PrismVerify-9B es un modelo de verificación de groundedness y detección de alucinaciones para pipelines de generación aumentada por recuperación (RAG), desarrollado por Flintglass. Se construye como un fine-tuning del modelo base Qwen/Qwen3.5-9B (9.653 millones de parámetros, contexto de 262K tokens, licencia Apache-2.0) y se entrena mediante RLVR on-policy puro con GRPO con recorte estilo PPO. El modelo recibe un contexto recuperado y una afirmación candidata, y devuelve un veredicto JSON estrictamente conforme a esquema (FAITHFUL, UNSUPPORTED o CONTRADICTION) junto con una justificación breve basada en evidencia.

El problema que resuelve es concreto: en sistemas RAG, el generador puede producir afirmaciones no respaldadas por el contexto recuperado o que lo contradicen directamente. PrismVerify actúa como juez verificador (llm-as-a-judge) que calibra precisión y recall en la detección de alucinaciones, con una salida estructurada que se puede integrar directamente en pipelines de producción sin post-procesado frágil.

Su relevancia actual radica en los resultados reportados sobre 8.857 tareas de verificación RAG estrictamente reservadas (cinco benchmarks, sin fuga de datos): mejora el F1 macro de 0,6802 a 0,7700 frente al base de 9B y supera al base Qwen3.8-27B (tres veces mayor) en RAGTruth, DocNLI, LongRAG-8K y en el F1 macro agregado de los cinco benchmarks. Genera veredictos de unos 53 tokens de media en menos de un segundo en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B), fine-tuning supervisado + RLVR on-policy con GRPO |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (heredada del base Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0; BF16 safetensors; LoRA PEFT (r=64) |
| Idiomas soportados | Ingles y multilingue (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado), GGUF, adaptador LoRA PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de 9.653 millones de parametros con ventana de contexto de 262K tokens. Sobre esa base se aplica un fine-tuning que combina datos del corpus PrismVerify-Corpus (68.600 filas, sin fuga de datos) y entrenamiento por refuerzo on-policy puro con GRPO con recorte estilo PPO (denominado "PPO-Clipped GRPO" en la model card). El entrenamiento bloquea estrictamente 3.646 solapamientos con el conjunto de evaluacion antes de comenzar, de modo que los resultados reportados corresponden a tareas genuinamente reservadas.

La innovacion tecnica principal es el uso de RLVR (reinforcement learning with verifiable rewards) sobre una tarea de verificacion con recompensa objetiva: la correccion del veredicto y la validez del esquema JSON. Esto calibra simultaneamente precision y recall, corrigiendo la tendencia del base a marcar como alucinaciones respuestas fieles. La evaluacion se realiza de forma determinista (temperatura 0.0, modo sin thinking) y el modelo mantiene una validez de esquema JSON estricta del 99,97 por ciento en el conjunto agregado. Se incluye tambien un adaptador LoRA independiente (r=64) junto a los pesos fusionados en BF16.

## Capacidades

- Verificacion de groundedness: compara una afirmacion contra un contexto recuperado y emite veredicto FAITHFUL, UNSUPPORTED o CONTRADICTION.
- Deteccion de alucinaciones con justificacion breve basada en evidencia (unas 30 palabras maximo en el campo reason).
- Salida JSON estrictamente conforme a esquema, con validez reportada del 99,97 por ciento en el conjunto de evaluacion agregado.
- Modo sin thinking (non-thinking) para respuestas rapidas; el base soporta etiquetas think y el modo de decodificacion determinista usado en evaluacion es sin thinking.
- Capacidad multilingue heredada del base (la model card declara en y multilingual).
- Uso como juez en pipelines llm-as-a-judge y como componente de verificacion en arquitecturas RAG.
- Soporte de integracion via transformers, llama.cpp, Ollama y endpoints compatibles (tag endpoints_compatible).
- Generacion de texto conversacional como capacidad heredada del base, aunque el fine-tuning esta orientado a la tarea de verificacion.

## Casos de uso

- Verificacion de respuestas en produccion RAG: tras generar una respuesta con documentos recuperados, se pasa cada afirmacion junto con el contexto a PrismVerify para descartar o marcar las no respaldadas antes de mostrarlas al usuario; su salida JSON permite automatizar el filtrado.
- Moderacion de contenido factual en atencion al cliente: el modelo comprueba que las respuestas del bot sobre politicas, precios o plazos esten respaldadas por la documentacion interna recuperada, reduciendo afirmaciones inventadas en conversaciones multi-turno.
- Evaluacion offline de calidad de pipelines RAG: se usa como juez para medir la tasa de alucinacion de un generador sobre un conjunto de pares contexto-afirmacion, con veredictos deterministas y reproducibles.
- Verificacion de resumenes y respuestas extractivas: dado un documento largo (hasta 262K tokens de contexto) y un resumen candidato, detecta contradicciones y datos ausentes del texto fuente.
- Auditoria de respuestas en dominio financiero: el modelo se evaluo en FinQA-OOD y puede emplearse para comprobar cifras y entidades en respuestas sobre informes financieros, marcando discrepancias numericas entre contexto y afirmacion.
- Control de calidad en generacion de codigo documentado: verificar que la documentacion o las explicaciones generadas sobre un fragmento de codigo se correspondan con el contenido real del repositorio recuperado.
- Filtro previo en agentes multi-paso: antes de ejecutar una accion basada en una conclusion intermedia, el agente valida que esa conclusion este respaldada por las observaciones recuperadas.
- Despliegue en entornos con recursos limitados: con cuantizacion Q4_K_M ocupa unos 5,5 GB de VRAM y genera veredictos en menos de un segundo, lo que permite ejecutarlo junto al generador en una sola GPU de consumo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 8.857 tareas reservadas, decodificacion determinista (temperatura 0.0, modo sin thinking). F1 por benchmark y F1 macro de PrismVerify-9B:

| Benchmark (tareas reservadas) | F1 base Qwen3.5-9B | F1 base Qwen3.8-27B | F1 PrismVerify-9B | Delta vs 9B | F1 macro PrismVerify-9B | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|
| RAGTruth Test (2.700) | 0,7027 | 0,7518 | 0,8010 | +9,83 pts | 0,8447 | 99,96 % | 52,9 |
| HaluEval Test (1.500) | 0,7193 | 0,7425 | 0,7359 | +1,66 pts | 0,7249 | 100,0 % | 45,5 |
| DocNLI Test (2.000) | 0,7996 | 0,7995 | 0,8059 | +0,63 pts | 0,8085 | 100,0 % | 54,7 |
| FinQA-OOD (1.657) | 0,2663 | 0,3938 | 0,3194 | +5,31 pts | 0,5361 | 99,88 % | 57,6 |
| LongRAG-8K Bench (1.000) | 0,9339 | 0,9341 | 0,9376 | +0,37 pts | 0,9360 | 100,0 % | 53,8 |
| Media 5 benchmarks | 0,6844 | 0,7243 | 0,7200 | +3,56 pts | 0,7700 | 99,97 % | 52,9 |

El F1 macro agregado de PrismVerify-9B (0,7700) supera al del base de 9B en 8,98 puntos y al del base Qwen3.8-27B en 1,41 puntos. El modelo mejora en los cinco benchmarks simultaneamente respecto al base de 9B. Nota: la model card expresa los deltas en porcentaje, pero la diferencia entre valores F1 corresponde a puntos absolutos.

## Requisitos de hardware

- VRAM estimada: unos 5,5 GB con cuantizacion Q4_K_M (GGUF); aproximadamente 10 GB con Q8_0; en torno a 19-20 GB en BF16 (tamano del repo: 20 GB).
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100; cualquier GPU consumer con al menos 6-8 GB de VRAM para Q4_K_M.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, transformers con device_map auto, endpoints compatibles (tag endpoints_compatible); vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: veredictos de unos 53 tokens de media en menos de un segundo en GPUs de consumo (segun el autor); throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 macro 5 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-9B | 9.653 M | 262K | 0,7700 | Apache-2.0 | Hugging Face (safetensors + GGUF + LoRA) |
| Qwen3.5-9B (base) | 9.000 M aprox. | 262K | 0,6802 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27.000 M aprox. | no disponible | 0,7559 | no disponible | Hugging Face |

Comparado con el base de 9B, PrismVerify mejora 8,98 puntos de F1 macro con el mismo tamano y contexto. Frente al base de 27B, tres veces mayor, gana 1,41 puntos de F1 macro y supera en RAGTruth (+4,92 puntos), DocNLI, LongRAG-8K y el agregado. No se dispone de comparacion con otros verificadores especializados de alucinaciones en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado como verificador de groundedness contra un contexto dado; no debe usarse como generador general ni como sustituto del modelo principal en tareas abiertas.
- Riesgo de alucinacion residual: aunque calibrado, el 0,03 por ciento de salidas no conformes a esquema en el agregado implica que el pipeline debe validar el JSON antes de consumirlo.
- Rendimiento desigual por dominio: en FinQA-OOD el F1 absoluto es bajo (0,3194), por lo que en dominios financieros o fuera de distribucion la fiabilidad es limitada y conviene validacion adicional.
- La evaluacion reportada es del propio autor; no se han publicado resultados independientes en la informacion disponible.
- Idiomas: la model card declara ingles y multilingue, pero los benchmarks reportados son en ingles; el rendimiento en castellano no esta cuantificado.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar el base, puede arrastrar sesgos de sus datos de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de los datos del corpus.
- El modo thinking del base no se usa en la evaluacion; el comportamiento con thinking activado no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-9B
- GGUF cuantizados: https://huggingface.co/flintglass/PrismVerify-9B-GGUF
- Dataset PrismVerify-Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Companion encoder PrismVerify-Large: https://huggingface.co/flintglass/PrismVerify-Large
- Companion multilingue PrismVerify-Multilingual: https://huggingface.co/flintglass/PrismVerify-Multilingual
- Demo en vivo: https://huggingface.co/spaces/flintglass/PrismVerify-Demo
- PrismParse-4B: https://huggingface.co/flintglass/PrismParse-4B
- PrismParse-2B: https://huggingface.co/flintglass/PrismParse-2B
- PrismEmbed-Multilingual: https://huggingface.co/flintglass/PrismEmbed-Multilingual
- PrismEmbed-Large: https://huggingface.co/flintglass/PrismEmbed-Large
- PrismEmbed-Small: https://huggingface.co/flintglass/PrismEmbed-Small
