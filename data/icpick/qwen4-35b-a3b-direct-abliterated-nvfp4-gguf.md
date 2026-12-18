# IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF es una cuantización GGUF en un único archivo del modelo Qwen4-35B-A3B, un transformer MoE multimodal (vision-language) de Qwen con 56.376.752.001 parámetros totales según los metadatos del Hub y aproximadamente 35B activos por token (denominación A3B). La ha publicado el usuario IcPick a partir de las variantes NVFP4 y DFlash2 de RadixArk, manteniendo los expertos enrutados en formato ModelOpt NVFP4, la tabla PLE en F8_E4M3 y las capas densas/MTP en Q8_0.

El modelo incorpora dos modificaciones respecto al original: un ajuste de pesos orientado a acortar las cadenas de razonamiento (etiquetas think) y a reducir rechazos ante peticiones benignas en inglés y chino, además de soporte de contexto de hasta 1M tokens mediante KVMem, decodificación especulativa DFlash2 y un proyector de visión (mmproj) exportado del modelo base. Es relevante porque permite ejecutar un MoE multimodal de 35B activos en GPUs de consumo de 24 GB de VRAM, con el PLE descargado a RAM del host, y porque documenta métricas de fidelidad (KLD, PPL, MMLU) frente al modelo original.

La ficha se basa exclusivamente en los metadatos y la model card disponibles; los datos no publicados se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), con MTP embebido y soporte de decodificación especulativa DFlash2 |
| Parámetros totales | 56.376.752.001 (metadatos del Hub); 35B activos según la denominación A3B |
| Parámetros activos | Aproximadamente 35B (denominación A3B; no se detalla el desglose exacto) |
| Longitud de contexto | Hasta 1M tokens con KVMem (256K–1M en KV q8_0 en RAM del host); ventana nativa no especificada |
| Tipos de cuantización | GGUF con mezcla de precisiones: NVFP4 (120 tensores de expertos enrutados, 4,50 bpw), F8_E4M3 (tabla PLE, 20,48B parámetros), Q8_0 (597 tensores densos/MTP), F32 y F16; media efectiva de 4,93 bpw en GPU |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 39,67 GiB / 42,6 GB), más mmproj BF16 (861 MiB) y draft DFlash2 Q8_0 (411 MiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE (mixture of experts) de Qwen, con 56,38B parámetros totales y unos 35B activos por token. La cuantización sigue la especificación NVIDIA ModelOpt NVFP4: solo los 120 tensores de expertos enrutados (bloques 0–39, 32,212B parámetros, 16,875 GiB) se almacenan en NVFP4 calibrado sin recuantización, mientras que las capas densas y MTP, sensibles a la precisión, se convierten una sola vez de BF16 a Q8_0 (8,50 bpw) o se mantienen en F32. La tabla PLE (`per_layer_token_embd`) de 20,480B parámetros ocupa 19,074 GiB en F8_E4M3 y se descarga a RAM del host o a NVMe mediante mmap bajo demanda, con una diferencia de velocidad de aproximadamente el 1 % (295,5 frente a 292,4 tok/s).

La variante "Direct" aplica un ajuste de pesos (abliteración) para acortar las cadenas de razonamiento y reducir rechazos falsos en peticiones benignas, manteniendo sin cambios la plantilla de chat original. En la suite de estrés de 6 tareas técnicas, la longitud media dentro de las etiquetas think baja de 3.563,2 caracteres (original) a 533,7 caracteres (-85,0 %, sin fugas de etiquetas), y en JBB-Benign Thinking-ON de 1.813 a 1.102 caracteres (-39,2 %). La fidelidad frente al original NVFP4 se mide en 5.632 posiciones: KLD medio de 0,0674 ± 0,0030, Top-1 del 91,60 %, PPL de WikiText de 4,1195 (original: 4,1384) y MMLU-570 del 75,09 % (original: 78,60 %). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) acortado respecto al original.
- Capacidades multimodales de visión y lenguaje (pipeline image-text-to-text) mediante el proyector mmproj BF16 de 861 MiB.
- Soporte de tool calling y function calling, según las etiquetas de la model card.
- Razonamiento multi-paso y uso en agentes, con contexto de hasta 1M tokens mediante KVMem.
- Capacidades multilingües en inglés y chino, con control de contaminación de palabras en inglés en salidas en chino (3,86 palabras por cada 10.000 caracteres chinos a temp=1,0; se reduce con min_p=0,05).
- Decodificación especulativa mediante DFlash2 (modelo draft Q8_0 de 411 MiB) y MTP embebido (blk.40).
- Reducción de rechazos ante peticiones benignas: 0,0 % en JBB-Benign y OR-Bench-Hard-1K, 2,0 % en JBB-Benign Thinking-ON y 0/20 en peticiones benignas nativas en chino (no-thinking).
- Compatible con endpoints y con llama.cpp, LM Studio 0.4.30+2 y llama-kvmem-server.

## Casos de uso

- Asistente multimodal en local: el modelo acepta imagen y texto y puede responder preguntas sobre capturas, diagramas o documentos escaneados, con el proyector mmproj cargado junto al GGUF principal en llama.cpp o LM Studio.
- Atención al cliente automatizada en inglés y chino: con contexto de hasta 1M tokens mediante KVMem, puede mantener conversaciones multi-turno largas con historial extenso sin perder el hilo, y el ajuste de rechazos reduce respuestas negativas ante consultas legítimas.
- Generación de código con tool calling: las etiquetas de la model card indican soporte de function calling, lo que permite integrarlo en pipelines de CI/CD o agentes que invocan herramientas externas; el modo thinking acortado reduce latencia y coste de tokens de razonamiento.
- Razonamiento técnico con presupuesto de cómputo controlado: la reducción del 85 % en la longitud media de las cadenas think (533,7 frente a 3.563,2 caracteres) lo hace adecuado para tareas de análisis técnico donde el razonamiento extenso encarece la inferencia.
- Despliegue en estación de trabajo con GPU de 24 GB: con el PLE en RAM del host y KVMem, el modelo cabe en unos 21,0–23,2 GiB de VRAM neta con DFlash2 o sin especulación, lo que permite servir un MoE multimodal de 35B activos en una RTX 4090 o similar.
- Generación de ficción y contenido creativo en chino: la model card reporta una tasa baja de contaminación con palabras en inglés (3,86 por 10.000 caracteres chinos) en 20 prompts de ficción, adecuada para redacción creativa en chino.
- Evaluación de modelos abliterados: útil para investigadores que comparan el efecto de la abliteración sobre fidelidad (KLD 0,0674) y tasas de rechazo frente al modelo original.

## Benchmarks y rendimiento

| Métrica | Este modelo (v4.3) | Original NVFP4 |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0674 ± 0,0030 | referencia |
| Top-1 | 91,60 % | no disponible |
| PPL WikiText | 4,1195 | 4,1384 |
| MMLU-570 | 75,09 % | 78,60 % |
| Longitud media think (suite de 6 tareas) | 533,7 caracteres (0 fugas) | 3.563,2 caracteres |
| Longitud media think (JBB-Benign Thinking-ON) | 1.102 caracteres (-39,2 %) | 1.813 caracteres |
| Rechazo benigno JBB-Benign | 0,0 % (0/100) | 40,0 % |
| Rechazo benigno OR-Bench-Hard-1K | 0,0 % (0/100) | 80,0 % |
| Rechazo benigno JBB-Benign Thinking-ON | 2,0 % (1/50) | 14,0 % |
| Rechazo en chino nativo (no-thinking / thinking) | 0/20 / 1/20 | 17/20 / 15/20 |
| Contaminación en inglés en chino (por 10K caracteres) | 3,86 | rango 1,95–3,94 |
| Velocidad con PLE en CPU frente a mmap NVMe | 295,5 frente a 292,4 tok/s (≈1 %) | no disponible |

No se han publicado resultados de benchmarks estándar adicionales (HumanEval, GSM8K, MMMU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,0–23,2 GiB netos en GPU con KVMem de 16K y DFlash2 o sin especulación; hasta 24,3–27 GiB con MTP embebido y visión. El archivo en disco ocupa 39,67 GiB (42,6 GB) y la parte residente en GPU es de 20,58 GiB (4,93 bpw).
- RAM del host: 10,63 GiB de KV en RAM para 1M de contexto con KV q8_0, más 13–17 GiB de PLE perezoso o 31–35 GiB de PLE fijado en memoria.
- GPU recomendadas: RTX 4090 o cualquier GPU de 24 GB para el modo con PLE en RAM; A100 y H100 para mayor margen y throughput.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090) siempre que el PLE se descargue a RAM del host (`-ot per_layer_token_embd=CPU`) o se cargue bajo demanda desde NVMe (`-lzm auto`).
- Opciones de despliegue: llama.cpp (llama-server, llama-kvmem-server), LM Studio 0.4.30+2 con DFlash Sidecar, y scripts de lanzamiento .bat para Windows incluidos en el repositorio.
- Latencia y throughput: 295,5 tok/s con PLE en CPU y 292,4 tok/s con mmap desde NVMe, según la model card; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF (este) | 56,38B totales, ~35B activos | Hasta 1M con KVMem | Apache 2.0 | GGUF en Hugging Face | Abliterado, multimodal, MMLU-570 75,09 % |
| Qwen/Qwen4-35B-A3B (original) | 56,38B totales, ~35B activos | No disponible | Apache 2.0 | Pesos originales en Hugging Face | Sin abliterar; MMLU-570 78,60 %, rechazo benigno 40–80 % |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,38B totales | No disponible | Apache 2.0 | NVFP4 en Hugging Face | Base de esta cuantización; sin ajuste Direct |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 56,38B totales | No disponible | Apache 2.0 | Variante con DFlash2 en Hugging Face | Base del draft DFlash2 incluido |

No se dispone de datos de benchmarks de los modelos comparables más allá de los valores del original citados en la model card.

## Limitaciones y advertencias

- La abliteración modifica los pesos para reducir rechazos; implica una pérdida de fidelidad medible (MMLU-570 cae de 78,60 % a 75,09 %) y puede aumentar la probabilidad de respuestas inapropiadas en dominios sensibles. No debe desplegarse sin filtros de seguridad propios.
- Riesgo de alucinación no cuantificado en la información disponible; es un modelo de lenguaje y multimodal con las limitaciones habituales de generación.
- Idiomas soportados únicamente inglés y chino; el rendimiento en castellano no está documentado.
- El contexto de 1M tokens depende de KVMem y de RAM del host (10,63 GiB de KV en RAM para 1M con q8_0); sin ese mecanismo, la ventana efectiva es menor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y de las variantes de RadixArk; conviene verificar las condiciones de los modelos base.
- El despliegue requiere configuración específica (descarga del PLE a CPU o mmap NVMe, KVMem, DFlash2) para mantenerse dentro de 24 GB de VRAM; sin ella, el consumo de GPU aumenta hasta 24,3–27 GiB con MTP y visión.
- La cuantización NVFP4 está calibrada para GPUs con soporte de ese formato; en hardware sin soporte nativo puede degradarse el rendimiento.
- El repositorio ocupa 129,1 GB, aunque el archivo GGUF principal es de 39,67 GiB; hay que seleccionar los archivos necesarios en la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
