# ChukarAI/Qwen3.5-0.8B-JAX-TPU

## Resumen

Qwen3.5-0.8B-JAX-TPU es un port de inferencia en JAX/XLA del modelo Qwen/Qwen3.5-0.8B, desarrollado por ChukarAI y orientado especificamente a TPU v5e-8 (8 chips TPU v5 lite con 16,9 GB de HBM por chip). No se trata de un modelo nuevo con pesos propios: el repositorio contiene unicamente la model card, mientras que los pesos se transmiten en streaming directamente desde el checkpoint original de Qwen (revision `2fc06364715b967f1860aea9cf38778875588b17`). El codigo de inferencia vive en la release v1.1.0 del repositorio GitHub del autor.

El modelo subyacente es un decoder hibrido de 24 capas que combina 18 capas Gated DeltaNet con 6 capas de atencion completa (una de atencion completa cada cuatro capas), tamano oculto 1024, FFN de 3584, vocabulario de 248.320 tokens y dimension de cabeza 256. El port carga exclusivamente los 320 tensores de la ruta de texto (1,50 GB en BF16), excluyendo los tensores visuales y de MTP, por lo que la release es solo texto.

La relevancia de esta ficha es acotada: es un artefacto de ingenieria para ejecutar un modelo pequeno en hardware TPU con JAX, no una propuesta de modelo con benchmarks propios. Su interes practico reside en la validacion de paridad numerica frente a una referencia, el soporte de carga en streaming y la posibilidad de reproducirlo en entornos gratuitos como Kaggle o Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido decoder: 18 capas Gated DeltaNet + 6 capas de atencion completa (atencion completa cada 4 capas) |
| Parametros totales | 0,8B (heredados de Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4096 tokens en el ambito validado del port |
| Tipos de cuantizacion | BF16 en pesos almacenados, activaciones FP32; no se documentan otros formatos |
| Idiomas soportados | en, eo, fa, de, fr, zh, ja, ko, it, es, ru, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carga en streaming desde el checkpoint de Qwen); el repo solo contiene la card |
| Capas (GDN + full) | 24 (18 + 6) |
| Tamano oculto | 1024 |
| FFN | 3584 |
| Vocabulario | 248.320 |
| Dimension de cabeza | 256 |
| `lm_head` | atado (tied) |
| Tensores de texto | 320 |
| Payload de texto almacenado (BF16) | 1,50 GB |
| HBM de malla tras carga (TP=8) | 2,11 GB |
| TP validado | TP=8 |
| Hardware objetivo | TPU v5e-8 (8 x TPU v5 lite, 16,9 GB HBM por chip) |
| Libreria | jax |

## Arquitectura y entrenamiento

El port reproduce la arquitectura del checkpoint original de Qwen3.5-0.8B: un decoder hibrido que intercala capas Gated DeltaNet (un mecanismo de estado lineal con compuerta) con capas de atencion completa cada cuatro capas. Esta combinacion busca reducir el coste de atencion en secuencias largas manteniendo la capacidad de recuperacion de las capas de atencion completa. La geometria es compacta: 24 capas, oculto 1024, FFN 3584, cabeza de 256 dimensiones y vocabulario de 248.320 entradas con `lm_head` atado.

No se aportan datos sobre el entrenamiento del modelo base en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. El trabajo de ChukarAI no entrena pesos; implementa la ruta de forward en JAX/XLA, la carga en streaming de safetensors y un CLI de paridad que compara logits y secuencias de tokens contra una referencia precalculada. La innovacion tecnica destacable es precisamente esa infraestructura de validacion: un informe de referencia reconstruible sin PyTorch ni tokenizer en el camino de comparacion, mas sumas SHA256 para verificar artefactos.

## Capacidades

- Generacion de texto autorregresiva en modo greedy (decodificacion voraz), unico modo validado en esta release.
- Ruta solo texto: los tensores visuales y de MTP quedan excluidos de la carga.
- Soporte multilingue heredado del modelo base: ingles, esperanto, persa, aleman, frances, chino, japones, coreano, italiano, espanol, ruso e hindi.
- Carga en streaming de pesos desde el repositorio de Hugging Face, sin descargar el checkpoint completo a disco.
- Validacion de paridad numerica frente a una referencia publicada (informe y logits en el dataset de benchmarks del autor).
- Ejecucion con particionado de tensor en 8 chips (TP=8) sobre TPU v5e.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Validacion de ports a JAX/TPU: el CLI de paridad compara logits y secuencias de tokens contra la referencia publicada, lo que permite verificar que una implementacion nueva reproduce el comportamiento del checkpoint original antes de desplegarla.
- Investigacion de arquitecturas hibridas: las 18 capas Gated DeltaNet y 6 de atencion completa se pueden instrumentar en JAX para medir coste y comportamiento por capa sin depender de PyTorch.
- Experimentacion docente en TPU: al caber en el HBM de una TPU v5e-8 (pico de 1,53 GB) y en el de una TPU v2-8 de Colab (8 GB por nucleo), sirve para practicas de paralelismo de tensor y sharding con XLA.
- Prototipado de pipelines de inferencia en streaming: el patron de carga progresiva de safetensors es reutilizable para servir modelos pequenos en entornos con memoria de host limitada (RSS pico de 8,571 GB en la ejecucion de referencia).
- Generacion de texto multilingue de bajo coste: para tareas de completado o clasificacion en los doce idiomas soportados, con contexto de hasta 4096 tokens, en un solo chip o malla pequena.
- Benchmarking de infraestructura: las latencias publicadas (prefill BF16 de 13,13 ms para 512 tokens y 23,42 ms para 1024; decodificacion caliente de 5,76 ms/token) permiten comparar configuraciones de compilacion XLA y topologias de malla.
- Reproducibilidad de resultados: el dataset de benchmarks con informes, logits y `SHA256SUMS.txt` facilita auditorias de terceros sobre la implementacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos publicados son de rendimiento de la implementacion en TPU v5e-8 con batch size 1 y decodificacion greedy:

| Metrica | Valor |
|---|---|
| Tiempo de carga | ~3,138 s |
| RSS pico en host | ~8,571 GB |
| HBM pico | ~1,526 GB |
| Prefill BF16 (512 tokens) | 13,13 ms |
| Prefill BF16 (1024 tokens) | 23,42 ms |
| Decodificacion caliente BF16 | 5,76 ms/token |
| TP validado | 8 |

## Requisitos de hardware

- VRAM/HBM estimada: pico de 1,526 GB de HBM por malla en la ejecucion de referencia con TP=8; 2,11 GB de HBM de malla tras la carga, incluyendo tensores replicados y buffers de runtime.
- GPU: no aplica al camino validado; el pipeline no requiere GPU en ninguna etapa. El `torch` que se instala es la build de CPU, usado solo por el lector de safetensors BF16.
- TPU recomendadas: TPU v5e-8 (8 chips, 16,9 GB HBM por chip), tanto en Kaggle como en Google Cloud TPU VM.
- Hardware de consumo: no procede; el objetivo es TPU. En Colab, la TPU v2-8 gratuita (8 GB de HBM por nucleo) deberia acomodar el modelo segun los picos publicados, aunque el autor advierte que no se ha verificado ninguna ejecucion en Colab.
- Despliegue: JAX + XLA con `libtpu`; el CLI `run_tpu.py` y `compare_parity.py` de la release v1.1.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 13,13 ms (512 tokens) y 23,42 ms (1024 tokens); decodificacion de 5,76 ms/token en caliente, con batch size 1 y sin sampling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JAX-TPU (este) | 0,8B | 4096 tokens (ambito validado) | Port JAX/XLA para TPU v5e-8, solo texto | apache-2.0 | Card en HF; codigo en release de GitHub; pesos en streaming desde Qwen |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible en la informacion | Checkpoint original (incluye ruta visual y MTP) | apache-2.0 | Hugging Face |
| Qwen3.8-27B-JAX-TPU (ChukarAI) | 27B | no disponible en la informacion | Port JAX/TPU del mismo autor, mayor escala | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento de calidad entre estas opciones; la comparacion se limita a parametros, ambito y disponibilidad.

## Limitaciones y advertencias

- Ambito restringido: batch size 1, solo decodificacion greedy, solo texto y contexto de hasta 4096 tokens. No hay sampling ni soporte de batch mayor.
- El repositorio de Hugging Face no contiene pesos: solo la model card. Los pesos se transmiten desde el checkpoint de Qwen y el codigo reside en una release de GitHub, lo que anade una dependencia externa para reproducir.
- Requiere 8 dispositivos TPU y una pila JAX/jaxlib/libtpu emparejada; en Kaggle se advierte explicitamente de no reinstalar ni actualizar esas librerias.
- La ejecucion en Colab no esta verificada; la viabilidad se infiere de los picos de memoria publicados.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de toxicidad para este port ni para el modelo base en la informacion disponible.
- Idiomas: aunque se listan doce idiomas, no se aportan metricas de calidad por idioma; el rendimiento en lenguas de bajos recursos como el esperanto o el persa no esta cuantificado.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Qwen y de los artefactos de referencia antes de un despliegue en produccion.
- El modelo de 0,8B tiene capacidad limitada para razonamiento complejo y generacion de codigo; no se han publicado evaluaciones que respalden su uso en tareas de alta exigencia.
- Las cifras de latencia corresponden a una topologia y compilacion concretas; no deben extrapolarse a otras configuraciones sin medir.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/ChukarAI/Qwen3.5-0.8B-JAX-TPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Release v1.1.0 en GitHub: https://github.com/ChukarAI/qwen3.8-27b-jax-tpu/releases/tag/v1.1.0
- Dataset de benchmarks y paridad: https://huggingface.co/datasets/ChukarAI/qwen-hybrid-jax-tpu-benchmarks
- Model card del port de 27B del mismo autor: https://huggingface.co/ChukarAI/Qwen3.8-27B-JAX-TPU
