# ahrazzle/SiliQwen-3.0

## Resumen

SiliQwen-3.0 (nombre interno: Qwen2.5-1.5B-Instruct-Ternary-MXFP8-KVCache-Hadamard-mlabs) es una release de inferencia en bits ultra-bajos desarrollada por ahrazzle sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. No es un modelo nuevo entrenado desde cero, sino un checkpoint de investigación que combina pesos cuantizados en un formato mixto U-1 + MXFP8 de 4,7304 bits por peso con una cache KV comprimida a 3,0625 bits por elemento sin datos de calibración.

Su relevancia técnica reside en dos innovaciones concretas: la separación exacta a 0 bits por peso del sesgo de las claves de atención (aprovechando la linealidad del RoPE para mover el sesgo al lado de la query) y una cuantización de la cache KV basada en rotaciones Hadamard y niveles Lloyd-Max derivados de una normal estándar. El modelo está pensado para investigadores que evalúan calidad de caches KV de bajo bit y ejecución CUDA bare-metal en arquitectura sm_86, no para servir en producción.

La release se distribuye con un contenedor de pesos `.slqw v2` verificado con códigos Hamming (72,64) SECDED e IRIS digests, un motor CUDA propio en el repositorio Moissanite-Labs/qwen y métricas ancladas a un preregistro determinista. Con 912.714.688 bytes en disco, cabe en GPUs consumer de 8 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos cuantizados en formato mixto U-1 + MXFP8 |
| Parametros totales | 1.500 millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_position_embeddings de config; medido hasta 128K en arena estática) |
| Tipos de cuantizacion | Pesos: U-1 a 4,5 bpw (183 tensores) y MXFP8 a 8,25 bpw (14 tensores), media 4,7304 bpw. Cache KV: 3,0625 bpw por defecto, 2,5625 bpw y 4,000 bpw (perfil V720) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-1.5B-Instruct) |
| Formato de pesos | Contenedor propietario `.slqw v2` (912.714.688 bytes), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros con RoPE (rope_theta = 1.000.000,0), embeddings atados y ventana de 32.768 posiciones. No hay entrenamiento adicional: el checkpoint es una transformación de los pesos del modelo base a un contenedor cuantizado de 4,7304 bits por peso, con 197 tensores lineales protegidos por Hamming (72,64) SECDED sobre 255.950.400 palabras y digests IRIS FMIX32.

Las innovaciones técnicas se centran en la atención. Primero, la separación exacta a 0 bpw del `k_bias`: como RoPE es lineal, `RoPE(k + b_k) = RoPE(k) + RoPE(b_k)`, de modo que solo se rota y cuantiza `W_k * h` y el término `q_rot^T RoPE(b_k)` se evalúa en el lado de la query, eliminando el sesgo de la cache. El ablation reportado muestra 40/40 en Passkey retrieval con la separación frente a 0/40 sin ella. Segundo, la cuantización de la cache KV sin calibración: las claves y valores se rotan con `H_8 x Had.16.3` y se redondean con niveles Lloyd-Max derivados de una normal estándar. Tercero, un codebook esférico opcional V720 de 4,000 bpw que ajusta cada vector de valor a un punto de una esfera fija con un código de radio separado. El motor CUDA es bare-metal para sm_86, con arena estática de memoria sin asignación dinámica en 1.000 pasos de decodificación y guardas fail-closed para posiciones fuera de rango.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas matemáticos (se reportan métricas GSM8K NLL y ARC-Easy).
- Retrieval de contexto largo: 40/40 en Passkey con la separación de `k_bias` activada.
- Ejecución de inferencia con cache KV comprimida a 3,0625 bpw, 2,5625 bpw o 4,000 bpw según perfil.
- Verificación de integridad de pesos mediante Hamming SECDED e IRIS digests.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación sobre cuantización de cache KV: el modelo permite comparar perfiles de 3,0625, 2,5625 y 4,000 bpw frente a BF16 en tareas de retrieval y perplejidad, con métricas preregistradas y logs de verificación reproducibles.
- Evaluación de motores CUDA bare-metal en sm_86: sirve como banco de pruebas para medir latencia y throughput de un motor sin asignación dinámica, con arena estática de 1686,44 MiB a B=1 y 128K de contexto.
- Estudio de separación de sesgos en atención con RoPE: el ablation 40/40 frente a 0/40 en Passkey documenta el impacto de excluir `k_bias` de la cache, útil para diseñar esquemas de compresión en otros modelos Qwen2.
- Reproducibilidad de releases de investigación: el contenedor `.slqw v2` con Hamming SECDED y `verification_receipt.json` permite verificar bit a bit la integridad de los pesos en entornos de laboratorio.
- Experimentos de decodificación especulativa o comparativas de precisión: la cache de 3,0625 bpw con rotaciones Hadamard y niveles Lloyd-Max sirve de referencia para validar esquemas de cuantización sin calibración.
- Despliegue en GPUs consumer de 8 GiB para prototipos: con 912.714.688 bytes de pesos y una arena de 1686,44 MiB a B=1 y 128K, el modelo cabe en una RTX 3080 Laptop para pruebas de concepto, no para producción.

## Benchmarks y rendimiento

| Metrica | SiliQwen-3.0 | BF16 baseline | Nota |
|---|---|---|---|
| WikiText-2 perplexity | 10,847 | 9,708 | Empeora con la cuantización |
| GSM8K NLL | 1,3135 | 1,3236 | Mejora ligera |
| ARC-Easy | 75,00% | 77,00% | Caída de 2 puntos |
| Passkey retrieval | 40/40 (100,0%) | 40/40 | 0/40 sin separación de `k_bias` |
| Throughput B=1, t=128 | 187,90 tok/s | 190 tok/s (objetivo) | Objetivo preregistrado no alcanzado |
| Throughput B=16 | 1263,09 tok/s | 1300 tok/s (objetivo) | Objetivo preregistrado no alcanzado |
| Logit cosine (umbrales) | 0,9055 / 0,9533 | 0,9995 (objetivo) | Umbrales ajustados no alcanzados |

El autor declara explícitamente que los objetivos de throughput y los umbrales estrictos de logit-cosine no se cumplieron y se divulgan como tales.

## Requisitos de hardware

- VRAM estimada: 1686,44 MiB de arena estática a B=1 y 128K de contexto (2076,06 MiB en vivo); 3744,44 MiB a B=16 y 32K.
- GPU recomendada: sm_86 con 8 GiB; la medición se realizó en una RTX 3080 Laptop (8192 MiB).
- No es compatible con GPUs de arquitecturas distintas a sm_86 según el motor CUDA incluido.
- Opciones de despliegue: motor CUDA propio en Moissanite-Labs/qwen con ruta de verificación en Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 187,90 tok/s a B=1 y t=128; 1263,09 tok/s a B=16.
- Memoria de pesos en disco: 912.714.688 bytes (aproximadamente 0,9 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-3.0 | 1,5B | 32.768 | Apache 2.0 | `.slqw v2` (4,7304 bpw) | HF, 72 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | safetensors BF16 | HF, modelo base |
| Moissanite Qwen 2.0 | 1,5B | 32.768 | Apache 2.0 | `.slqw v2` (4,7304 bpw) | Release previa del mismo autor |

La comparativa con otras alternativas cuantizadas (GGUF Q4, AWQ, GPTQ) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una iteración de investigación, no un modelo para producción; el propio autor lo declara como checkpoint preservado para reproducibilidad.
- La perplejidad en WikiText-2 empeora de 9,708 a 10,847 y ARC-Easy cae de 77,00% a 75,00% respecto a BF16.
- Los objetivos preregistrados de throughput y los umbrales estrictos de logit-cosine no se alcanzaron.
- Solo soporta inglés; no hay datos de rendimiento multilingüe.
- El motor CUDA está restringido a sm_86; no hay soporte documentado para otras arquitecturas, ni para vLLM, llama.cpp, Ollama o TGI.
- El formato `.slqw v2` es propietario y requiere el motor de Moissanite-Labs/qwen; no es directamente convertible a safetensors o GGUF según la información disponible.
- La licencia Apache 2.0 se hereda del modelo base; no se documentan restricciones adicionales, pero conviene revisar el NOTICE_UPSTREAM_LICENSE.txt incluido.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas más allá de las métricas listadas.
- La ventana de contexto de 32.768 tokens en config contrasta con las mediciones a 128K en arena estática; no está claro si el modelo generaliza a 128K sin degradación.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-3.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del motor: https://github.com/Moissanite-Labs/qwen
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
