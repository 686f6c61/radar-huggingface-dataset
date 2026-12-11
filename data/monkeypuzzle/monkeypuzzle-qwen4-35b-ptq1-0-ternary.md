# MonkeyPuzzle/MonkeyPuzzle-Qwen4-35B-PTQ1.0-Ternary

## Resumen

MonkeyPuzzle-Qwen4-35B-PTQ1.0-Ternary es una cuantizacion ternaria (PTQ1_0, clase 1,58 bits) del modelo MoE Qwen/Qwen4-35B-A3B, desarrollada por MonkeyPuzzle. El objetivo declarado es ejecutar el tronco principal del modelo completamente residente en 12 GB de VRAM, medido sobre una RTX 3060 (12288 MiB), manteniendo los pesos en codigos ternarios de {-1, 0, +1} con una escala FP16 por cada 128 pesos.

El artefacto se distribuye en dos shards GGUF: el primero contiene el tronco principal (9,61 GB) con expertos y atencion en ternario, `ssm_out`, `attn_output` y shared-expert en F16, y embed/head en Q4_0; el segundo contiene una tabla de embeddings n-grama ("engram") de 20,48B parametros en IQ4_NL (11,52 GB) que se transmite de forma perezosa desde CPU/SSD. El total real de parametros segun safetensors es de 55.518.065.792.

Es relevante porque demuestra una via practica para servir un MoE de ~56B parametros totales en hardware de consumo, a costa de una perdida considerable de calidad frente a BF16 o IQ2_XS. Requiere un fork parcheado de llama.cpp (PrismML) y no carga en el llama.cpp upstream sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, tronco 35B-A3B) con tabla de embeddings n-grama ("engram"); pesos ternarios PTQ1_0 |
| Parametros totales | 55.518.065.792 (tronco 35B-A3B + engram de 20,48B) |
| Parametros activos | 3B (herencia del modelo base 35B-A3B) |
| Longitud de contexto | 8k verificado en los comandos de ejemplo; ~32k probado con delta de VRAM de ~10,1 GB |
| Tipos de cuantizacion | PTQ1_0 ternario (expertos y atencion), F16 (ssm_out, attn_output, shared-expert), Q4_0 (embed/head), IQ4_NL (tabla engram) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parametros en el tronco y 3B activos por token, al que se anade una tabla de embeddings n-grama de 20,48B parametros (denominada "engram") que actua como memoria asociativa. La cuantizacion se aplica solo al tronco: los expertos y las proyecciones de atencion se codifican en ternario PTQ1_0 con una escala FP16 por grupo de 128 pesos y una rotacion de Hadamard plegada en los pesos. El router, las normas y el gating se mantienen en precision alta, y el shared-expert, `ssm_out` y `attn_output` se conservan en F16 tras un analisis de "lesiones" tensor a tensor.

El pipeline de cuantizacion consta de cuatro etapas: GPTQ ternario con calibracion por trazas (WikiText-2 mas trazas del profesor sobre GSM8K, MATH, MBPP y UltraChat, que redujo los fallbacks de Hessian en expertos muertos de 642 a 54), dos rondas de destilacion de escalas por bloques contra el profesor BF16 local con los codigos congelados, y precision mixta guiada por lesion. Los resultados progresivos en perplejidad WikiText-2 fueron: v1 solo PTQ 10,81; v2 con trazas 11,48; v3 con destilacion por bloques 11,07; v4 con precision mixta 9,86; v5 final 9,32.

## Capacidades

- Generacion de texto conversacional en ingles, con modo thinking y modo no-thinking (el autor recomienda parametros de muestreo distintos para cada uno).
- Razonamiento de un solo paso y tareas triviales con calidad solida; el razonamiento multi-paso es el punto debil declarado.
- Generacion de codigo: 56% en HumanEval-164 con el extractor original y 71% con un protocolo extract-first mas logit-bias.
- Aritmetica y problemas de nivel escolar: 171/250 en GSM8K-250 con extractor-v2.
- Servidor compatible con la API de OpenAI mediante `llama-server`.
- Soporte de contexto extendido hasta ~32k tokens con incremento moderado de VRAM.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Prototipado y demos en hardware de consumo: permite ejecutar un MoE de ~56B parametros en una RTX 3060 de 12 GB, util para validar prompts y flujos antes de escalar a un modelo de mayor precision.
- Generacion de codigo asistida en local: con un 56-71% en HumanEval-164, sirve para autocompletado y generacion de funciones simples en entornos sin GPU de datacenter, integrado via `llama-server` con la API compatible de OpenAI.
- Tareas de un solo paso en pipelines de texto: clasificacion, extraccion y reformateo donde el modelo rinde de forma solida y la latencia de 65-80 tok/s es suficiente.
- Experimentacion con cuantizacion ternaria: el artefacto y la documentacion del pipeline en GitLab permiten reproducir y estudiar el efecto de PTQ1_0, calibracion por trazas y precision mixta sobre un MoE.
- Servicio de chat de bajo coste en ingles: con 9,6 GB de VRAM a 8k de contexto, cabe en una unica GPU consumer para atencion conversacional simple.
- Investigacion sobre embeddings n-grama: la tabla engram separada y transmitida desde CPU permite estudiar el impacto de esta memoria asociativa (el autor documenta una perdida de ~1,65 nats/token si se elimina).

## Benchmarks y rendimiento

| Metrica | MonkeyPuzzle PTQ1.0 Ternary (v5) | Referencia UD-IQ2_XS |
|---|---:|---:|
| Perplejidad WikiText-2 (8x512, engram activo) | 9,32 | 6,69 |
| GSM8K-250 (extractor-v2) | 171/250 (156 en bruto) | no disponible |
| HumanEval-164 | 92/164 (56%) extractor original; 116/164 (71%) con protocolo extract-first + logit-bias | no disponible |
| Velocidad de decodificacion | ~65-80 tok/s | 29,3 tok/s (offload parcial) |
| VRAM | 9,6 GB a 8k de contexto; ~10,1 GB a 32k | no cabe completa |

Resultados progresivos de perplejidad WikiText-2 durante el desarrollo: v1 10,81; v2 11,48 (GSM8K-50 de 9 a 20/50); v3 11,07 (HumanEval-50 de 17 a 30); v4 9,86; v5 9,32. No se han publicado resultados de MMLU ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,6 GB para el tronco a 8k de contexto; ~10,1 GB a 32k. La tabla engram (11,5 GB) no reside en VRAM y se transmite desde CPU/SSD.
- GPU recomendadas: RTX 3060 12 GB (medido por el autor); cualquier GPU con al menos 12 GB de VRAM para el tronco.
- Cabe en GPU consumer de 12 GB o superior; por debajo de 12 GB provoca OOM segun el autor.
- Despliegue: exclusivamente mediante el fork parcheado PrismML de llama.cpp (`llama-cli` y `llama-server`); el llama.cpp upstream no carga el artefacto tal cual. Requiere los flags `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU -ngl 999`.
- Almacenamiento: ambos shards deben estar en el mismo directorio; el engram se lee de forma perezosa desde SSD, por lo que se recomienda almacenamiento rapido.
- Throughput medido: ~65-80 tok/s en RTX 3060, frente a 29,3 tok/s de la referencia IQ2_XS con offload parcial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MonkeyPuzzle-Qwen4-35B-PTQ1.0-Ternary | 55,5B totales / 3B activos | 8k-32k | 9,32 | Apache-2.0 | GGUF, requiere fork de llama.cpp |
| Qwen4-35B-A3B (BF16, base) | 35B tronco / 3B activos | no disponible | referencia de mayor calidad | Apache-2.0 | safetensors, ecosistema estandar |
| Referencia UD-IQ2_XS del mismo base | 35B tronco / 3B activos | no disponible | 6,69 | Apache-2.0 | GGUF, llama.cpp upstream; no cabe completa en 12 GB |

## Limitaciones y advertencias

- Calidad muy por debajo de BF16 e IQ2_XS: el autor lo describe como el techo del PTQ con solo escalas, ya que los codigos ternarios no se mueven.
- El razonamiento multi-paso es el punto debil; las tareas triviales y de un solo paso son solidas.
- Requiere el fork parcheado PrismML de llama.cpp; el runtime upstream no carga el modelo.
- La tabla engram debe conservarse y transmitirse desde CPU/SSD; eliminarla degrada la generacion en ~40 tokens y cuesta ~1,65 nats/token.
- El flag `-ot per_layer_token_embd=CPU` es imprescindible: sin el se produce OOM en GPUs de 12 GB.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion y sesgos heredados del modelo base no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia de un fork no estandar de llama.cpp anade coste de mantenimiento en produccion.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/MonkeyPuzzle/MonkeyPuzzle-Qwen4-35B-PTQ1.0-Ternary
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitLab (pipeline, scripts y documentacion): https://gitlab.com/Lalaggi/MonkeyPuzzle
- Documentacion del parche de runtime: https://gitlab.com/Lalaggi/MonkeyPuzzle/-/blob/main/docs/PRISM_PATCH.md
