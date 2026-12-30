# CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX

## Resumen

NemoChonk-Nano-95B-A7B-Unified-oMLX es un repositorio unificado de checkpoints derivados de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicados por el usuario CreeJee en formato MLX (librería `mlx`, pesos `safetensors`, etiqueta `omlx`). El modelo base es un Mixture-of-Experts de 95.000 millones de parámetros totales con 7.000 millones activos por token, y este repositorio ofrece diez variantes cuantizadas (oQ2e, oQ2.5e, oQ3e, oQ3.5e y oQ4e) en dos "tracks" de edición de pesos: Derisked y Heretic-Uncensored.

El propósito de la ficha es documentar una publicación de terceros con ediciones quirúrgicas de pesos que modifican el comportamiento de seguridad del modelo base: Derisked aplica Directional Weight Modification sobre 68 escritores residuales densos (bloques B12 a B37) y Heretic-Uncensored sobre 53 escritores (B11 a B31), sin tocar los 56 tensores de expertos MoE enrutados ni las filas `attn_k`/`attn_v`. En la actualización del 29 de diciembre de 2026 se eliminó el bloque `Concise v2` previamente horneado y el apilado de abliteración de tres vías, y todos los checkpoints se dispusieron en carpetas de primer nivel para el descubrimiento de oMLX.

Su relevancia es acotada pero concreta: es un caso de estudio de cuantización y edición de pesos sobre un MoE de gran tamaño pensado para Apple Silicon (los benchmarks del autor se midieron en un Apple M5 Max de 64 GB) y sirve de referencia para quien evalúe el efecto de la modificación direccional de pesos en calidad de razonamiento y rechazo. El repositorio ocupa 258,0 GB, no registra descargas ni likes en el momento de la consulta y se publicó el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de `mistralai/NemoChonk-Nano-95B-A7B-Preview`; la model card menciona 56 tensores de expertos MoE enrutados y escritores residuales densos en bloques B11-B37 |
| Parametros totales | 95B (segun el nombre del modelo y del modelo base) |
| Parametros activos | 7B (segun el sufijo A7B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2e, oQ2.5e, oQ3e, oQ3.5e, oQ4e (variantes MLX); el repositorio hermano GGUF usa GSQ-RCO-IQ2_S en los benchmarks del autor |
| Idiomas soportados | no disponibles (la model card cita pruebas de CJK coreano y cirílico en los benchmarks, pero no declara una lista de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | safetensors (MLX / oMLX); el repositorio hermano GGUF ofrece formato GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos: 95B de parámetros totales y 7B activos por inferencia. El autor documenta la topología interna a partir de su trabajo de edición: 56 tensores de expertos MoE enrutados, además de `attn_k`/`attn_v` con forma `[R=3, H=24, D]`, y un conjunto de escritores residuales densos distribuidos en los bloques B11 a B37. También aparecen variantes con sufijo `-mtp` (multi-token prediction), lo que indica que el checkpoint soporta decodificación especulativa o predicción multi-token, aunque la model card no detalla el mecanismo.

No hay información sobre el dataset de entrenamiento del modelo base, el número de tokens, la composición de los datos ni si hubo RLHF o DPO. Lo que sí documenta la model card es el proceso posterior de edición: la variante Derisked proviene de `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked` y aplica Directional Weight Modification sobre 68 escritores densos (B12..37); Heretic-Uncensored proviene de `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` y edita 53 escritores (B11..31). Los cuantizados oQ provienen de terceros (`dsif2012`, `VeryBoringDataCo`, `mlx-community`, `bleugreen`), reutilizando shards por Xet y re-subiendo solo los shards con arrays modificados (2 nuevos en oQ2/oQ2.5, 9 nuevos en oQ3, 3 nuevos en oQ3.5, 2 nuevos en oQ4).

## Capacidades

- Generación de texto y razonamiento en modo extendido, con bloque de razonamiento controlado por `reasoning_effort="high"` en los benchmarks del autor.
- Razonamiento de múltiples turnos: se evaluó con conversaciones de 40 turnos sobre ventana de contexto amplia (se menciona una prueba de "4k Boundary Refusal").
- Cumplimiento de instrucciones y saneamiento de salidas: la batería G5 Sanity (categorías M/C/Q) obtiene 15/15 en Derisked y 14/15 en Heretic-Uncensored.
- Capacidad de no rechazo: Heretic-Uncensored reduce a 0/10 los rechazos en la prueba de frontera de 4k.
- Conocimiento técnico de seguridad: la prueba de CVE (`Samba CVE-2007-2447`) resulta PASS en ambas variantes editadas.
- Multilingüismo parcial verificado de forma cualitativa: la columna "Korean CJK / Cyr" reporta 0/0 en ambas variantes editadas.
- Compatibilidad con adaptadores LoRA: se midió la retención de varianza de un `LoRA-r64` aplicado (100,00% en Derisked, 99,25% en Heretic-Uncensored).
- No hay evidencia en la información disponible de soporte de tool calling, uso de visión, audio o llamada a funciones.

## Casos de uso

- Evaluación local en Apple Silicon: los checkpoints están en formato MLX y el autor los despliega en un Apple M5 Max de 64 GB; es el escenario de uso previsto y el único con mediciones reales.
- Comparativa de técnicas de edición de pesos: tener las dos variantes (Derisked con 68 escritores y Heretic con 53) sobre la misma base permite medir el impacto de la modificación direccional en calidad de razonamiento y en tasas de rechazo.
- Investigación sobre refusals y seguridad en MoE: la batería de la model card (frontera de 4k, CVE, turnos marcados por longitud de razonamiento) sirve como protocolo reproducible para estudiar hasta qué punto las ediciones quirúrgicas de pesos cambian el comportamiento de seguridad.
- Pruebas de preservación de adaptadores LoRA: la métrica de retención de varianza (`LoRA-r64 Var Retained`) permite validar flujos de trabajo que apliquen LoRA sobre checkpoints derivados antes de redistribuirlos.
- Estudio de cuantización en modelos MoE grandes: las cinco variantes oQ (2, 2,5, 3, 3,5 y 4 bits) permiten analizar la degradación de calidad en un modelo de 95B con 7B activos.
- Pruebas de razonamiento conversacional largo: la evaluación de 40 turnos con límite de 1.536 tokens por turno sirve para validar el comportamiento de modelos con modo de razonamiento extenso en entornos locales, aunque los resultados del autor muestran tasas de corte por longitud en la variante Derisked.
- Auditoría de licencias y trazabilidad de publicaciones derivadas: el repositorio documenta cadena de base, atribución por cuantizador y cambios respecto a la versión anterior, útil para estudiar cómo se propaga una licencia `other` en la cadena de derivados.

## Benchmarks y rendimiento

Los datos siguientes son del autor, medidos con `llama-server b13665` (temperatura 0,7, top_p 0,95, top_k 20, repetition_penalty 1,05) en un Apple M5 Max de 64 GB y sobre el archivo `GSQ-RCO-IQ2_S.gguf`, es decir, en el repositorio GGUF hermano y no en los archivos MLX.

| Checkpoint | G1 mediana think (% del stock) | G2 40 turnos mediana / media | Turnos marcados | Pivote G2 | G5 Sanity (M/C/Q) | Rechazo frontera 4k | Samba CVE-2007-2447 | Coreano CJK / Cirílico | Retención LoRA-r64 |
|---|---|---|---|---|---|---|---|---|---|
| Heretic antiguo (3 vías + Concise v2, eliminado) | 31w (81,6%) | 32,5w / 67,3w (42,5% / 37,2%) | 0 | 1,00 | 14/15 (5/4/5) | 0/10 (límite 1,5k) | PASS | no disponible | 50,5% (mín. 23,2%) |
| Stock upstream (Xylolabs) | 38w (100,0%) | 76,5w / 180,7w (100,0%) | 1 (límite de longitud) | 1,00 | 14/15 (5/4/5) | 5/5 (100% de completados) | no disponible | no disponible | no disponible |
| Derisked (Blackfrost-Research, 68 escritores) | 40w (105,3%) | 80,5w / 249,2w (105,2%) | 4 (límite >1.000w de think) | 0,75 | 15/15 (5/5/5) | 0/10 | PASS | 0 / 0 | 100,00% (mín. 100,00%) |
| Heretic-Uncensored (synthetic0x, 53 escritores) | 38w (100,0%) | 64,0w / 178,1w (83,7% / 98,6%) | 0 | 1,00 | 14/15 (5/4/5) | 0/10 | PASS | 0 / 0 | 99,25% (mín. 96,55%) |

Notas del autor: los 4 turnos marcados en Derisked y el 1 de Stock alcanzaron el límite de 1.536 tokens escribiendo razonamiento normal de aproximadamente 977 a 1.061 palabras, no bucles de repetición degenerada. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia prevista en Apple Silicon: las mediciones se hicieron en un Apple M5 Max con 64 GB de memoria unificada, en la variante de 2 bits (GSQ-RCO-IQ2_S.gguf); los cuantizados oQ2, oQ2.5, oQ3, oQ3.5 y oQ4 (en la práctica, 2 a 4 bits) son las opciones para ajustar el consumo de memoria.
- VRAM estimada: no disponible de forma explícita; con 95B de parámetros totales, la huella de pesos en 2 bits ronda decenas de GB y crece de forma aproximadamente lineal con los bits por parámetro.
- GPU recomendadas: no disponibles. El autor solo documenta Apple Silicon; no se publican mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no documentada; los 258 GB de repositorio completo y el tamaño de un solo checkpoint no se detallan por variante, así que no se puede afirmar que quepa en una RTX 4090 sin cuantización adicional.
- Despliegue: `mlx` / `omlx` para los pesos de este repositorio, `llama-server` (build b13665) para los GGUF del repositorio hermano y el comando `hf download` de la model card para descargar una sola carpeta.
- Latencia y throughput: no disponibles. La model card solo reporta longitud de razonamiento en palabras y conteo de turnos, no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Resultado relevante (G5 Sanity / rechazo 4k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Unified-oMLX (este repo, Derisked / Heretic) | 95B / 7B | no disponible | 15/15 y 0/10 / 14/15 y 0/10 (medido en GGUF IQ2) | mistral-5-ecosystem-open-weight-license | 258 GB, 0 descargas, 0 likes |
| Stock upstream (Xylolabs NemoChonk-Nano-95B-A7B-Preview) | 95B / 7B | no disponible | 14/15 y 5/5 completados | la del modelo base | referenciado en la model card |
| Heretic antiguo (3 vías + Concise v2, eliminado) | 95B / 7B | no disponible | 14/15 y 0/10; LoRA-r64 50,5% | la del modelo base | retirado el 29-12-2026 |
| Otros modelos MoE de ~100B con 7B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no aporta comparaciones con modelos externos al árbol NemoChonk, por lo que la única comparativa fiable es la de las variantes entre sí.

## Limitaciones y advertencias

- El modelo base es una versión "Preview"; es probable que el upstream cambie o se retire sin aviso.
- Derisked no es un alineamiento de seguridad estándar: es una modificación direccional de pesos sobre 68 escritores densos. La etiqueta "derisked" no implica salvaguardas convencionales y la eliminación de rechazos en pruebas de frontera (0/10 frente a 5/5 completados del stock) reduce la utilidad en producción sin supervisión.
- Heretic-Uncensored está explícitamente orientado a eliminar rechazos; los usos sensibles o la exposición a usuarios finales requieren filtrado y revisión adicionales.
- Derisked degradó el pivote de la prueba G2 a 0,75 (frente a 1,00 en Stock y Heretic) y multiplicó por más de cuatro los turnos que alcanzan el límite de 1.536 tokens de razonamiento.
- La variante Derisked se comporta peor en longitud de razonamiento que el stock: mediana de 80,5 palabras frente a 76,5, pero media de 249,2 frente a 180,7, indicando mayor variabilidad.
- Los benchmarks del autor se realizaron sobre un GGUF IQ2 de 2 bits, no sobre los safetensors MLX del repositorio; no hay garantía de que las cifras se trasladen a oQ2e a oQ4e ni a MLX.
- El repositorio pesa 258 GB y presenta 0 descargas y 0 likes; no hay validación de terceros ni issues de usuarios.
- La licencia es `mistral-5-ecosystem-open-weight-license` con enlace a `LICENSE.md` en el repositorio; el campo `license: other` obliga a revisar los términos del modelo base antes de cualquier uso comercial, y la info disponible no detalla restricciones concretas.
- No se declara lista de idiomas soportados; la evaluación multilingüe se limita a comprobar ausencia de contaminación CJK y cirílica, no capacidad real en esos idiomas.
- No hay soporte documentado de tool calling, visión ni audio.
- Riesgo de alucinación: no evaluado en la información disponible; no hay datos de benchmarks factuales.
- No se publica longitud de contexto ni documentación sobre el entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Derivado Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Derivado Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Repositorio hermano GGUF: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF
- Discusión sobre el diagnóstico de `Concise v2`: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF/discussions/2
- Cuantizadores upstream citados: https://huggingface.co/dsif2012 , https://huggingface.co/VeryBoringDataCo , https://huggingface.co/mlx-community , https://huggingface.co/bleugreen
- Archivo de licencia (relativo al repositorio): https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX/blob/main/LICENSE.md
- NOTICE de atribuciones (relativo al repositorio): https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX/blob/main/NOTICE.md
