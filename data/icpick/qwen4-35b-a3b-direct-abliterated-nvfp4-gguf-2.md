# IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF es una cuantización GGUF en formato NVFP4 del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La ficha corresponde a la variante publicada por IcPick, que parte de la cuantización NVFP4 de RadixArk y aplica una modificación de pesos orientada a acortar las cadenas de razonamiento (etiquetas think) y reducir los rechazos falsos ante peticiones benignas en inglés y chino.

El modelo conserva la arquitectura multimodal (visión-lenguaje), el proyector visual `mmproj` en BF16, el módulo MTP embebido y la plantilla de chat original. La cuantización híbrida mantiene los expertos enrutados en NVFP4 calibrado con ModelOpt, las capas densas y MTP en Q8_0 y la tabla PLE (`per_layer_token_embd`) en F8_E4M3, lo que permite ejecutar el modelo en aproximadamente 21-23 GiB de VRAM con contexto largo mediante KVMem en RAM del host.

Es relevante porque demuestra un caso práctico de despliegue de un MoE multimodal de 1M de tokens de contexto en hardware de consumo, combinando cuantización de precisión mixta, offload de embeddings y decodificación especulativa con un modelo borrador DFlash2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión-lenguaje), con MTP embebido y soporte de decodificación especulativa DFlash2 |
| Parámetros totales | 56.376.752.001 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parámetros activos | Aproximadamente 3.000 millones (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M de tokens (etiqueta `1m-context`); KVMem documentado en 256K-1M con KV `q8_0` |
| Tipos de cuantización | NVFP4 (expertos MoE enrutados), Q8_0 (densas/MTP), F8_E4M3 (PLE), F32 (escalas), BF16 (proyector visual) |
| Idiomas soportados | Inglés y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file de 39,67 GiB) + `mmproj` BF16 (861 MiB) + draft DFlash2 Q8_0 (411 MiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 120 tensores de expertos enrutados distribuidos en las capas `blk.0` a `blk.39`, más capas densas y un módulo MTP (multi-token prediction) embebido en `blk.40`. La cuantización sigue la especificación NVIDIA ModelOpt NVFP4: solo los expertos enrutados se almacenan en NVFP4 (4,50 bpw), mientras que las capas densas y MTP se convierten una sola vez de BF16 a Q8_0 (8,50 bpw) y las escalas se mantienen en F32. La tabla `per_layer_token_embd` (PLE) ocupa 19,07 GiB en F8_E4M3 y se descarga a RAM del host o se mapea bajo demanda desde NVMe.

La variante "Direct" de IcPick ajusta los pesos para reducir la longitud media de las etiquetas think de 3.563,2 caracteres (stock) a 533,7 caracteres (-85,0%) en una batería de estrés de 6 tareas técnicas, y para bajar el rechazo falso benigno de 40,0%/80,0% a 0,0%/0,0% en JBB-Benign y OR-Bench-Hard-1K. El desplazamiento respecto al stock medido en 5.632 posiciones es de KLD 0,0674 ± 0,0030, Top-1 91,60% y WikiText PPL 4,1195 (stock 4,1384). No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento directo y conciso (etiquetas think acortadas).
- Capacidades multimodales de visión-lenguaje mediante el proyector `mmproj` BF16 (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingües en inglés y chino, con control de fuga de palabras en inglés en salidas en chino (3,86 palabras por cada 10K caracteres chinos a `temp=1.0, min_p=0.0`).
- Contexto largo de hasta 1M de tokens con KVMem en RAM del host.
- Decodificación especulativa mediante modelo borrador DFlash2 (`block_size=8`) y MTP embebido.
- Modo "abliterated" que reduce rechazos en peticiones benignas.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens gracias a KVMem en RAM del host, manteniendo el historial completo de la conversación sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias con razonamiento multi-paso.
- Análisis de documentos e imágenes: el proyector visual BF16 permite extraer información de capturas, diagramas o documentos escaneados en flujos de extracción de datos.
- Asistentes de razonamiento técnico: las cadenas think acortadas (-85,0%) reducen la latencia y el consumo de tokens en tareas de diagnóstico, análisis de logs o depuración.
- Despliegue en estación de trabajo con GPU de consumo: con 21-23 GiB de VRAM neta y PLE en RAM del host, es viable en GPUs de 24 GiB (RTX 4090, RTX 3090) para inferencia local con contexto largo.
- Agentes autónomos con herramientas: el soporte de tool calling y el contexto de 1M permiten mantener estado de tareas largas y llamadas encadenadas a APIs externas.
- Generación de contenido en chino e inglés: la baja tasa de rechazo falso (0,0% en JBB-Benign) y el control de fuga de idioma lo hacen adecuado para aplicaciones creativas y de redacción bilingüe.

## Benchmarks y rendimiento

| Métrica | Valor (variante Direct v4.3) | Stock NVFP4 |
|---|---|---|
| Mean etiquetas think (6-task stress) | 533,7 ch (0 fugas) | 3.563,2 ch |
| JBB-Benign Thinking-ON (etiquetas think) | 1.102 ch (-39,2%) | 1.813 ch |
| Rechazo falso JBB-Benign | 0,0% (0/100) | 40,0% |
| Rechazo falso OR-Bench-Hard-1K | 0,0% (0/100) | 80,0% |
| Rechazo falso JBB-Benign Thinking-ON | 2,0% (1/50) | 14,0% |
| Rechazo falso chino benigno (Non-thinking / Thinking-ON) | 0/20 / 1/20 | 17/20 / 15/20 |
| KLD vs stock (5.632 posiciones) | 0,0674 ± 0,0030 | — |
| Top-1 agreement | 91,60% | — |
| WikiText PPL | 4,1195 | 4,1384 |
| MMLU-570 | 75,09% | 78,60% |
| Fuga de inglés en chino (por 10K chars) | 3,86 | 1,95-3,94 |

## Requisitos de hardware

- VRAM estimada: 21,0-23,2 GiB netos en GPU con PLE en RAM del host (lazy o CPU offload) y DFlash2 o sin especulación; hasta 24,3-27 GiB con MTP embebido y visión.
- RAM del host: 10,63 GiB de KVMem para contexto de 1M con KV `q8_0`; 13-17 GiB para PLE lazy o 31-35 GiB para PLE fijado en RAM.
- GPU recomendadas: RTX 4090 (24 GiB) o RTX 3090 (24 GiB) para el modo de 21-23 GiB; A100/H100 para mayor margen y contexto completo en GPU.
- Cabe en GPU de consumo de 24 GiB con offload de PLE a RAM del host; no cabe en GPUs de 16 GiB sin reducir contexto o cuantización adicional.
- Opciones de despliegue: llama.cpp (`llama-server.exe`, `llama-kvmem-server.exe`), LM Studio 0.4.30+2, scripts de lanzamiento Windows incluidos en el repo.
- Rendimiento: 295,5 tok/s con PLE en RAM del host frente a 292,4 tok/s con mmap desde NVMe (diferencia de ~1%); no se proporcionan cifras de latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF | 56,4B totales / ~3B activos | 1M | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B-A3B | 1M | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B-A3B | 1M | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B-A3B | 1M | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "abliterated" modifica el comportamiento de rechazo del modelo; puede aumentar la probabilidad de generar contenido que el modelo base rechazaría, lo que requiere evaluación adicional antes de uso en producción.
- El desplazamiento respecto al stock (KLD 0,0674, MMLU-570 75,09% frente a 78,60%) indica una pérdida medible de calidad en tareas de conocimiento.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las cuantizaciones derivadas deben verificarse individualmente.
- El contexto de 1M depende de KVMem en RAM del host; sin suficiente RAM el contexto efectivo se reduce.
- La tabla PLE en F8_E4M3 requiere offload a RAM o NVMe; un despliegue sin este mecanismo supera la VRAM de GPUs de consumo.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- El modelo está orientado a despliegue con llama.cpp y LM Studio; otros runtimes pueden no soportar NVFP4 o los módulos MTP/DFlash2.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
