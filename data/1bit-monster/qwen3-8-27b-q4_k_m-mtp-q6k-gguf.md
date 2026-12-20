# 1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF

## Resumen

Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF es una cuantización GGUF publicada por el usuario 1bit-MONSTER sobre el modelo base Qwen/Qwen3.8-27B. Se trata de una cuantización k-quant estándar Q4_K_M de todo el modelo, con el bloque de predicción multi-token (MTP, `blk.64`) fijado en Q6_K en lugar de Q4_K_M, lo que añade 0,08 GiB sobre la versión Q4_K_M plana a cambio de preservar el comportamiento de decodificación especulativa.

El archivo ocupa 15,73 GiB en disco y está pensado para ejecutarse en GPUs integradas tipo Strix Halo (Radeon 8060S, gfx1151) mediante la ruta GGUF de llama.cpp dentro del motor 1bit. Su interés práctico es que es la configuración sobre la que el autor midió todas sus cifras de velocidad: 560,3 tok/s de prefill (pp512), 12,51 tok/s de decodificación sin drafter y 18,93 tok/s con decodificación especulativa activada mediante el head MTP incluido en el propio archivo.

El autor advierte explícitamente de que el archivo queda por debajo de su umbral de calidad (93,627 % de coincidencia top-1 frente a BF16, con un umbral de referencia del 95 %). Es una elección orientada a velocidad de decodificación con drafting y prefill, no a fidelidad máxima: para calidad recomienda alternativas como la cuantización dinámica UD-Q4_K_M de Unsloth o Q5_K_M con MTP en Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque de predicción multi-token (MTP) en `blk.64` (15 tensores, 8 cuantizables) |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar; el nombre indica 27B pero no se infiere tamaño de pesos a partir de él) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (en las pruebas se usó `-c 4096` en servidor y `-c 512` en perplejidad) |
| Tipos de cuantizacion | Q4_K_M para el tronco completo; Q6_K para el bloque MTP (`blk.64`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de la familia Qwen3.8. Esta publicación no es un modelo entrenado desde cero, sino una cuantización del base: el autor cuantiza el tronco completo a Q4_K_M y mantiene el bloque MTP (`blk.64`, quince tensores de los cuales ocho son cuantizables) en Q6_K. El MTP es un head de predicción multi-token que actúa como drafter para decodificación especulativa, verificando varias posiciones de borrador por paso de decodificación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO, ya que la model card se centra en la metodología de cuantización y en las mediciones de calidad y velocidad. La innovación técnica destacable de esta publicación es precisamente la receta de cuantización: un tronco uniforme en Q4_K_M permite verificar cuatro posiciones de borrador de forma más barata que un tronco con cuantización mixta (i-quant), lo que se traduce en una decodificación con drafting más rápida (19,18 frente a 14,17 tok/s en la comparativa con UD-Q4_K_M) y un prefill un 62 % superior (609 frente a 376 pp512).

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Decodificación especulativa nativa mediante el head MTP incluido en el archivo (`--spec-type draft-mtp --spec-draft-n-max 3`), con una tasa de aceptación de borradores del 37,85 % (335/885) medida en servidor.
- Compatible con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPUs integradas: el archivo está dimensionado (15,73 GiB) para ejecutarse en iGPUs tipo Strix Halo (Radeon 8060S, gfx1151) con llama.cpp, ofreciendo 12,51 tok/s de decodificación plana y 18,93 tok/s con drafting, suficiente para asistentes conversacionales locales sin GPU dedicada.
- Decodificación especulativa de alto rendimiento: al incluir el head MTP en Q6_K dentro del propio GGUF, se puede activar `--spec-type draft-mtp` sin necesidad de un modelo drafter separado, lo que simplifica el despliegue en entornos con memoria limitada.
- Servidores de chat con contexto moderado: con `llama-server -ngl 99 -c 4096 -np 1 -fa on` el modelo atiende conversaciones multi-turno de hasta 4K tokens con un prefill de 560,3 tok/s, adecuado para aplicaciones de chat interactivo en local.
- Procesamiento por lotes de prompts largos: el prefill medido (560,3 tok/s en pp512, y 609 pp512 en la variante con tronco uniforme) lo hace útil para tareas de resumen o clasificación sobre documentos de varios cientos de tokens en hardware de gama integrada.
- Evaluación y benchmarking de cuantizaciones: el archivo incluye métricas reproducibles de KLD (0,020742) y coincidencia top-1 (93,627 %) frente a BF16 con el instrumento y el comando exactos, lo que lo convierte en una referencia práctica para comparar recetas de cuantización k-quant frente a esquemas dinámicos.
- Despliegue en pipelines de CI/CD para pruebas de regresión de calidad: al ser un GGUF con licencia Apache 2.0 y métricas de fidelidad publicadas, puede integrarse en validaciones automáticas que comprueben que una nueva cuantización no degrada por debajo de un umbral de KLD o top-1.

## Benchmarks y rendimiento

Calidad frente a referencia BF16 (instrumento `llama-perplexity` 0.8.0-dev, build 2, commit `8a263c4fa`, CPU only, `wiki.test.raw`, 16 chunks × 512 = 4.080 posiciones puntuadas, vocabulario completo de 248.320 tokens):

| Metrica | Valor |
|---|---|
| Mean KLD | 0,020742 ± 0,000743 |
| Same top-1 token | 93,627 ± 0,382 % |
| PPL(Q) / PPL(base) | 1,007025 ± 0,003702 |
| Mean PPL(Q) | 7,510092 ± 0,296156 |
| Mean PPL(base) | 7,457703 ± 0,293709 |
| Cor(ln PPL(Q), ln PPL(base)) | 99,56 % |
| RMS Δp | 3,592 ± 0,144 % |

Velocidad en Strix Halo (Radeon 8060S iGPU, gfx1151, mismo build):

| Prueba | Resultado | Estado MTP |
|---|---|---|
| pp512 (prefill) | 560,3 ± 65,5 tok/s | n/a — prefill sin drafter |
| Decodificación plana | 12,51 tok/s | off — sin drafter en el servidor |
| Decodificación con drafting | 18,93 tok/s | on — `--spec-type draft-mtp --spec-draft-n-max 3` |
| Aceptación de borradores | 335 / 885 = 37,85 % | on — contador `draft acceptance` del servidor |

Comparativa interna del autor frente a otras cuantizaciones del mismo base:

| Archivo | Same top-1 | KLD | Tamaño | Decode con drafting | pp512 |
|---|---|---|---|---|---|
| Este archivo (Q4_K_M + MTP Q6_K) | 93,627 % | 0,020742 | 15,73 GiB | 19,18 tok/s | 609 |
| UD-Q4_K_M (Unsloth) | 95,980 % | 0,009719 | 15,43 GiB | 14,17 tok/s | 376 |
| Q5_K_M + MTP Q6_K | 95,833 % | no disponible | 18,23 GiB | no disponible | no disponible |

Nota del autor: `llama-perplexity` no carga el bloque MTP (`blk.64.*`), por lo que la columna KLD no puede ver ese bloque; fijarlo en Q6_K solo afecta a bytes y comportamiento de drafting, no a la métrica de KLD.

## Requisitos de hardware

- VRAM estimada: 15,73 GiB en disco según la model card; el tamaño real en memoria depende del backend y del contexto configurado (no se detalla en la información proporcionada).
- GPU medidas: Strix Halo (Radeon 8060S iGPU, gfx1151) con `-ngl 99`; no se publican mediciones en GPUs dedicadas.
- Cabe en GPU de consumo: sí, en iGPUs con memoria unificada de al menos ~16 GiB como Strix Halo; no hay datos para RTX 4090, A100 o H100 en la información disponible.
- Opciones de despliegue: llama.cpp (ruta GGUF del motor 1bit), con `llama-server` y `llama-bench`; el archivo incluye el head MTP para usar `--spec-type draft-mtp --spec-draft-n-max 3`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput medidos: 560,3 tok/s de prefill (pp512) y 12,51 tok/s de decodificación plana en Strix Halo; con drafting activado, 18,93 tok/s. La medición de decodificación usa prompt de 461 tokens, 128 tokens greedy, 5 repeticiones y máximo de las 5 (caja compartida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (same top-1 vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Q4_K_M + MTP Q6_K) | No disponible | No disponible | 93,627 % | Apache 2.0 | Hugging Face, 15,73 GiB |
| Unsloth UD-Q4_K_M (mismo base) | No disponible | No disponible | 95,980 % | Apache 2.0 | Hugging Face, 15,43 GiB |
| Q5_K_M + MTP Q6_K (mismo base) | No disponible | No disponible | 95,833 % | Apache 2.0 | Hugging Face, 18,23 GiB |

Las tres alternativas son cuantizaciones del mismo Qwen3.8-27B, por lo que comparten arquitectura, idioma y licencia. La diferencia está en el compromiso calidad/velocidad/tamaño: UD-Q4_K_M gana en fidelidad y tamaño, mientras que este archivo gana en decodificación con drafting y prefill. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: 93,627 % de coincidencia top-1 frente a un umbral de referencia del 95 %; el autor lo describe explícitamente como una elección de velocidad, no de calidad.
- La métrica KLD no refleja el bloque MTP: `llama-perplexity` no carga `blk.64.*` (registra el aviso `unused tensor blk.64.*` quince veces), por lo que el KLD es idéntico entre distintos ajustes del head MTP.
- Idioma: solo inglés según la etiqueta de idioma; no se garantiza rendimiento en castellano.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de sesgos en la información disponible.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.8-27B.
- Alcance de parámetros sin verificar: el recuento de parámetros del repo está marcado como no verificado; el tamaño de pesos y la VRAM no deben inferirse de él.
- Las mediciones de velocidad se tomaron en una caja compartida (máximo de 5 repeticiones) y en una iGPU concreta (Strix Halo); el rendimiento en otras GPUs no está caracterizado.
- La información sobre contexto máximo, tool calling, agentes y capacidades multimodales no está disponible en la model card.

## Enlaces

- [Hugging Face: 1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF](https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF)
- [Colección de variantes Qwen3.8 de 1bit-MONSTER](https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1)
- [Perfil del autor 1bit-MONSTER](https://huggingface.co/1bit-MONSTER#families)
- [Modelo base: Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
