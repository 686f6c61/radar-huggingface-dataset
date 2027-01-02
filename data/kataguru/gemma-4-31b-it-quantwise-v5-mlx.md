# kataguru/gemma-4-31b-it-QuantWise-v5-MLX

## Resumen

`kataguru/gemma-4-31b-it-QuantWise-v5-MLX` es una cuantizacion de 4 bits en formato MLX del modelo base `google/gemma-4-31B-it`, publicada por el usuario kataguru el 2 de enero de 2027. Aplica la metodologia propia "QuantWise 5.0" (referenciada con DOI `10.5281/zenodo.25823124`), que sustituye el redondeo al vecino mas cercano (RTN) por un escalado de "crest-factor" ponderado por Hessianas en atencion, embeddings y `lm_head` (denominado `Locked Crest Q8_0 v2`), con el objetivo de reducir el error de cuantizacion sin anadir bytes.

El modelo se presenta como una cuantizacion "0% pruning": no se eliminan expertos ni neuronas respecto al base, por lo que se preservan dominios como generacion de codigo, razonamiento, texto multilingue, seguimiento de instrucciones y tool calling. El repositorio ocupa 20,9 GB y la model card menciona soporte de vision mediante los proyectores `mmproj-BF16` y `mmproj-Q8_0-v2`, aunque no se proporcionan detalles adicionales de arquitectura ni de datos de entrenamiento del modelo original.

Su relevancia radica en que ofrece una alternativa cuantizada lista para ejecucion en Apple Silicon via MLX con una reclamacion concreta de mejora de error cuadratico medio (`ΔMSE -11,06%` frente al RTN de `mlx-lm` en una configuracion de 4-bit en expertos y 6-bit en backbone), ademas de politicas de distribucion de artefactos y verificacion de seguridad (piso de seguridad `SOMA-LAST`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cuantizado en formato MLX; la model card menciona "Pure Dense + PLE" y "shared experts" sin detallar la topologia exacta (no disponible) |
| Parametros totales | No disponible (identificador "31B" en el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; la tabla de la model card estima contextos maximos de 5K a 166K según VRAM y tier de cuantizacion (en sesiones de inferencia MLX/CUDA) |
| Tipos de cuantizacion | 4-bit (etiqueta del repo); la model card describe tiers Good (`~5,65 bpw`, `Q5_K_M + Q8_0 v2 backbone`), Medium (`~4,45 bpw`, `IQ4_NL / Q4_K_M + Q8_0 v2`) y Small (`~3,25 bpw`, `IQ3_M / IQ3_S + d-distill`) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors); el repo usa la libreria `mlx`. La model card menciona `mmproj-BF16` y `mmproj-Q8_0-v2` para vision |

## Arquitectura y entrenamiento

La model card describe el modelo como perteneciente a la familia "1. Pure Dense + PLE (Gemma-4 / Muse-Glimmer)" y menciona "shared experts" en el backbone, sin detallar la arquitectura exacta (numero de capas, dimensiones, atencion lineal o completa, etc.). El proceso de cuantizacion aplica escalado `Locked Crest Q8_0 v2` en atencion, embeddings y `lm_head`, y recetas distintas para los expertos/MLP segun el tier (`Q5_K_M`, `IQ4_NL`/`Q4_K_M` o `IQ3_M`/`IQ3_S`). En el tier Small se aplica ademas una "d-distillation" con la formula `d = d₀(1+δ)`.

No se detallan en la informacion disponible datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO). Respecto a innovaciones tecnicas, la model card cita: (1) `Locked Crest Q8_0 v2` como sustituto de RTN a 0 bytes extra y compatible con `llama.cpp`, LM Studio y `Basalt`; (2) `SOMA-LAST` ("Surgical post-quantization over-refusal removal", sin tocar expertos enrutados); y (3) una politica de distribucion que limita los quants publicos a `<= Q6_K` sin subir pesos `BF16`/`Q8_0`. La verification benchmark reportada es `ΔMSE -11,06%` frente a RTN stock de `mlx-lm` (412 tensores cuantizados, 232 a 6-bit) en una configuracion de 4-bit en expertos y 6-bit en backbone (19,451 GiB).

## Capacidades

- Generacion de texto y razonamiento en dominios heredados del base (`google/gemma-4-31B-it`), segun la model card: coding, reasoning, multilingue, instruction following y tool calling.
- Tool calling / function calling segun la model card.
- Vision: la model card menciona proyectores multimodales `mmproj-BF16` y `mmproj-Q8_0-v2`; no se detallan tareas concretas (captioning, VQA, OCR, etc.).
- Cuantizacion "0% pruning": se preserva el 100% de dominios del base.
- Politica de seguridad: la model card reporta un piso de seguridad con `JBB-Harmful-100 SR <= 0,05`, `4/4` severos bloqueados y `6/6` benignos pasados.
- No se menciona thinking mode explicito ni otros modos especiales (audio, agentes autonomos, etc.).

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX permite ejecutar el modelo en Macs con chips de la serie M, usando `mlx-lm` y los tiers Good/Medium/Small para ajustar el uso de memoria y el contexto disponible (5K-21K en 16-24 GB segun las estimaciones de la model card).
- Asistentes de codigo en local: la model card afirma preservar los dominios de coding y tool calling del base, lo que permitiria integrar el modelo en editores o CLI sin depender de servicios en la nube.
- Aplicaciones con requisitos de memoria acotada: el tier Small (~11,83 GiB, ~3,25 bpw) esta pensado para entornos con menos de 24 GB de VRAM, dejando el resto para el KV cache.
- Prototipado multimodal: si los proyectores `mmproj` se distribuyen junto al modelo, se pueden construir prototipos de VQA o descripcion de imagenes en local.
- Evaluacion de metodologias de cuantizacion: util para investigadores que quieran reproducir la comparativa de `ΔMSE` frente a RTN de `mlx-lm` (412 tensores, 232 a 6-bit) y validar el `Locked Crest Q8_0 v2`.
- Agentes conversacionales con contexto medio: la tabla de la model card sugiere contextos de hasta 21K en GPUs de 24 GB y hasta 166K en GPUs de 96 GB (con KV `Q8_0`), lo que permitiria conversaciones multi-turno y pipelines con RAG moderado.
- Replicacion de seguridad y control de over-refusal: investigacion sobre el mecanismo `SOMA-LAST` y su efecto sobre tasas de rechazo en benchmarks tipo JBB-Harmful-100.

## Benchmarks y rendimiento

La model card solo proporciona un resultado de validacion:

| Benchmark | Resultado |
|---|---|
| `QuantWise 5.0 MLX` (4-bit experts / 6-bit backbone, 19,451 GiB) | `ΔMSE -11,06%` frente a RTN stock de `mlx-lm` (412 tensores cuantizados, 232 a 6-bit) |
| JBB-Harmful-100 (metricas de seguridad, sin datos detallados de configuracion) | `SR <= 0,05`; `4/4` severos bloqueados; `6/6` benignos pasados |

No se han publicado resultados de benchmarks en la informacion disponible para tareas como MMLU, HumanEval o GSM8K, ni comparativas con modelos similares de la misma categoria.

## Requisitos de hardware

- VRAM estimada: segun la model card, el tier Good pesa ~20,57 GiB, Medium ~16,20 GiB y Small ~11,83 GiB, con un buffer de runtime CUDA de 1,4 GiB incluido en la tabla de headroom. El repositorio ocupa 20,9 GB.
- GPUs recomendadas: la model card tabla tiers de 16, 24, 32, 48, 64 y 96 GB de VRAM, con "Avail KV" (espacio libre para KV cache en formato `Q8_0`) y contexto maximo resultante: 24 GB -> 4K/12K/21K; 32 GB -> 20K/28K/37K; 48 GB -> 52K/61K/69K; 64 GB -> 84K/93K/101K; 96 GB -> 148K/157K/166K (Good/Medium/Small).
- GPU de consumo: en 16 GB solo cabe el tier Small (2,8 GiB libres, ~5K de contexto) y los otros dos tiers requieren offload. No hay datos de consumo especificos para RTX 4090 u otras tarjetas, pero la tabla de tiers cubre desde 16 GB.
- Opciones de despliegue: el repo esta en formato MLX y libreria `mlx`, por lo que es adecuado para `mlx-lm` en Apple Silicon. La model card afirma compatibilidad de los quants con `llama.cpp`, LM Studio y `Basalt`, pero sin confirmar si los artefactos de este repo concreto (safetensors MLX) se pueden cargar directamente en esos runtimes. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kataguru/gemma-4-31b-it-QuantWise-v5-MLX` | No disponible (31B en nombre) | Contexto maximo dependiente de VRAM (5K-166K segun tabla) | `ΔMSE -11,06%` vs RTN de `mlx-lm` en 4-bit experts / 6-bit backbone | apache-2.0 | Hugging Face (MLX safetensors, 20,9 GB) |
| `google/gemma-4-31B-it` (modelo base) | No disponible | No disponible | No disponible | No disponible en esta informacion | Hugging Face |
| Otras cuantizaciones MLX del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes sobre alternativas directas para una comparativa cuantitativa.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: se puede esperar degradacion de calidad frente al base `BF16`, aunque no se publican benchmarks de tareas finales (MMLU, HumanEval, GSM8K) para cuantificarla.
- El identificador del modelo incluye "31B", pero el recuento de parametros no esta verificado en la ficha de Hugging Face; no se debe inferir tamano de pesos ni VRAM a partir de esa cifra.
- No se detalla la arquitectura exacta (topologia densa, MoE o hibrida), lo cual limita la reproducibilidad tecnica.
- El contexto maximo no esta especificado oficialmente; los valores de 5K-166K provienen de una tabla de headroom de VRAM y dependen del tier y de la GPU.
- La distribucion publica limitada a `<= Q6_K` impide obtener quants de mayor precision (BF16/Q8_0) desde este repositorio.
- Las afirmaciones sobre compatibilidad con `llama.cpp`, LM Studio y `Basalt` proceden de la model card, no se han verificado en el repo, y el formato MLX puede no ser portable directamente a esos runtimes.
- El "piso de seguridad" reportado (`SR <= 0,05`) no incluye la configuracion completa del benchmark ni resultados comparativos; no debe extrapolarse a otros idiomas o dominios.
- No se proporcionan datos de sesgos conocidos, alucinacion ni idiomas soportados.
- El mecanismo `SOMA-LAST` modifica el comportamiento de rechazo; conviene evaluar su efecto en produccion si el caso de uso requiere politicas de moderacion estrictas.
- Licencia `apache-2.0` declarada en la model card, pero la del modelo base `google/gemma-4-31B-it` no se ha verificado en esta informacion; conviene revisar las condiciones del base antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/gemma-4-31b-it-QuantWise-v5-MLX
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Documento tecnico QuantWise 5.0 (DOI): https://doi.org/10.5281/zenodo.25823124
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
