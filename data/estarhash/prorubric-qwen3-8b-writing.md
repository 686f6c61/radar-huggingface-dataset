# EstarHash/ProRubric-Qwen3-8B-Writing

## Resumen

ProRubric-Qwen3-8B-Writing es un checkpoint de 8.190.735.360 parametros derivado de Qwen/Qwen3-8B mediante aprendizaje por refuerzo con rubricas a nivel de protocolo (metodo ProRubric), desarrollado por el autor EstarHash y asociado al articulo "Scoring Higher, Answering Worse: Mitigating Reward Hacking in Rubric-Based RL via Protocol-Level Rubrics" (ICLR 2027, arXiv:2609.38847).

El modelo aborda el problema del reward hacking en el ajuste por RL basado en rubricas: en lugar de evaluar dimensiones de rubrica de forma aislada, ProRubric define dimensiones conjuntivas con clausulas explicitas de fallo, de modo que una puntuacion alta exige cumplir simultaneamente todos los requisitos del protocolo. El checkpoint presentado corresponde al dominio de escritura (Writing), semilla 42 y paso de RL 300.

Es relevante para equipos que quieran reproducir o aplicar alineacion por rubricas sobre un modelo base abierto de 8B con licencia Apache-2.0 y pesos en safetensors. No se ha publicado informacion sobre longitud de contexto efectiva tras el RL ni sobre idiomas soportados en la ficha del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-8B (detalles especificos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B y se ajusta mediante RL (PPO/GRPO) implementado con `verl` v0.8.0, con semilla 42 y 300 pasos de entrenamiento. El metodo ProRubric introduce dimensiones de rubrica conjuntivas a nivel de protocolo, acompanadas de clausulas de fallo explicitas, para reducir el reward hacking observado cuando el modelo optimiza la puntuacion del rubrica sin mejorar la calidad real de la respuesta.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset de RL, ni sobre si se aplicaron fases previas de SFT, RLHF o DPO adicionales. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio de escritura, objetivo del ajuste por RL.
- Optimizacion guiada por rubricas de protocolo con dimensiones conjuntivas y clausulas de fallo.
- Hereda las capacidades del modelo base Qwen/Qwen3-8B (razonamiento, codigo, matematicas, multilingue), aunque la ficha no documenta evaluaciones especificas tras el RL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de textos de marketing y copywriting con criterios de calidad explicitos: se pueden formular las rubricas de protocolo (tono, estructura, llamada a la accion, ausencia de afirmaciones no verificables) y usar el modelo para producir borradores que cumplan todas las dimensiones simultaneamente.
- Redaccion tecnica y documentacion de producto: util para generar guias y fichas donde el cumplimiento de requisitos (terminologia consistente, secciones obligatorias, avisos legales) es evaluable mediante rubricas conjuntivas.
- Evaluacion y reescritura de textos existentes: el modelo puede aplicarse a tareas de mejora iterativa donde cada iteracion debe satisfacer un conjunto de clausulas de fallo antes de considerarse valida.
- Investigacion en alineacion y reward hacking: sirve como checkpoint de referencia (semilla 42, paso 300) para reproducir experimentos de RL con rubricas a nivel de protocolo frente a rubricas por dimension aislada.
- Entrenamiento de modelos evaluadores o recompensas: los textos generados bajo protocolo ProRubric pueden usarse como datos de preferencia o de evaluacion para ajustar modelos de recompensa en dominio de escritura.
- Despliegue self-hosted con licencia permisiva: al publicarse en Apache-2.0 y safetensors, puede integrarse en pipelines internos de generacion de contenido sin restricciones de licencia comercial conocidas.
- Fine-tuning posterior en dominios de escritura especializados (legal, editorial, periodistico) partiendo de un modelo ya alineado por rubricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 16-17 GB para los 8,19B parametros, mas overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 9-10 GB; con 4 bits: alrededor de 5-6 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para despliegue en BF16; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 y tarjetas con 24 GB en BF16; en GPUs de 8-12 GB seria necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: al ser safetensors compatible con el ecosistema Qwen3, deberia poder cargarse con vLLM, TGI, llama.cpp (tras conversion a GGUF) u Ollama (tras empaquetado); el autor no documenta ninguna de estas opciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProRubric-Qwen3-8B-Writing | 8,19B | no disponible | RL con rubricas de protocolo (ProRubric) | Apache-2.0 | Hugging Face (56 descargas) |
| Qwen/Qwen3-8B | 8,19B | no disponible en la informacion | Base instructivo de Qwen | Apache-2.0 | Hugging Face |
| Otros checkpoints RL sobre Qwen3-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de ProRubric-Qwen3-8B-Writing frente al modelo base ni frente a alternativas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks ni evaluaciones cualitativas en la ficha; el rendimiento real frente a Qwen/Qwen3-8B es desconocido.
- El ajuste se limita al dominio de escritura (Writing); no hay evidencia de que las capacidades de codigo, matematicas o tool calling del modelo base se mantengan intactas tras 300 pasos de RL.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza el comportamiento multilingue.
- El articulo describe el problema del reward hacking en RL con rubricas; aunque el metodo busca mitigarlo, no hay datos publicados que cuantifiquen la mejora en este checkpoint concreto.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3-8B y del articulo asociado antes de produccion.
- Checkpoint con muy baja adopcion (56 descargas, 0 likes) y actualizado recientemente; no hay comunidad ni soporte documentado.
- No se documentan variantes cuantizadas oficiales; cualquier cuantizacion seria una conversion de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/EstarHash/ProRubric-Qwen3-8B-Writing
- Paper (OpenReview, ICLR 2027): https://openreview.net/forum?id=hNBtS0z51X
- Paper (arXiv): https://arxiv.org/abs/2609.38847
- Codigo: https://github.com/Estrellajer/ProRubric
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
