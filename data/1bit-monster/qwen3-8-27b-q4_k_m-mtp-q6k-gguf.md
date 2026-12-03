# 1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF

## Resumen

Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF es una cuantización GGUF del modelo Qwen3.8-27B (27.320.697.856 parámetros) publicada por el usuario 1bit-MONSTER. El paquete combina un tronco cuantizado en Q4_K_M con el bloque de multi-token prediction (MTP, `blk.64`, quince tensores de los cuales ocho son cuantizables) fijado en Q6_K. El resultado ocupa 15,73 GiB en disco (16,9 GB de repositorio) y está pensado para ejecutarse en la ruta GGUF de llama.cpp dentro del motor propietario "1bit engine" del autor, con especial atención a iGPU Strix Halo (Radeon 8060S, gfx1151).

El modelo base es Qwen3.8-27B, del que no se proporcionan detalles de arquitectura interna ni de entrenamiento en la información disponible; la model card se centra exclusivamente en la receta de cuantización, las métricas de fidelidad (divergencia KL frente a la referencia BF16) y las cifras de velocidad en hardware concreto. La licencia declarada es Apache 2.0 y el idioma soportado según los metadatos es únicamente inglés.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantización concreta con mediciones reproducibles (KLD, same-top-1, PPL, tok/s, aceptación de draft); por otro, advierte de que, según el propio autor, la variante `UD-Q4_K_M` de Unsloth Dynamic es 0,31 GiB más pequeña, tiene 2,13 veces menor KLD y +2,35 puntos de same-top-1, por lo que este archivo solo se justifica cuando priman el decode con drafting y el prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B); detalles internos no disponibles. Incluye bloque MTP (`blk.64`) para decodificación especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (las pruebas usan `-c 4096` y `n_ctx=512` para perplejidad) |
| Tipos de cuantizacion | Tronco Q4_K_M; bloque MTP en Q6_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo como dato de parámetros del base) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base Qwen3.8-27B más allá de su tamaño (27,3 mil millones de parámetros) y de la existencia de un bloque de multi-token prediction denominado `blk.64`, compuesto por quince tensores, ocho de ellos cuantizables. Este bloque MTP actúa como cabecera de drafting para decodificación especulativa: el servidor genera borradores con `--spec-type draft-mtp --spec-draft-n-max 3` y el tronco los verifica. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovación técnica destacable de esta publicación es la receta de cuantización mixta: mantener el tronco en Q4_K_M uniforme y subir solo el bloque MTP a Q6_K. Según el autor, esto cuesta 0,08 GiB adicionales sobre un Q4_K_M plano y no mejora la calidad medible (el instrumento de perplejidad ni siquiera carga `blk.64`, como se explica en la sección de benchmarks), pero es la configuración sobre la que se midieron todas las cifras de velocidad publicadas. El autor argumenta que un tronco Q4_K uniforme verifica cuatro posiciones de draft de forma más barata que un tronco con cuantización mixta tipo i-quant, lo que se traduce en mayor velocidad de decode con drafting y mayor prefill.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3.8-27B, si bien no se detallan en la información disponible.
- Decodificación especulativa con cabecera MTP integrada en el propio archivo GGUF.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Idiomas: únicamente inglés según los metadatos (`language: en`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling, function calling ni modo thinking.

## Casos de uso

- Inferencia local en iGPU Strix Halo: el archivo está calibrado y medido en Radeon 8060S (gfx1151) con llama.cpp, alcanzando 18,93 tok/s con drafting y 12,51 tok/s sin él; es el escenario principal declarado por el autor.
- Servicio conversacional de baja latencia en hardware integrado: con `llama-server -ngl 99 -c 4096 -np 1 -fa on` y drafting MTP activo se obtiene un aumento de aproximadamente el 51 % en velocidad de decode (12,51 a 18,93 tok/s), útil para chat interactivo en equipos sin GPU dedicada.
- Evaluación de recetas de cuantización: la model card documenta el instrumento exacto (`llama-perplexity` 0.8.0-dev, commit `8a263c4fa`, CPU only, `wiki.test.raw`, 16 chunks × 512 posiciones) y la referencia BF16 con sha256, lo que permite reproducir la comparación KLD entre escalones de la escalera k-quant.
- Prototipado de decodificación especulativa: sirve para medir aceptación de draft (37,85 % reportado, 335/885) y ajustar `--spec-draft-n-max` en pipelines de llama.cpp antes de pasar a producción.
- Comparación de esquemas de cuantización: el autor contrasta explícitamente esta receta con Unsloth Dynamic (`UD-Q4_K_M`), lo que la hace útil como control en estudios de calidad-por-byte frente a cuantizaciones mixtas.
- Despliegue en entornos con restricciones de memoria: 15,73 GiB en disco y licencia Apache 2.0 permiten integrarlo en imágenes de contenedor o dispositivos con VRAM/RAM unificada limitada, siempre que el idioma de trabajo sea inglés.
- Prefill intensivo en servidores modestos: 560,3 ± 65,5 tok/s en pp512 (609 pp512 en la comparación con UD-Q4_K_M) lo hacen adecuado para tareas con prompts largos y generación corta, como clasificación o extracción.

## Benchmarks y rendimiento

Calidad, medida con `llama-perplexity` en modo KL-divergence contra referencia BF16 (`base-bf16.kld`, sha256 `22ab9aac...`, 1,89 GiB), sobre `wiki.test.raw`, 16 chunks × 512 = 4.080 posiciones, vocabulario completo de 248.320 tokens:

| Metrica | Valor |
|---|---|
| Mean KLD | 0,020742 ± 0,000743 |
| Same top-1 token | 93,627 ± 0,382 % |
| PPL(Q) / PPL(base) | 1,007025 ± 0,003702 |
| Mean PPL(Q) | 7,510092 ± 0,296156 |
| Mean PPL(base) | 7,457703 ± 0,293709 |
| Cor(ln PPL(Q), ln PPL(base)) | 99,56 % |
| RMS Δp | 3,592 ± 0,144 % |

Velocidad en Strix Halo (Radeon 8060S iGPU, gfx1151), build `8a263c4fa`, decode con `llama-server -ngl 99 -c 4096 -np 1 -fa on`, prompt de 461 tokens, 128 tokens greedy, 5 repeticiones, máximo de las 5:

| Prueba | Resultado | Estado MTP |
|---|---|---|
| pp512 (prefill) | 560,3 ± 65,5 tok/s | n/a |
| Decode plano | 12,51 tok/s | off |
| Decode con drafting | 18,93 tok/s | on (`--spec-type draft-mtp --spec-draft-n-max 3`) |
| Aceptación de draft | 335 / 885 = 37,85 % | on |

Comparación con Unsloth Dynamic `UD-Q4_K_M` citada por el autor: 0,31 GiB más pequeño, KLD 0,009719 frente a 0,020742 (2,13 veces menor), +2,35 puntos de same-top-1, +0,30 tok/s en decode plano; a cambio, este archivo logra el decode con drafting más rápido medido (19,18 frente a 14,17 tok/s) y +62 % de prefill (609 frente a 376 pp512). El control Q4_K_M plano mide 563,8 ± 79,2 tok/s en pp512, dentro del ruido respecto a este archivo. Limitación conocida: `llama-perplexity` registra quince veces `unused tensor blk.64.*`, por lo que la columna KLD no evalúa el bloque MTP.

## Requisitos de hardware

- VRAM/RAM estimada: 15,73 GiB en disco para el archivo GGUF; en iGPU con memoria unificada se ejecuta con `-ngl 99` en Strix Halo (Radeon 8060S, gfx1151).
- GPU recomendadas: el autor solo documenta Strix Halo (Radeon 8060S iGPU). No se proporcionan mediciones para A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma compatibilidad ni rendimiento en RTX 4090 u otras GPU consumer; los datos disponibles son de iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`, `llama-perplexity`), ruta GGUF del "1bit engine" del autor. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 12,51 tok/s decode plano y 18,93 tok/s con drafting en Strix Halo; 560,3 ± 65,5 tok/s en pp512. Sin datos para otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Decode plano | Decode MTP | Tamano | Licencia |
|---|---|---|---|---|---|---|---|
| Este archivo (Q4_K_M + MTP Q6_K) | 27,3 B | no disponible | 0,020742 | 12,51 tok/s | 18,93 tok/s (19,18 en comparativa) | 15,73 GiB | Apache 2.0 |
| Unsloth Dynamic `UD-Q4_K_M` | 27,3 B (mismo base) | no disponible | 0,009719 | +0,30 tok/s sobre este | 14,17 tok/s | 0,31 GiB menos | Apache 2.0 (heredada) |
| Q4_K_M plano (control) | 27,3 B (mismo base) | no disponible | no disponible | no disponible | no disponible | 0,08 GiB menos | Apache 2.0 (heredada) |

No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El autor reconoce explícitamente que este archivo no es el ganador en calidad por byte: `UD-Q4_K_M` es más pequeño, tiene 2,13 veces menor KLD y +2,35 puntos de same-top-1. Solo se justifica por velocidad de decode con drafting y prefill.
- El instrumento de perplejidad no carga `blk.64`, por lo que la métrica KLD no evalúa el bloque MTP; la calidad de la cabecera de drafting no está medida con ese instrumento.
- Idioma limitado a inglés según los metadatos; no se declara soporte multilingüe.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- Las cifras de velocidad proceden de un único equipo (Strix Halo, gfx1151) descrito como compartido; el propio autor usa el máximo de 5 repeticiones como estimación menos contaminada, lo que implica variabilidad.
- No hay datos de rendimiento en GPU dedicadas (A100, H100, RTX 4090), por lo que no puede recomendarse para esos entornos sin validación previa.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones del Qwen3.8-27B original antes de uso comercial.
- El modelo base Qwen3.8-27B no se describe en la información disponible (arquitectura, entrenamiento, contexto), lo que limita la evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Colección de variantes Qwen3.8 de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Página de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
