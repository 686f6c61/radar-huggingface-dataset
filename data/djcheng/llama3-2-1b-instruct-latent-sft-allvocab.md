# DJCheng/LLaMA3.2-1B-Instruct-Latent-SFT-AllVocab

## Resumen

LLaMA3.2-1B-Instruct-Latent-SFT-AllVocab es un ajuste fino (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct publicado por el usuario DJCheng, que implementa la tecnica Latent-SFT descrita en el articulo "Latent-SFT: LLM Latent Reasoning as Chain of Superposition" (EMNLP 2026, arXiv:2510.15522). El modelo sustituye el razonamiento en tokens discretos por un razonamiento latente: en lugar de generar tokens intermedios, itera sobre representaciones continuas obtenidas como combinacion ponderada de todo el vocabulario de embeddings (superposicion de vocabulario completo, `softmax(logits) @ E`).

El checkpoint tiene 1.235.814.400 parametros (aproximadamente 1,24 mil millones), hereda la arquitectura transformer decoder de Llama 3.2 1B y se distribuye en safetensors con un tamano de repositorio de 2,5 GB. Su relevancia radica en que propone una alternativa al chain-of-thought textual para modelos pequenos, reduciendo el coste de generar pasos de razonamiento explicitos y abriendo la puerta a entrenamiento posterior con RL (el trabajo complementario Latent-GRPO, arXiv:2604.27998, usa una variante Top-10 de este mismo enfoque).

Es un modelo de investigacion con muy poca traccion en el Hub (73 descargas, 0 likes en el momento de la consulta) y sin licencia ni idiomas declarados en los metadatos, por lo que debe tratarse como un artefacto experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.2 1B) con razonamiento latente por superposicion de vocabulario completo |
| Parametros totales | 1.235.814.400 (aprox. 1,24 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3.2 1B, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 2,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder denso de 1,24 B de parametros, y se ajusta con Latent-SFT, un procedimiento de supervised fine-tuning en el que el razonamiento intermedio no se emite como tokens sino como estados latentes. En cada paso de razonamiento, el modelo calcula la distribucion softmax sobre todo el vocabulario y proyecta esa distribucion sobre la matriz de embeddings (`probs @ embed.weight`), obteniendo un vector continuo que se realimenta como entrada al siguiente paso. La secuencia de estados latentes se acumula entre las etiquetas think de apertura y cierre, y solo despues se genera la respuesta final en tokens discretos.

Esta variante concreta, AllVocab, se entrena y evalua con superposicion de vocabulario completo, a diferencia del checkpoint hermano Top10 (K=10), disenado para el entrenamiento RL posterior de Latent-GRPO. La model card insiste en que para inferencia con este checkpoint debe usarse superposicion de vocabulario completo y no truncamiento Top-k. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; el tag "math" y el prompt de ejemplo (razonamiento paso a paso con respuesta en `\boxed{}`) sugieren un enfasis en problemas matematicos.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3 (cabeceras `start_header_id`/`end_header_id`).
- Razonamiento latente multi-paso: iteracion sobre estados continuos antes de emitir la respuesta, controlada por las etiquetas think.
- Razonamiento matematico y resolucion de problemas paso a paso (prompt de ejemplo orientado a respuestas en `\boxed{}`).
- Generacion de respuesta final en tokens discretos tras el bloque latente, con muestreo configurable (temperature 0.6, top_p 0.95 en el ejemplo).
- Compatibilidad con el ecosistema transformers, text-generation-inference y endpoints compatibles (segun tags del Hub).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni multilingueismo especifico.

## Casos de uso

- Investigacion en razonamiento latente: reproducir los experimentos del paper Latent-SFT sobre un checkpoint ya fusionado en safetensors, sin necesidad de reentrenar, para comparar superposicion de vocabulario completo frente a Top-k.
- Experimentos de eficiencia en cadenas de razonamiento: evaluar si el razonamiento latente reduce el numero de tokens generados frente a chain-of-thought textual en problemas matematicos de dificultad media, usando el bucle de inferencia del ejemplo de la model card.
- Punto de partida para RL con Latent-GRPO: aunque el trabajo RL usa la variante Top-10, este checkpoint sirve como referencia base para estudiar el efecto de la superposicion completa antes de aplicar optimizacion con politicas de grupo.
- Prototipado en GPU de consumo: con 1,24 B de parametros en bfloat16 (aprox. 2,5 GB de pesos) cabe en tarjetas consumer de 8-12 GB, lo que permite iterar sobre el bucle de inferencia latente en local.
- Docencia y divulgacion: ilustrar de forma practica la diferencia entre razonamiento en tokens y razonamiento en espacio continuo, con un codigo de inferencia autocontenido de unas 40 lineas.
- Analisis de la dinamica de estados latentes: el script de ejemplo devuelve el numero de estados latentes generados, lo que facilita estudiar cuantos pasos latentes necesita el modelo segun el tipo de problema.
- Evaluacion de robustez de la superposicion de vocabulario: comparar el comportamiento con truncamiento Top-k frente a vocabulario completo para medir la degradacion introducida por la aproximacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, GSM8K, HumanEval ni metricas comparativas; solo remite a los articulos arXiv:2510.15522 y arXiv:2604.27998 para los resultados experimentales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en bfloat16 (solo pesos) y del orden de 3-4 GB contando cache KV y estados latentes; en float32, unos 5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 sin problemas de capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna con 8 GB o mas; tambien puede ejecutarse en CPU en float32, aunque el bucle latente secuencial sera lento.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan recetas para llama.cpp, Ollama ni vLLM, y el bucle de inferencia latente personalizado (realimentacion de `probs @ embed.weight`) no es un modo estandar de esos servidores.
- Latencia y throughput estimados: no disponibles. El bucle latente anade un forward por paso de razonamiento con `use_cache=True`, por lo que la latencia crece linealmente con el numero de estados latentes (hasta `max_new_tokens`, 128 en el ejemplo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaMA3.2-1B-Instruct-Latent-SFT-AllVocab | 1,24 B | No disponible | Razonamiento latente (superposicion de vocabulario completo) | No disponible | Hugging Face, safetensors |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | No disponible en esta ficha | Chain-of-thought textual estandar | Llama 3.2 Community License (segun el modelo base) | Hugging Face, safetensors |
| DJCheng/LLaMA3.2-1B-Instruct-Latent-SFT-Top10 | 1,24 B | No disponible | Razonamiento latente con truncamiento Top-10 | No disponible | Hugging Face, safetensors |
| Latent-GRPO (variante RL, arXiv:2604.27998) | No disponible | No disponible | Razonamiento latente con optimizacion por politicas de grupo | No disponible | Codigo en GitHub; checkpoint no confirmado |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento para contrastar con modelos de otros autores; las diferencias entre las tres primeras filas son de metodo de entrenamiento e inferencia, no de arquitectura ni de tamano.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: al derivar de Llama 3.2, es previsible que apliquen los terminos de la Llama 3.2 Community License del modelo base, pero la ficha no lo confirma; verificar antes de cualquier uso comercial.
- Idiomas no declarados: no hay garantia documentada de comportamiento multilingue; asumir uso principal en ingles.
- Modelo de investigacion con 73 descargas y 0 likes: sin validacion comunitaria ni mantenimiento demostrado.
- Riesgo de alucinacion: como cualquier modelo de 1,24 B, la fiabilidad factual es limitada, y el razonamiento latente no es auditable paso a paso como el chain-of-thought textual, lo que dificulta detectar errores intermedios.
- Inferencia no estandar: requiere el bucle personalizado con superposicion de vocabulario completo; usar truncamiento Top-k o un servidor de inferencia generico puede degradar la calidad de forma no documentada.
- Longitud de contexto no confirmada en la informacion proporcionada; no asumir la ventana de Llama 3.2 1B sin verificarla en la configuracion del repositorio.
- El checkpoint Top10 y el AllVocab no son intercambiables: mezclarlos en entrenamiento RL o en evaluacion invalida las comparaciones.
- Sin datos de benchmarks publicados en la ficha: no hay evidencia cuantitativa de mejora frente al modelo base en tareas estandar.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/DJCheng/LLaMA3.2-1B-Instruct-Latent-SFT-AllVocab
- Checkpoint hermano Top-10: https://huggingface.co/DJCheng/LLaMA3.2-1B-Instruct-Latent-SFT-Top10
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Paper Latent-SFT (ACL Anthology): https://aclanthology.org/2026.emnlp-main.2346/
- Paper Latent-SFT (arXiv): https://arxiv.org/abs/2510.15522
- Codigo Latent-SFT: https://github.com/DJC-GO-SOLO/Latent-SFT
- Paper Latent-GRPO (arXiv): https://arxiv.org/abs/2604.27998
- Codigo Latent-GRPO: https://github.com/DJC-GO-SOLO/Latent-GRPO
- DOI del paper: https://doi.org/10.18653/2026.emnlp-main.2346
