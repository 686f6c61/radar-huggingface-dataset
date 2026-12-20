# 1bit-MONSTER/Qwen3.8-27B-Q5_K_M-MTP-Q6K-GGUF

## Resumen

Qwen3.8-27B-Q5_K_M-MTP-Q6K-GGUF es una cuantización GGUF en formato Q5_K_M del modelo base Qwen/Qwen3.8-27B, publicada por el usuario 1bit-MONSTER. Se trata de un artefacto de inferencia, no de un modelo entrenado desde cero: el autor ha comprimido el modelo original manteniendo el bloque de multi-token prediction (MTP, `blk.64`) en Q6_K para preservar la calidad de la decodificación especulativa. El resultado ocupa 18,23 GiB en disco (19,6 GB de repositorio) frente a los 54,66 GB del BF16 de referencia.

La relevancia de esta ficha es doble. Por un lado, documenta una receta de cuantización concreta con métricas de divergencia KL medidas contra la referencia BF16 y con umbral de calidad explícito (95 % de coincidencia en el top-1). Por otro, muestra el estado del arte en despliegue local de modelos de ~27B en hardware integrado: el autor reporta 15,92 tok/s en decodificación con el cabezal MTP activo sobre un AMD Strix Halo (Radeon 8060S), frente a 11,04 tok/s sin él.

El modelo está orientado a generación de texto conversacional en inglés, con licencia Apache 2.0 heredada del modelo base. No se dispone de información sobre la arquitectura interna del Qwen3.8-27B más allá de lo que revela la model card de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; la cuantización incluye un bloque MTP en `blk.64` con 15 tensores, 8 cuantizables) |
| Parametros totales | no disponible (el nombre del modelo indica 27B; el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (los tests de velocidad usan `-c 4096` como configuración de servidor, no como contexto nativo) |
| Tipos de cuantizacion | Q5_K_M para el cuerpo del modelo; Q6_K para el bloque MTP (`blk.64`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (18,23 GiB en disco) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Qwen3.8-27B ni sobre su proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, o innovaciones técnicas del modelo original. La model card de esta cuantización no los documenta.

Lo que sí está documentado es la técnica de cuantización aplicada. El autor parte del GGUF BF16 de referencia (54,66 GB, 866 tensores, sha256 `37dbec17e5b27d28f904ec38335cd7e4ce6692d7b3ac3030ea16405b01a9032c`) y produce una versión Q5_K_M del cuerpo completo manteniendo el bloque MTP en Q6_K. El bloque MTP es un cabezal de predicción multi-token que permite decodificación especulativa: el modelo propone varios tokens candidatos y el modelo principal los verifica, acelerando la generación. El autor señala explícitamente que la ruta de cálculo de perplejidad (`llama-perplexity`) no carga `blk.64`, por lo que las métricas de divergencia KL no reflejan el efecto de fijar ese bloque en Q6_K; su impacto se limita al comportamiento de drafting y al tamaño en disco.

La selección de la cuantización sigue una regla declarada por el autor: elegir el rung más pequeño cuya coincidencia top-1 menos un error estándar agrupado por chunks sea igual o superior al 95 %. El Q5_K_M cumple ese criterio (95,848 % − 0,152 % = 95,696 %), mientras que el Q4_K_M del mismo autor no lo cumple (93,627 %) y arrastra una advertencia explícita.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline `text-generation` y etiqueta `conversational`.
- Decodificación especulativa mediante el cabezal MTP incluido en el archivo (`--spec-type draft-mtp --spec-draft-n-max 3`), con una tasa de aceptación medida del 54,55 % (390 de 715 borradores).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Despliegue local en equipos con GPU integrada de gran ancho de banda: el autor valida el archivo sobre un AMD Strix Halo (Radeon 8060S, gfx1151) con `llama-server -ngl 99 -c 4096 -np 1 -fa on`, obteniendo 15,92 tok/s con drafting activo. Es adecuado para asistentes conversacionales en local sin GPU dedicada de gama alta.
- Servicio de chat en inglés con latencia interactiva: con 15,92 tok/s en decodificación y 476,78 tok/s de prefill (pp512), el modelo sostiene conversaciones de un solo usuario con tiempos de primera respuesta bajos para prompts de varios cientos de tokens.
- Evaluación de recetas de cuantización: el repositorio documenta el instrumento completo (`llama-perplexity` en modo KL-divergence, corpus `wiki.test.raw`, 80 chunks × 512 posiciones, vocabulario completo de 248.320 tokens sin truncado top-k), lo que lo convierte en una referencia reproducible para comparar rungs de la escalera k-quant.
- Integración en pipelines con llama.cpp: al ser un GGUF estándar, puede cargarse con `llama-server`, `llama-cli` o `llama-bench` sin conversión adicional, lo que facilita su uso en entornos de CI o scripts de evaluación automatizada.
- Punto de partida para decodificación especulativa con MTP: el archivo incluye el cabezal `blk.64` funcional, de modo que un equipo que quiera medir el impacto del drafting en su propio hardware puede activarlo y desactivarlo con los mismos pesos.
- Base para comparativas de calidad frente al Q4_K_M del mismo autor: al existir ambos archivos con la misma referencia BF16 y el mismo protocolo de medición, el Q5_K_M sirve como rung de referencia cuando la calidad prima sobre el tamaño (18,23 GiB frente al archivo Q4_K_M más pequeño y rápido).

## Benchmarks y rendimiento

Métricas de calidad de cuantización (divergencia KL contra el BF16 de referencia, `llama-perplexity` en modo KL-divergence sobre `wiki.test.raw`, vocabulario completo de 248.320 tokens):

| Metrica | 16-chunk ladder | 80-chunk settling run |
|---|---|---|
| Mean KLD | 0,007944 ± 0,000439 | 0,009380 ± 0,000222 |
| Same top-1 token | 95,833 ± 0,313 % | 95,848 ± 0,140 % |
| PPL(Q) / PPL(base) | 1,000911 ± 0,002358 | 1,007325 ± 0,001239 |
| Mean PPL(Q) | 7,464497 ± 0,293428 | 6,750670 ± 0,116225 |
| Mean PPL(base) | 7,457703 ± 0,293709 | 6,701580 ± 0,115092 |
| Cor(ln PPL(Q), ln PPL(base)) | 99,82 % | 99,74 % |
| RMS Δp | 2,278 ± 0,111 % | 2,725 ± 0,063 % |

Métricas de velocidad (Strix Halo, Radeon 8060S, build `8a263c4fa`):

| Test | Resultado | Estado MTP |
|---|---|---|
| pp512 (prefill) | 476,78 ± 0,87 tok/s | no aplica |
| Decode, plano | 11,04 tok/s | desactivado |
| Decode con drafting | 15,92 tok/s | activado (`--spec-type draft-mtp --spec-draft-n-max 3`) |
| Aceptación de borradores | 390 / 715 = 54,55 % | activado |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ocupa 18,23 GiB en disco, por lo que el requisito de memoria es del orden de esa cifra más overhead de contexto KV.
- GPU recomendadas: el autor valida sobre AMD Strix Halo (Radeon 8060S iGPU, gfx1151) con `-ngl 99` y flash attention activada. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado en la información disponible; 18,23 GiB supera la VRAM de tarjetas de 16 GB y encaja en tarjetas de 24 GB solo si el contexto KV y el overhead lo permiten, extremo no verificado por el autor.
- Opciones de despliegue: `llama-server` y `llama-bench` de llama.cpp (build `8a263c4fa` / `a685a04e`), con soporte de `--spec-type draft-mtp`. El autor menciona la ruta GGUF de llama.cpp dentro de su "1bit engine" sobre HRX GPU. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: prefill 476,78 ± 0,87 tok/s (pp512); decodificación 11,04 tok/s sin drafting y 15,92 tok/s con drafting, medidos como máximo de 5 repeticiones con prompt de 461 tokens y 128 tokens greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad (same top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Q5_K_M-MTP-Q6K (este) | 27B (no verificado) | no disponible | Q5_K_M + MTP Q6_K | 95,848 % (80 chunks) | Apache 2.0 | GGUF, 18,23 GiB |
| Qwen3.8-27B-Q4_K_M-MTP-Q6K (mismo autor) | 27B (no verificado) | no disponible | Q4_K_M + MTP Q6_K | 93,627 % (por debajo del umbral del 95 %) | Apache 2.0 | GGUF, archivo más pequeño |
| Qwen3.8-27B BF16 de referencia | 27B (no verificado) | no disponible | BF16 | referencia | Apache 2.0 | GGUF, 54,66 GB, 866 tensores |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; no hay benchmarks de tarea que permitan estimarlo.
- Limitaciones de contexto e idioma: el modelo declara únicamente inglés (`en`); la longitud de contexto nativa no está documentada y los 4096 tokens usados en los tests son una configuración de servidor, no una cota del modelo.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base Qwen/Qwen3.8-27B.
- El bloque MTP (`blk.64`) no se carga en la ruta de `llama-perplexity`, por lo que las métricas de KLD no miden su efecto; su fijado en Q6_K solo afecta a tamaño en disco y comportamiento de drafting.
- La tasa de aceptación de borradores (54,55 %) se midió en un único entorno (Strix Halo) y con `--spec-draft-n-max 3`; puede variar en otro hardware o con otra configuración.
- El autor advierte de que el equipo de pruebas es compartido y que las mediciones de velocidad usan el máximo de 5 repeticiones como estimación menos contaminada, no la media.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-20): no hay validación comunitaria independiente.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q5_K_M-MTP-Q6K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante Q4_K_M del mismo autor: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Colección de variantes Qwen3.8: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Perfil del autor: https://huggingface.co/1bit-MONSTER
