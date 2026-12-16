# Jakevin/Qwen4-35B-A3B-PLEFree-GGUF

## Resumen

Qwen4-35B-A3B-PLEFree-GGUF es una cuantizacion GGUF publicada por el usuario Jakevin sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.875.202.944 parametros totales y 3B parametros activos por token. La particularidad de esta variante es que elimina por completo la tabla Per-Layer Embedding (PLE) N-gram del modelo original (2,903 GB en cuantizado, 41 GB en BF16) y las operaciones PLE de la capa 1, dejando `n_ple == 0`, de modo que `llama.cpp` sin modificar puede cargar y ejecutar el modelo directamente con decodificacion especulativa MTP nativa.

El autor compensa la perdida de la PLE destilando una LoRA de rango 32 con 54,36 M de parametros (sobre `embed_tokens`, `lm_head`, 40 expertos compartidos, 30 bloques GDN `qkv_gate`/`ssm_out` y 10 bloques QSA `q/k/v/o`) mediante Top-64 Logit-KL sobre un corpus de cinco dominios, y la fusiona en `Q8_0`. El resultado es un unico fichero GGUF de 13,888 GB con perplexity de 6,0536 en WikiText-2 y 74,56 % en MMLU-570 (72,63 % en modo raw), que alcanza 61,28 tok/s en decodificacion con MTP en un Apple M4 Pro.

Es relevante porque demuestra que es posible reducir drásticamente el peso de un MoE de 35B con PLE manteniendo un comportamiento razonable en benchmarks y sin requerir forks de `llama.cpp`, lo que facilita el despliegue en hardware de consumo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con QSA (sparse attention), GDN (recurrencia), hyper-connections y bloque MTP de borrador especulativo; PLE eliminada (`n_ple == 0`) |
| Parametros totales | 35.875.202.944 |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa `-c 32768`) |
| Tipos de cuantizacion | GGUF con mezcla de `IQ2_XS`, `Q4_K`, `Q5_K`, `Q6_K` y `Q8_0`; `mmproj-BF16.gguf` opcional para vision |
| Idiomas soportados | Ingles (en) y chino (zh); incluye filtro opcional de tokens para chino tradicional (`tw_filter/ban_simplified_tw_token_ids.json`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 13,888 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.875.202.944 parametros totales y 3B activos. Esta variante conserva intactos los expertos del tronco (`IQ2_XS`/`Q4_K`/`Q5_K`/`Q6_K`/`Q8_0`), la atencion dispersa QSA, la recurrencia GDN, las hyper-connections y el bloque `blk.40` de MTP (Multi-Token Prediction) usado como borrador de decodificacion especulativa. Se eliminan por completo `per_layer_token_embd.weight` (2,903 GB cuantizado / 41 GB en BF16), los seis tensores `blk.1.ple_*` y las claves de metadatos `qwen4exp.ple.*` y `split.*`, de forma que `qwen4exp.cpp` en `llama.cpp` fija `n_ple = 0` y omite la PLE automaticamente.

Para compensar la eliminacion de la PLE se entrena una LoRA de rango 32 con 54,36 M de parametros sobre `embed_tokens`, `lm_head`, 40 expertos compartidos, 30 bloques GDN (`qkv_gate` y `ssm_out`) y 10 bloques QSA (`q`, `k`, `v`, `o`), con alineacion exacta de cabezas V en GDN `(16,2,128)->(2,16,128)`. El entrenamiento usa Top-64 Logit-KL sobre un corpus de cinco dominios sin artefactos (se depuran artefactos `@-@` de WikiText) y la LoRA se fusiona en `Q8_0`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas: el autor reporta evaluacion en MMLU-570 con `enable_thinking=False` y pruebas con prompts de matematicas.
- Generacion de codigo: se han probado prompts de Python y C++ en las mediciones de decodificacion.
- Tool calling / function calling: no disponible explicitamente en la informacion proporcionada; el arranque con `--jinja` sugiere soporte de plantillas de chat.
- Razonamiento multi-paso y agentes: no documentado en la model card.
- Decodificacion especulativa nativa con MTP (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Vision multimodal opcional mediante `mmproj-BF16.gguf` (902,8 MB): OCR y resumen de graficos de benchmarks.
- Filtro opcional de chino tradicional (`tw_filter/ban_simplified_tw_token_ids.json`).
- Modo thinking del modelo base: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en equipos Apple Silicon: el modelo cabe en un fichero GGUF de 13,888 GB y corre en `llama.cpp` sin modificar con `-ngl 99 -fa on`; en un M4 Pro alcanza 47,28 tok/s sin especulacion y 61,28 tok/s con MTP, lo que lo hace viable para asistentes interactivos en portatiles de gama alta.
- Atencion al cliente bilingue (ingles/chino): el modelo soporta ambos idiomas y el filtro de chino tradicional permite normalizar la salida para mercados de Taiwan o Hong Kong.
- Generacion de codigo asistida en editor: los prompts de Python y C++ forman parte de las pruebas de decodificacion del autor, y el servidor `llama-server` con `--jinja` puede exponerse como endpoint compatible con APIs conversacionales.
- Analisis de graficos y documentos tecnicos: con `mmproj-BF16.gguf` el modelo hace OCR y resume graficos de benchmarks multi-serie (4097 tokens de prompt de imagen a 149,3 tok/s y 23,5 tok/s de decodificacion en M4 Pro).
- Prototipado de agentes con decodificacion especulativa: el bloque MTP nativo con tasa de aceptacion del 59,62 % reduce la latencia de generacion, adecuado para bucles de razonamiento iterativo en entornos de investigacion.
- Evaluacion comparativa de tecnicas de compresion: el modelo sirve como referencia reproducible para estudiar el impacto de eliminar la PLE y destilar con Logit-KL, con perplexity y MMLU publicados.
- Servicio de inferencia en un solo fichero: al no requerir forks de `llama.cpp`, encaja en pipelines de CI/CD que empaquetan un GGUF y lo sirven con `llama-server`.

## Benchmarks y rendimiento

| Benchmark | Valor | Notas |
|---|---|---|
| Tamano del GGUF | 13,888 GB | 0,000 GB de PLE (6 tensores `blk.1.ple_*` y `per_layer_token_embd.weight` eliminados) |
| WikiText-2 Test PPL (30 chunks, c=512) | 6,0536 | `llama-perplexity -ngl 99` |
| Chinese `eval_zh` PPL (25 chunks, c=512) | 10,1426 | `llama-perplexity -ngl 99` |
| MMLU-570 (prior-debiased / raw) | 74,56 % (72,63 % raw) | 1-token logprobs, `enable_thinking=False` |
| Decodificacion en vivo (`--spec-type none`) | 47,28 tok/s | 5 prompts agregados (EN/ZH/Python/C++/Math), 0 degeneracion |
| Decodificacion en vivo (`--spec-type draft-mtp --spec-draft-n-max 3`) | 61,28 tok/s | MTP nativo `blk.40`, aceptacion 59,62 %, 0 degeneracion |
| Vision (OCR + resumen de graficos) | 4097 tokens de prompt de imagen a 149,3 tok/s; decodificacion 23,5 tok/s | `mmproj-BF16.gguf`, `-c 8192`, M4 Pro |

Hardware de referencia: Apple M4 Pro, `llama.cpp b12973` sin modificar.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero GGUF ocupa 13,888 GB; con `-ngl 99` el modelo completo se descarga en GPU unificada o VRAM. Para contexto de 32768 y `-fa on` se necesita margen adicional para KV cache, no cuantificado en la informacion disponible.
- Vision: añade 902,8 MB (`mmproj-BF16.gguf`).
- GPU recomendadas: no hay recomendaciones explicitas del autor; el unico hardware verificado es Apple M4 Pro. Por tamano, encaja en GPUs consumer de 16-24 GB (RTX 4080/4090) y en profesionales (A100, H100) con amplio margen.
- Cabe en GPU consumer: si, en tarjetas con al menos 16 GB de VRAM para el peso del modelo sin contar la KV cache.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-perplexity`) sin modificar; el tag `endpoints_compatible` sugiere compatibilidad con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 47,28 tok/s sin especulacion y 61,28 tok/s con MTP en M4 Pro; en vision, 149,3 tok/s de prefill de imagen y 23,5 tok/s de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PLEFree-GGUF (este) | 35,88B totales / 3B activos | No disponible (ejemplo con `-c 32768`) | MMLU-570 74,56 %; WikiText-2 PPL 6,0536 | Apache 2.0 | GGUF unico 13,888 GB |
| Qwen/Qwen4-35B-A3B (base) | 35,88B totales / 3B activos | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Pesos originales con PLE |
| SpeedD3-v2-16GB-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF de 16 GB (referencia del autor) |

La informacion disponible solo permite comparar con el modelo base y la variante `SpeedD3-v2-16GB-GGUF` mencionada por el autor; no se aportan datos de benchmarks de ninguno de los dos.

## Limitaciones y advertencias

- La eliminacion de la PLE y la destilacion con LoRA introducen una perdida de calidad no cuantificada frente al modelo base; no se publican comparativas directas con Qwen4-35B-A3B original.
- La perplexity en chino (`eval_zh` 10,1426) es notablemente peor que en ingles (WikiText-2 6,0536), lo que sugiere mayor degradacion en ese idioma.
- Solo se declaran ingles y chino; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento de la LoRA no se detallan; conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Las metricas de rendimiento provienen de un unico hardware (Apple M4 Pro) y de `llama.cpp b12973`; no hay datos en GPUs dedicadas.
- El repositorio tiene 12 descargas y 0 likes, y fue creado y actualizado el mismo dia (16 de diciembre de 2026): es una publicacion reciente sin validacion comunitaria.
- El tag `endpoints_compatible` no garantiza compatibilidad con APIs de terceros; el unico cliente verificado es `llama-server`.
- La cuantizacion mixta (`IQ2_XS` en algunos expertos) puede degradar tareas sensibles a precision numerica, como matematicas o codigo complejo.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-PLEFree-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
