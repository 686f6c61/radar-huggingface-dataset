# keptn/muse-glimmer-1.5-30b-uncensored-ktq

## Resumen

Muse-Glimmer-1.5-30B-Uncensored KTQ es una recopilación de contenedores cuantizados de precisión mixta del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario keptn en Hugging Face. Utiliza el formato propietario KTQ-v1 (Knapsack Trellis Quant), con pasos fraccionales de 1/8 bit por parámetro y una combinación híbrida de los modos `cub` y `mad`, diseñado específicamente para ejecutarse con Radiance sobre GPU AMD RDNA 4 (RX 9070 de 16 GiB y R9700 de 32 GiB). El pipeline declarado es image-text-to-text, por lo que el modelo procesa entradas de imagen, vídeo y texto.

El modelo base tiene 30.000 millones de parámetros y, en esta versión cuantizada, se distribuye en siete niveles de calidad (`m335` hasta `m695`) que ocupan entre 18,99 GiB y 29,85 GiB, permitiendo ejecutarlo en configuraciones de 16 GiB con descarga de partes a RAM hasta 2×32 GiB en tensor paralelo. La versión incorpora el borrador especulativo DFlash-2 (1,94 GiB) y conserva intactos los 609 tensores BF16 de visión y vídeo, el `token_embd` y las 104 proyecciones GQA `attn_k`/`attn_v`. Es relevante porque ofrece una alternativa de cuantización de muy alta fidelidad (deltas de KLD de 0,00058 a 0,02783 respecto a BF16) para hardware AMD, un ecosistema tradicionalmente menos cubierto que NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text con atención GQA, torre de visión y vídeo y decodificación especulativa DFlash-2 |
| Parámetros totales | 30.000 millones (según nombre del modelo base) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la ficha; la model card menciona configuraciones con KV de 1M (BF16), ~475K-600K (i8) y ~256K (BF16 en 24 GiB) según nivel y hardware |
| Tipos de cuantización | KTQ-v1 (Knapsack Trellis Quant), precisión mixta híbrida `cub` + `mad`, pasos fraccionales de 1/8 bit por parámetro, activaciones selectivas `a8g128` en FFN y `f16` exacto en atención |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores Radiance (`.rad`), con recetas y sumas de verificación SHA256 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal (image-text-to-text) de 30.000 millones de parámetros con atención GQA y torres de visión y vídeo. La versión KTQ conserva íntegros en BF16 los 609 tensores de visión y vídeo, el módulo de embeddings de tokens y las 104 proyecciones GQA `attn_k` y `attn_v`, de modo que la pérdida de precisión se concentra en las proyecciones FFN y de atención. En el nivel híbrido se aplican activaciones `a8g128` (int8 por grupo de 128) a las 93 proyecciones FFN no kurtósicas (52 `ffn_gate_up` y 41 `ffn_down`), mientras que las proyecciones de atención (`attn_q`, `attn_gate`, `attn_output`), `lm_head` y 11 capas `ffn_down` de alta kurtosis (0-7, 23, 32 y 43) permanecen en `cub` con activaciones `f16` exactas.

La cuantización KTQ-v1 emplea una formulación de mochila (knapsack) con rejilla Trellis y pasos fraccionales de 1/8 bit por parámetro. Se incluye el borrador especulativo DFlash-2 (1,94 GiB) para decodificación especulativa con cero `sure-flips` (0 de 45.318) sobre wikitext-2-raw-v1 en todos los niveles reconstruidos `m470`-`m646`. La model card no detalla datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Las recetas de cada nivel y las sumas SHA256 se publican junto con el repositorio.

## Capacidades

- Generación de texto, razonamiento y matemáticas (prueba de compuerta `math_thinking`).
- Procesamiento de imagen y vídeo como entrada (pipeline image-text-to-text, torre de visión y vídeo en BF16).
- Llamada a herramientas y funciones (prueba de compuerta `tool_call`).
- Modo de pensamiento (prueba de compuerta `math_thinking` con etiquetas think).
- Manejo de contexto largo (prueba `needle_64k` superada; configuraciones de KV de hasta 1M en BF16).
- Decodificación especulativa con DFlash-2 para acelerar la generación.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto largo aprovechando ventanas de hasta 475K-600K tokens con KV i8 en una R9700 de 32 GiB, manteniendo fidelidad alta (top-1 98,43% en `m595`).
- Análisis de imágenes y vídeo en producción: el pipeline image-text-to-text permite describir, clasificar o extraer información de vídeo y fotografía con torres de visión y vídeo intactas en BF16.
- Asistentes de código con function calling: la compuerta `tool_call` y el soporte de GQA lo hacen adecuado para agentes que invocan APIs y ejecutan pipelines multi-paso.
- Investigación en modelos sin censura: el modelo base es una variante "uncensored", útil para estudios sobre alineamiento, seguridad y comportamiento en dominios restringidos en entornos controlados.
- Despliegue en hardware AMD RDNA 4: los niveles `m335` (18,99 GiB) y `m470` (22,99 GiB) permiten inferencia en una RX 9070 de 16 GiB (con embeddings y visión en RAM) o en 2×16 GiB en tensor paralelo.
- Razonamiento matemático y de contexto largo: la configuración `m695` con KV BF16 de 1M en 2×32 GiB TP2 sirve para tareas de recuperación de aguja en pajar y razonamiento encadenado.
- Evaluación comparativa de cuantizaciones: los niveles publicados con métricas KLD y PPL permiten estudiar el compromiso fidelidad/tamaño en un modelo multimodal de 30B.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `wikitext-2-raw-v1` (488 fragmentos, 287.883 posiciones, KV BF16, referencia BF16 PPL 7,8566):

| Nivel | Tamaño | KL Mean | Delta vs BF16 | Top-1 | Delta Top-1 | PPL | Valor |
|---|---|---|---|---|---|---|---|
| m695 | 29,85 GiB | 0,00058 | +0,00058 | 99,05% | -0,95 pp | 7,8585 | 10,83 |
| m646 | 28,26 GiB | 0,00133 | +0,00133 | 98,56% | -1,44 pp | 7,8608 | 10,18 |
| m595 | 26,68 GiB | 0,00154 | +0,00154 | 98,43% | -1,57 pp | 7,8609 | 10,54 |
| m545 | 25,25 GiB | 0,00232 | +0,00232 | 97,94% | -2,06 pp | 7,8667 | 10,43 |
| m470 | 22,99 GiB | 0,00534 | +0,00534 | 97,01% | -2,99 pp | 7,8798 | 9,88 |
| m405 | 21,02 GiB | 0,01160 | +0,01160 | 95,68% | -4,32 pp | 7,9056 | 9,21 |
| m335 | 18,99 GiB | 0,02783 | +0,02783 | 93,22% | -6,78 pp | 7,9907 | 8,19 |

En `eval160_glimmer_4k_v3` (160 documentos, 263.514 posiciones, referencia BF16 PPL 6,7606): `m646` 97,89%, `m595` 97,84%, `m545` 97,44%, `m470` 96,50%. En throughput: con 2× R9700 en TP2 (230 W), `m595` alcanza 3.875 tok/s a 16K y 3.599 tok/s a 64K en prefill (+15,5% frente a `r0.7.9` con `i8g128` global, +35% frente a `cub f16` puro).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 18,99 GiB (`m335`) y 29,85 GiB (`m695`), más 1,94 GiB para el borrador DFlash-2.
- GPU recomendadas: AMD Radeon RX 9070 (16 GiB) para `m335` y `m470` (con embeddings/visión en RAM); R9700 (32 GiB) para `m545`-`m695`; configuraciones TP2 (2×16 GiB o 2×32 GiB) y TP4 (4×32 GiB) con KV en BF16.
- Cabe en GPU de consumo: sí, en AMD RDNA 4 (RX 9070 de 16 GiB con `m335`, descargando embeddings y visión a RAM). La model card no menciona compatibilidad con GPU NVIDIA.
- Opciones de despliegue: Radiance (`stilldeadcode/radiance:2.14.0` o superior) y el complemento `ktquant/radiance-ktq` (versión `ktq-2.14.0-r0.7.18+`), que activa automáticamente la metadata `a8g128` por tensor. Se publican YAML de TP1 y TP2/TP4.
- Latencia y throughput: prefill de 3.875 tok/s a 16K y 3.599 tok/s a 64K en `m595` sobre 2× R9700 TP2 a 230 W. No se publican datos de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (KTQ-v1) | 30B | Hasta ~1M (KV BF16 en 2×32 GiB) | PPL 7,8585 (m695) a 7,9907 (m335) sobre wikitext-2 | Apache 2.0 | Hugging Face, formato `.rad` |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | No disponible | Referencia BF16 PPL 7,8566 | Apache 2.0 | Hugging Face |
| Modelos GGUF de 30B (say, de la misma familia) | 30B | No disponible | No disponible | Depende del modelo | Hugging Face |
| No disponible (no se identifican alternativas directas de KTQ para AMD RDNA 4) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo base es una variante "uncensored" y puede responder a contenidos que otros modelos rechazan, lo que requiere políticas de uso y moderación en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; la cuantización introduce un delta de KLD de hasta 0,02783 en `m335`, con impacto potencial en tareas sensibles.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; el contexto máximo real depende del nivel y del hardware (KV BF16 de 1M solo en 2×32 GiB TP2; ~256K en 24 GiB).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es "uncensored" y su uso está sujeto a las políticas de contenido del proveedor y a obligaciones de transparencia.
- Dependencia de software: requiere Radiance 2.14.0 o superior y el complemento `ktquant/radiance-ktq`; no es compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Hardware restringido: optimizado para AMD RDNA 4; no se mencionan NVIDIA A100, H100 ni RTX 4090. El contenedor `m335` requiere descargar embeddings y visión a RAM, lo que puede reducir el rendimiento.
- Verificación de integridad: la model card recomienda comprobar `SHA256SUMS` antes de desplegar en producción.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/keptn/muse-glimmer-1.5-30b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Releases del complemento Radiance-KTQ: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- YAML TP1: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- YAML TP2/TP4: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
