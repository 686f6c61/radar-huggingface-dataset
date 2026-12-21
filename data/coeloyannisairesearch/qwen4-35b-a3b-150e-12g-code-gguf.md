# Coeloyannisairesearch/Qwen4-35B-A3B-150E-12G-Code-GGUF

## Resumen

Qwen4-35B-A3B-150E-12G-Code-GGUF es una cuantización GGUF en un único archivo del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Coeloyannisairesearch. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 256 expertos enrutados por capa, de los cuales esta build conserva 150, seleccionados específicamente para preservar la capacidad de generación de código. Incluye además la capa MTP (multi-token prediction) de borrador integrada para decodificación especulativa.

La build está diseñada para ejecutarse en aproximadamente 12 GiB de memoria con una ventana de contexto de 65.536 tokens, lo que la hace viable en equipos Apple Silicon de 24 GB. El repositorio ocupa 22,0 GB en disco, aunque la mayor parte corresponde a la tabla de embeddings n-gram por capa, que permanece en el lado de CPU y se lee de disco según necesidad.

Es relevante porque propone una estrategia alternativa a las cuantizaciones estándar de baja precisión: en lugar de reducir bits por peso, recorta el número de expertos activos por capa. El autor documenta con detalle sus mediciones y reconoce explícitamente que, para uso general, la cuantización UD-IQ1_M de Unsloth es mejor opción, reservando esta build para cargas centradas en código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 256 expertos enrutados por capa, con capa MTP de borrador integrada |
| Parámetros totales | 42.696.456.064 (según metadatos del Hub) |
| Parámetros activos | No disponible (la nomenclatura del modelo indica 3B activos, no confirmado en la información proporcionada) |
| Longitud de contexto | 65.536 tokens (configuración de referencia documentada) |
| Tipos de cuantización | GGUF; esta build usa selección de 150 de 256 expertos por capa con tabla de embeddings n-gram por capa; caché KV en q8_0 |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único, ~22 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura MoE de 256 expertos enrutados por capa. Esta build concreta aplica una técnica de poda de expertos: mantiene 150 de los 256 expertos por capa, elegidos para conservar la habilidad de programación, y añade la capa MTP integrada del modelo base para decodificación especulativa. No se trata de una cuantización por reducción de bits, sino de una reducción del número de expertos disponibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card menciona el uso de una tabla de embeddings n-gram por capa (`per_layer_token_embd`) que reside en CPU y se lee de disco, lo que explica que el archivo pese 22 GB pese a ejecutarse en ~12 GiB de memoria. El autor indica que la selección de expertos se evaluó contra un conjunto de 80 tareas de programación difíciles creadas después del lanzamiento del modelo base, nunca usadas para construir el archivo.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe.
- Generación y resolución de código, con ventaja medida en tareas de programación aisladas con tests.
- Razonamiento con modo de pensamiento (etiquetas think), con presupuesto configurable mediante `--reasoning-budget`.
- Tool calling / function calling: evaluado en 400 casos paralelos, con 332 aciertos frente a 342 de UD-IQ1_M.
- Decodificación especulativa mediante capa MTP integrada.
- Capacidad multilingüe declarada en los tags del repositorio.
- No se documentan capacidades de visión, audio ni agentes multi-paso; de hecho, el autor advierte que la evaluación independiente con trabajo multi-paso en terminal dio resultados inferiores.

## Casos de uso

- Generación de código en entornos con memoria limitada: con ~12 GiB de huella y 65.536 tokens de contexto, puede ejecutarse en un Apple Silicon de 24 GB para autocompletado y resolución de problemas de programación aislados, donde la build obtiene 99/160 frente a 78/160 de UD-IQ1_M.
- Asistencia de programación local sin GPU dedicada: el despliegue con llama.cpp y la tabla de embeddings en CPU permite usar el modelo en portátiles con memoria unificada, manteniendo el contexto largo necesario para repositorios medianos.
- Evaluación de estrategias de poda de expertos: útil para investigadores que quieran comparar selección de expertos frente a cuantización por bits en modelos MoE, dado que el autor publica metodología y resultados detallados.
- Tool calling en pipelines de automatización: los 332/400 casos resueltos permiten integrarlo en flujos que requieran invocación de funciones, aunque con rendimiento ligeramente inferior a UD-IQ1_M.
- Experimentación con decodificación especulativa: la capa MTP integrada permite probar configuraciones de borrador en llama.cpp sin añadir un modelo draft separado.
- Prototipado de asistentes conversacionales en inglés: el modelo soporta conversación multi-turno con contexto de 65.536 tokens, adecuado para prototipos donde la memoria es la restricción principal.
- No recomendado para recuperación factual amplia: el autor indica explícitamente que para conocimiento general conviene usar UD-IQ1_M (50/60 frente a 36/60 en MMLU-Pro con pensamiento limitado).

## Benchmarks y rendimiento

Mediciones del autor en llama.cpp b13002, Apple M5 de 24 GB, caché de contexto de 8 bits, presupuesto de pensamiento de 2.048 tokens salvo indicación contraria. Muestreo: temperatura 1.0, top-p 0.95, top-k 20, min_p 0, sin penalización de presencia.

| Métrica | Esta build | UD-IQ1_M | 192E-11G (release anterior) |
|---|---|---|---|
| Memoria a 65.536 de contexto | 12.010 MiB | 12.196 MiB | 10.957 MiB |
| Velocidad (tokens/s, generación) | 37,4 | 44,2 | 41,4 |
| Hard coding, 80 tareas × 2 semillas | 99/160 | 78/160 | 75/160 |
| Tareas de hard coding resueltas al menos una vez (de 80) | 64 | 46 | 46 |
| Hard coding, primeras 20 tareas, pensamiento sin límite | 19/20 | 13/20 | — |
| Tool calls, 400 casos paralelos | 332/400 | 342/400 | 341/400 |
| HumanEval+ (164), contexto 32.768 | 142/164 | — | 141/164 |
| MMLU-Pro (60 preguntas), contexto 32.768 | 36/60 | 50/60 | 44/60 |
| MMLU-Pro (60 preguntas), pensamiento sin límite | 38/60 | 52/60 | — |

El autor reporta que la ventaja en hard coding frente a UD-IQ1_M es de +21 de 160 con intervalo bootstrap del 95 % de +7 a +35 y p = 0,007 en test exacto de signos. La desventaja en MMLU-Pro sin límite de pensamiento es de 38/60 frente a 52/60, con p = 0,003. Una prueba ciega independiente publicada por un lector no reprodujo la ventaja en código y situó esta build por detrás de UD-IQ1_M en conjunto.

## Requisitos de hardware

- VRAM/memoria estimada: ~12 GiB a 65.536 tokens de contexto, medido como huella pico del servidor (chip + proceso) en Apple M5 de 24 GB.
- GPU recomendadas: no se documentan GPUs dedicadas; las mediciones son en Apple Silicon. Por tamaño, cabría en GPUs consumer de 16 GB o más, pero no hay datos de rendimiento en esas plataformas.
- Cabe en consumer: sí, en Apple Silicon de 24 GB con la configuración documentada; requiere mantener `per_layer_token_embd` en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `-c 65536 -ctk q8_0 -ctv q8_0 -ot per_layer_token_embd=CPU --jinja --reasoning on --reasoning-budget 2048`). El repositorio está marcado como compatible con endpoints.
- Latencia y throughput: 37,4 tokens/s de generación en Apple M5 de 24 GB, aproximadamente un 15 % más lento que UD-IQ1_M (44,2 tokens/s). En hard coding sin límite de pensamiento, ~155 s por tarea frente a 113 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hard coding | MMLU-Pro | Licencia |
|---|---|---|---|---|---|
| Esta build (150E-12G-Code) | 42,7B totales | 65.536 | 99/160 | 36/60 (38/60 sin límite) | Apache 2.0 |
| Qwen4-35B-A3B UD-IQ1_M (Unsloth) | ~35B (cuantizado IQ1_M) | 65.536 | 78/160 | 50/60 (52/60 sin límite) | Apache 2.0 (modelo base) |
| Qwen4-35B-A3B-192E-11G-GGUF | 42,7B totales | No disponible | 75/160 | 44/60 | Apache 2.0 |

## Limitaciones y advertencias

- El propio autor recomienda UD-IQ1_M para uso general a 12 GB: esta build solo destaca en código.
- Una prueba ciega independiente no reprodujo la ventaja en código y la situó por detrás de UD-IQ1_M en conjunto.
- En conocimiento general (MMLU-Pro) la brecha es de 14 puntos con pensamiento limitado y de 14 puntos sin límite, con p = 0,003.
- Sin límite de pensamiento, la build genera mucho más texto en preguntas de conocimiento: mediana de ~1.880 tokens frente a ~420, y 7 de 60 respuestas agotaron el límite de 32.768 tokens sin terminar.
- La ventaja en tool calling no está demostrada: 332/400 frente a 342/400, p = 0,27.
- Las tareas de hard coding son problemas aislados con tests; no cubren trabajo multi-paso en terminal, donde la evaluación independiente da resultados inferiores.
- La mayoría de puntuaciones se midieron con el pensamiento limitado a 2.048 tokens, lo que afectó a 116 de 160 intentos en esta build.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; la debilidad en MMLU-Pro sugiere menor fiabilidad en recuperación factual.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones del modelo base Qwen/Qwen4-35B-A3B deben verificarse por separado.
- El archivo debe ejecutarse con la tabla de embeddings en CPU; moverla a GPU elevaría la memoria muy por encima de 12 GiB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Coeloyannisairesearch/Qwen4-35B-A3B-150E-12G-Code-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release anterior del autor: https://huggingface.co/Coeloyannisairesearch/Qwen4-35B-A3B-192E-11G-GGUF
- Cuantización de referencia UD-IQ1_M de Unsloth: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
