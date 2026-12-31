# BlivionIaG/Muse-Glimmer-1.5-30B-HI2-v7-3.07bpw

## Resumen

Muse-Glimmer-1.5-30B-HI2-v7-3.07bpw es un checkpoint cuantizado en formato HI2 v7.0 (mixed-lattice con QAD por capas) del modelo de texto `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario BlivionIaG. La cuantización reduce el checkpoint original de 55,463 GiB a 11,975 GiB mediante una mezcla de códecs de 2,5 a 8 bits por peso (3,0681 bpw de media en GPU) que combina redes de celosía ternaria, `plain8` y exponentes micro `u4`, con destripado de valores atípicos (`K_out = 8`) y transformada FWHT-128 aplicada a las activaciones.

El objetivo declarado es encajar los pesos en una GPU de 12 GiB (por ejemplo, RX 6700 XT) manteniendo una ventana de contexto de 204,800 tokens con caché KV en `int8` o `hi2-8b`. Para ello se preservan en BF16 únicamente `embed_tokens` (2,505 GiB, alojados en RAM de host por `hix2`) y las 209 normas RMSNorm, y se omiten por completo el codificador visual ViT-G/14 y el drafter DFlash-2 del modelo base, de modo que el resultado es exclusivamente texto.

La relevancia de esta ficha es acotada pero concreta: es un ejemplo de cuantización "quirúrgica" por capa y por proyección con ajuste posterior de escalas mediante QAD, orientada a hardware AMD RDNA y Apple Metal. No obstante, el modelo tiene 0 descargas y 0 likes, no se han publicado benchmarks de tareas posteriores (MMLU, GSM8K, suites de código) y la calidad se respalda únicamente mediante métricas de logits frente al profesor BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención mixta 3:1 (ventana deslizante de 2048 en 39 capas + 13 capas globales NoPE); 52 capas, `n_kv = 2`, `head_dim = 128` |
| Parámetros totales | 59,553,253,376 B de safetensors en el modelo base (55,463 GiB, 12 shards, 1,436 tensores incluidos 809 visuales); `meta-models/Muse-Glimmer-1.5-30B` según su identificador, alcance no verificado para el checkpoint cuantizado |
| Parámetros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 204,800 tokens (ventana evaluada por el autor con `seq = 1`) |
| Tipos de cuantización | HI2 v7.0 mixed-lattice a 3,07 bpw de media GPU: `u24_tri_f1_k2p75_d4` (31,00% de bytes), `u24_tri_f0_k2p5` (29,49%), `u24_tri_f1_k3_d3` (16,91%), `plain8` (14,99%), `u24_p3sum_k3p25` (6,10%), `u24_p3sum_k3p75` (1,51%); activaciones `pertok_sym_int8` (W+A8); caché KV en `int8_per32`, `hi2-8b`, `hi2-6b`, `hi2-5b` o `hi2-4b` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (53 shards: `static.safetensors` y `model-layer-00..51.safetensors`; 769 tensores indexados; sin `.hix2pack`) |

## Arquitectura y entrenamiento

El modelo base emplea un layout de atención mixto 3:1: 39 capas locales con ventana deslizante de 2.048 tokens y 13 capas globales sin codificación posicional (NoPE), con `n_kv = 2` y `head_dim = 128`. Cada una de las 52 capas contiene 8 proyecciones cuantizadas (`q`, `k`, `v`, `self_attn.gate`, `o`, `mlp.gate`, `mlp.up`, `mlp.down`) más `lm_head`, totalizando 417 blobs `HI2BLOB7`. La asignación de códecs depende de la posición de la capa: las capas de borde (L0, L1, L50, L51) reciben tensiones más altas (`cid=18` a 3,75 bpw en `q`/`gate`/`o`), las 12 capas globales internas usan `cid=17` (3,25 bpw) en esas mismas proyecciones, y las 36 capas de ventana deslizante internas bajan a `cid=6` (3,00 bpw). Las proyecciones `k`/`v` se mantienen en `plain8` (8,00 bpw) en todas las capas, igual que `lm_head` (1,253 GiB). En las 52 proyecciones `mlp.down` se aplica además destripado de atípicos `K_out = 8` antes de la FWHT y exponentes micro `u4` con `blk_k = 64`.

La cuantización se calibró con un corpus de texto real curado: 15 categorías, lista verificación `disjoint_verified = true`, huella `corpus_sha256 = ce3bbea8...`, 262.144 tokens de entrenamiento (128 × 2.048) y 30.720 tokens de evaluación disjunta (15 × 2.048). Sobre esa base se ejecutó QAD por capas con códigos congelados y ajuste de `scale_mult`: 120 pasos de AdamW por capa, `batch = 4`, `seq_len = 2048`, `lr = 0.005`, `l2_reg = 0.01`, `eval_every = 20`, `final_kl = false`. Se aceptaron 52/52 capas, con un cambio medio de MSE de validación de -8,37% (rango de -0,32% en L6 a -25,08% en L32) y 142 vectores `hi2v7_scale_mult` aplicados. La receta corresponde a `6700xt-200k-int8` / `i8-4`, commit `95c9f3f5`, PR #193 del repositorio `BlivionIaG/hi2`. No se informa de RLHF, DPO ni de la composición del dataset de preentrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional en modo solo texto (`pipeline_tag: text-generation`, con la etiqueta `conversational`).
- Razonamiento y matemáticas: capacidad derivada del modelo base de 30B, sin mediciones publicadas para este checkpoint.
- Generación de código: heredada del modelo base, sin benchmarks ejecutados en esta versión cuantizada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documentan modos de razonamiento ni presencia de etiquetas think.
- Capacidades multilingües: no disponibles (el campo de idiomas no está cumplimentado).
- Capacidad de contexto largo: hasta 204.800 tokens con `seq = 1`, viable gracias a la combinación de ventana deslizante 3:1 y caché KV comprimida.
- Capacidad visual: no incluida, el codificador ViT-G/14 (809 tensores) y el drafter DFlash-2 se omiten en este checkpoint.

## Casos de uso

- Inferencia local en GPU de 12 GiB: es el caso de uso principal y el que motiva la receta `6700xt-200k-int8`. Con `int8` de caché KV y `chunk = 512`, los pesos ocupan 9,468 GiB en GPU y el conjunto (pesos + caché) 11,109 GiB, lo que permite ejecutar el modelo en tarjetas como RX 6700 XT sin cuantizar a más de 3 bits.
- Procesamiento de documentos largos de una sola pasada: la ventana de 204.800 tokens permite analizar contratos, expedientes o hilos completos sin trocear, siempre que el backend admita el paginador de KV de `hix2` y se acepte un único flujo secuencial.
- Evaluación y experimentación con cuantización extrema: el checkpoint sirve como referencia reproducible para comparar la pérdida de calidad de un esquema mixed-lattice por capas (3,07 bpw) frente al BF16 del profesor, con `Top-1 Agree = 87,11%` y KLD media de 0,151804.
- Asistentes conversacionales con memoria extensa: la combinación de 39 capas locales de 2.048 tokens y 13 globales encaja en diálogos largos donde la mayor parte de la atención se resuelve localmente y solo se necesita recuperación global esporádica.
- Prototipado en entornos HIP/RDNA y Apple Metal 4: permite validar la compatibilidad de los códecs `hi2-8b` en HIP y `int8_per32` en Metal antes de decidir un despliegue con más recursos.
- Investigación sobre QAD por capas: los datos de aceptación (52/52 capas, mejora media de MSE de -8,37%) y la asignación de códecs por grupo son un material concreto para reproducir la receta con otros modelos y presupuestos de memoria.
- Fine-tuning ligero sobre pesos cuantizados: no se documenta soporte; el checkpoint se publica solo en safetensors HI2 y no se informa de herramientas de entrenamiento compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la model card lo indica explícitamente. La única evaluación publicada es de logits frente al profesor BF16:

| Métrica | Valor |
|---|---|
| PPL del profesor | 5,6536 |
| PPL del candidato | 6,0102 |
| Ratio de PPL | 1,0631 |
| KLD media | 0,151804 |
| Top-1 Agree | 87,11% |
| Top-5 Agree | 98,38% |
| ConfFlip | 2,47% |
| HMFlip | 2,36% |
| HPFlip | 0,56% |

La evaluación se realizó con el cuantizador `six_pillars` en modo held-out, sobre n = 30.705 tokens predichos en 15 ventanas disjuntas de 2.048 tokens y con configuración W+A8.

## Requisitos de hardware

- Pesos en GPU: 9,468 GiB (10.166.200.960 B estimados, 3,0681 bpw medios), más 2,505 GiB de `embed_tokens` en BF16 que `hix2` coloca en RAM de host.
- Total del checkpoint: 11,975 GiB (12.857.820.800 B indexados en 53 shards); el tamaño del repositorio es de 12,9 GB.
- Huella con contexto de 204.800 tokens y `seq = 1`, según la aritmética del asignador de `hix2@7a0f2ddd`: con `chunk = 1024` (`scratch = 269,9 MiB`), 11,213 GiB en `int8`, 11,131 GiB en `hi2-8b`, 10,802 GiB en `hi2-6b`, 10,637 GiB en `hi2-5b` y 10,473 GiB en `hi2-4b`; con `chunk = 512` (`scratch = 163,2 MiB`) los valores son 11,109, 11,027, 10,698, 10,533 y 10,368 GiB respectivamente.
- GPU objetivo: RX 6700 XT (12 GiB) para la que se diseñó la receta. No se detallan otras GPU compatibles.
- Soporte de backend por modo de caché KV: `int8_per32` en HIP/RDNA y Metal 4; `hi2-8b`, `hi2-6b`, `hi2-5b` y `hi2-4b` solo en HIP/RDNA.
- Opciones de despliegue: el formato `HI2BLOB7` y los tensores `hi2v7_scale_mult` no son safetensors estándar; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La única referencia es el repositorio `BlivionIaG/hi2`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-HI2-v7-3.07bpw | no verificado (base: 59,55 B en safetensors BF16) | HI2 v7.0, 3,07 bpw medios GPU | 204.800 | PPL 6,0102 vs 5,6536 del profesor; Top-1 Agree 87,11%; sin benchmarks de tareas | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | 59.553.253.376 B (55,463 GiB) | BF16 | no disponible en la ficha | referencia (profesor) | no disponible | fuente del checkpoint |
| Otras cuantizaciones de 3 bpw del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye descripciones de corrientes alternativas cuantizadas del mismo modelo ni de checkpoints de su categoría.

## Limitaciones y advertencias

- El checkpoint es solo texto: el codificador ViT-G/14 y el drafter DFlash-2 del modelo base se omiten, por lo que no hay capacidades multimodales ni decodificación especulativa.
- No hay benchmarks de tareas posteriores (MMLU, GSM8K, código); toda la evidencia de calidad es de logits frente al profesor y de un muestreo de 30.705 tokens.
- La atención requiere un runtime específico (`hix2`) compatible con `HI2BLOB7`, las transformadas FWHT-128 y los vectores `hi2v7_scale_mult`; con runners safetensors convencionales no hay garantía de carga correcta.
- Las cachés `hi2-8b`/`6b`/`5b`/`4b` solo funcionan en HIP/RDNA; en Metal 4 solo se soporta `int8_per32`.
- Las cifras de huella de memoria con 204.800 tokens son cálculos del asignador, no mediciones en ejecución.
- El repositorio registra 0 descargas y 0 likes, y se publicó el 2026-12-31; no existe evidencia pública de uso en producción.
- El campo de idiomas no está cumplimentado, por lo que no hay garantía declarada de cobertura multilingüe ni de calidad por idioma.
- No se documentan sesgos conocidos ni evaluación de riesgos de alucinación para este checkpoint.
- La licencia apache-2.0 se declara para el checkpoint; no se especifican condiciones adicionales del modelo base en la información disponible.
- Las etiquetas de cuantización (`qad`, `3.07-bit`, `hi2-v7`) implican una precisión efectiva muy baja; el KLD medio de 0,151804 y un 2,47% de ConfFlip son coherentes con una degradación no despreciable frente al BF16.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/Muse-Glimmer-1.5-30B-HI2-v7-3.07bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio del cuantizador: https://github.com/BlivionIaG/hi2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
