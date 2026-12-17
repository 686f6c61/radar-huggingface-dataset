# ChukarAI/Qwen3.8-27B-JAX-TPU

## Resumen

ChukarAI/Qwen3.8-27B-JAX-TPU es un port de inferencia en JAX/XLA del modelo Qwen/Qwen3.8-27B, desarrollado por Chukar AI y orientado a hardware TPU (específicamente Kaggle TPU v5e-8 y TPU v5 lite). No es un modelo nuevo ni un fine-tune de pesos: el repositorio contiene exclusivamente código, fixtures congelados e informes de validación, mientras que los pesos se descargan en streaming directamente desde el repositorio oficial de Qwen. El objetivo es ofrecer una implementación de referencia numérica en JAX con paridad estricta en FP32 frente a la implementación PyTorch oficial.

El modelo base es un decoder híbrido con 48 capas Gated DeltaNet y 16 capas de atención completa (atención completa en los índices donde `(i+1) % 4 == 0`), tamaño oculto 5120, FFN de 17.408 y vocabulario de 248.320 tokens. El port carga únicamente los 851 tensores del camino de texto (26.896 B parámetros, 53.792 GB en BF16) y excluye los 333 tensores visuales y 15 MTP del modelo original. La relevancia de este lanzamiento radica en que permite ejecutar un modelo de 27B en TPUs de 16,9 GB de HBM por chip mediante sharding TP=8 y carga en streaming, algo poco habitual en el ecosistema open source, dominado por CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder híbrido: 48 capas Gated DeltaNet + 16 capas de atención completa (atención completa en `(i+1) % 4 == 0`) |
| Parametros totales | 26.896 B (851 tensores del camino de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la model card; se han validado ejecuciones a 512, 1024 y 4096 tokens |
| Tipos de cuantizacion | BF16 para pesos almacenados, FP32 para activaciones y precisión `highest` en matmul |
| Idiomas soportados | en, eo, fa, de, fr, zh, ja, ko, it, es, ru, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, descargados en streaming desde Qwen/Qwen3.8-27B) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas Gated DeltaNet (una variante de atención lineal con estado recurrente) con capas de atención completa intercaladas cada cuatro capas. El hidden size es 5120, el FFN 17.408 y el vocabulario 248.320 tokens. Se aplica RoPE parcial con θ = 1e7 sobre 64 de las 256 dimensiones de cabeza. Los kernels de Gated DeltaNet provienen de Google MaxText (Apache 2.0), y las operaciones de capa replican exactamente la implementación oficial `qwen3_5` de Transformers.

El repositorio no incluye información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Lo que documenta es el port en sí: carga en streaming de un solo shard en RAM del host cada vez, sharding TP=8 sobre 8 chips TPU v5 lite, y re-replicación de las proyecciones k/v de atención completa porque 4 KV heads no pueden repartirse entre 8 dispositivos. La validación se realiza con paridad estricta FP32 contra PyTorch, priorizando corrección sobre velocidad.

## Capacidades

- Generación de texto autorregresiva con decodificación greedy (batch size 1 en la configuración validada).
- Razonamiento y generación de código heredados del modelo base Qwen3.8-27B.
- Capacidades multilingües según los 12 idiomas declarados en la model card (en, eo, fa, de, fr, zh, ja, ko, it, es, ru, hi).
- Soporte de contexto largo validado hasta 4096 tokens (con una falla de gate estricto documentada a esa longitud).
- Capacidades visuales y de predicción multi-token (MTP) del modelo base: excluidas en este port, que es text-only.
- Tool calling / function calling: no documentado en la información disponible para este port.

## Casos de uso

- Referencia numérica para portar modelos híbridos a JAX/TPU: el repositorio sirve como implementación de referencia con paridad FP32 verificada frente a PyTorch, útil para equipos que necesitan validar sus propias implementaciones de Gated DeltaNet en aceleradores no-CUDA.
- Investigación en arquitecturas híbridas atención lineal/atención completa: permite estudiar el comportamiento de las 48 capas DeltaNet y 16 de atención completa en hardware TPU con métricas de latencia y memoria publicadas.
- Ejecución de un modelo de 27B en TPUs de gama de entrada: con 12,9–15,3 GB de HBM por chip en TPU v5e-8, es una vía para experimentar con modelos grandes en Kaggle TPU gratuito o TPU VMs alquiladas sin GPUs de 80 GB.
- Benchmarking de compilación XLA: los tiempos de cold-start (≈901 s para la ejecución de 4K en tres pasos) y la separación entre TTFT en caliente y compilación sirven para planificar despliegues con XLA.
- Prototipado de pipelines de inferencia en streaming: el cargador que mantiene un solo shard en RAM del host es reutilizable para entornos con memoria de host limitada (~32,2 GB de cgroup en el contenedor de Kaggle).
- Evaluación multilingüe en TPU: los 12 idiomas declarados permiten probar generación en lenguas como persa, esperanto o hindi sobre infraestructura TPU, aunque sin benchmarks publicados que cuantifiquen la calidad por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento publicados son de latencia y memoria en TPU v5e-8, TP=8, batch size 1, decodificación greedy:

| Metrica | Valor |
|---|---|
| TTFT (prefill en caliente FP32) | 153 ms a 512 tokens · 309 ms a 1024 tokens |
| Latencia inter-token (decode en caliente FP32) | 17,3–18,1 ms/token a 512 · 19,2–19,9 ms/token a 1024 |
| HBM pico por chip | 12,932 GB (baseline P0) · 15,315 GB (ejecución 4K) |
| Compilación XLA en frío (ejecución 4K) | ≈901 s en tres pasos (590,0 + 2,5 + 308,4 s), excluida del TTFT |

No se han medido latencia y memoria frente a longitud de contexto, batch sizes mayores que 1 ni throughput.

## Requisitos de hardware

- VRAM/HBM estimada: 12,932 GB por chip en el baseline P0 y 15,315 GB por chip en la ejecución de 4K, sobre TPU v5 lite con 16,9 GB de HBM por chip.
- GPU recomendadas: no aplica; el port está diseñado para TPU. La model card menciona una referencia CUDA para PyTorch, pero no se publican requisitos de GPU.
- Cabe en GPU consumer: no disponible; el objetivo declarado es TPU v5e-8 (8 chips) y TP=1 para modelos más pequeños de la familia.
- Opciones de despliegue: JAX/XLA sobre TPU con `jax`, `jaxlib` y `libtpu` del entorno; no es un stack de serving (se describe como "Numerical Reference Engine"). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Memoria de host: ~32,2 GB de cgroup RAM en el contenedor de Kaggle; el cargador mantiene un solo shard en RAM cada vez.
- Latencia y throughput: TTFT de 153 ms a 512 tokens y 309 ms a 1024; 17,3–19,9 ms por token en decode en caliente; throughput no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChukarAI/Qwen3.8-27B-JAX-TPU | 26,896 B (texto) | Validado hasta 4096 tokens | TTFT 153 ms @512, 17,3–18,1 ms/token en TPU v5e-8 | Apache 2.0 | Hugging Face + GitHub |
| Qwen/Qwen3.8-27B | 27B (modelo completo, incluye visión y MTP) | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.8-9B / 4B / 2B / 0.8B (familia JAX/TPU) | 9B / 4B / 2B / 0.8B | no disponible | Paridad TP=8 y TP=1 verificada según release v1.1.0 | Apache 2.0 | GitHub Release v1.1.0 |

La comparativa se limita a la familia Qwen3.8 porque la información proporcionada no incluye datos de modelos de terceros con arquitectura híbrida DeltaNet comparable en TPU.

## Limitaciones y advertencias

- Falla documentada de un gate estricto a 4096 tokens: el propio autor lo declara en la model card, por lo que el contexto largo no está plenamente validado.
- Port text-only: excluye 333 tensores visuales y 15 MTP, de modo que no ofrece capacidades de visión ni predicción multi-token.
- No es un stack de serving: es una implementación de referencia numérica; no se han medido throughput, batch sizes mayores que 1 ni escalado con la longitud de contexto.
- Compilación XLA en frío muy costosa (≈901 s para la ejecución de 4K), lo que penaliza despliegues con reinicios frecuentes.
- Solo se ha validado con batch size 1 y decodificación greedy; no hay datos sobre sampling, beam search ni concurrencia.
- Dependencia de un stack JAX/libtpu concreto: la model card advierte de no reinstalar ni actualizar `jax`/`jaxlib`/`libtpu` en la imagen de Kaggle.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; heredados del modelo base Qwen3.8-27B.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio no incluye los pesos, que se rigen por la licencia de Qwen/Qwen3.8-27B.
- Repositorio con 0 descargas y tamaño de 0,0 GB: no contiene pesos, solo código y fixtures, por lo que requiere descarga adicional de 53,79 GB en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/ChukarAI/Qwen3.8-27B-JAX-TPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GitHub v1.0.0: https://github.com/ChukarAI/qwen3.8-27b-jax-tpu
- GitHub Release v1.1.0: https://github.com/ChukarAI/qwen3.8-27b-jax-tpu/releases/tag/v1.1.0
- Dataset de benchmarks: https://huggingface.co/datasets/ChukarAI/qwen-hybrid-jax-tpu-benchmarks
