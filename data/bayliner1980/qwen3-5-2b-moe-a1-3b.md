# bayliner1980/Qwen3.5-2B-MoE-A1.3B

## Resumen

Qwen3.5-2B-MoE-A1.3B es un experimento de "moeficación" publicado por el usuario bayliner1980: toma el modelo denso Qwen/Qwen3.5-2B (1.880 millones de parametros) y convierte cada capa MLP en una mezcla de 32 expertos de 192 neuronas cada uno, con un router que activa los 12 mejores por token. El resultado mantiene el mismo numero de capas (24, combinando Gated DeltaNet y atención completa con puerta), el mismo tamano oculto (2048) y el mismo vocabulario (248.320 con embeddings atados), pero reduce el computo activo del MLP al 37,5% del original. No hay preentrenamiento adicional: la conversion es puramente estructural.

El modelo es relevante como prueba de concepto de destilación estructural sin entrenamiento: demuestra que se puede reducir el coste de inferencia de un transformer denso pequeno a costa de una perdida medible de calidad. Los parametros totales suben ligeramente (1,89B frente a 1,88B) mientras los activos por token bajan a 1,32B (813M excluyendo embeddings). Es una pieza interesante para quienes investigan técnicas de sparse upcycling, routing y eficiencia en inferencia, no tanto para producción directa.

La ficha se basa exclusivamente en la model card y los metadatos publicados en Hugging Face. No hay paper, blog ni repositorio adicional asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Gated DeltaNet + atención completa con puerta), MLP convertido a MoE |
| Parametros totales | 1.888.165.696 (1,89B) |
| Parametros activos | 1,32B por token (813M excluyendo embeddings) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repo; no se documentan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura parte del Qwen3.5-2B denso: 24 capas que alternan Gated DeltaNet (atención lineal con estado recurrente) y atención completa con puerta, tamano oculto 2048, vocabulario de 248.320 tokens con embeddings atados y MLP SwiGLU de 6144 neuronas por capa. La modificacion sustituye cada MLP por 32 expertos de 192 neuronas con un router que selecciona top-12 por token, de modo que el computo activo del MLP cae al 37,5%. El modelo no se reentrena: la conversion es estructural y el router se introduce sin ajuste posterior documentado.

No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La model card indica explicitamente que el modo thinking no se entreno tras la conversion y recomienda mantenerlo desactivado. Tampoco se documenta ninguna innovacion adicional como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento basico y respuesta a preguntas de sentido comun (con degradacion respecto al denso original).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue limitado: solo ingles declarado.
- Modo thinking: presente en la plantilla de chat pero no entrenado tras la conversion; se recomienda desactivarlo.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Investigacion en sparse upcycling: servir como referencia para estudiar como afecta la moeficación sin reentrenamiento a la perplejidad y a tareas de sentido comun, comparando directamente con el denso base.
- Experimentos de routing: analizar el comportamiento del router top-12 sobre 32 expertos en un modelo pequeno, util para validar tecnicas de balanceo de carga antes de escalar a modelos mayores.
- Prototipado de eficiencia en inferencia: medir el ahorro real de computo activo (37,5% del MLP) en GPUs consumer frente al denso de 1,88B, con la advertencia de la perdida de calidad.
- Docencia y divulgacion: ejemplo didactico de como se transforma un transformer denso en MoE y que compromisos implica, con numeros concretos de parametros activos y benchmarks.
- Generacion de texto corto en ingles para demos internas donde la calidad no sea critica y se priorice el coste de computo.
- Base para fine-tuning posterior: al ser Apache 2.0 y compatible con transformers, puede servir de punto de partida para ajustes especificos que recuperen parte de la calidad perdida.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-2B (denso) | Este modelo |
|---|---|---|
| Wikitext-2 ppl (menor es mejor) | 13,60 | 14,68 (+7,9%) |
| C4 ppl (menor es mejor) | 18,73 | 25,29 (+35%) |
| HellaSwag | 0,565 | 0,497 |
| ARC-Easy | 0,679 | 0,664 |
| ARC-Challenge | 0,413 | 0,370 |
| WinoGrande | 0,623 | 0,579 |
| OpenBookQA | 0,350 | 0,324 |
| Media de tareas | 0,526 | 0,487 |
| Recuerdo de hechos (287 hechos) | 0,948 | 0,760 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,8 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica unos 5-6 GB en una GPU consumer.
- En cuantizacion de 8 bits cabria en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB. No se publican versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores; tambien A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: si, en cualquier GPU con 6 GB o mas en bfloat16.
- Opciones de despliegue: transformers (probado con 5.5.0) y, para kernels rapidos de DeltaNet, el paquete fla-core. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-MoE-A1.3B | 1,89B | 1,32B | no disponible | Apache 2.0 | Moeficación sin reentrenamiento; peor perplejidad y tareas que el denso |
| Qwen/Qwen3.5-2B (denso) | 1,88B | 1,88B | no disponible | Apache 2.0 | Modelo base; mejor calidad en todos los benchmarks publicados |
| Otros MoE pequenos (p. ej. variantes de Qwen MoE) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparacion directa con el denso base es la mas informativa: el MoE pierde 7,9% en Wikitext-2, 35% en C4, 0,039 en la media de tareas y 0,188 en recuerdo de hechos, a cambio de reducir el computo activo del MLP al 37,5%.

## Limitaciones y advertencias

- Perdida de calidad significativa frente al denso base, especialmente en perplejidad de C4 (+35%) y en recuerdo de hechos (0,948 a 0,760); la model card advierte explicitamente de no confiar en el modelo para hechos.
- El modo thinking no fue entrenado tras la conversion; usarlo degrada la salida.
- Solo soporta ingles declarado; no se documenta multilingue.
- No se documenta longitud de contexto; no debe asumirse la del modelo base sin verificacion.
- Riesgo de alucinacion elevado por la perdida de recuerdo de hechos.
- Sin datos de sesgos publicados; al derivar de Qwen3.5-2B hereda los sesgos del base, no evaluados aqui.
- Licencia Apache 2.0 permite uso comercial, pero la calidad degradada limita su idoneidad en produccion.
- Requiere transformers 5.5.0 y fla-core para kernels rapidos; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- Modelo experimental con 340 descargas y 5 likes; no hay mantenimiento ni garantias documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/bayliner1980/Qwen3.5-2B-MoE-A1.3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Apoyo al autor: https://ko-fi.com/bayliner1980
