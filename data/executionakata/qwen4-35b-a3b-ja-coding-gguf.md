# executionakata/Qwen4-35B-A3B-ja-coding-GGUF

## Resumen

Qwen4-35B-A3B-ja-coding-GGUF es una compilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) publicada por el usuario executionakata. No se trata de un fine-tuning: el autor aplica una modificación quirúrgica y sin entrenamiento sobre la matriz `output.weight`, dejando el resto de pesos (las 40 capas del transformer y la embedding per-layer) bit a bit idénticos al modelo base de Unsloth. El objetivo es condicionar la generación hacia japonés y código, eliminando las filas de vocabulario asociadas a caracteres chinos y a prosa inglesa no deseada.

La modificación se apoya en el toolkit Qwen4-35B-A3B-ja-kit v0.5.0, que aplica un perfil "coding" junto con una sonda de invariabilidad de bucle (`probe_ja_v2_loop_inv.npz`). Según la model card, se ponen a cero 53.492 filas de vocabulario ajeno, se redirigen condicionalmente 92.205 filas de prosa inglesa y se preservan intactas 102.623 filas de japonés, código, Rust y tokens especiales. El resultado son ficheros GGUF listos para ejecutar en llama.cpp, LM Studio, Ollama y Strata sin necesidad de LoRA ni de `logit_bias` en tiempo de ejecución.

Es relevante para desarrolladores que necesiten un modelo de código con salida fiable en japonés y sin filtraciones de caracteres chinos, manteniendo la licencia Apache-2.0 y el rendimiento del modelo base. El repositorio ocupa 260,1 GB e incluye cuantizaciones desde UD-Q4_K_S (34,18 GB) hasta UD-Q8_K_XL (62,29 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B, 40 capas `blk.0..39`) |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Unsloth Dynamic: UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 56,4 mil millones de parámetros totales y 40 capas. La model card menciona una embedding per-layer (PLE, `per_layer_token_embd.weight`) en el shard 2, lo que sugiere una arquitectura con embeddings por capa además de la embedding de tokens estándar. No se detalla el número de expertos ni los parámetros activos por token.

No hay entrenamiento ni fine-tuning en esta publicación. La única modificación es sobre `output.weight`, aplicada de forma determinista mediante el toolkit ja-kit v0.5.0: se ponen a cero 53.492 filas de vocabulario correspondientes a caracteres chinos, UTF-8 ajenos y tokens no deseados; se redirigen condicionalmente 92.205 filas de prosa inglesa; y se mantienen bit a bit 102.623 filas de japonés, código, Rust y tokens especiales. El resto de pesos es idéntico al modelo de Unsloth. La verificación diferencial cubre 248.320 filas con 0 errores en todas las cuantizaciones, aunque solo UD-Q4_K_XL se validó con generación en GPU en vivo.

## Capacidades

- Generación de texto y razonamiento en japonés e inglés, con sesgo explícito hacia japonés y código.
- Generación de código, incluido código en Rust (la model card verifica traits como `Fn`, `Eq`, `Ord`, `Hz` y llamadas como `.take()`).
- Modo thinking del modelo base Qwen4-35B-A3B (la model card remite a los ajustes de sampler oficiales de Thinking).
- Soporte de tool calling y function calling heredado del modelo base (no se detalla en la model card, pero es una capacidad estándar de la familia Qwen4).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Capacidades multilingües limitadas a japonés e inglés por el condicionamiento de `output.weight`.
- Sin overhead de inferencia: no requiere LoRA ni `logit_bias` en tiempo de ejecución.
- Compatible con llama.cpp, LM Studio, Ollama y Strata.
- Soporte opcional de visión mediante `mmproj` y de draft models MTP, descargables sin modificar desde el repo de Unsloth.

## Casos de uso

- Generación de código en producción con salida en japonés: el modelo produce código y comentarios en japonés sin filtrar caracteres chinos, adecuado para equipos de desarrollo en Japón que necesitan documentación y nombres de variables en su idioma.
- Asistencia de programación en Rust: la model card verifica la preservación de traits y métodos de Rust, por lo que se puede usar en pipelines de revisión de código Rust con salida en japonés.
- Procesamiento de ficheros con nombres y contenido japonés: la verificación de roundtrip de cadenas (`café.csv`, `設定.json`, `行列表現`, `能否`) demuestra que el modelo preserva correctamente nombres de fichero y cadenas con caracteres japoneses y acentos, útil en herramientas de automatización de sistemas de ficheros.
- Agentes de código multi-paso: hereda el soporte de tool calling y razonamiento del modelo base, por lo que puede integrarse en flujos de agente que editan código, ejecutan tests y corrigen errores.
- Evaluación de calidad de cuantización: el repo incluye scripts (`quant_quality.py`, `opencode_ja_eval.py`) y sondas que permiten a investigadores reproducir la verificación diferencial de 248.320 filas y medir KL/PPL por condición.
- Despliegue en local con Ollama o LM Studio: las cuantizaciones UD-Q4_K_S (34,18 GB) y UD-Q4_K_XL (36,24 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU consumer.
- Ficción japonesa sin censura: el autor publica un track separado (`Heretic-v2-ja-novel-GGUF`) para este caso, no incluido en este repo.

## Benchmarks y rendimiento

Resultados de `quant_quality.py` (5.994 posiciones) sobre UD-Q4_K_XL con PLE `IQ4_NL`, comparados con el stock 0.1.75.1:

| Condición | code Top-1 / KL / PPL | english Top-1 / KL / PPL | agent Top-1 / KL | ja_novel PPL (Δ) | ja_novel EN/1k (k=20) | Top-64 baneados |
|---|---|---|---|---|---|---|
| lp=1 (UD-Q4_K_XL) | 99,00% / 0,00086 / 1,976 (stock 1,982) | 97,50% / 0,00179 / 5,443 | 99,30% / 0,00088 | 36,217 (-3,94%) | 1,24 (-54,4%) | 0 / 5.994 (stock 1.355) |
| lp=2 (UD-Q4_K_XL) | 99,40% / 0,00087 / 1,960 (stock 1,966) | 98,10% / 0,00176 / 5,419 | 99,50% / 0,00206 | 36,170 (-3,94%) | 1,19 (-56,3%) | 0 / 5.994 (stock 1.346) |

Resultados en vivo con `llama-server` (CUDA 13, 2.86.1, PLE `IQ4_NL`): carga en 8,7 s, 12,7–12,8 tok/s, preservación exacta de `café.csv`, `設定.json`, `行列表現` y `能否` (4/4), con 0 filtraciones ajenas, 0 escapes de delimitador y 0 `U+FFFD`.

Apéndice con PLE `Q8_0` opcional (21,76 GB): `quant_quality.py` con lp=1 da code KL 0,00087 (PPL 1,955), ja_novel PPL 36,112 (-3,92%) y 0/5.994 baneados; lp=2 da code KL 0,00087 (PPL 1,948), ja_novel PPL 35,928 (-3,89%) y 0/5.994 baneados. `opencode_ja_eval.py` con 80 respuestas: 80/80 `stop`, 0 filtraciones ajenas (0,000/10k tokens visibles, límite superior Wilson 95% de 1,01/10k), Suite C = 1,000, Suite R = 1,000, 7/7 en string-roundtrip, traits de Rust, compuestos japoneses y `unittest` de Python PASS.

## Requisitos de hardware

- VRAM estimada: UD-Q4_K_S requiere unos 34,18 GB de peso más overhead de contexto; UD-Q4_K_XL, 36,24 GB; UD-Q8_K_XL, 62,29 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para las cuantizaciones altas; para UD-Q4_K_S/XL, una GPU de 48 GB (A6000, L40S) es suficiente.
- Consumer GPU: UD-Q4_K_S cabe en RTX 4090 (24 GB) solo con offload parcial a CPU; no cabe completo en una sola consumer GPU.
- Despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y Strata. Para visión, añadir `mmproj` de Unsloth; para decodificación especulativa, draft models MTP de Unsloth.
- Latencia y throughput: 12,7–12,8 tok/s medidos en `llama-server` con CUDA 13 sobre UD-Q4_K_XL; el tiempo de carga fue de 8,7 s. No hay mediciones publicadas para el resto de cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4 mil M | no disponible | Apache-2.0 | safetensors, GGUF | Modelo original sin condicionamiento de idioma |
| Qwen4-35B-A3B-ja-coding-GGUF (este) | 56,4 mil M | no disponible | Apache-2.0 | GGUF | `output.weight` condicionado a ja/código, resto idéntico |
| Qwen4-35B-A3B-Heretic-v2-ja-novel-GGUF | no disponible | no disponible | Apache-2.0 | GGUF | Track de ficción japonesa sin censura del mismo autor |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4 mil M | no disponible | Apache-2.0 | GGUF | Cuantizaciones UD-* sin modificar, base de este repo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La modificación de `output.weight` pone filas a `logit = 0.0`, no a `-inf`. Es obligatorio mantener `top_k=20` o `min_p >= 0.01`; de lo contrario, tokens ajenos podrían aparecer en la salida.
- Ajustes de sampler recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `repeat_penalty=1.0` (valores oficiales de Thinking de Qwen4-35B-A3B).
- Solo UD-Q4_K_XL se validó con generación en GPU en vivo; el resto de cuantizaciones pasaron verificación diferencial de 248.320 filas pero no benchmarks de generación en hardware local.
- El condicionamiento limita la salida a japonés e inglés; el modelo puede degradar su rendimiento en otros idiomas distintos de ja/en.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de factualidad específicas para esta variante.
- Sesgos: no se documentan sesgos conocidos en la model card; al ser una modificación de vocabulario, los sesgos del modelo base persisten.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribución a Qwen y Unsloth según los ficheros `NOTICE` y `MODIFICATIONS.md`.
- El repo ocupa 260,1 GB, lo que requiere espacio de almacenamiento considerable si se descargan varias cuantizaciones.
- La fecha de creación (2026-12-10) y el ID del modelo base (Qwen4-35B-A3B) deben verificarse contra el repositorio oficial de Qwen antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- Toolkit ja-kit v0.5.0: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Track de ficción japonesa: https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-novel-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
