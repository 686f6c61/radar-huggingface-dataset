# aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-4.0bpw-mixed

## Resumen

Muse-Glimmer-1.5-30B-assistant-EXL3-4.0bpw-mixed es una cuantización EXL3 de 4,0 bits por peso (bpw) en precisión mixta del drafter DFlash-2 del modelo Muse-Glimmer-1.5-30B-assistant, publicada por aktor-lab. No es un modelo generativo completo, sino un componente de decodificación especulativa: un drafter de bloques (`DFlash2DraftModel`, `block_size=16`) que predice tokens candidatos que el modelo objetivo de 30B verifica en paralelo. Su función es acelerar la inferencia del modelo objetivo sin degradar la calidad de la salida.

El repositorio ocupa 1,708 GB (1,590 GiB), un 69,2 % menos que el maestro BF16 de 5,544 GB, y está pensado para ejecutarse con ExLlamaV3 (`EXL3`, `mul1`) sobre GPUs Blackwell y DGX Spark. Según las mediciones del autor en un gate greedy emparejado de 32 prompts, logra una aceptación media de `tau=2.8326` (+0,0202 frente a BF16) y 139,21 t/s, un 1,64x sobre el objetivo sin decodificación especulativa (84,81 t/s) y un 16,1 % más rápido que el drafter BF16. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (`DFlash2DraftModel`) para decodificación especulativa por bloques sobre el modelo objetivo Muse-Glimmer-1.5-30B-assistant |
| Parametros totales | 853.725.440 (metadatos del Hub para los pesos publicados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo; calibración con filas de 4K) |
| Tipos de cuantizacion | EXL3 `mul1` trellis codebook, receta mixta: k/v=6, fc+q/o=5, up=4, gate/down=3.5 (3,99 bpw efectivos); `-rcp` preserva 10 conv `kernel_projections` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3), librería `exllamav3` |

## Arquitectura y entrenamiento

El drafter es un modelo de predicción por bloques de 16 tokens (`block_size=16`) que se engancha a cinco capas del modelo objetivo (`target_layer_ids=[1, 13, 25, 37, 49]`) y utiliza el token de máscara `201818`. No se ha entrenado desde cero en este repositorio: es una cuantización calibrada del drafter maestro BF16 `meta-models/Muse-Glimmer-1.5-30B-assistant`. La calibración se realizó con ExLlamaV3 v1.7.4 sobre 7,70 GB de Hessians de activación capturados en el objetivo, procedentes de 260 filas coherentes de 4K (967.313 tokens de contexto y 4.160 bloques de draft), separando las entradas de `q_proj` (solo bloque) de las de `k/v_proj` (contexto más bloque). El proceso completo requirió 8,5 millones de pasos en una RTX PRO 6000.

La innovación principal es la receta de precisión mixta por tipo de tensor: se asignan 6 bits a k/v, 5 a fc y q/o, 4 a up y 3,5 a gate/down, con lo que se obtiene un tamaño efectivo de 3,99 bpw. Se preservan en BF16 los 10 `kernel_projections` de convolución y se restaura byte a byte el BF16 tras la compilación. El autor verificó 36/36 lineales EXL3 y 45/45 tensores BF16 (convoluciones, selectores y normas) con SHA-256, sin NaN ni Inf. La consecuencia práctica es un drafter más pequeño que el QAT NVFP4 de 1,870 GB con mayor tasa de aceptación.

## Capacidades

- Decodificación especulativa por bloques de 16 tokens sobre el modelo objetivo Muse-Glimmer-1.5-30B-assistant.
- Aceleración de la generación autorregresiva: 139,21 t/s frente a 84,81 t/s del objetivo sin drafter (1,64x).
- Aceptación por dominio medida: agentic `tau=3.1236`, código `2.7881`, prosa `2.6478`.
- Paridad greedy de 26/32 frente al objetivo batch-1 en 7.481 tokens, con las mismas posiciones de primera divergencia (`41, 60, 103, 162, 197`).
- Integración con ExLlamaV3 (`exllamav3`) y despliegue en GPUs Blackwell y DGX Spark.
- No es un modelo de chat ni de generación autónoma: no produce respuestas por sí mismo, solo candidatos para verificación.
- Soporte de tool calling, agentes, visión o audio: no disponible (depende del modelo objetivo, no del drafter).

## Casos de uso

- Servicio de chat de baja latencia: acoplar el drafter al objetivo EXL3 4.0 bpw en ExLlamaV3 para reducir el tiempo por token en un 39 % (de 84,81 a 139,21 t/s) en despliegues interactivos de un solo usuario.
- Generación de código en IDE o CI: el dominio de código muestra `tau=2.7881`, por lo que la aceptación se mantiene alta en completados de código y la latencia percibida baja en asistentes de autocompletado.
- Flujos agénticos multi-paso: con `tau=3.1236` en el dominio agentic, es el escenario donde el drafter rinde mejor; útil en bucles de tool calling con muchas llamadas cortas.
- Redacción y resumen de prosa: `tau=2.6478` sigue por encima del BF16 global, adecuado para pipelines de generación de documentos donde el coste por token importa.
- Despliegue en DGX Spark o estación Blackwell: el tamaño de 1,590 GiB deja margen de VRAM para el objetivo de 30B cuantizado en el mismo equipo.
- Evaluación comparativa de drafters: usar la matriz publicada (BF16, 4.0, 5.0 y 6.0 bpw) para elegir el punto de la escalera según VRAM y velocidad objetivo.
- Reproducción de integridad: verificar `SHA256SUMS.txt` y los 36/36 lineales EXL3 en pipelines de auditoría de modelos cuantizados.

## Benchmarks y rendimiento

Matriz de drafters publicada por el autor (gate greedy emparejado de 32 prompts: 11 de código, 10 de prosa, 11 agentic; `max_new_tokens=256`; objetivo EXL3 4.0 bpw; línea base sin drafter 84,81 t/s):

| Drafter | Tamano (GB / GiB) | vs BF16 | Receta | tau medio | delta_tau | t/s | Speedup vs plano |
|---|---:|---:|---|---:|---:|---:|---:|
| BF16 maestro | 5,544 GB | base | BF16 sin cuantizar | 2,8124 | 0,0000 | 119,93 | 1,41x |
| 4.0 bpw mixed (este repo) | 1,708 / 1,590 | -69,2 % | k/v=6, fc+q/o=5, up=4, gate/down=3.5 | 2,8326 | +0,0202 | 139,21 | 1,64x |
| 5.0 bpw | 2,031 / 1,892 | -63,4 % | EXL3 5-bit entero (`mul1`) | 2,8209 | +0,0085 | 138,18 | 1,63x |
| 6.0 bpw | 2,351 / 2,189 | -57,6 % | EXL3 6-bit entero (`mul1`) | 2,8113 | -0,0011 | 134,02 | 1,58x |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores miden aceptación y velocidad de decodificación especulativa, no calidad del modelo objetivo.

## Requisitos de hardware

- VRAM para el drafter: 1,708 GB en disco y 1,590 GiB en memoria; hay que sumar la del objetivo Muse-Glimmer-1.5-30B-assistant EXL3 4.0 bpw.
- GPU recomendadas: Blackwell (RTX PRO 6000 usada para calibración) y DGX Spark, según las etiquetas del repositorio.
- GPU de consumo: no disponible como dato explícito; el tamaño del drafter es compatible con GPUs de 16-24 GB solo si el objetivo también cabe en la misma VRAM.
- Despliegue: ExLlamaV3 (`exllamav3`, `EXL3`, `mul1`); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 139,21 t/s de decodificación con el objetivo 4.0 bpw en la configuración medida; 1,64x sobre el objetivo sin drafter.

## Comparativa con modelos similares

| Modelo | Tamano | tau medio | t/s | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este drafter (4.0 bpw mixed) | 1,708 GB | 2,8326 | 139,21 | Apache-2.0 | Hugging Face (aktor-lab) |
| Drafter 5.0 bpw | 2,031 GB | 2,8209 | 138,18 | Apache-2.0 | Hugging Face (aktor-lab) |
| Drafter 6.0 bpw | 2,351 GB | 2,8113 | 134,02 | Apache-2.0 | Hugging Face (aktor-lab) |
| Drafter BF16 maestro | 5,544 GB | 2,8124 | 119,93 | Apache-2.0 | Hugging Face (meta-models) |
| Drafter QAT NVFP4 | 1,870 GB | no disponible | no disponible | no disponible | mencionado en la model card |

No se dispone de comparativas con drafters de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: sin el objetivo Muse-Glimmer-1.5-30B-assistant no genera respuestas útiles.
- El gate de aceptación se midió con 32 prompts y 256 tokens nuevos; el rendimiento puede variar con otros dominios y longitudes.
- La paridad greedy es 26/32 frente al objetivo batch-1; las divergencias se atribuyen a empates FP16 entre GEMM batch-16 y GEMV batch-1, pero no es paridad exacta.
- La cuantización EXL3 requiere ExLlamaV3; no hay pesos GGUF ni compatibilidad declarada con llama.cpp, Ollama o vLLM.
- Los idiomas soportados no están declarados en el repositorio; dependen del modelo objetivo.
- Riesgo de sesgos y alucinación: no evaluado en esta ficha; heredado del modelo objetivo.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base y los pesos del objetivo tienen sus propias condiciones que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-4.0bpw-mixed
- Modelo base (drafter maestro): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Objetivo EXL3 4.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw
- Escalera EXL3 (6.0 / 5.0 / 3.5 / 3.0 bpw): https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-6.0bpw , https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-5.0bpw , https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.5bpw , https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.0bpw
- Colección Muse-Glimmer-1.5-30B EXL3: https://huggingface.co/collections/aktor-lab/muse-glimmer-15-30b-exl3-6b25c3b6fa481a4771dceb0d
- Repositorio GitHub Hyperflare: https://github.com/aktor-lab/Muse-Glimmer-1.5-30B-Hyperflare
- Manifiesto de integridad: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-4.0bpw-mixed/blob/main/SHA256SUMS.txt
- Web del autor: https://aktorlab.com
- Redes del autor: https://x.com/AktorLab , https://x.com/lasse_ai , https://x.com/niklaslenz_ai
