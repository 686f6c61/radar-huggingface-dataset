# 1bit-MONSTER/Mamba-370M-GGUF

## Resumen

Mamba-370M-GGUF es la conversión a formato GGUF del modelo base Mamba-370M de state-spaces, publicada por el usuario 1bit-MONSTER. Mamba-370M es un modelo de lenguaje de arquitectura SSM (State Space Model, modelo de espacio de estados) puro, sin mecanismos de atención ni capas MoE, con 371.516.416 parámetros. El repositorio incluye el fichero de precisión completa f16 y cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con `llama-quantize`.

Su relevancia radica en que documenta y reproduce una corrección del kernel Vulkan `SSM_SCAN` para Mamba-1 en llama.cpp, que llevó la velocidad de decodificación de 25,8 tok/s a 173,5 tok/s en hardware Strix Halo. Además, el autor advierte explícitamente de que ninguna cuantización alcanza su umbral de calidad (mismo top-1 ≥ 95 % frente a f16), por lo que recomienda usar el fichero f16 salvo en entornos con restricciones de memoria.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, y está orientado a inferencia local en CPU y GPU mediante el motor 1bit y llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba-1 (SSM puro, sin atención ni MoE) |
| Parámetros totales | 371.516.416 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (Q4_0, IQ4_XS y Q3_K_M pendientes de publicación) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Mamba-370M emplea una arquitectura de espacio de estados (SSM) pura, sin bloques de atención ni mezcla de expertos. El modelo fue entrenado originalmente por state-spaces y esta ficha corresponde a una conversión GGUF realizada a partir de la copia en formato transformers `state-spaces/mamba-370m-hf` (commit `b519127f`). El vocabulario del fichero f16 es de 50.280 tokens.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La innovación técnica destacable de este repositorio no está en el entrenamiento, sino en la corrección del kernel Vulkan `SSM_SCAN` de Mamba-1 en llama.cpp, que eliminó una brecha de corrección y rendimiento que limitaba la velocidad de decodificación. El autor también documenta un bug en el matmul repacked de CPU de llama.cpp para pesos q4_0 e iq4_nl, corregido en su fork (llama.cpp#514, engine#3531).

## Capacidades

- Generación de texto autoregresiva mediante arquitectura SSM.
- Razonamiento y respuesta a preguntas básicas (el autor verifica que el fichero responde correctamente a una pregunta conocida).
- Inferencia local en CPU y GPU (ruta HRX en el motor 1bit, llama.cpp).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de arquitecturas SSM en producción: el modelo sirve como caso de referencia para validar implementaciones de Mamba-1 en llama.cpp y motores derivados, comparando logits y perplejidad frente al f16.
- Inferencia en dispositivos con memoria limitada: las cuantizaciones Q4_K_M (222 MiB) y Q5_K_M (259 MiB) permiten ejecutar el modelo en equipos con poca RAM o VRAM, aceptando la pérdida de calidad documentada.
- Reproducción de benchmarks de hardware: el repositorio incluye comandos `llama-bench` y resultados medidos en Strix Halo, útiles para comparar rendimiento entre backends (CPU, Vulkan, HRX).
- Desarrollo y depuración de kernels: el caso del fix `SSM_SCAN` y del bug de matmul repacked lo convierte en un banco de pruebas para kernels de SSM en llama.cpp.
- Investigación sobre sensibilidad a cuantización: al publicar KLD y mismo top-1 para cada cuantización, permite estudiar cómo afecta la cuantización a modelos SSM pequeños.
- Pruebas de integración de GGUF en pipelines propios: el modelo es ligero (715 MiB en f16) y adecuado para validar cargadores GGUF, metadatos y tokenizadores en herramientas internas.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, Strix Halo) con `llama-bench -p 512 -n 128 -r 3` sobre `mamba-370m-f16.gguf`:

| Test | Resultado |
|---|---|
| Prefill pp512 | 3.723 ± 37 tok/s |
| Decode tg128 | 135 ± 1,7 tok/s |

Medición anterior (septiembre de 2026) con el backend Vulkan del motor (ya retirado): pp512 6.530 tok/s, tg128 163 tok/s. El fix del kernel `SSM_SCAN` llevó la decodificación de 25,8 tok/s a 173,5 tok/s.

Calidad de cuantizaciones frente a f16 (KLD y mismo top-1, CPU, `-c 512 --chunks 8`, wikitext-2):

| Fichero | Tamaño | KLD medio vs f16 | Mismo top-1 | HRX tg128 |
|---|---|---|---|---|
| `mamba-370m-f16.gguf` (recomendado) | 715 MiB | 0 (referencia) | 99,95 % (self) | 135 tok/s |
| `mamba-370m-Q8_0.gguf` | 385 MiB | 0,0186 | 92,16 % | 167 tok/s |
| `mamba-370m-Q6_K.gguf` | 301 MiB | 0,1320 | 78,78 % | 197 tok/s |
| `mamba-370m-Q5_K_M.gguf` | 259 MiB | 0,1508 | 76,47 % | 103 tok/s |
| `mamba-370m-Q4_K_M.gguf` | 222 MiB | 0,2546 | 72,21 % | 108 tok/s |

Tras el fix del bug de matmul repacked, las cuantizaciones pendientes miden: Q4_0 0,287, IQ4_XS 0,177 y Q3_K_M 0,560 de KLD medio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 715 MiB para f16, 385 MiB para Q8_0, 301 MiB para Q6_K, 259 MiB para Q5_K_M y 222 MiB para Q4_K_M.
- Cabe en cualquier GPU de consumo actual y en equipos con poca memoria; el f16 cabe en GPUs con 1 GB o más de VRAM.
- GPU recomendadas: no hay una recomendación explícita; los datos de rendimiento se midieron en AMD Ryzen AI Max+ 395 (Radeon 8060S) mediante la ruta HRX.
- Opciones de despliegue: motor 1bit (`1bit serve -m mamba-370m-f16.gguf --device hrx`) y llama.cpp (con `llama-bench`, `llama-perplexity`, `llama-quantize`).
- Latencia y throughput: 135 tok/s de decodificación y 3.723 tok/s de prefill en f16 sobre Strix Halo; hasta 197 tok/s de decodificación con Q6_K.
- Advertencia de compatibilidad: con builds antiguas de CPU de llama.cpp, usar `--no-repack` para evitar el bug de matmul en pesos q4_0 e iq4_nl.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mamba-370M-GGUF (este) | 371.516.416 | Mamba-1 SSM | no disponible | Apache 2.0 | GGUF |
| state-spaces/mamba-370m | 371.516.416 | Mamba-1 SSM | no disponible | Apache 2.0 | safetensors (transformers) |
| state-spaces/mamba-370m-hf | 371.516.416 | Mamba-1 SSM | no disponible | Apache 2.0 | safetensors (transformers) |

No se dispone en la información proporcionada de comparativas de rendimiento frente a modelos de tamaño similar (por ejemplo, transformers de ~350M parámetros).

## Limitaciones y advertencias

- Calidad insuficiente en cuantizaciones: ninguna cuantización alcanza el umbral del autor (mismo top-1 ≥ 95 %); Q8_0 se queda en 92,16 % y Q4_K_M en 72,21 %. El autor recomienda usar f16 salvo restricción de memoria.
- Sensibilidad extrema a la cuantización: Mamba-370M pierde mucha calidad al cuantizarse, más que modelos transformer de tamaño comparable.
- Bug conocido en llama.cpp de CPU para pesos q4_0 e iq4_nl (matmul repacked); corregido en el fork del autor, pero las builds antiguas producen ruido (KLD ~21, mismo top-1 ~2 %).
- Ficheros Q4_0, IQ4_XS y Q3_K_M no publicados todavía; pendientes de que 1bit OS incluya el fix.
- Sin datos de sesgos, alucinación, idiomas soportados ni longitud de contexto en la información disponible.
- Modelo base pequeño (370M) con capacidades limitadas de razonamiento y generación; no apto para tareas de alta exigencia sin validación.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- El modelo se distribuye como caso de referencia técnico, no como modelo listo para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Mamba-370M-GGUF
- Modelo base: https://huggingface.co/state-spaces/mamba-370m
- Copia transformers del modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Registro de calidad: https://github.com/1bit-MONSTER/engine/blob/main/registry/quality-runs/Mamba-370M-GGUF/run.md
- PR del fix en llama.cpp: https://github.com/1bit-MONSTER/llama.cpp/pull/514
- Issue del bug de matmul: https://github.com/1bit-MONSTER/engine/issues/3531
- Issue de auditoría de publicación: https://github.com/1bit-MONSTER/engine/issues/3723
- Issue de seguimiento del port Mamba: https://github.com/1bit-MONSTER/engine/issues/3741
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
