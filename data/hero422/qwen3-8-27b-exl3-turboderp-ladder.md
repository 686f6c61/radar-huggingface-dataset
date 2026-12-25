# Hero422/qwen3.8-27b-exl3-turboderp-ladder

## Resumen

`Hero422/qwen3.8-27b-exl3-turboderp-ladder` es un repositorio que recopila en un único lugar todas las variantes de cuantización EXL3 de `turboderp/Qwen3.8-27B-exl3`, empaquetadas en el formato de contenedor `radiance` (extensión `.rad`). No es un modelo entrenado desde cero, sino una conversión cuantizada de un modelo base Qwen3.8 de 27.000 millones de parámetros, publicada por el usuario Hero422 para participar en el reto de cuantización de radiance.

El repositorio incluye 16 ficheros que cubren un rango de 1,40 a 6,00 bits por peso (bpw), con ramas "self-calibrated" (SC) y "plain", ocupando entre 4,94 GiB y 18,86 GiB cada uno (185,1 GB en total). La única modificación respecto a los tensores originales de turboderp es la cuantización del `token_embd.weight` mediante un codebook de Lloyd-Max con rotación Walsh-Hadamard de 128 puntos, que reduce el coste del embedding de 0,756 bpw a entre 0,148 y 0,290 bpw según el tamaño.

Su relevancia es práctica: permite desplegar un modelo de 27B en GPUs de consumo con pérdidas de calidad medibles y publicadas (KLD frente a bf16 y top-1 en el leaderboard del reto), y ofrece una alternativa más ligera (EXL3-V2) con un 10-31 % menos de KLD a igual tamaño. Requiere `radiance 1.13.0` y plugins específicos (`qc-exl3-ladder`), por lo que no es directamente utilizable en vLLM, llama.cpp u Ollama.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen35_exl3` según los plugins de radiance); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (≈26,9B, según la fórmula de bpw de la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (según el ejemplo de ejecución con `--max-model-len 262144`) |
| Tipos de cuantizacion | EXL3 (trellis + codebooks + escalas), 16 variantes de 1,40 a 6,00 bpw; embedding con Lloyd-Max de 3 a 6 bits y rotación FWHT-128 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores `.rad` (radiance), ficheros individuales por tamaño; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer de aproximadamente 26,9B de parámetros. Sobre él, turboderp aplicó una cuantización EXL3 (trellis quantization con codebooks y escalas) en dos ramas: "self-calibrated" (SC) y "plain". Hero422 no reentrena ni recalibra esos tensores: los lee bit a bit tal como se publicaron, incluida la cabeza `output.weight` a la precisión de su rama.

La única intervención propia es sobre el embedding de tokens (`token_embd.weight`, matriz de 248.320 × 5.120 en bf16, 2,54 GB, ≈0,756 bpw del modelo). Se cuantiza con el cuantizador `rtn` de radiance: rotación por bloques de 128 columnas con transformada Walsh-Hadamard de 128 puntos para dispersar outliers, codebook Lloyd-Max de 2^B niveles ajustado a los propios pesos del embedding (sin datos de texto, usando cada 160.ª fila), una escala bf16 por grupo de 128 valores elegida por búsqueda de mínimo error cuadrático, y decodificación en el momento de la búsqueda mediante el kernel `embed_tq` (nivel de codebook × escala de grupo, luego rotación inversa), de modo que la tabla bf16 nunca reside en memoria. Los anchos de bits (3 bits hasta 2,50 bpw, 4 bits en 3,00-4,00, 5 bits en 5,00, 6 bits en 6,00) se eligieron a mano a partir de un barrido puntuado por KLD frente al embedding bf16 de referencia.

No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen3.8-27B, aunque la model card no las detalla.
- Código y matemáticas: no se documentan explícitamente en la información disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible (el campo de idiomas no está informado).
- Contexto largo: el ejemplo de ejecución configura 262.144 tokens de longitud máxima, lo que sugiere soporte de ventanas muy largas con caché KV en bf16.
- Capacidades especiales: no se mencionan visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Despliegue de un modelo de 27B en GPU de consumo: el fichero de 4,00 bpw ocupa 12,75 GiB y alcanza 96,4 % de top-1 y KLD 0,00952, por lo que puede cargarse en una RTX 4090 de 24 GB con margen para caché KV bf16 en contextos moderados.
- Evaluación comparativa de cuantizaciones: el repositorio reúne 16 puntos de la curva tamaño-calidad (de 1,578 a 6,023 bpw reales) con KLD y top-1 publicados, lo que permite trazar la frontera de Pareto y elegir el tamaño mínimo aceptable para una tarea concreta.
- Investigación sobre cuantización de embeddings: la receta documentada (FWHT-128 + Lloyd-Max + escalas por búsqueda) sirve como referencia reproducible para estudiar el impacto de comprimir `token_embd.weight` de 0,756 a 0,148-0,290 bpw.
- Servicios con ventanas de contexto muy largas: configurado con `--max-model-len 262144` y caché KV bf16, es adecuado para análisis de documentos extensos o repositorios completos, siempre que la VRAM lo permita.
- Entornos con restricciones de memoria extrema: las variantes de 1,40-2,00 bpw (4,94-6,64 GiB) permiten ejecutar el modelo en GPUs de 8-12 GB aceptando una caída de calidad conocida (top-1 de 72,0 % a 85,8 %).
- Reproducción de resultados de leaderboard: al leer los tensores de turboderp bit a bit, el repositorio sirve para verificar puntuaciones de KLD y top-1 sobre el corpus privado del reto (595 documentos, 1,05M posiciones, KV bf16, publicado el 2026-11-01).
- Base para cuantizaciones propias: las recetas en `recipes/` y el código de decodificación `embed_tq` facilitan adaptar el pipeline a otros modelos o anchos de bits.

## Benchmarks y rendimiento

Los únicos datos publicados son las puntuaciones del leaderboard del reto de cuantización de radiance (corpus privado de 595 documentos, 1,05M posiciones puntuadas, KV bf16, a fecha 2026-11-01):

| Fichero | Rama | GiB | bpw real | KLD | Top-1 |
|---|---|---|---|---|---|
| qwen3.8-27b-exl3-1.40bpw.rad | SC | 4,94 | 1,578 | 0,58332 | 72,0 % |
| qwen3.8-27b-exl3-1.60bpw.rad | SC | 5,51 | 1,759 | 0,39054 | 76,8 % |
| qwen3.8-27b-exl3-1.80bpw.rad | SC | 6,07 | 1,940 | 0,25844 | 81,0 % |
| qwen3.8-27b-exl3-2.00bpw.rad | SC | 6,64 | 2,121 | 0,15402 | 85,8 % |
| qwen3.8-27b-exl3-2.00bpw-plain.rad | plain | 7,09 | 2,263 | 0,14763 | 86,0 % |
| qwen3.8-27b-exl3-2.20bpw.rad | SC | 7,21 | 2,302 | 0,10247 | 88,1 % |
| qwen3.8-27b-exl3-2.50bpw-plain.rad | plain | 8,50 | 2,715 | 0,07784 | 90,0 % |
| qwen3.8-27b-exl3-3.00bpw.rad | SC | 9,77 | 3,120 | 0,03488 | 93,1 % |
| qwen3.8-27b-exl3-3.00bpw-plain.rad | plain | 10,07 | 3,215 | 0,03481 | 93,4 % |
| qwen3.8-27b-exl3-3.50bpw-plain.rad | plain | 11,48 | 3,666 | 0,02005 | 95,0 % |
| qwen3.8-27b-exl3-4.00bpw.rad | SC | 12,75 | 4,072 | 0,00952 | 96,4 % |
| qwen3.8-27b-exl3-4.00bpw-plain.rad | plain | 12,90 | 4,119 | 0,00901 | 96,6 % |
| qwen3.8-27b-exl3-5.00bpw.rad | SC | 15,88 | 5,071 | 0,00260 | 98,2 % |
| qwen3.8-27b-exl3-5.00bpw-plain.rad | plain | 15,88 | 5,071 | 0,00281 | 98,0 % |
| qwen3.8-27b-exl3-6.00bpw.rad | SC | 18,86 | 6,023 | 0,00106 | 98,7 % |
| qwen3.8-27b-exl3-6.00bpw-plain.rad | plain | 18,86 | 6,023 | 0,00104 | 98,8 % |

Coste medido del embedding cuantizado frente a bf16 (sobre un subconjunto de 102k posiciones del corpus público del reto, 52 documentos de 4096 tokens): 6 bits prácticamente gratis, 4 bits ≈ +0,6 % de KLD a 2,00 bpw y ≈ +2 % a 4,00 bpw, y 2 bits claramente perjudicial (+14 % / +54 %). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,94 GiB (1,40 bpw) y 18,86 GiB (6,00 bpw) solo de pesos; hay que sumar la caché KV en bf16, cuyo tamaño depende de la longitud de contexto (con 262.144 tokens la caché es considerable y excede con facilidad los 24 GB).
- GPU recomendadas: A100 80 GB o H100 para contextos largos y las variantes de 5,00-6,00 bpw; RTX 4090 (24 GB) para las variantes de 2,00 a 4,00 bpw con contextos moderados; GPUs de 8-12 GB para las variantes de 1,40-2,00 bpw.
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 12 GB (variantes de 1,40-2,20 bpw) hasta una RTX 4090 (hasta 4,00 bpw con margen).
- Opciones de despliegue: exclusivamente `radiance 1.13.0` con los plugins `qc-exl3-ladder` (arquitectura `qwen35_exl3`, kernels `exl3_dense` / `exl3r4d` y gather `embed_tq`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en el estado documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hero422/qwen3.8-27b-exl3-turboderp-ladder | ≈26,9B | 262.144 (configurable) | `.rad` (EXL3) | Apache-2.0 | Ladder de 1,40-6,00 bpw; embedding cuantizado con Lloyd-Max |
| turboderp/Qwen3.8-27B-exl3 | ≈26,9B | No disponible | EXL3 (formato de turboderp) | No disponible en la información | Modelo base de esta conversión; embedding en bf16 (0,756 bpw) |
| Hero422/qwen3.8-27b-exl3-v2-rad | ≈26,9B | No disponible | `.rad` (EXL3-V2) | No disponible en la información | Cuantización propia del autor; 10-31 % menos KLD a igual tamaño; 16 tamaños de 1,5 a 9,0 bpw; recomendada por el propio autor frente a este ladder |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base Qwen3.8-27B puede heredar sesgos de sus datos de entrenamiento, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información proporcionada; las cuantizaciones agresivas (1,40-2,00 bpw) degradan la fidelidad de la distribución (KLD 0,15-0,58) y previsiblemente aumentan los errores.
- Limitaciones de contexto e idioma: el campo de idiomas no está informado; el contexto máximo práctico depende de la VRAM disponible para la caché KV bf16.
- Restricciones de licencia: Apache-2.0 en este repositorio, pero la licencia del modelo base `turboderp/Qwen3.8-27B-exl3` no está confirmada en la información disponible; conviene verificarla antes de uso comercial.
- Dependencia de software muy específica: requiere `radiance 1.13.0` y plugins externos (`qc-exl3-ladder`, en un pull request de Codeberg), lo que limita la portabilidad y el soporte a largo plazo.
- El autor recomienda explícitamente usar EXL3-V2 salvo que se necesiten los tensores exactos de turboderp; este repositorio está pensado como línea base para el reto, no como la mejor opción de calidad por tamaño.
- El repositorio pesa 185,1 GB en total; hay que descargar un único fichero `.rad` concreto, no el repositorio completo.
- Las puntuaciones de KLD y top-1 provienen de un corpus privado del reto y no equivalen a benchmarks estándar de tareas; no hay datos de MMLU, HumanEval ni GSM8K.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hero422/qwen3.8-27b-exl3-turboderp-ladder
- Modelo base: https://huggingface.co/turboderp/Qwen3.8-27B-exl3
- Variante recomendada EXL3-V2: https://huggingface.co/Hero422/qwen3.8-27b-exl3-v2-rad
- Plugins `qc-exl3-ladder` para radiance: https://codeberg.org/StillDeadcode/radiance/pulls/292
