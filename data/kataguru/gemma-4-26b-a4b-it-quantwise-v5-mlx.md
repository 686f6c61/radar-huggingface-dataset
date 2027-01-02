# kataguru/gemma-4-26b-a4b-it-QuantWise-v5-MLX

## Resumen

`kataguru/gemma-4-26b-a4b-it-QuantWise-v5-MLX` es una cuantizacion de la familia QuantWise 5.0 (variante MLX) aplicada al modelo `google/gemma-4-26B-A4B-it`. Lo publica el usuario kataguru, no el fabricante original: es un artefacto derivado, creado directamente a partir de los pesos oficiales de Gemma 4 26B-A4B-it bajo licencia Apache 2.0, sin pruning de dominios (0 % de expertos o neuronas eliminados). El autor lo presenta como una cuantizacion que combina expertos en 4 bits y backbone en 6 bits, con un esquema propio de escalado de crest factor ponderado por Hessiano ("Locked Crest Q8_0 v2") para attention, shared experts, embeddings y `lm_head`.

El problema que aborda es el de preservar calidad en modelos sparse Transformer-MoE mientras se reduce el peso del repositorio a 15,8 GB, de forma que el modelo pueda cargarse en GPUs de consumo y de gama profesional con margen para KV cache. Frente a un RTN estándar de `mlx-lm`, el autor reporta una mejora de `ΔMSE` del -11,22 % sobre 297 tensores cuantizados (117 a 6 bits). El repo se publico el 2 de enero de 2027, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Transformer-MoE (base Gemma 4 26B-A4B-it) |
| Parametros totales | ~26B en el modelo base (no verificado en este repo) |
| Parametros activos | ~4B (sufijo A4B del modelo base; no verificado en este repo) |
| Longitud de contexto | Hasta 256K segun tabla de KV del autor (depende de VRAM; max. aprox. 58K en 16 GB, 122K en 24 GB, 186K en 32 GB, 256K desde 48 GB) |
| Tipos de cuantizacion | 4-bit en expertos, 6-bit en backbone; tiers Good (~4,45 bpw), Medium (~3,45 bpw), Small (~2,45 bpw); KV cache `Q8_0` |
| Idiomas soportados | No disponibles en la ficha del repo (heredados del base; no verificados aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `mlx`); vision projector en `mmproj-BF16` y `mmproj-Q8_0-v2` |

## Arquitectura y entrenamiento

El modelo es un Transformer MoE disperso. El autor lo clasifica en la familia "Sparse Transformer-MoE (OLMoE / DeepSeek / Qwen3.5)" y describe la cuantizacion en dos niveles: expertos en 4 bits y backbone (attention, shared experts, embeddings, `lm_head`) en 6 bits, con escalado mediante "Locked Crest Q8_0 v2". La cuantizacion es posterior al entrenamiento; no se indica entrenamiento adicional relevante.

No se detallan en la ficha datos de preentrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF/DPO en el modelo base. Tampoco se documenta una etapa de destilacion para los tiers Good/Medium/Small mas alla de la mencion generica a `d`-distillation en los tres niveles (ausente en Good, presente en Medium y Small con `d = d0(1+delta)`). La principal innovacion reivindicada es el esquema de cuantizacion compatible con `llama.cpp` de stock y LM Studio sin parches, con un "Safety Floor" SOMA-LAST que elimina sobre-rechazo tras la cuantizacion.

## Capacidades

- Generacion de texto, razonamiento, codigo, matematicas e instruction following (heredadas del base; el autor declara 0 % de pruning).
- Tool calling / function calling: soportado en la descripcion del autor.
- Capacidades multilingues: heredadas del base, sin listado de idiomas en la ficha.
- Vision: el repo incluye dos proyecciones multimodales (`mmproj-BF16` y `mmproj-Q8_0-v2`).
- "Safety Floor" integrado en la cuantizacion: el autor reporta 4/4 bloqueos severos y 6/6 casos benignos aprobados bajo `JBB-Harmful-100 SR <= 0,05`.
- Compatibilidad con LM Studio, `llama.cpp` y `Basalt` segun el autor.
- Compatibilidad con MLX (libreria declarada del repo).

## Casos de uso

- Asistente de codigo en entorno local: el modelo hereda rendimiento de Gemma 4 26B-A4B y la cuantizacion 4/6 bits permite ejecutarlo en una RTX 4090 o similar con margen de contexto de ~74K tokens, suficiente para ficheros completos y contexto de repositorio.
- Atencion al cliente multi-turno: la ventana efectiva de 58K a 122K segun VRAM permite hilos largos con historial extenso, y el Safety Floor reduce falsos positivos de rechazo.
- Razonamiento y analisis documental en escritorio: en GPUs de 24–32 GB se puede mantener el modelo y contextos de 100K–180K tokens para resumen largo y Q&A sobre contratos o informes.
- Pipelines de agentes con tool calling: el soporte de function calling y la preservacion completa de dominios lo hacen candidato para agentes con varias herramientas en entornos controlados.
- Procesamiento visual de documentos y capturas: los dos `mmproj` permiten image captioning, OCR asistido y preguntas sobre imagenes dentro del mismo repositorio.
- Desarrollo y evaluacion de tecnicas de cuantizacion: el repo sirve como referencia reproducible para investigadores que comparan MSE y KL entre RTN y esquemas tipo QuantWise sobre MoE.
- Uso en portatiles Apple con chip M-series via MLX: el stack MLX declarado permite ejecutar el modelo en memoria unificada sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

El unico dato cuantitativo del autor:

| Benchmark | Resultado |
|---|---|
| QuantWise 5.0 MLX (4-bit experts / 6-bit backbone, 14.728 GiB) | Delta MSE -11,22 % frente a stock `mlx-lm` RTN (297 tensores cuantizados, 117 a 6 bits) |

## Requisitos de hardware

- Tamano del repo: 15,8 GB (incluye pesos cuantizados y proyecciones `mmproj`); tier Good estimado en ~13,37 GiB, Medium ~10,36 GiB, Small ~7,36 GiB.
- VRAM y contexto disponible segun tabla del autor (con 1,4 GiB de runtime CUDA):
  - 16 GB: 1,2 GiB -> ~9K tokens (Good); 4,2 GiB -> ~34K (Medium); 7,2 GiB -> ~58K (Small).
  - 24 GB: 9,2 GiB -> ~74K (Good); 12,2 GiB -> ~98K (Medium); 15,2 GiB -> ~122K (Small).
  - 32 GB: 17,2 GiB -> ~138K (Good); hasta ~186K con Small.
  - 48 GB o mas: contexto maximo de 256K.
- GPU consumer: cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y en tarjetas de 16 GB solo con tier Medium o Small y contexto corto. En Apple Silicon, mediante MLX en memoria unificada.
- GPU profesional: A100/H100 (40–80 GB) permiten contexto maximo de 256K y margen amplio.
- Opciones de despliegue: `llama.cpp` de stock y LM Studio para los tiers GGUF, segun el autor; MLX para este repo concreto; vLLM y TGI no se mencionan en la ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kataguru/gemma-4-26b-a4b-it-QuantWise-v5-MLX | ~26B totales / ~4B activos (base) | Hasta 256K segun VRAM | Apache 2.0 | MLX safetensors | Cuantizacion Post-Training, 4-bit expertos / 6-bit backbone |
| google/gemma-4-26B-A4B-it | ~26B totales / ~4B activos | no disponible | Apache 2.0 | BF16 (safetensors) | Modelo original; ocupa mas VRAM (~50+ GB) |
| Cuantizacion stock `mlx-lm` RTN del mismo base | Igual | Igual | Apache 2.0 | MLX safetensors | Referencia frente a la que se mide el -11,22 % de MSE |
| Tiers Good/Medium/Small QuantWise 5.0 en GGUF | Igual | Igual | Apache 2.0 | GGUF (`IQ4_NL/Q5_K_S`, `IQ3_M/IQ3_S`, `IQ2_S/IQ2_XS`) | Distribucion companion en `llama.cpp` / LM Studio |

## Limitaciones y advertencias

- Es un artefacto de terceros: los pesos no vienen avalados por Google. El alcance y la calidad de la cuantizacion dependen del autor (kataguru).
- El conteo de parametros no esta verificado en el repo; no uses el sufijo 26B-A4B para inferir el tamano exacto de pesos.
- Los benchmarks publicados se limitan a una metrica de reconstruccion (Delta MSE) frente a otra cuantizacion, no a evaluaciones de calidad tarea a tarea (MMLU, HumanEval, etc.). No hay garantias de rendimiento comparable al BF16 original.
- La tabla de "Avail KV" del autor asume GPU con runtime CUDA de 1,4 GiB y KV cache `Q8_0`; en MLX o en configuraciones distintas el margen de contexto puede variar.
- Riesgo de alucinacion: heredado del modelo base. La cuantizacion agresiva en tiers Medium/Small (IQ3, IQ2) puede degradar mas el rendimiento.
- Idiomas no documentados; aunque el base es multilingue, no se garantiza cobertura concreta en la ficha.
- Licencia Apache 2.0 permite uso comercial, pero la distribucion se limita por politica del autor a cuantizaciones `<= Q6_K` y sin `BF16`/`Q8_0`. Tenlo en cuenta si necesitas el modelo sin cuantizar.
- Los resultados de safety (`JBB-Harmful-100 SR <= 0,05`) son del autor y no han sido verificados de forma independiente.
- Repositorio recien publicado (0 descargas, 0 likes), sin comunidad ni issues; ausencia de soporte practico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/gemma-4-26b-a4b-it-QuantWise-v5-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Nota tecnica del autor (DOI): https://doi.org/10.5281/zenodo.25823124
