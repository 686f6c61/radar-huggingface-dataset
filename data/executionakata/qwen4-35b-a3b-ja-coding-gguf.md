# executionakata/Qwen4-35B-A3B-ja-coding-GGUF

## Resumen

Qwen4-35B-A3B-ja-coding-GGUF es una compilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario executionakata bajo licencia Apache 2.0. Se trata de una variante orientada a programación y uso general en japonés e inglés, construida sobre las cuantizaciones dinámicas Unsloth (`UD-*`) desde `UD-Q4_K_S` hasta `UD-Q8_K_XL`. La modificación aplicada no reentrena el modelo base: todos los bloques transformer (`blk.0..39`) y el embedding por capa del segundo shard permanecen bit a bit idénticos al original; solo se altera la matriz `output.weight` mediante un kit externo (`Qwen4-35B-A3B-ja-kit v0.5.0`) con perfil `coding` y una sonda invariante de bucle.

El interés de esta ficha reside en que ejemplifica una técnica de ajuste sin entrenamiento (training-free) sobre la cabeza de salida de un modelo MoE: se anulan filas de vocabulario asociadas a idiomas extranjeros y chino, se atenúan condicionalmente filas de prosa inglesa y se preservan intactas las filas de japonés, código, Rust y tokens especiales. El objetivo declarado es eliminar la fuga de caracteres chinos y reducir la deriva hacia el inglés en respuestas japonesas de programación, sin añadir latencia de inferencia ni requerir LoRA o `logit_bias` en tiempo de ejecución.

El modelo base Qwen4-35B-A3B es un MoE con 56.376.690.560 parámetros totales según los safetensors del repositorio original, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parámetros totales y 3 mil millones activos. Esta discrepancia entre el nombre y el recuento real de safetensors debe tenerse en cuenta. El repositorio ocupa 300,6 GB e incluye nueve cuantizaciones, con verificación diferencial completa de 248.320 filas en todas ellas, aunque solo `UD-Q4_K_XL` ha sido validada con generación real en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 bloques (`blk.0..39`), con embedding por capa (PLE) en el segundo shard |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); la nomenclatura indica 35B |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Unsloth Dynamic: UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL |
| Idiomas soportados | ja, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 40 bloques y un mecanismo de embedding por capa (PLE, `per_layer_token_embd.weight`) distribuido en el segundo shard. La variante publicada aquí no modifica ninguno de esos componentes: según la model card, los 40 bloques y el PLE del shard 2 son bit a bit idénticos a `unsloth/Qwen4-35B-A3B-GGUF`. La única edición se realiza sobre `output.weight`, la matriz de proyección al vocabulario, mediante el kit `Qwen4-35B-A3B-ja-kit v0.5.0` con perfil `coding` y la sonda `probe_ja_v2_loop_inv.npz`.

La intervención sobre `output.weight` se desglosa en tres grupos: 53.492 filas anuladas a cero (idiomas extranjeros, chino y prefijos UTF-8 estáticos), 92.205 filas de prosa inglesa con atenuación condicional y 102.623 filas de japonés, código, Rust y tokens especiales mantenidas sin cambios. No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documenta ninguna innovación de decodificación especulativa ni atención lineal; el único elemento técnico diferencial es la optimización condicional de la cabeza de salida sin reentrenamiento.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con sesgo explícito hacia el japonés en contextos de programación.
- Generación de código, incluido código Rust (la model card menciona preservación de tokens y traits como `Fn`, `Eq`, `Ord`, `Hz` y `.take()`).
- Razonamiento multi-paso y modo "thinking" heredado del modelo base Qwen4-35B-A3B (la model card cita los valores de muestreo recomendados para la variante Thinking).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el perfil `agent` aparece en las métricas de evaluación.
- Capacidades multilingües limitadas a japonés e inglés; el chino y otros idiomas se han neutralizado deliberadamente en la cabeza de salida.
- Uso como modelo de agente en pipelines de código: la evaluación `opencode_ja_eval.py` reporta 80 de 80 respuestas completadas y suites de código y razonamiento con puntuación 1.000.
- Compatibilidad directa con LM Studio, llama.cpp, Ollama y Strata sin LoRA ni `logit_bias` en tiempo de ejecución.

## Casos de uso

- Asistencia a la programación en japonés: el modelo mantiene tokens de código, Rust y términos compuestos japoneses como `行列表現`, `配列表` o `時系列表`, lo que lo hace adecuado para autocompletado y revisión de código en equipos que trabajan en japonés.
- Eliminación de fugas de chino en producción: al anular 53.492 filas de vocabulario asociadas al chino y a idiomas extranjeros, se reduce el riesgo de que aparezcan caracteres chinos en respuestas japonesas, un problema habitual en modelos multilingües entrenados con mezcla de idiomas.
- Agentes de código multi-paso: el perfil `agent` y la suite `opencode_ja_eval.py` (80 de 80 respuestas completadas) respaldan su uso en bucles de razonamiento con llamadas a herramientas, siempre que se configure el muestreo recomendado.
- Despliegue local en estaciones de trabajo: las cuantizaciones `UD-Q4_K_XL` (36,24 GB) y `UD-Q4_K_S` (34,18 GB) permiten ejecución en GPU de consumo de gama alta con llama.cpp o LM Studio, sin necesidad de infraestructura de servidor.
- Generación de documentación técnica bilingüe japonés-inglés: la atenuación condicional de prosa inglesa y la preservación del japonés permiten alternar registros sin que el modelo derive hacia el inglés de forma involuntaria.
- Integración en pipelines de CI/CD para revisión de código: la compatibilidad con `llama-server` y la verificación de integridad de procedencia (`qwen4_ja_kit.*`) facilitan su uso como servicio interno con trazabilidad de la modificación aplicada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye nueve variantes con verificación diferencial de 248.320 filas, lo que permite seleccionar el equilibrio entre tamaño y fidelidad para experimentos de investigación.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas internas del kit de evaluación, no a benchmarks estándar como MMLU o HumanEval.

| Metrica | UD-Q4_K_XL (lp=1) | UD-Q4_K_XL (lp=2) | Modelo base (lp=1) |
|---|---|---|---|
| `code` Top-1 | 99,00 % | 99,40 % | no disponible |
| `code` KL | 0,00086 | 0,00087 | no disponible |
| `code` PPL | 1,976 | 1,960 | 1,982 |
| `english` Top-1 | 97,50 % | 98,10 % | no disponible |
| `english` KL | 0,00179 | 0,00176 | no disponible |
| `english` PPL | 5,443 | 5,419 | no disponible |
| `agent` Top-1 | 99,30 % | 99,50 % | no disponible |
| `agent` KL | 0,00088 | 0,00206 | no disponible |
| `ja_novel` PPL | 36,217 (-3,94 %) | 36,170 (-3,94 %) | no disponible |
| `ja_novel` ingles por 1k (k=20) | 1,24 (-54,4 %) | 1,19 (-56,3 %) | no disponible |
| Top-64 palabras prohibidas | 0 / 5.994 | 0 / 5.994 | 1.355 / 5.994 |

En la prueba de humo con `llama-server` (CUDA 13, versión 2.86.1) sobre `UD-Q4_K_XL`, el modelo cargó en 8,7 segundos y generó a 12,7-12,8 tokens por segundo. La evaluación `opencode_ja_eval.py` con PLE `Q8_0` reportó 80 de 80 respuestas completadas, cero fugas de idioma extranjero en 10.000 tokens visibles (tasa 0,000, límite superior Wilson 95 % de 1,01 por 10k), Suite C = 1.000, Suite R = 1.000 y 7 de 7 pruebas de `unittest` superadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 34-36 GB para `UD-Q4_K_S` y `UD-Q4_K_XL`; 41-43 GB para las variantes `UD-Q5_*`; 51-52 GB para `UD-Q6_*`; 62,29 GB para `UD-Q8_K_XL`.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones Q6 y Q8; RTX 4090 (24 GB) no es suficiente para las cuantizaciones de este repositorio, que parten de 34,18 GB, salvo uso con offload a RAM.
- Cabe en GPU de consumo: no de forma completa; requeriría offload parcial de capas a memoria del sistema con llama.cpp.
- Opciones de despliegue: LM Studio, llama.cpp (`llama-server`), Ollama y Strata; la model card menciona además la posibilidad de sustituir el PLE por el `Q8_0` oficial de Unsloth (21,76 GB) en Strata mediante `--ple-gguf`.
- Latencia y throughput: 12,7-12,8 tokens por segundo y carga en 8,7 segundos medidos en `llama-server` con CUDA 13 sobre `UD-Q4_K_XL`; no se especifica la GPU empleada.
- Muestreo obligatorio: `top_k=20` o `min_p >= 0.01`, junto con los valores recomendados `temperature=1.0`, `top_p=0.95`, `min_p=0.0`, `repeat_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| executionakata/Qwen4-35B-A3B-ja-coding-GGUF | 56,38 B totales (3 B activos según nomenclatura) | no disponible | Apache 2.0 | GGUF (9 cuantizaciones) | Cabeza de salida modificada para japonés y código |
| Qwen/Qwen4-35B-A3B (base) | 56,38 B totales (3 B activos según nomenclatura) | no disponible | Apache 2.0 | safetensors | Modelo original sin modificación de vocabulario |
| unsloth/Qwen4-35B-A3B-GGUF | 56,38 B totales (3 B activos según nomenclatura) | no disponible | Apache 2.0 | GGUF (UD-*) | Cuantizaciones dinámicas sin parche de salida |
| executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | Variante sin censura orientada a chat y prosa japonesa |

## Limitaciones y advertencias

- La modificación de `output.weight` anula 53.492 filas del vocabulario; el modelo no debe emplearse para generar texto en chino u otros idiomas distintos del japonés y el inglés.
- La atenuación condicional de 92.205 filas de prosa inglesa puede degradar la calidad del inglés en contextos no relacionados con código; la model card no cuantifica esta pérdida.
- Solo `UD-Q4_K_XL` ha sido validada con generación real en GPU; las demás cuantizaciones pasaron verificación diferencial de 248.320 filas pero no benchmarks de generación.
- El muestreo debe incluir `top_k=20` o `min_p >= 0.01`; sin ello, la anulación a `logit = 0.0` (en lugar de `-inf`) puede producir tokens no deseados.
- No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, por lo que no es posible comparar su rendimiento general con otros modelos.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en contextos largos; la longitud de contexto no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantías sobre la idoneidad del parche de vocabulario en producción.
- El repositorio ocupa 300,6 GB, lo que exige espacio de almacenamiento considerable incluso para descargar una sola cuantización.
- La discrepancia entre el nombre "35B" y los 56,38 mil millones de parámetros de los safetensors debe verificarse antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- Kit de herramientas: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Repositorio del kit en GitHub: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Variante Heretic v2 para chat: https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- Cuantizaciones originales de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
