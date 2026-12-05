# flintglass/PrismVerify-8B-v2

## Resumen

PrismVerify-8B-v2 es un modelo de verificacion de groundedness y deteccion de alucinaciones disenado especificamente para pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla el autor independiente flintglass y parte de `Qwen/Qwen3-8B` como modelo base, sobre el que se aplica un ajuste fino mediante GRPO on-policy (RLVR) para que el modelo emita veredictos estructurados en JSON comparando una afirmacion contra un contexto recuperado. Su proposito no es generar texto abierto, sino actuar como verificador estricto: recibe un bloque `[CONTEXT]` y un bloque `[CLAIM]` y devuelve `FAITHFUL`, `UNSUPPORTED` o `CONTRADICTION`.

La version v2 se presenta como un endurecimiento contra contraejemplos: incorpora el corpus `PrismVerify-Hard-Corpus`, formado por pares de edicion minima (numeros, tablas, fechas, entidades) que difieren en un unico detalle critico, y reporta mejoras sobre v1 en ese conjunto OOD (94,52 % F1, +2,44 puntos) manteniendo el rendimiento en los benchmarks originales. El modelo tiene 8.190.735.360 parametros, licencia Apache-2.0 y esta orientado a ejecucion en GPU de consumo con ventanas de contexto de hasta 8K tokens en los escenarios evaluados.

Es relevante ahora porque ataca uno de los fallos mas persistentes de los sistemas RAG en produccion: la verificacion fiable de que la respuesta generada esta respaldada por las fuentes recuperadas. Al ser un modelo pequeno, con salida JSON estricta (99,94 % de cumplimiento en 9.923 tareas) y licencia permisiva, puede insertarse como paso de validacion en pipelines existentes sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-8B); no se detalla configuracion especifica |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K evaluados en LongRAG-8K; maxima del modelo base no confirmada en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); bfloat16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B. El ajuste se realiza con GRPO on-policy puro (RLVR, aprendizaje por refuerzo con recompensa verificable) sobre el corpus `flintglass/PrismVerify-Corpus`, con una mezcla del 16,7 % del corpus `flintglass/PrismVerify-Hard-Corpus` para reforzar la sensibilidad a contraejemplos de edicion minima. La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de los dos corpus citados.

La innovacion principal no es arquitectonica sino de objetivo y formato: el entrenamiento empuja al modelo a comparar afirmacion y contexto de forma aislada (sin conocimiento externo), prestando atencion explicita a numeros, unidades, fechas, negaciones, atribuciones de entidad y calificadores de alcance, y a emitir exclusivamente un objeto JSON con veredicto, flag de alucinacion y una razon de 30 palabras o menos. La evaluacion reportada se hace de forma determinista (`temperature=0.0`, `enable_thinking=False`), lo que sugiere soporte de las etiquetas think heredadas de Qwen3, aunque el modo de verificacion las desactiva.

## Capacidades

- Verificacion de groundedness: clasifica una afirmacion como `FAITHFUL`, `UNSUPPORTED` o `CONTRADICTION` respecto a un contexto dado.
- Deteccion de alucinaciones con flag booleano y razon corta en JSON estricto.
- Sensibilidad a contraejemplos numericos, de tabla, temporales y de entidad (pares de edicion minima).
- Manejo de contextos largos de hasta 8K tokens en el benchmark LongRAG-8K.
- Salida JSON estructurada con cumplimiento del 99,94 % en 9.923 tareas (100 % en el conjunto Hard).
- Capacidad de razonamiento heredada de Qwen3, desactivable mediante `enable_thinking=False` para inferencia determinista.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Multilingue: solo ingles declarado.

## Casos de uso

- Validacion de respuestas RAG en produccion: insertar el modelo como paso posterior al generador para comprobar que cada afirmacion esta respaldada por los fragmentos recuperados, descartando o marcando respuestas no soportadas antes de mostrarlas al usuario.
- Auditoria de contratos y clausulas: comparar clausulas generadas o resumidas contra el texto original para detectar cambios en cifras, umbrales o condiciones, como en el ejemplo de la model card (US$10 million frente a US$10 billion).
- Verificacion en dominios financieros: el benchmark FinQA-OOD muestra rendimiento limitado (25,98 % F1), por lo que encaja mejor como filtro de primera pasada que como verificador autonomo en finanzas.
- Control de calidad en resumenes documentales: comprobar resumenes de documentos largos (hasta 8K tokens) contra el texto fuente en flujos de DocNLI.
- Moderacion de contenido factual en asistentes: marcar respuestas con `hallucinated: true` para activar reintentos, escalado a revision humana o respuestas de fallback.
- Evaluacion automatizada de otros LLM: usar el modelo como juez de groundedness en pipelines de evaluacion continua, aprovechando la salida JSON parseable y el determinismo con `temperature=0.0`.
- Filtrado previo en bases de conocimiento: descartar pares pregunta-respuesta no soportados por la fuente antes de indexarlos en un sistema RAG.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluacion determinista, `temperature=0.0`, `enable_thinking=False`, 9.923 tareas retenidas):

| Benchmark | Tareas | Qwen3-8B (base) | PrismVerify-8B (v1) | PrismVerify-8B-v2 | Delta vs base |
|---|---:|---:|---:|---:|---:|
| OOD PrismVerify-Hard F1 (pairwise acc) | 1.066 (533 pares) | 89,37 % (80,49 %) | 93,10 % (86,68 %) | 94,52 % (89,12 %) | +5,15 / +8,63 pts |
| RAGTruth Test (F1 alucinacion / macro) | 2.700 | 56,47 % / 69,99 % | 73,23 % / 78,47 % | 70,56 % / 77,08 % | +14,09 pts |
| HaluEval Test (F1 alucinacion) | 1.500 | 72,39 % | 73,82 % | 73,42 % | +1,03 pts |
| DocNLI Test (F1 alucinacion) | 2.000 | 69,87 % | 75,42 % | 75,35 % | +5,48 pts |
| FinQA-OOD (F1 alucinacion) | 1.657 | 25,88 % | 25,19 % | 25,98 % | +0,10 pts |
| LongRAG-8K (F1 alucinacion) | 1.000 | 83,59 % | 90,39 % | 91,03 % | +7,44 pts |
| Media F1 alucinacion (5 benchmarks) | 8.857 | 61,64 % | 67,61 % | 67,27 % | +5,63 pts |
| Cumplimiento JSON estricto | 9.923 | 99,95 % | 99,78 % | 99,94 % (100 % en Hard) | — |

Nota: en RAGTruth, HaluEval, DocNLI y la media de 5 benchmarks, v1 supera ligeramente a v2; la mejora de v2 se concentra en el conjunto OOD Hard y en LongRAG-8K.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,4 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 20-24 GB para contexto corto y mas para 8K tokens.
- VRAM estimada en GGUF Q4_K_M: en torno a 5 GB de pesos; Q8_0 en torno a 9 GB.
- GPU recomendadas: A100 40/80 GB, H100 para mayor throughput; RTX 4090 (24 GB) cabe en bfloat16 con contexto moderado; RTX 3090 (24 GB) similar.
- GPU de consumo: cabe en tarjetas de 8-12 GB usando cuantizaciones Q4_K_M o Q5_K_M via llama.cpp/Ollama.
- Opciones de despliegue: transformers, vLLM, TGI (tag `text-generation-inference` y `endpoints_compatible` en Hugging Face), llama.cpp y Ollama mediante los GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---:|---|---|---|
| PrismVerify-8B-v2 | 8,19 B | 8K evaluados | Verificador RAG con salida JSON | Apache-2.0 |
| PrismVerify-8B (v1) | no disponible | no disponible | Verificador RAG (version previa) | Apache-2.0 |
| Qwen3-8B (base) | ~8 B | no disponible en la informacion | LLM generalista | Apache-2.0 |

No se dispone de datos de benchmarks de otros verificadores de alucinaciones comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la version anterior del mismo autor.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea degradado.
- Rendimiento bajo en dominios financieros: 25,98 % F1 en FinQA-OOD, insuficiente para verificacion autonoma en ese ambito.
- En varios benchmarks (RAGTruth, HaluEval, DocNLI y media de 5) v2 obtiene resultados ligeramente inferiores a v1; la mejora se concentra en el conjunto OOD Hard, lo que puede implicar un compromiso entre robustez a contraejemplos y rendimiento general.
- Riesgo de alucinacion residual: aunque el modelo esta entrenado para detectar alucinaciones, sigue siendo un LLM y puede emitir veredictos incorrectos; no debe usarse como unica barrera en produccion.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al heredar Qwen3-8B, puede arrastrar sesgos del modelo base y de los corpus de entrenamiento.
- Dependencia de formato: el modelo espera un prompt de sistema especifico y bloques `[CONTEXT]`/`[CLAIM]`; desviarse de ese formato puede degradar la calidad de la verificacion.
- Ventana de contexto: los escenarios evaluados llegan a 8K tokens; no se confirma el maximo real del modelo base ni el comportamiento mas alla de 8K.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y de los datasets empleados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente; los resultados proceden unicamente de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-8B-v2
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismVerify-8B-v2-GGUF
- Dataset PrismVerify-Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Dataset PrismVerify-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
