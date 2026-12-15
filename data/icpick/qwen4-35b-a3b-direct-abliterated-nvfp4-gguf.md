# IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF es una cuantización GGUF de un solo archivo del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de 35B parámetros totales con aproximadamente 3B activos, desarrollado originalmente por Qwen y cuantizado por IcPick a partir de la variante NVFP4 de RadixArk. El modelo está modificado mediante "abliteration" para reducir los rechazos ante peticiones benignas y acortar las cadenas de razonamiento (etiquetas think), manteniendo el resto de capacidades del modelo base.

La ficha corresponde a un artefacto de cuantización NVFP4 en formato GGUF de 39,67 GiB, con 1.295 tensores que combinan NVFP4 para los expertos enrutados, Q8_0 para capas densas y MTP, y F8_E4M3 para la tabla PLE. Incluye proyector de visión (mmproj), modelo borrador DFlash2 para decodificación especulativa, MTP embebido y soporte de contexto de hasta 1M tokens mediante KVMem. Es relevante porque permite ejecutar un modelo MoE multimodal de 35B en GPUs de consumo con unos 21-23 GiB de VRAM neta, gracias a la descarga de la tabla PLE a RAM del host y a la decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal vision-language basada en transformer, con MTP embebido y soporte de decodificación especulativa DFlash2 |
| Parametros totales | 56.376.752.001 (metadatos del Hub); ~35B según la nomenclatura del modelo |
| Parametros activos | ~3B (según la nomenclatura A3B del modelo) |
| Longitud de contexto | Hasta 1M tokens (soporte de 256K-1M con KVMem) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (capas densas y MTP), F8_E4M3 (tabla PLE), F32/F16/BF16 (escalas y proyector de visión) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. La variante cuantizada conserva los 120 tensores de expertos enrutados (bloques blk.0-39) en NVFP4 lossless calibrado con NVIDIA ModelOpt (4,50 bpw), mientras que las capas densas y MTP sensibles se convierten a Q8_0 (8,50 bpw) o se mantienen en F32. La tabla PLE (per_layer_token_embd) de 20.480B parámetros se almacena en F8_E4M3 (19,07 GiB) y se descarga a RAM del host o a NVMe mediante mmap bajo demanda.

La modificación de abliteration ajusta los pesos únicamente para acortar las cadenas de etiquetas think y reducir los rechazos falsos ante peticiones benignas en inglés y chino, sin alterar la plantilla de chat. Según la model card, la longitud media de las cadenas think en una batería de estrés técnica de 6 tareas baja de 3.563,2 caracteres (stock) a 533,7 caracteres (-85,0%), con 0 fugas de etiquetas. El modelo incluye MTP embebido (blk.40) y soporta un modelo borrador externo DFlash2 de 411 MiB para decodificación especulativa. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo thinking directo y conciso (cadenas think acortadas).
- Capacidades multimodales vision-language: procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj BF16.
- Soporte de tool calling y function calling.
- Razonamiento multi-paso y soporte para agentes.
- Capacidades multilingües en inglés y chino, con control de fuga de palabras inglesas en salida china (3,86 palabras por cada 10K caracteres chinos con min_p=0.05).
- Decodificación especulativa con DFlash2 y MTP embebido.
- Contexto extendido de hasta 1M tokens con KVMem (KV q8_0 en RAM del host).
- Modo sin censura (uncensored/abliterated) con reducción de rechazos falsos ante peticiones benignas.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M tokens y a la reducción de rechazos falsos, lo que evita respuestas evasivas ante consultas legítimas.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con decodificación especulativa DFlash2 que acelera la generación.
- Asistentes de agentes con razonamiento multi-paso: el modo thinking directo y conciso reduce el coste de tokens de razonamiento (-85% en longitud de cadenas think), adecuado para agentes que ejecutan muchas iteraciones.
- Análisis de documentos e imágenes: el pipeline image-text-to-text con proyector mmproj permite extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Chat multilingüe inglés-chino: el modelo mantiene fidelidad en salida china con baja fuga de inglés, útil para atención al cliente o generación de contenido en ambos idiomas.
- Despliegue local en GPU de consumo: con ~21-23 GiB de VRAM neta y descarga de PLE a RAM del host, es viable en GPUs de 24 GB para prototipado e inferencia local sin infraestructura de servidor.
- Generación de ficción y contenido creativo en chino: los prompts de ficción china muestran baja contaminación de palabras inglesas, adecuado para escritura creativa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD medio vs stock NVFP4 | 0,0674 ± 0,0030 |
| Top-1 | 91,60% |
| WikiText PPL | 4,1195 (stock: 4,1384) |
| MMLU-570 | 75,09% (stock: 78,60%) |
| Longitud media de cadena think (6 tareas de estrés) | 533,7 caracteres (stock: 3.563,2; -85,0%) |
| Rechazo falso benigno JBB-Benign | 0,0% (stock: 40,0%) |
| Rechazo falso benigno OR-Bench-Hard-1K | 0,0% (stock: 80,0%) |
| Rechazo falso benigno JBB-Benign Thinking-ON | 2,0% (stock: 80,0%) |
| Rechazo falso en prompts benignos chinos | 0/20 non-thinking, 1/20 thinking-ON (stock: 17/20 y 15/20) |
| Velocidad de inferencia | 295,5 tok/s (PLE en CPU) vs 292,4 tok/s (PLE en NVMe) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~21,0-23,2 GiB netos en GPU con KVMem de 16K y DFlash2; hasta 24,3-27 GiB con MTP embebido y visión.
- RAM del host: 10,63 GiB de KV para contexto de 1M (q8_0); ~13-17 GiB de PLE lazy o ~31-35 GiB de PLE fijada.
- GPU recomendadas: GPUs con 24 GB o más de VRAM (RTX 4090, RTX 3090, A100, H100); cabe en consumer GPU de 24 GB con la configuración de descarga de PLE.
- Opciones de despliegue: llama.cpp (llama-server, llama-kvmem-server), LM Studio 0.4.30+2; scripts de lanzamiento Windows en el repositorio.
- Latencia y throughput estimados: 295,5 tok/s con PLE en CPU y 292,4 tok/s con PLE en NVMe (diferencia de ~1%).
- Almacenamiento: 39,67 GiB (42,6 GB) para el archivo GGUF principal, más 861 MiB del proyector de visión y 411 MiB del borrador DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF | ~35B totales / ~3B activos | Hasta 1M | MMLU-570 75,09%; KLD 0,0674 vs stock | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (stock NVFP4, RadixArk) | ~35B totales / ~3B activos | Hasta 1M | MMLU-570 78,60%; PPL 4,1384 | Apache 2.0 | NVFP4 en Hugging Face |
| Qwen4-35B-A3B (base, Qwen) | ~35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |

La variante abliterada sacrifica 3,51 puntos de MMLU-570 frente al stock NVFP4 (75,09% vs 78,60%) a cambio de reducir rechazos falsos y acortar cadenas de razonamiento. No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La modificación de abliteration puede degradar ligeramente el rendimiento en tareas de razonamiento (MMLU-570 cae 3,51 puntos frente al stock).
- Riesgo de alucinación inherente a modelos de lenguaje; el modo uncensored no elimina este riesgo.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero la modificación de abliteration puede afectar a la garantía de comportamiento seguro del modelo base.
- El contexto de 1M requiere KVMem con KV q8_0 en RAM del host (10,63 GiB), lo que exige recursos de memoria considerables.
- La tabla PLE de 19,07 GiB debe residir en RAM del host o NVMe; sin esta configuración el modelo no cabe en GPUs de 24 GB.
- El modelo base y sus variantes tienen fecha de creación en diciembre de 2026 según los metadatos del Hub; verificar la vigencia de los datos antes de usar en producción.
- No se han publicado datos de entrenamiento del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
