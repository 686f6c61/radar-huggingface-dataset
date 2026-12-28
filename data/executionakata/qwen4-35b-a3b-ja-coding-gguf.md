# executionakata/Qwen4-35B-A3B-ja-coding-GGUF

## Resumen

Qwen4-35B-A3B-ja-coding-GGUF es una cuantización GGUF lista para usar del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario executionakata el 10 de diciembre de 2026 y actualizada el 26 de diciembre de 2026. No es un reentrenamiento del modelo base, sino una modificación quirúrgica de la matriz de salida (`output.weight`) destinada a eliminar la fuga de texto en chino y otras lenguas extranjeras en generaciones en japonés, manteniendo intactas las capas transformer y la matriz de embeddings por capa (PLE).

El modelo resuelve un problema concreto de los modelos Qwen: la contaminación del japonés con caracteres chinos (los llamados *hanzi leak* o *zh leak*) y con textos en inglés. La intervención se realiza sin entrenamiento: se aplica un kit (Qwen4-35B-A3B-ja-kit v0.5.0) que pone a cero las filas de `output.weight` correspondientes a prefijos UTF-8 de lenguas extranjeras y atenúa filas de prosa inglesa, preservando las filas de japonés, código, Rust y tokens especiales.

La relevancia práctica radica en que el usuario puede obtener un GGUF directamente ejecutable en llama.cpp, LM Studio, Ollama y Strata, con cero sobrecoste de inferencia (sin LoRA ni `logit_bias` en tiempo de ejecución) y sin alterar el resto de los pesos respecto al modelo base. El repositorio ocupa 300,6 GB e incluye nueve cuantizaciones `UD-*` desde `UD-Q4_K_S` (34,18 GB) hasta `UD-Q8_K_XL` (62,29 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3B segun el sufijo A3B del nombre (no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Unsloth Dynamic GGUF `UD-*`: UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL; matrices `output.weight` en Q6_K o Q8_0 y PLE en IQ4_NL, Q5_1 u Q8_0 segun el nivel |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama, Strata) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones activos en cada paso de inferencia, según el sufijo A3B. La model card menciona 40 capas transformer (`blk.0..39`) y una matriz de embeddings por capa denominada `per_layer_token_embd.weight`, almacenada en el segundo shard. El contexto máximo, la composición del dataset de entrenamiento del modelo base y la presencia de RLHF o DPO no están documentados en la información disponible.

La intervención de esta variante GGUF se limita a la matriz de salida. Concretamente, se aplican dos operaciones: la puesta a cero de 53.492 filas de `output.weight` asociadas a prefijos UTF-8 de lenguas extranjeras y chino, y la atenuación condicional de 92.205 filas de prosa inglesa. Las 102.623 filas restantes (japonés, código, Rust y tokens especiales) se conservan íntegras. El procedimiento emplea el perfil `--profile coding` del kit junto con una sonda de invariancia de bucle (`probe_ja_v2_loop_inv.npz`) y requiere cuantizaciones `UD-Q4_K_S` o superiores. El autor afirma que el resto de pesos coincide bit a bit con `unsloth/Qwen4-35B-A3B-GGUF` y que se ha verificado un total de 248.320 filas sin errores en todos los ficheros publicados.

La model card advierte que los resultados de validación en GPU real solo se han medido con `UD-Q4_K_XL`; las demás cuantizaciones pasaron la verificación de diferencias fila a fila, pero no se sometieron a generación en hardware. También incide en un requisito de muestreo importante: como la puesta a cero se hace con `logit = 0,0` y no con `-inf`, es obligatorio usar `top_k=20` o `min_p >= 0,01`. Los valores recomendados por Qwen4-35B-A3B Thinking son `temperature=1,0`, `top_p=0,95`, `top_k=20`, `min_p=0,0` y `repeat_penalty=1,0`.

## Capacidades

- Generación de texto en japonés sin contaminación china en la salida (el autor reporta 0 apariciones de palabras prohibidas de las top-64 frente a 1.355 en el modelo sin modificar, sobre 5.994 posiciones evaluadas).
- Generación de código y documentación técnica en japonés e inglés, con preservación de identificadores, cadenas UTF-8 y nombres de fichero según las pruebas del autor (`café.csv`, `設定.json`, `能否`).
- Conversación multiturno (etiqueta `conversational` en el Hub).
- Compatibilidad con `endpoints_compatible` del Hub de Hugging Face.
- Ejecución sin LoRA adicional ni `logit_bias` en tiempo de ejecución sobre llama.cpp, LM Studio, Ollama y Strata.
- Tool calling y función de agentes: no confirmado explícitamente en la model card de esta variante; el modelo base Qwen4-35B-A3B lo soporta presumiblemente pero no se documenta aquí.
- Capacidades multimodal (visión): no incluidas; el autor remite al `mmproj` original de `unsloth/Qwen4-35B-A3B-GGUF` si se necesita.
- Decodificación especulativa MTP: disponible solo con el modelo borrador original, no incluido en este repositorio según la model card.

## Casos de uso

- Asistentes de programación en japonés: el modelo conserva las filas de japonés y de código (Rust, Python, etc.) al tiempo que suprime las fugas de chino que suelen aparecer en comentarios y cadenas de texto generados por el Qwen4 original, lo que mejora la legibilidad de las respuestas para desarrolladores japoneses.
- Herramientas de generación de documentación técnica bilingüe ja-en: la atenuación condicional de prosa inglesa reduce mezclas no deseadas en documentos escritos en japonés, manteniendo la capacidad en inglés cuando el prompt lo exige.
- Despliegue en local con LM Studio u Ollama: el GGUF `UD-Q4_K_S` (34,18 GB) se carga en una única máquina con dos GPU consumer de 24 GB o una GPU profesional de 40 GB o más, sin necesidad de configuración de samplers avanzada más allá de `top_k=20`.
- Sustitución directa del `output.weight` para pipelines existentes: los usuarios de Strata pueden sustituir el segundo shard por la variante `Q8_0` oficial (21,76 GB) para subir la fidelidad de la capa de salida sin tocar el resto de pesos.
- Evaluación de cuantizaciones en entornos CI: el autor ejecutó una batería de pruebas (`quant_quality.py`, `opencode_ja_eval.py`, tests de ida y vuelta de cadenas, pruebas de humo de `llama-server`) sobre `UD-Q4_K_XL`, lo que sirve de plantilla reutilizable para pipelines de evaluación de cuantizaciones GGUF.
- Educación e investigación sobre intervenciones en la matriz de salida: la metodología de cero por prefijos UTF-8 y atenuación condicional sirve como estudio de caso reproducible de edición de pesos sin reentrenamiento en un MoE de 56B parámetros.

## Benchmarks y rendimiento

Los datos publicados se refieren a métricas de calidad de cuantización sobre 5.994 posiciones de evaluación (`quant_quality.py`), con `UD-Q4_K_XL` y PLE en `IQ4_NL` como configuración por defecto, comparados con el modelo original sin modificar:

| Condicion | code Top-1 / KL / PPL | english Top-1 / KL / PPL | agent Top-1 / KL | ja_novel PPL | ja_novel ingles /1k | Top-64 palabras prohibidas |
| --- | --- | --- | --- | ---: | ---: | :---: |
| lp=1 (UD-Q4_K_XL) | 99,00% / 0,00086 / 1,976 (base 1,982) | 97,50% / 0,00179 / 5,443 | 99,30% / 0,00088 | 36,217 (-3,94%) | 1,24 (-54,4%) | 0 / 5.994 (base 1.355) |
| lp=2 (UD-Q4_K_XL) | 99,40% / 0,00087 / 1,960 (base 1,966) | 98,10% / 0,00176 / 5,419 | 99,50% / 0,00206 | 36,170 (-3,94%) | 1,19 (-56,3%) | 0 / 5.994 (base 1.346) |

Prueba de humo en `llama-server` (CUDA 13, versión 2.86.1, segundo shard con PLE `IQ4_NL` estándar): carga correcta en 8,7 s, 12,7–12,8 tok/s, cero apariciones de lenguas extranjeras, cero `U+FFFD` y 4/4 cadenas preservadas.

Resultados con PLE `Q8_0` (21,76 GB) en Strata, con CVEC desactivado: `quant_quality.py` sobre 5.994 posiciones, lp=1 con `code KL=0,00087` y PPL 1,955, `ja_novel PPL 36,112` (-3,92%), cero apariciones de palabras prohibidas. El resto de la tabla para lp=2 está truncado en la información disponible.

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 34,2 GB para `UD-Q4_K_S` hasta 62,3 GB para `UD-Q8_K_XL` (tamaño de los dos shards en disco, que sirve de cota inferior para VRAM en carga completa).
- GPU recomendadas: A100 40 GB o 80 GB, H100 80 GB y GPU con 48 GB o más para cuantizaciones superiores a `UD-Q4_K_XL`; para `UD-Q4_K_S` y `UD-Q4_K_M` cabe en dos RTX 4090 (24 GB cada una) con reparto por capas o en una única GPU de 40–48 GB.
- Consumer GPU: `UD-Q4_K_S` y `UD-Q4_K_M` caben con reparto en dos RTX 4090; ni el `UD-Q4_K_S` ni las cuantizaciones superiores caben en una sola RTX 4090 de 24 GB sin offload a RAM.
- Opciones de despliegue: llama.cpp (binarios oficiales), LM Studio, Ollama, Strata (opcionalmente con el segundo shard `Q8_0` como `--ple-gguf`) y el servidor `llama-server` con CUDA 13.
- Latencia y throughput: 8,7 s de carga y 12,7–12,8 tok/s medidos en `llama-server` sobre `UD-Q4_K_XL` (GPU no especificada en la model card).
- Restricción de sampler: obligatorio `top_k=20` o `min_p >= 0,01`; con `top_k` deshabilitado, las filas puestas a cero (`logit = 0,0`) pueden aparecer en la salida muy ocasionalmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-coding-GGUF | 56,38B totales (≈3B activos) | no disponible | ja, en | Apache-2.0 | GGUF (9 cuantizaciones UD-*) |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales (≈3B activos) | no disponible | multilingüe amplio | Apache-2.0 | safetensors y GGUF oficial |
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF | 56,38B totales (≈3B activos) | no disponible | ja, en | Apache-2.0 | GGUF (v0.6.0 con LoRA japonés) |
| executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF | 56,38B totales (≈3B activos) | no disponible | ja, en | Apache-2.0 | GGUF, sin censura, orientado a prosa |

Las variantes publicadas por el mismo autor difieren en el método de adaptación: la presente variante solo modifica `output.weight` sin entrenamiento; la `SelfCleanV2-u65` v0.6.0 integra un LoRA japonés entrenado; la `Heretic-v2-ja-chat` está orientada a chat y prosa sin censura.

## Limitaciones y advertencias

- La atenuación es selectiva por prefijo UTF-8 y filas de prosa inglesa; puede degradar ligeramente la generación en inglés respecto al modelo base en tareas creativas no evaluadas.
- El repositorio no incluye el proyector multimodal ni el modelo borrador MTP; para visión o decodificación especulativa hay que descargar el GGUF original de `unsloth/Qwen4-35B-A3B-GGUF`.
- Sin `top_k=20` o `min_p >= 0,01`, las filas puestas a cero (`logit=0,0`) pueden filtrarse a la salida: la configuración de sampler es obligatoria en producción.
- Las únicas mediciones en hardware real son `UD-Q4_K_XL` con PLE `IQ4_NL` y la configuración Strata con PLE `Q8_0`; las otras siete cuantizaciones solo se han validado por diferencia de filas.
- El contexto máximo no está documentado en la información proporcionada; no debe asumirse el del Qwen4 base sin verificarlo.
- El despliegue por defecto es bilingüe (japonés e inglés); el uso en español o en otros idiomas no está validado y puede basarse en inglés.
- El autor no aclara qué evalúa exactamente la métrica de "palabras prohibidas top-64"; los números reportados son de su propia herramienta (`quant_quality.py`), no de benchmarks estándar.
- El repositorio ocupa 300,6 GB, por lo que no es viable una descarga completa en discos domésticos; conviene seleccionar solo la cuantización requerida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth (base cuantizada): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Kit y release v0.6.0: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit/releases/tag/v0.6.0
- Kit en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Variante v0.6.0 SelfCleanV2 u65 GGUF: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Variante v0.6.0 SC117 GGUF: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Variante v0.6.0 GSQ-RCO: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Variante SC117 GSQ-RCO: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Variante SC117 Strata: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Variante CHiPS: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Variante Heretic-v2 chat: https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
