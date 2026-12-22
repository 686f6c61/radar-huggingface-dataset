# joshuaswarren/SelfForge-35B-Gen6-GGUF

## Resumen

SelfForge-35B-Gen6-GGUF es la version cuantizada en formato GGUF del modelo SelfForge-35B-Gen6, publicado por el usuario joshuaswarren en Hugging Face. Se trata de una "soup" de pesos (mezcla 0.80/0.20 con programacion WSD, warmup-stable-decay) promovida a partir de un modelo base del mismo autor, orientada a inferencia local con llama.cpp. El repositorio incluye dos cuantizaciones: Q4_K_M (35,5 GB) y Q8_0 (59,1 GB).

El modelo declara 55.518.065.792 parametros en los metadatos del Hub, aunque el nombre comercial indica "35B", lo que sugiere una arquitectura MoE con parametros activos inferiores al total; el conversor empleado (`Qwen4MoeForConditionalGeneration`) apunta a una arquitectura tipo Qwen4 MoE. La licencia es Apache 2.0 y el pipeline no esta declarado. Es relevante para desarrolladores que quieran ejecutar un modelo de gran tamano en hardware local o en servidores con llama.cpp sin depender de APIs externas.

La informacion publicada es muy escasa: no hay model card detallada del modelo base, ni idiomas declarados, ni benchmarks completos. Esta ficha refleja unicamente los datos disponibles y marca explicitamente lo que no se conoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el conversor `Qwen4MoeForConditionalGeneration` sugiere transformer MoE tipo Qwen4) |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Los unicos indicios tecnicos son: (1) el nombre del conversor usado en llama.cpp, `Qwen4MoeForConditionalGeneration`, que implica una arquitectura MoE de la familia Qwen4; (2) la descripcion "promoted 0.80/0.20 WSD soup", que indica una mezcla de pesos con proporcion 0.80/0.20 y programacion de learning rate WSD (warmup-stable-decay); y (3) la referencia a una evaluacion "canary 47/50 vs Gen-4 46/50" y "OptBench-v4 +0.0031" como criterios de promocion frente a la generacion anterior (Gen-4).

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales. La cuantizacion se realizo con llama.cpp build `b13494`, primera version cuyo conversor qwen4exp registra `Qwen4MoeForConditionalGeneration`; se requiere llama.cpp >= b13494 para cargar los ficheros.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Ejecucion local mediante llama.cpp.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Inferencia local en estacion de trabajo: con la cuantizacion Q4_K_M (35,5 GB) el modelo puede cargarse en una GPU con 48 GB de VRAM (A6000, L40S) o en un Mac con memoria unificada de 64 GB o superior usando llama.cpp, permitiendo prototipado sin coste de API.
- Despliegue en servidor con llama.cpp: el formato GGUF y la compatibilidad con `endpoints_compatible` permiten servir el modelo detras de una API compatible con OpenAI mediante `llama-server`, integrandolo en aplicaciones existentes que ya consumen ese contrato.
- Chat conversacional autoalojado: el tag `conversational` y el pipeline de generacion de texto lo hacen adecuado para asistentes internos donde los datos no deben salir de la infraestructura propia.
- Evaluacion comparativa de "model soups": investigadores que estudien tecnicas de fusion de pesos (WSD soup) pueden usar este modelo como referencia reproducible frente a Gen-4, dado que la model card reporta metricas canary (47/50 vs 46/50) y OptBench-v4 (+0.0031).
- Cuantizacion y benchmarking de llama.cpp: el par Q4_K_M / Q8_0 permite medir la degradacion de calidad y el ahorro de memoria entre ambas cuantizaciones en el mismo modelo base.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en GGUF, puede servir como punto de partida para experimentos de adaptacion con LoRA en entornos de investigacion, aunque requeriria volver a los pesos originales en safetensors del modelo base.

## Benchmarks y rendimiento

La unica metrica publicada en la model card es la evaluacion de promocion:

| Metrica | SelfForge-35B-Gen6 | SelfForge-35B-Gen-4 | Diferencia |
|---|---|---|---|
| Canary | 47/50 | 46/50 | +1 |
| OptBench-v4 | no disponible (solo delta) | no disponible | +0.0031 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~35,5 GB de pesos (mas overhead de contexto y KV cache, tipicamente 2-6 GB adicionales segun longitud de contexto); Q8_0 ~59,1 GB de pesos.
- GPU recomendadas: para Q4_K_M, A6000 (48 GB), L40S (48 GB) o H100/A100 de 80 GB con holgura; para Q8_0, A100/H100 80 GB.
- GPU de consumo: Q4_K_M no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en una sola tarjeta; seria necesario repartir entre varias GPU o usar offload a RAM del sistema. Q8_0 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: llama.cpp >= b13494 (requisito explicito de la model card), `llama-cli` (smoke-test realizado por el autor), `llama-server`, y cualquier frontend que consuma GGUF (Ollama, LM Studio, text-generation-webui) siempre que use un build de llama.cpp >= b13494.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo base ni de benchmarks publicados para establecer una comparativa rigurosa con alternativas de la misma categoria. La unica comparacion documentada es frente a la generacion anterior del propio autor (SelfForge-35B-Gen-4), con una mejora de 1 punto en canary (47/50 vs 46/50) y +0.0031 en OptBench-v4.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SelfForge-35B-Gen6-GGUF | 55,5 B (metadatos) | no disponible | Apache 2.0 | GGUF en HF |
| SelfForge-35B-Gen-4 | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Informacion muy escasa: no hay model card del modelo base, ni idiomas declarados, ni contexto, ni benchmarks estandar; evaluar su calidad en produccion requiere pruebas propias.
- Riesgo de alucinacion: no cuantificado; al no haber evaluaciones publicadas de factualidad, debe asumirse el riesgo habitual de los LLM.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base SelfForge-35B-Gen6, ya que la model card solo declara la del repositorio GGUF.
- Dependencia de version: requiere llama.cpp >= b13494; builds anteriores no reconoceran la arquitectura qwen4exp y fallaran al cargar.
- Requisitos de memoria elevados: incluso la cuantizacion Q4_K_M (35,5 GB) queda fuera de GPUs de consumo de 24 GB, lo que limita su despliegue a servidores o estaciones con 48 GB o mas.
- Procedencia y mantenimiento: el autor es un usuario individual, el modelo tiene 0 likes y fue creado en diciembre de 2026; no hay garantia de soporte continuado.
- El nombre "35B" no coincide con los 55,5 B declarados en los metadatos; si es MoE, el numero de parametros activos no esta publicado, lo que impide estimar con precision el coste por token.

## Enlaces

- Repositorio GGUF: https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-GGUF
- Modelo base: https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6
- llama.cpp: https://github.com/ggml-org/llama.cpp
