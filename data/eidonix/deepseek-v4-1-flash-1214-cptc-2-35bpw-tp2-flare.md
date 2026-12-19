# eidonix/DeepSeek-V4.1-Flash-1214-CPTC-2.35bpw-TP2-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-CPTC-2.35bpw-TP2-FLARE es un paquete de runtime experimental publicado por el usuario eidonix sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo entrenado desde cero, sino una compresión post-entrenamiento de los pesos del modelo base mediante cuantización fraccional CPTC-E2M1 (Computed Permutation Trellis Coding), aplicada a las 40 capas MoE enrutadas con una tasa media de 2,3499 bits por peso (bpw) y 74,35 GiB por rango en expertos enrutados.

El paquete está diseñado para ejecutarse de forma nativa en el runtime Flare sin parches, sobre dos GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB (arquitectura SM120/gb202) con topología PCIe P2P y tensor parallelism TP2. Incluye kernels SM120a compilados, grafos de ejecución CUDA capturados para decodificación especulativa MTP-7 y metadatos firmados.

Su relevancia radica en que demuestra que una compresión agresiva a 2,35 bpw mantiene una fidelidad alta respecto al modelo original (KL de 0,03888 nats en la evaluación screen-256, con 93,91 % de Top-1) y amplía la capacidad de caché KV hasta 8,34-8,81 millones de tokens en el hardware objetivo, a cambio de un rendimiento de inferencia todavía no optimizado. Es un research preview, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión y decodificación especulativa MTP-7 (modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 8.344.832 tokens de caché KV usable con MTP-7 y 8.810.880 con MTP-0 en 2× RTX PRO 6000 (capacidad de servicio, no longitud de entrenamiento) |
| Tipos de cuantizacion | CPTC-E2M1 fraccional post-entrenamiento con mezcla {2,25, 2,50, 2,75, 3,00} bpw, media 2,3499 bpw; per_row_fp16 y compensación de salida plegada por experto; sin QAD |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors dentro del paquete de runtime Flare (no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 40 capas MoE enrutadas, soporte multimodal de texto e imagen (pipeline image-text-to-text) y decodificación especulativa MTP-7 (multi-token prediction con 7 tokens de borrador). Sobre ese modelo, este paquete aplica exclusivamente compresión post-entrenamiento: cuantización fraccional CPTC-E2M1 con asignación de bits tipo water-filling en pasos de 0,25 bpw y un suelo duro de 2,25 bpw, junto con representación per_row_fp16 y compensación de salida plegada por experto. No hay reentrenamiento ni ajuste fino (zero QAD).

La innovación técnica principal es CPTC (Computed Permutation Trellis Coding), descrito en el paper arXiv:2611.22019 de Muhammed Fatih Balın. El paquete añade decodificación E2M1 en Tensor Cores con 8 registros, integración con el runtime Flare y kernels SM120a compilados. El runtime usa grafos CUDA capturados para MTP-7 y MTP-0, y el prefill emplea 2 términos A4 (--cptc-prefill-terms 2). Los kernels de prefill y decode para SM120 son prototipos tempranos no optimizados y se ejecutan fuera del megakernel persistente b12x de capa completa, lo que explica el rendimiento inferior en velocidad frente a variantes anteriores.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (etiquetas think) heredado del modelo base.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Llamada a herramientas y function calling: 67/101 argumentos exactos y 97/101 esquemas válidos en las pruebas del autor.
- Razonamiento matemático y generación de código: 5/5 en matemáticas y 3/3 en Python en las pruebas de sanidad conductual.
- Recuperación en contexto largo: 1/1 en la prueba de aguja en 32K tokens.
- Decodificación especulativa MTP-7 con tasa de aceptación del 65,1 % global y 73,1 % en tareas de tool calling.
- Capacidad de servicio de contexto muy extendida: 8,34-8,81 millones de tokens de caché KV en el hardware objetivo.
- Multilingüismo: no disponible (los idiomas del modelo base no se detallan en la información proporcionada).

## Casos de uso

- Evaluación de investigación en cuantización extrema: el paquete sirve para reproducir y auditar los resultados de fidelidad CPTC-E2M1 (KL de 0,03888 nats, paridad offline-live de +0,00089) frente a recetas alternativas como PRQ, VQ3 o TrellisMX en el mismo modelo base.
- Servicio de contexto ultralargo en un nodo de dos GPU: con 8,34-8,81 millones de tokens de caché KV, permite cargar corpus documentales completos o historiales de conversación muy extensos sin fragmentar la ventana, útil para análisis de repositorios o expedientes.
- Agentes con tool calling en bucle: la tasa de aceptación MTP-7 del 73,1 % en tareas de tool calling y los 97/101 esquemas válidos lo hacen apto para prototipos de agentes multi-paso, siempre que se acepte el rendimiento no optimizado.
- Asistente multimodal de prototipo: al conservar el pipeline image-text-to-text del modelo base, puede procesar consultas sobre imágenes junto a texto en un entorno de investigación con las dos RTX PRO 6000 dedicadas.
- Generación y revisión de código en pipelines internos: las pruebas de sanidad (3/3 Python) y el soporte de tool calling permiten integrarlo en flujos de revisión o generación asistida, con la advertencia de que no es un formato cargable por vLLM ni llama.cpp.
- Banco de pruebas de decodificación especulativa: los grafos capturados MTP-7 y MTP-0 y la métrica de aceptación permiten estudiar el equilibrio entre velocidad y fidelidad al activar o desactivar el borrador (--mtp-draft-tokens=0).
- Investigación sobre compresión de MoE: la receta fraccional con suelo de 2,25 bpw y compensación plegada por experto es un caso de estudio reproducible para quienes diseñan esquemas de cuantización post-entrenamiento.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación screen-256, KL forward con kl128 sobre 6.144 filas, y pruebas en vivo sobre 2× RTX PRO 6000):

| Dimension | PRQ (2,771 bpw) | VQ3 (2,771 bpw) | TrellisMX (2,389 bpw) | CPTC-E2M1 (2,350 bpw, esta release) |
|---|---:|---:|---:|---:|
| Tamano de expertos enrutados (bpw / GiB por rango) | 2,771 / 87,67 | 2,771 / 87,67 | 2,389 / 75,60 | 2,3499 / 74,35 |
| Cache KV usable en vivo (2× RTX PRO 6000) | 5.446.656 tok | 5.446.656 tok | — | 8.344.832 tok (MTP-7) / 8.810.880 tok (MTP-0) |
| KL forward screen-256 (kl128) | 0,07425 (90,53 % Top-1) | 0,06064 (91,93 %) | 0,04842 (92,99 %) | 0,03888 (93,91 % Top-1) |
| Paridad KL offline-live | — | — | — | +0,00089 [-0,00042, +0,00221] |
| Tool calling (argumentos exactos) | 67/101 | 68/101 | — | 67/101 (97/101 esquema) |
| Throughput prefill 32K | 20,3k tok/s | — | 20,8k tok/s | 11.171 tok/s |
| Decode C=1 | 168,0 tok/s | — | 195,2 tok/s | 104,5 tok/s |
| Decode C=4 (suma) | 358,5 tok/s | — | 345,2 tok/s | 182,9 tok/s (152,7 comm) |
| Decode C=16, 2K (suma) | — | — | — | 318,6 tok/s (275,3 comm) |
| Tasa de aceptación MTP-7 | — | — | — | 65,1 % global (73,1 % en tool calling) |

Desglose de KL por rol en screen-256: tool_call 0,00027; sampled_eos 0,000014; post_tool_turn 0,01658; content 0,03068; think 0,04278. Pruebas de sanidad conductual: 5/5 matemáticas, 3/3 Python, 1/1 aguja en 32K. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- GPU: 2× NVIDIA RTX PRO 6000 Blackwell de 96 GB (sm_120 / gb202) con topología PCIe P2P funcional (iommu=pt, Resizable BAR y PCIe relaxed ordering activados).
- VRAM estática por rango: 86,98 GiB (87,38 GiB con MTP-7; 87,00 GiB con MTP-0); caché KV adicional de 13,9-14,7 GiB para 8,34-8,81 millones de tokens.
- Controlador: NVIDIA 595.99.02 o superior con CUDA 13.2.
- RAM de host: mínimo 256 GiB, recomendado 320+ GiB; las tablas de embeddings Engram ocupan 188,8 GiB de RAM de host. Se recomienda vm.swappiness=1 para evitar swapping en el arranque con --verify-weights.
- Almacenamiento: 360,25 GiB de descarga y al menos 450 GiB libres en SSD NVMe local; no servir directamente desde NFS.
- No cabe en GPU de consumo: requiere dos aceleradores de 96 GB; no hay soporte para RTX 4090 ni similares.
- Despliegue: exclusivamente mediante el CLI nativo de Flare (flare run con --revision gb202 --deployment gb202-tp2). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput medidos: 11.171 tok/s de prefill en 32K; 104,5 tok/s de decode con concurrencia 1; 182,9 tok/s sumados con concurrencia 4; 318,6 tok/s sumados con concurrencia 16 en 2K. El autor advierte que estos valores reflejan kernels SM120 no optimizados y quedan por debajo de variantes anteriores (168,0 y 358,5 tok/s en PRQ).

## Comparativa con modelos similares

| Modelo | Parametros / bpw | Contexto o cache KV | Fidelidad (KL screen-256) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CPTC-E2M1 (esta release) | 2,3499 bpw, 74,35 GiB/rango | 8,34-8,81 M tokens KV | 0,03888 (93,91 % Top-1) | MIT | Runtime Flare, 2× RTX PRO 6000 |
| PRQ (2,771 bpw) | 2,771 bpw, 87,67 GiB/rango | 5,45 M tokens KV | 0,07425 (90,53 %) | no disponible | misma familia Flare |
| Direct VQ3 (2,771 bpw) | 2,771 bpw, 87,67 GiB/rango | 5,45 M tokens KV | 0,06064 (91,93 %) | no disponible | misma familia Flare |
| TrellisMX (2,389 bpw) | 2,389 bpw, 75,60 GiB/rango | no disponible | 0,04842 (92,99 %) | no disponible | misma familia Flare |

Frente a las tres alternativas de la misma familia, CPTC-E2M1 logra el menor tamaño por rango y la mayor fidelidad, pero el menor throughput de decodificación y prefill. No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un research preview experimental: el propio autor lo etiqueta como tal y los kernels SM120 de prefill y decode son prototipos no optimizados.
- Rendimiento de inferencia inferior a variantes anteriores: 11,2k tok/s de prefill y 104,5 tok/s de decode C=1 frente a 20,3k y 168,0 tok/s de PRQ.
- Formato propietario del runtime Flare: no es cargable por Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad y el ecosistema de herramientas.
- Requisitos de hardware muy estrictos: dos RTX PRO 6000 de 96 GB con P2P, 256+ GiB de RAM de host y 450 GiB de NVMe; no hay ruta de despliegue en GPU de consumo.
- Riesgo de alucinación y sesgos: no hay datos publicados sobre sesgos del modelo base ni evaluaciones de alucinación en la información disponible.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingüe depende del modelo base.
- Fidelidad no uniforme por rol: el KL en modo de pensamiento (0,04278) y contenido (0,03068) es mayor que en tool calling (0,00027), por lo que el razonamiento interno puede degradarse más que las llamadas a herramientas.
- Licencia MIT en el paquete, pero el modelo base y la técnica CPTC tienen su propia atribución (paper arXiv:2611.22019); conviene revisar las condiciones del modelo base antes de uso comercial.
- Verificación de pesos y firma del publicador: el autor recomienda comprobar la huella de la clave de eidonix y detener la ejecución si Flare informa de una clave de desarrollo o falla la verificación.
- Las tablas de embeddings Engram en RAM de host (188,8 GiB) implican que el arranque en frío con --verify-weights puede ser lento y sensible al swapping.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-CPTC-2.35bpw-TP2-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper de CPTC: arXiv:2611.22019 (Computed Permutation Trellis Coding: Near-Optimal Quantization from Two Multiplications and a 64-Byte Table, Muhammed Fatih Balın, 2026)
