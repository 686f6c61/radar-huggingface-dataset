# kataguru/gemma-4-e2b-it-QuantWise-v5-MLX

## Resumen

`kataguru/gemma-4-e2b-it-QuantWise-v5-MLX` es una cuantizacion de 4 bits del modelo `google/gemma-4-E2B-it`, publicada por el usuario kataguru con la metodologia propietaria QuantWise 5.0 y formato de pesos MLX (Apple Silicon). El modelo base es un Gemma 4 de la serie E2B (2B parametros efectivos) afinado para instrucciones, con arquitectura densa que incluye modulos PLE (Per-Layer Embeddings) / Engram.

La aportacion principal de esta version no es el modelo base sino el esquema de cuantizacion: QuantWise 5.0 combina un backbone siempre activo en `Q8_0 v2` ("Locked Crest") con expertos/MLP en 4 bits, sin poda (0% pruning) y sin parches de motor. Segun la model card, esto reduce el error cuadratico medio de cuantizacion un 9,26% frente al RTN estandar de `mlx-lm` sobre 320 tensores cuantizados (145 en 6 bits), manteniendo compatibilidad con el ecosistema MLX y llama.cpp/LM Studio.

Es relevante para desarrolladores que despliegan Gemma 4 E2B en Apple Silicon (Mac con chip M-series) y necesitan una version cuantizada que conserve capacidades de vision (via `mmproj-BF16` y `mmproj-Q8_0-v2`), tool calling y multilingue sin degradacion severa. El repo ocupa 4,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con PLE (Per-Layer Embeddings) / Engram, segun model card |
| Parametros totales | No disponible (recuento de parametros sin verificar en HF) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | Hasta 128K tokens segun la tabla de Avail KV de la model card |
| Tipos de cuantizacion | 4-bit (expertos/MLP) + backbone `Q8_0 v2`; tiers disponibles: Good (~5,65 bpw), Medium (~4,45 bpw), Small (~3,25 bpw) |
| Idiomas soportados | No disponibles en la ficha de HF; la model card menciona cobertura multilingue heredada del base |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (`safetensors`, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B-it` es un transformer denso con modulos PLE / Engram que, segun la model card, se mantiene integro al 100% en esta cuantizacion: no hay poda de expertos ni neuronas (0% pruning). La cuantizacion QuantWise 5.0 aplica un esquema mixto: el backbone siempre activo (atencion, expertos compartidos, embeddings y `lm_head`) se cuantiza con `Q8_0 v2` usando escalado de crest-factor ponderado por Hessian, mientras que los modulos MLP/expertos van en 4 bits. El resultado declarado es una reduccion del 9,26% en MSE respecto al RTN estandar de `mlx-lm` sobre 320 tensores (145 de ellos a 6 bits), con un tamano de 4,031 GiB en la variante 4-bit/6-bit.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones de decodificacion especulativa. La model card menciona un "Protective-ATLAS & Safety Floor (SOMA-LAST)" que elimina sobre-rechazo post-cuantizacion sin tocar expertos enrutados, pero no describe el procedimiento en detalle. El tier Small incorpora una tecnica de "d-distillation" con `d = d0(1+δ)`; los tiers Good y Medium no la necesitan por estar por encima de 4,2 bpw.

## Capacidades

- Generacion de texto, razonamiento, codigo, matematicas e instrucciones heredadas del base `gemma-4-E2B-it`.
- Capacidades de vision completas mediante los ficheros `mmproj-BF16` y `mmproj-Q8_0-v2` incluidos en el repo.
- Soporte multilingue (la model card lo declara como dominio preservado, sin lista de idiomas).
- Tool calling / function calling segun declaracion de la model card.
- Razonamiento multi-paso orientado a agentes.
- Modo "thinking" no confirmado explicitamente en la informacion disponible.
- Piso de seguridad declarado: `JBB-Harmful-100 SR <= 0,05`, con 4/4 casos severos bloqueados y 6/6 benignos aceptados.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y los tiers Good/Medium/Small permiten ejecutar Gemma 4 E2B en un MacBook con 16 GB de memoria unificada, cargando el tier Medium (~2,65 GiB) y dejando espacio para cache KV a 128K.
- Asistentes de codigo en el IDE: el modelo conserva el dominio de codigo del base y soporta tool calling, por lo que puede integrarse en plugins tipo Continue o Cursor para autocompletado y refactorizacion local.
- Agentes con vision: los ficheros `mmproj` habilitan tareas como lectura de capturas de pantalla, analisis de documentos escaneados o descripcion de imagenes en pipelines automatizados sin salir del dispositivo.
- Atencion al cliente multilingue en local: con 128K de contexto (segun Avail KV) y soporte multilingue, se pueden gestionar conversaciones multi-turno largas con historial completo.
- Pipelines de CI/CD para revision de codigo: el modelo puede analizar diffs y ejecutar tareas de razonamiento estructurado con tool calling dentro de un runner con GPU o Apple Silicon.
- Prototipado de investigacion sobre cuantizacion: al tratarse de una implementacion QuantWise 5.0 documentada con DOI, sirve como referencia reproducible para comparar esquemas de cuantizacion mixta frente a RTN.
- Despliegue en entornos con GPU de 16 GB o superior mediante llama.cpp/LM Studio, aprovechando que la model card declara compatibilidad con stock llama.cpp sin parches.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| QuantWise 5.0 MLX (4-bit expertos / 6-bit backbone, 4,031 GiB) | ΔMSE -9,26% frente a RTN estandar de `mlx-lm` (320 tensores cuantizados, 145 a 6-bit) |
| JBB-Harmful-100 SR | <= 0,05 (4/4 severos bloqueados, 6/6 benignos aceptados) |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. Los datos proporcionados solo cubren metricas de cuantizacion y seguridad.

## Requisitos de hardware

- VRAM para inferencia: el tier Good ocupa ~3,37 GiB, el Medium ~2,65 GiB y el Small ~1,94 GiB. El repo completo ocupa 4,4 GB.
- Headroom de cache KV (Q8_0 KV) declarado para 128K de contexto, con 1,4 GiB de runtime CUDA incluido: 11,2 GiB libre en GPU de 16 GB; 19,2 GiB en 24 GB; 27,2 GiB en 32 GB; 43,2 GiB en 48 GB; 59,2 GiB en 64 GB; 91,2 GiB en 96 GB.
- GPU consumer: cabe holgadamente en RTX 4090 (24 GB), RTX 4080 (16 GB) y gamas de 12-16 GB. En Apple Silicon, cualquier Mac con 16 GB de memoria unificada es suficiente para el tier Medium a contexto largo.
- GPU de centro de datos: A100, H100, H200 y similares no son necesarias; el modelo es pequeno.
- Opciones de despliegue: MLX (`mlx-lm`), llama.cpp, LM Studio y Basalt segun la model card. TGI y vLLM no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `kataguru/gemma-4-e2b-it-QuantWise-v5-MLX` (este) | No disponible | 128K | MLX safetensors | Apache-2.0 | Cuantizacion QuantWise 5.0 de Gemma 4 E2B |
| `google/gemma-4-E2B-it` | No disponible | No disponible | BF16 safetensors | Apache-2.0 | Modelo base oficial |
| Otras cuantizaciones de Gemma 4 E2B en MLX (RTN de `mlx-lm`) | No disponible | 128K | MLX safetensors | Apache-2.0 | Referencia negativa: QuantWise 5.0 declara 9,26% menos MSE |

No se dispone de datos de modelos comparables adicionales (p. ej. Llama 3.2 3B, Qwen 2.5 3B, Phi-3.5 mini) en la informacion proporcionada para esta ficha; no se inventan cifras.

## Limitaciones y advertencias

- Recuento de parametros y numero de descargas/likes: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica un modelo sin validacion comunitaria.
- Idiomas soportados: no se listan explicitamente en la ficha de HF; la cobertura multilingue es una declaracion generica de la model card.
- Riesgo de alucinacion propio de un modelo de 2B parametros efectivos: no hay benchmarks de precision factual en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; habria que evaluar en uso real.
- La cuantizacion a 4 bits de MLP/expertos puede degradar tareas sensibles a precision (matematicas avanzadas, codigo complejo) respecto al base BF16; no hay datos publicados que cuantifiquen esa perdida.
- Distribucion publica limitada a cuantizaciones `<= Q6_K` segun politica del autor; no se publican pesos BF16 ni Q8_0 completos.
- Licencia Apache-2.0, por lo que el uso comercial esta permitido, pero conviene verificar los terminos del modelo base `google/gemma-4-E2B-it` por si impone condiciones adicionales de uso aceptable.
- La metodologia QuantWise 5.0 es propietaria del autor y se documenta mediante un DOI de Zenodo; no es un esquema estandar auditado por terceros.
- Las cifras de Avail KV y compatibilidad llama.cpp las declara el autor en la model card y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/gemma-4-e2b-it-QuantWise-v5-MLX
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Referencia del metodo QuantWise 5.0 (DOI): https://doi.org/10.5281/zenodo.25823124
- Repositorio de `mlx-lm`: no disponible en la informacion proporcionada
- Repositorio de llama.cpp: no disponible en la informacion proporcionada
