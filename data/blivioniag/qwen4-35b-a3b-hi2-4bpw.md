# BlivionIaG/Qwen4-35B-A3B-HI2-4bpw

## Resumen

Qwen4-35B-A3B-HI2-4bpw es un checkpoint cuantizado a 4 bits del modelo multimodal Qwen4-35B-A3B, publicado por el usuario BlivionIaG mediante su herramienta de cuantizacion `hi2` v5.0. Se trata de una cuantizacion post-entrenamiento (PTQ) orientada especificamente al despliegue en GPUs AMD de arquitectura RDNA2 (`gfx1030`), servida a traves del fork `vllm-rdna`. El modelo base es un transformer MoE multimodal (image-text-to-text) de Qwen, con 40 capas y 256 expertos enrutados por capa, de los que 8 se activan por token.

El checkpoint reduce el modelo original de 105,84 GiB a 39,94 GiB (2,65x mas pequeno), manteniendo una mezcla de pesos del 97,18 % en INT4 y 2,82 % en INT8, con un bpw medido de 4,2572. Emplea tablas de filas INT8 (`int8row`) para los embeddings, incluyendo 128 fragmentos de embeddings n-gram PLE que suman 19,37 GiB. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia radica en que permite ejecutar un MoE multimodal de gran tamano en hardware AMD consumer/prosumer (Radeon PRO V620) con un rendimiento medido de 51,6 tok/s en decodificacion mono-stream y 15.176 tok/s en prefill. Es un artefacto de nicho, orientado a entornos AMD RDNA2 con vLLM modificado, y no un modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), 40 capas, 256 expertos enrutados por capa, 8 activos por token; incluye atencion, atencion lineal, expertos compartidos, vision tower y MTP |
| Parametros totales | 27.401.678.270 (safetensors del checkpoint cuantizado); modelo base: 113.646.722.552 B (105,84 GiB) |
| Parametros activos | 8 de 256 expertos enrutados por token (modelo base etiquetado como A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (97,18 % de los lineales) + INT8 plano (2,82 %); activaciones INT8 simetricas por token; tablas de filas INT8 (`int8row`) para embeddings; 4,2572 bpw medido |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, 42.889.944.988 B); libreria vllm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas y 256 expertos enrutados por capa (8 activos por token), e incorpora componentes de atencion lineal, expertos compartidos, una torre de vision y un modulo MTP (multi-token prediction). El checkpoint cuantizado conserva 1.006 tensores sin cuantizar (normas, routers, mezcladores de hyper-connection, proyecciones de estado conv/GDN, torre de vision y MTP) con `dense_dtype = preserve`.

La cuantizacion se realizo con `hi2` v5.0 aplicando INT8 simetrico por fila (`int8row`) en la entrada, embeddings n-gram (PLE) y una transformacion 1D FWHT-128 (`col_seed = 0x12345678`), codebooks `gauss_lm_i8`, `row_group = 64` y activaciones INT8 simetricas por token (`pertok_sym_int8`). Se usaron 262.144 tokens de calibracion; 4.938 expertos con pocos impactos recurrieron a PTQ solo de pesos (`expert_min_tokens = 128`). No se aplico quantizacion consciente del entrenamiento (`qad = false`). No se dispone de informacion sobre el entrenamiento original del modelo base (composicion del dataset, tokens, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (pipeline `image-text-to-text`).
- Procesamiento de imagenes y texto combinados (torre de vision preservada sin cuantizar).
- Razonamiento multi-paso y generacion de codigo (heredado del modelo base, sin benchmarks publicados en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Decodificacion con MTP (multi-token prediction) preservado en el checkpoint.

## Casos de uso

- Despliegue en GPUs AMD RDNA2: el checkpoint esta disenado para servirse con `vllm-rdna` en GPUs `gfx1030` (por ejemplo, Radeon PRO V620), permitiendo ejecutar un MoE multimodal de 35B en hardware AMD sin GPUs NVIDIA.
- Inferencia multimodal en produccion con vLLM: al usar el pipeline `image-text-to-text`, puede integrarse en servicios de descripcion de imagenes, VQA o analisis de documentos con imagenes, siempre que el backend soporte la cuantizacion `hi2`.
- Servicio de chat multi-turno: el modelo base es conversacional; el checkpoint permite servir conversaciones con prefill medido de 15.176 tok/s en TP=4, adecuado para cargas con prompts largos.
- Prototipado e investigacion en hardware AMD: util para investigadores que quieran evaluar modelos MoE multimodales en entornos RDNA2 sin acceso a NVIDIA, con un coste de memoria de 39,94 GiB.
- Generacion de codigo asistida: el modelo base soporta generacion de codigo; el checkpoint permite desplegarlo en infraestructura AMD para asistentes de codigo internos.
- Analisis de imagenes con contexto textual: al preservar la torre de vision, puede usarse para tareas de image-to-text como alt-text, moderacion visual o extraccion de informacion de capturas.
- Benchmarking de cuantizacion: sirve como referencia para comparar la perdida numerica de `hi2` frente a otras tecnicas (perplexity servida de 8,02 sobre 5.381 tokens).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decodificacion mono-stream (256 tokens) | 51,6 tok/s |
| Prefill (2.472 tokens) | 15.176 tok/s |
| Perplexity servida (5.381 tokens, 8 slices) | 8,02 |
| BPW medido | 4,2572 (avg_bpw 4,2580) |
| NMSE `embed_tokens` | 1,123e-4 |
| NMSE PLE n-gram embeddings | 4,175e-5 – 4,183e-5 |
| Min cosine PLE | 0,999897 |
| Peor perdida de energia no ponderada (8 tensores) | 0,01207 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 39,94 GiB en disco; en inferencia con TP=4 y `dtype=float16` se sirvio en 4x Radeon PRO V620 (cada una con 32 GB), es decir, aproximadamente 128 GB agregados.
- GPU recomendadas: Radeon PRO V620 (`gfx1030`) con TP=4 segun la verificacion del autor; otras GPUs RDNA2 con soporte en `vllm-rdna`.
- Cabe en consumer GPU: no de forma individual; requiere multiples GPUs o una GPU con al menos 40 GB libres para los pesos, mas overhead de activaciones y KV cache.
- Opciones de despliegue: `vllm-rdna` (fork especifico con `--quantization hi2`); no se indica soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 51,6 tok/s en decodificacion mono-stream y 15.176 tok/s en prefill con TP=4 sobre 4x Radeon PRO V620.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HI2-4bpw | 27,4 B (checkpoint) / 113,6 B (base) | no disponible | INT4+INT8 (`hi2`) | Apache-2.0 | AMD RDNA2 (`gfx1030`) |
| Qwen/Qwen4-35B-A3B (base) | 113,6 B | no disponible | BF16/FP16 | Apache-2.0 | NVIDIA/AMD generico |
| Otras cuantizaciones 4-bit del mismo base (GPTQ/AWQ) | no disponible | no disponible | INT4 | Apache-2.0 | NVIDIA (vLLM estandar) |

No se dispone de datos de rendimiento comparativo con otras cuantizaciones del mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de nicho: requiere `vllm-rdna` y GPUs AMD `gfx1030`; no es portable a vLLM estandar ni a otros backends sin trabajo adicional.
- Perdida de precision por cuantizacion: NMSE de 1,123e-4 en embeddings y perplexity servida de 8,02; puede degradar tareas sensibles a precision numerica.
- 4.938 expertos con pocos impactos usaron PTQ solo de pesos, lo que puede afectar a la calidad en dominios poco representados en la calibracion (262.144 tokens).
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan validar la calidad frente al modelo base.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos del modelo base no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el despliegue depende de un fork de vLLM no oficial (`vllm-rdna`) cuya madurez y soporte no estan garantizados.
- Repositorio sin descargas ni likes en el momento de la consulta; sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-HI2-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador `hi2`: https://github.com/BlivionIaG/hi2
- Fork de serving `vllm-rdna`: https://github.com/opengfx1030/vllm-rdna
