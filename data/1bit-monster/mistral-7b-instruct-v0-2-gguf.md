# 1bit-MONSTER/Mistral-7B-Instruct-v0.2-GGUF

## Resumen

Mistral-7B-Instruct-v0.2-GGUF es un repositorio espejo que redistribuye sin modificaciones el fichero cuantizado `mistral-7b-instruct-v0.2.Q4_K_M.gguf` publicado originalmente por TheBloke, derivado del modelo base `mistralai/Mistral-7B-Instruct-v0.2` de Mistral AI. El autor del repositorio (1bit-MONSTER) no ha cuantizado ni convertido los pesos: se limita a re-alojar los bytes de TheBloke en una revisión concreta y a acompanarlos de mediciones de rendimiento propias sobre hardware AMD Strix Halo.

El modelo subyacente es un transformer denso de 7.241.732.096 parámetros con licencia Apache 2.0, afinado para uso conversacional (chat). Esta ficha describe el artefacto GGUF tal como se distribuye en este repositorio, incluyendo la advertencia explícita del autor de que la cuantización Q4_K_M no alcanza su umbral de calidad interno (94,3 % de coincidencia top-1 frente al BF16, por debajo del 95 % que exigen para una cuantización "anunciada").

Su relevancia práctica es doble: por un lado, ofrece una vía de despliegue en CPU/GPU de gama consumer mediante llama.cpp o motores compatibles con GGUF; por otro, documenta con mediciones reproducibles (pp512 y tg128) el rendimiento real de esta cuantización en un Ryzen AI Max+ 395, lo que resulta útil para dimensionar despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral/Llama), no disponible el detalle exacto de capas y dimensiones en la información proporcionada |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (único fichero incluido en este repo); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base `Mistral-7B-Instruct-v0.2` es un transformer denso de aproximadamente 7,24 mil millones de parámetros, afinado por instrucciones a partir de la versión preentrenada de Mistral AI. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos no están disponibles en la model card del repositorio espejo.

El artefacto distribuido aquí es una cuantización Q4_K_M (bloques de 4 bits con escalas mixtas) generada por TheBloke y re-alojada sin cambios. El autor del repo mide la fidelidad de esta cuantización frente al BF16 del modelo original: 94,3 % de coincidencia top-1 y KLD medio de 0,0154 sobre 16 ventanas de 512 tokens de wikitext-2, evaluado en CPU el 2026-11-29. No hay innovaciones técnicas adicionales documentadas (ni decodificación especulativa, ni atención lineal, ni modo de razonamiento explícito).

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento y respuesta a instrucciones en formato chat, heredado del ajuste instruct del modelo base.
- Generación de código y matemáticas básicas, como capacidad general del modelo base (no hay benchmarks publicados en este repositorio que lo cuantifiquen).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Ejecución local mediante llama.cpp y motores compatibles con GGUF.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en este repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado en este repositorio.
- Visión, audio o modo thinking: no disponibles en este artefacto.

## Casos de uso

- Chat local en estación de trabajo: el fichero Q4_K_M de 4,4 GB de repo puede cargarse con llama.cpp o el motor 1bit (`1bit serve -m mistral-7b-instruct-v0.2.Q4_K_M.gguf --device hrx`) para asistentes conversacionales sin conexión, aprovechando que el modelo cabe en memoria unificada de equipos como el Ryzen AI Max+ 395.
- Prototipado de aplicaciones conversacionales: al ser compatible con endpoints, puede exponerse tras una API local para probar prompts y flujos de chat antes de migrar a una cuantización de mayor calidad o a un modelo mayor.
- Evaluación de cuantizaciones: el repositorio incluye métricas reproducibles (pp512, tg128, coincidencia top-1, KLD) que permiten comparar Q4_K_M frente a Q8_0 u otras variantes en el mismo hardware, útil para decidir el compromiso calidad/tamaño en producción.
- Inferencia en CPU o GPU integrada: con 48 tok/s de generación (tg128) y 2.052 tok/s de prefill (pp512) medidos en Strix Halo, es viable para tareas de resumen, clasificación y generación de respuestas en entornos sin GPU dedicada.
- Generación de texto por lotes en pipelines offline: el prefill alto permite procesar documentos largos en CPU/APU para tareas de extracción o reescritura, siempre que la ventana de contexto del modelo base sea suficiente (dato no disponible aquí).
- Base para ajuste o destilación: al estar bajo Apache 2.0, los pesos pueden reutilizarse en proyectos comerciales y modificarse, aunque para calidad conviene partir del BF16 o de un GGUF Q8_0 según recomienda el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se incluyen métricas de fidelidad de cuantización y de rendimiento de inferencia medidas por el autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 94,3 % | 16 × 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0154 | Mismo experimento |
| Umbral de calidad del autor | 95 % | El fichero queda por debajo |
| pp512 (prefill) | 2.052 ± 6 tok/s | Strix Halo, HRX, llama.cpp build 5776842df, `-ngl 99`, 2026-11-27 |
| tg128 (generación) | 48 ± 0,1 tok/s | Mismo experimento, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (Vulkan, retirado) | 1.192 tok/s | 2026-09, backend Vulkan ya eliminado |
| tg128 (Vulkan, retirado) | 38,0 tok/s | Mismo experimento anterior |

## Requisitos de hardware

- VRAM/memoria estimada: el fichero Q4_K_M ocupa aproximadamente 4,4 GB (tamaño del repo), por lo que requiere del orden de 4-5 GB de memoria para pesos más el espacio de contexto y buffers de llama.cpp.
- GPU recomendadas: no hay recomendaciones específicas en la información; las mediciones se hicieron en AMD Ryzen AI Max+ 395 (Radeon 8060S, memoria unificada) con el motor 1bit y llama.cpp.
- Cabe en GPU consumer: sí, por tamaño (4,4 GB) es apto para tarjetas con 6-8 GB o más de VRAM, aunque no hay mediciones publicadas en esas GPUs en este repo.
- Opciones de despliegue: llama.cpp (build 5776842df probado), motor 1bit (`1bit serve ... --device hrx`) y cualquier runtime compatible con GGUF; no se documentan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 48 tok/s de generación y 2.052 tok/s de prefill en Strix Halo con el motor 1bit; 38 tok/s y 1.192 tok/s respectivamente con el backend Vulkan retirado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este repo (Mistral-7B-Instruct-v0.2 Q4_K_M, espejo 1bit-MONSTER) | 7,24 B | No disponible | Apache 2.0 | 4,4 GB, 94,3 % top-1 vs BF16, 48 tok/s tg en Strix Halo |
| mistralai/Mistral-7B-Instruct-v0.2 (BF16 original) | 7,24 B | No disponible en esta ficha | Apache 2.0 | Referencia de calidad; requiere ~14-15 GB en BF16 |
| TheBloke/Mistral-7B-Instruct-v0.2-GGUF (origen) | 7,24 B | No disponible | Apache 2.0 | Mismos bytes que este repo; incluye múltiples cuantizaciones (Q2 a Q8, entre otras) |
| Mistral-7B-Instruct-v0.3 | 7,24 B | No disponible en esta ficha | Apache 2.0 | Versión posterior del mismo tamaño; no comparada con datos en esta información |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de rendimiento de tareas que permitan contrastar con modelos de otros autores.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del propio autor: 94,3 % de coincidencia top-1 frente al 95 % exigido; el autor recomienda usar Q8_0 o superior si importa la calidad.
- Es un espejo, no una cuantización propia: cualquier problema de los bytes de TheBloke se hereda sin cambios; el repo no ofrece garantías adicionales.
- Riesgo de alucinación: inherente a un modelo de 7 B afinado por instrucciones; no hay evaluación de factualidad en la información disponible.
- Contexto e idiomas: no disponibles en la información proporcionada, por lo que no se puede garantizar el comportamiento en ventanas largas ni en castellano.
- Tool calling, agentes y modo thinking no documentados: no asumir su disponibilidad en producción sin verificación previa.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar las atribuciones a Mistral AI y a TheBloke.
- Rendimiento medido en un único equipo (Strix Halo, una ventana en una máquina compartida): los valores de tok/s no son extrapolables sin medir en el hardware objetivo.
- El backend Vulkan fue retirado del motor 1bit; las cifras antiguas (1.192 / 38,0 tok/s) no son reproducibles con la versión actual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Mistral-7B-Instruct-v0.2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Cuantización original de TheBloke: https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.2-GGUF (revisión citada: 3a6fbf4a41a1d52e415a4958cde6856d34b2db93)
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER
