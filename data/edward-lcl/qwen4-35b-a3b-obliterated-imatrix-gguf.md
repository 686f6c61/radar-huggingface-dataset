# edward-lcl/Qwen4-35B-A3B-OBLITERATED-imatrix-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-imatrix-GGUF es una recopilación de cuantizaciones GGUF de menor tamaño del modelo Qwen4-35B-A3B-OBLITERATED, publicada por el usuario edward-lcl en Hugging Face. El modelo subyacente es un MoE de 35B parámetros totales con 3B activos por token, desarrollado originalmente por el equipo Qwen y posteriormente modificado por OBLITERATUS para eliminar los mecanismos de rechazo (refusal removal) mediante cirugía de representaciones iterativa sin LoRA, mezcla de pesos con rampa de profundidad y lexotomía de solo salida.

Este repositorio no entrena ni modifica el modelo: solo recuantiza los pesos ya publicados en formato GGUF, aplicando una matriz de importancia (imatrix) y una mezcla de tensores personalizada para preservar la calidad en cuantizaciones agresivas. La arquitectura es híbrida, combinando Gated DeltaNet con atención dispersa y hyper-connections, y se distribuye bajo licencia Apache-2.0.

La relevancia de esta ficha radica en que ofrece variantes Q3_K_M, IQ3_XXS e IQ2_M que reducen el uso de VRAM hasta unos 12,6 GB, permitiendo ejecutar un MoE de 35B en GPUs de consumo medio y en Macs de 24-32 GB, algo imposible con el Q4_K_M original de 35,5 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet + atención dispersa, con hyper-connections |
| Parámetros totales | 55.518.065.792 (según safetensors del modelo base); 35B nominales en la nomenclatura |
| Parámetros activos | 3B por token (MoE) |
| Longitud de contexto | 16K probado en los comandos de ejemplo; contexto nativo no disponible |
| Tipos de cuantización | Q3_K_M, IQ3_XXS, IQ2_M (con mezcla de tensores protegida); imatrix incluida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida que combina capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con atención dispersa, además de hyper-connections que mezclan cuatro flujos residuales. Solo 3B de los 35B parámetros nominales se activan por token, lo que reduce el coste computacional de inferencia. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La modificación OBLITERATED aplica cirugía de representaciones iterativa sin LoRA, mezcla de pesos con rampa de profundidad y lexotomía de solo salida para eliminar los rechazos. Sobre esa base, este repositorio aplica una matriz de importancia calculada con llama-imatrix sobre el Q4_K_M original y una recuantización con `--allow-requantize`. La mezcla de tensores personalizada mantiene en Q5_K/Q6_K los tensores pequeños críticos (hyper-connections `hc_*`, compuerta DeltaNet `ssm_beta_alpha`, proyecciones `attn_q`/`attn_k`, experto compartido `_shexp`, embeddings `token_embd`, `ple_key`/`ple_value`), mientras que solo los expertos enrutados bajan a 3 o 2 bits. La tabla `per_layer_token_embd` (160M filas × 128) se mantiene en Q4_0 (11,5 GB) y reside en memoria de CPU, leyendo solo las filas de los tokens actuales.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking activable.
- Razonamiento matemático: la model card reporta 30/30 en GSM8K-30 en todas las cuantizaciones.
- Conocimiento general y profesional: MMLU-Pro-60 con 40-50 aciertos según cuantización.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking lo habilita parcialmente.
- Modelo sin rechazos (refusal-removed): responde a peticiones que el modelo original rechazaría.
- Visión y audio: no disponibles.

## Casos de uso

- Despliegue en GPUs de consumo de 12-16 GB: la variante IQ2_M ocupa unos 12,6 GB de VRAM con contexto de 16K y caché KV q8_0, permitiendo ejecutar un MoE de 35B en tarjetas como RTX 3060 12 GB o RTX 4060 Ti 16 GB.
- Estaciones de trabajo Apple Silicon de 24-32 GB: Q3_K_M e IQ2_M están pensados para Macs de 24-32 GB, con velocidades medidas de 60-65 t/s en generación sobre un M5 Pro de 48 GB.
- Investigación sobre alineación y refusal removal: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo y comparar con el original, útil en trabajos de interpretabilidad.
- Generación de texto creativo sin restricciones temáticas: el modelo acepta peticiones que el original rechazaría, adecuado para ficción, guiones o contenido editorial que requiera libertad expresiva dentro de lo legal.
- Evaluación de cuantizaciones agresivas: los datos de perplejidad (7,859 en Q3_K_M frente a 7,734 en Q4_K_M) permiten estudiar el impacto de la recuantización con imatrix en arquitecturas MoE híbridas.
- Prototipado de asistentes conversacionales en local: con llama-server y contexto de 16K, sirve para probar pipelines de chat multi-turno sin depender de APIs en la nube.
- Benchmarking de hardware: las tablas de pp512, pp2048 y tg128 permiten comparar el rendimiento de distintas GPUs y backends (Metal, CUDA) con un modelo MoE de referencia.

## Benchmarks y rendimiento

Datos reportados en la model card (no son benchmarks formales, sino comprobaciones de sanidad con decodificación greedy, thinking activado y límite de 6K/8K tokens):

| Cuantización | Tamaño | VRAM usada | wikitext-2 PPL | GSM8K-30 | MMLU-Pro-60 (respondidas) |
|---|---:|---:|---:|---:|---:|
| Q3_K_M | 29,1 GB | ~17,2 GB | 7,859 ± 0,056 | 30/30 | 50/60 (50/53) |
| IQ3_XXS | 26,0 GB | ~14,3 GB | 8,156 ± 0,058 | 30/30 | 47/60 (47/51) |
| IQ2_M | 24,2 GB | ~12,6 GB | 8,623 ± 0,062 | 30/30 | 40/60 (40/43) |
| Q4_K_M (referencia) | 35,5 GB | ~21,1 GB | 7,734 ± 0,055 | 30/30 | 44/60 (44/48) |

Velocidad en Apple M5 Pro de 48 GB con llama.cpp b12977 (Metal), `-ngl 99 -fa 1 -ctk q8_0 -ctv q8_0`:

| Cuantización | pp512 | pp2048 | tg128 |
|---|---:|---:|---:|
| Q3_K_M | 1139 t/s | 1118 t/s | 60,7 t/s |
| IQ3_XXS | 1319 t/s | 1192 t/s | 64,7 t/s |
| IQ2_M | 1250 t/s | 1163 t/s | 61,6 t/s |
| Q4_K_M (referencia) | 1202 t/s | 1140 t/s | 65,1 t/s |

## Requisitos de hardware

- VRAM estimada: ~17,2 GB (Q3_K_M), ~14,3 GB (IQ3_XXS), ~12,6 GB (IQ2_M), con contexto de 16K y caché KV q8_0.
- GPU recomendadas: 24 GB (RTX 3090, RTX 4090, A10G) para Q3_K_M; 16 GB (RTX 4060 Ti 16 GB, RTX 4080) para IQ3_XXS; 12-16 GB (RTX 3060 12 GB, RTX 4070) para IQ2_M.
- Macs: 32 GB para Q3_K_M; 24 GB para IQ2_M.
- Cabe en GPU de consumo: sí, en las configuraciones indicadas, aunque parte de los pesos (la tabla `per_layer_token_embd`) reside en memoria de CPU.
- Opciones de despliegue: llama.cpp (build b12977 o superior, commit `1579b0254`), llama-server, LM Studio y Ollama (siempre que empaqueten b12977 o superior). La cadena de arquitectura es `qwen4exp`; builds anteriores como b9430 no cargan el modelo.
- Comando de ejemplo: `llama-server -m Qwen4-35B-A3B-OBLITERATED-Q3_K_M.gguf -ngl 99 -fa on -c 16384 -ctk q8_0 -ctv q8_0`.
- Muestreo recomendado para thinking: temperature 0.7, top_p 0.95, min_p 0.08, top_k 0.
- Latencia y throughput: 60-65 t/s de generación y 1100-1300 t/s de prefill en Apple M5 Pro; el rendimiento apenas varía entre cuantizaciones porque solo ~3B parámetros están activos por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED Q3_K_M (este repo) | 35B (55,5B reales) | 3B | 16K probado | Apache-2.0 | GGUF | Sin rechazos, PPL 7,859 |
| Qwen4-35B-A3B-OBLITERATED Q4_K_M (upstream) | 35B (55,5B reales) | 3B | 16K probado | Apache-2.0 | GGUF | Sin rechazos, PPL 7,734, 35,5 GB |
| Qwen4-35B-A3B (original) | 35B (55,5B reales) | 3B | no disponible | Apache-2.0 | safetensors/GGUF | Con rechazos, referencia de calidad |
| Alternativas de otros MoE pequeños | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo sin rechazos: responderá a peticiones que el modelo original rechazaría; el usuario es responsable del uso y de lo que genere, y debe emplearlo solo donde sea legal y apropiado.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el modo thinking y los límites de tokens pueden truncar respuestas (la model card indica que muchas fallas en MMLU-Pro fueron por alcanzar el límite de tokens).
- Sesgos conocidos: no documentados en la información proporcionada, pero heredados del modelo base y del proceso de eliminación de rechazos, que puede alterar el comportamiento en temas sensibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de un proceso de refusal removal cuyas implicaciones éticas y legales deben evaluarse.
- Compatibilidad: requiere llama.cpp b12977 o superior (commit `1579b0254`); builds antiguos como b9430 no cargan la arquitectura `qwen4exp`. Las herramientas que empaquetan llama.cpp (LM Studio, Ollama) necesitan versiones basadas en ese build.
- Calidad de la recuantización: los archivos se generaron recuantizando el Q4_K_M upstream con `--allow-requantize` (no desde Q8_0), lo que introduce una pérdida adicional de calidad; la model card indica que podría reemplazarse por una reconstrucción desde Q8_0.
- La tabla `per_layer_token_embd` en Q4_0 (11,5 GB) reside en CPU, por lo que el rendimiento depende del ancho de banda de memoria del sistema y no solo de la GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/edward-lcl/Qwen4-35B-A3B-OBLITERATED-imatrix-GGUF
- Modelo base (OBLITERATED): https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor de la modificación: https://huggingface.co/OBLITERATUS
- Dataset de imatrix referenciado: `eaddario/imatrix` (texto `combined_all_small`)
