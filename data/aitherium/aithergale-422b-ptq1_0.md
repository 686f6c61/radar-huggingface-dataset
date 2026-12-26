# Aitherium/AitherGale-422B-PTQ1_0

## Resumen

AitherGale-422B-PTQ1_0 es una cuantización GGUF experimental del modelo MoE multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Aitherium el 18 de diciembre de 2026. El modelo base es un MoE de Mistral 5 Flash con 422,1B de parámetros totales y 24,1B activos, 512 expertos enrutados repartidos en 37 bloques, ventana de contexto de 1M de tokens y visión nativa. Esta variante aplica cuantización ternaria uniforme de 1,75 bpw (PTQ1_0) a todos los expertos enrutados, manteniendo el tronco en precisión alta (Q8_0, Q6_K y F32).

El objetivo es reducir el cuerpo del modelo a 101,105 GiB (108.561.018.048 bytes en 9 shards) frente a los 255 GB del original en MXFP4 o los 158 GB del IQ2_M, de modo que quepa en hardware de 128 GB como un DGX Spark o un Mac Studio. La relevancia ahora mismo es limitada: el propio autor lo etiqueta como artefacto de investigación sin calibrar, sin rotación Hadamard ni calibración Hessian/imatrix, y pendiente de validación KLD en vivo. En un modelo hermano de 95B, esta misma receta PTQ1_0 degradó el rendimiento de código y razonamiento con un RMSE del 44-47,5% en los expertos enrutados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención, SSM y Hyper-Connections) derivada de Mistral 5 Flash; 512 expertos enrutados en 37 bloques |
| Parámetros totales | 422,1B (según la model card; el recuento de parámetros de HF no está verificado) |
| Parámetros activos | 24,1B |
| Longitud de contexto | 1M de tokens |
| Tipos de cuantización | GGUF mixta: expertos enrutados en TYPE_PTQ1_0 ternario (1,75 bpw); tronco con Q8_0 (proyecciones 2D de atención, GDP, compartidas y latentes), Q6_K (token_embd y output) y F32 (norms, gates del router, hc_* y parámetros SSM); proyector de visión Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (9 shards, 101,105 GiB; proyector de visión en archivo separado de 1,729 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral 5 Flash con componentes de SSM y Hyper-Connections (hc_*), 512 expertos enrutados en 37 bloques y 24,1B de parámetros activos sobre 422,1B totales. Incluye visión nativa que se sirve mediante un proyector mmproj independiente (AitherGale-422B-mmproj-Q8_0.gguf, 1.856.446.400 bytes). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización es un post-training quantization (PTQ) ternario uniforme sin rotación de Hadamard ni calibración Hessian/imatrix sobre los 512 expertos enrutados, con 1,75 bpw. Se generó desde ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF con el script deepseek_v4_quantizer.py (modo ptq1_0), en 1809,54 s sobre CUDA. Todos los shards, el SHA-256 reensamblado y las cabeceras de tensores están verificados bit a bit, pero la evaluación KLD en vivo y las mediciones de decodificación a batch=1 están pendientes de integrar el PR ggml-org/llama.cpp#35028 (grafo de la arquitectura nemochonk) en el runtime personalizado PTQ1_0/LB2_BIN.

## Capacidades

- Generación de texto y razonamiento de nivel frontier, heredados del modelo base Mistral 5 Flash.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión Q8_0.
- Ventana de contexto de 1M de tokens, apta para documentos extensos y conversaciones multi-turno largas.
- MoE con 24,1B de parámetros activos, lo que reduce el coste de cómputo por token frente a un modelo denso de 422B.
- Capacidades de código y matemáticas presentes en el modelo base, pero degradadas de forma esperada en esta variante según las advertencias del autor.
- Soporte de tool calling, agentes y razonamiento multi-paso: no confirmado de forma explícita para esta variante en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización extrema: el modelo sirve como banco de pruebas para medir el impacto de PTQ ternario sin rotar ni calibrar sobre un MoE de 422B, comparando KLD y precisión contra las variantes MixedV3-Hadamard y PTQ2_0.
- Despliegue de demostración en equipos de 128 GB: un DGX Spark o un Mac Studio con 128 GB puede cargar los 101,105 GiB del cuerpo más el proyector de visión, algo imposible con los 255 GB en MXFP4 del original.
- Evaluación de visión en local: el proyector mmproj Q8_0 permite experimentar con tareas image-text-to-text sin salir del hardware local, útil para prototipos de análisis documental con imágenes.
- Pruebas de integración de runtime: valida el soporte de TYPE_PTQ1_0 y LB2_BIN en el fork de llama.cpp antes de adoptar arquitecturas nemochonk en producción.
- Benchmarking comparativo de cuantizaciones: permite generar curvas de degradación entre 1,75 bpw ternario, IQ2_M (158 GB) y MXFP4 (255 GB) sobre la misma familia de modelos.
- Docencia y formación técnica: ilustra de forma práctica los conceptos de MoE, cuantización ternaria, bpw y calibración en modelos de cientos de miles de millones de parámetros.
- No se recomienda su uso en producción ni en pipelines de atención al cliente, generación de código o agentes autónomos hasta que exista una validación KLD en vivo, dado el RMSE de 44-47,5% observado en los expertos enrutados del modelo hermano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento que aparecen en la model card son referencias a otros modelos de la familia (AitherApex-552B con 0,0884 KLD y 88,28% Top-1; AitherZeal-35B con 148-179 tok/s en RTX 5090), no aplicables a esta variante.

## Requisitos de hardware

- Tamaño en disco: 101,105 GiB en 9 shards GGUF, más 1,729 GiB del proyector de visión.
- VRAM/unified memory estimada para inferencia: aproximadamente 102-110 GB si se carga el cuerpo completo y se reserva espacio para KV cache de contexto; para contexto de 1M se necesita memoria adicional significativa no cuantificada en la información disponible.
- Hardware objetivo declarado por el autor: una única DGX Spark de 128 GB o un Mac Studio de 128 GB.
- No cabe en GPU de consumo (RTX 4090, 5090, etc.), salvo con offload parcial muy agresivo; la model card recomienda para consumo AitherZeal-35B (8,81 GiB en GPU, 148-179 tok/s en RTX 5090) o AitherCore Anima 14B (6,04 GiB).
- Opciones de despliegue: llama.cpp (requiere el PR ggml-org/llama.cpp#35028 para el grafo nemochonk), y runtime propio LB2_BIN/awzeal-core. vLLM, TGI y Ollama no aparecen soportados en la información disponible.
- Latencia y throughput: no disponibles. Las mediciones de decodificación batch=1 están pendientes; el autor reporta 1809,54 s de tiempo de cuantización en CUDA, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización | Tamaño en disco | Licencia | Estado |
|---|---|---|---|---|---|---|
| AitherGale-422B-PTQ1_0 (este) | 422,1B / 24,1B | 1M | PTQ1_0 (1,75 bpw) + Q8_0/Q6_K | 101,1 GiB | mistral-5-ecosystem-open-weight-license | Experimental, sin KLD en vivo |
| NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B / 24,1B | 1M | MXFP4 / IQ2_M | 255 GB / 158 GB | igual | Base original de Mistral |
| AitherGale-422B-MixedV3-Hadamard | 422,1B / 24,1B | 1M | H_128 + PTQ2_0 / PTQ2_A32 / MXFP4 | no disponible | igual | Precisión superior, sin ternario |
| AitherApex-552B-1214-MixedV3-Hadamard | 552B | no disponible | MixedV3 con Hadamard | no disponible | igual | Frontier validado (0,0884 KLD / 88,28% Top-1) |

## Limitaciones y advertencias

- Es un artefacto de investigación sin calibrar: cuantización ternaria uniforme de 1,75 bpw sin rotación Hadamard ni calibración Hessian/imatrix, lo que provoca una pérdida notable de calidad.
- No ha superado la validación KLD en vivo; en el modelo hermano de 95B, la misma receta produjo un RMSE del 44-47,5% en los expertos enrutados y degradó código y razonamiento.
- Riesgo alto de alucinación y errores en tareas de precisión (código, matemáticas, razonamiento largo) hasta que se publique una medición KLD.
- Requiere un fork específico de llama.cpp (PR #35028) y el runtime PTQ1_0/LB2_BIN; otros runtimes estándar como vLLM, TGI o Ollama no están confirmados.
- Licencia restrictiva: free para pesos locales, benchmarks y productos embebidos, pero el alojamiento como API Model-as-a-Service independiente exige licencia comercial de Mistral.
- No se especifican idiomas soportados ni datos de sesgo; el modelo base es propietario y con licencia "other".
- El recuento de parámetros en Hugging Face no está verificado y no debe deducirse memoria ni tamaño a partir de él.
- No apto para producción: el autor recomienda explícitamente usar MixedV3-Hadamard o AitherApex-552B para cargas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherGale-422B-PTQ1_0
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- GGUF de referencia del base: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante de mayor precisión: https://huggingface.co/Aitherium/AitherGale-422B-MixedV3-Hadamard
- Flagship validado: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Flag Fronteriza rápida: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- Alternativa de escritorio: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Repositorio de referencia (PR llama.cpp): https://github.com/ggml-org/llama.cpp/pull/35028
- Forge del autor: https://app.aitherium.com/forge/models
- Blog técnico del autor: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Licencia (LICENSE.md dentro del repo): https://huggingface.co/Aitherium/AitherGale-422B-PTQ1_0/blob/main/LICENSE.md
