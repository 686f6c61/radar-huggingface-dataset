# IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF es una cuantización GGUF en un único archivo del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen), publicada por el usuario IcPick. El paquete integra los pesos en formato NVFP4 calibrado con ModelOpt de NVIDIA para los expertos enrutados, mantiene la proyección de visión (mmproj) y el módulo MTP embebido, y añade un modelo borrador DFlash2 para decodificación especulativa. El objetivo es ofrecer una distribución práctica de un MoE de 35B parámetros totales con 3B activos, contexto de hasta 1M tokens y capacidades de visión-lenguaje, ejecutable en GPUs de consumo mediante llama.cpp.

La versión v4.3 ajusta los pesos para acortar las cadenas de razonamiento (etiquetas think) y reducir rechazos falsos en peticiones benignas en inglés y chino, manteniendo la plantilla de chat original. Según la model card, el modelo pasa de una media de 3.563 caracteres dentro de las etiquetas think a 534 caracteres (-85%) con una deriva de perplejidad mínima (PPL 4,1195 frente a 4,1384 del original), y reduce el rechazo falso benigno del 40% al 0% en JBB-Benign.

Es relevante ahora porque combina tres tendencias: cuantización NVFP4 de bajo peso (4,50 bpw en expertos), decodificación especulativa con DFlash2 y gestión de KV en RAM del host (KVMem) para sostener contextos de 256K-1M tokens sin agotar la VRAM. El repositorio ocupa 129,1 GB e incluye varios archivos GGUF y scripts de lanzamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con módulo MTP embebido y proyector de visión |
| Parametros totales | 56.376.752.001 (metadatos del Hub); 35B nominales según nombre del modelo |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | Hasta 1M tokens (KVMem 256K-1M con KV `q8_0` en RAM del host) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (densos/MTP), F8_E4M3 (tabla PLE), F32 (escalas), BF16 (mmproj) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 39,67 GiB / 42,6 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un throughput alto con un coste computacional por token reducido. Esta cuantización conserva la estructura original: 120 tensores de expertos enrutados en NVFP4 (32,212B parámetros, 16,875 GiB), una tabla `per_layer_token_embd` en F8_E4M3 de 20,480B parámetros (19,074 GiB) que se descarga a RAM del host o NVMe, 597 tensores densos/MTP en Q8_0 y 576 tensores en F32 (incluidas escalas). El archivo GGUF tiene 1.295 tensores en total.

La innovación principal es la combinación de decodificación especulativa DFlash2 (modelo borrador Q8_0 de 411 MiB, `block_size=8`) con el módulo MTP embebido en `blk.40`, además de la gestión KVMem que mantiene la caché KV en RAM del host (10,63 GiB para 1M tokens en `q8_0`) para liberar VRAM. La model card indica que los pesos se ajustaron únicamente para acortar las cadenas think y reducir rechazos falsos, sin reentrenar el modelo desde cero; la deriva medida es KLD 0,0674 y PPL 4,1195 frente a 4,1384 del stock, con Top-1 del 91,60%. No se especifican en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo thinking conciso: las cadenas dentro de las etiquetas think se acortan un 85% de media respecto al modelo original.
- Tool calling y function calling (etiqueta `tool-calling`).
- Capacidades multimodales visión-lenguaje mediante el proyector `mmproj` BF16 (861 MiB) y pipeline `image-text-to-text`.
- Decodificación especulativa con DFlash2 y MTP embebido para acelerar la generación.
- Contexto largo de hasta 1M tokens con KVMem.
- Modo sin censura (abliterated/uncensored) con menor tasa de rechazo en peticiones benignas.
- Compatible con endpoints y con llama.cpp, LM Studio 0.4.30+2 y servidores `llama-kvmem-server`.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens gracias a KVMem, manteniendo el historial completo sin recortar y con baja tasa de rechazo en consultas legítimas.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar y refactorizar código con razonamiento acotado (cadenas think cortas reducen latencia y coste).
- Análisis de documentos e imágenes: al incluir proyector de visión, permite extraer información de capturas, diagramas o PDF escaneados y resumirlos en inglés o chino.
- Asistentes de investigación técnica: el modo thinking conciso y la ventana de 1M tokens permiten procesar artículos largos, papers o repositorios completos con razonamiento multi-paso.
- Despliegue en estaciones de trabajo con GPU de consumo: con 21-23 GiB de VRAM neta, cabe en RTX 4090 (24 GB) o RTX 5090, ofreciendo un MoE de 35B con visión y contexto largo en hardware local.
- Traducción y generación de contenido en chino: la model card reporta baja contaminación de palabras en inglés (3,86 por 10K caracteres chinos) en prompts de ficción, adecuado para redacción en chino.
- Agentes autónomos con herramientas: la combinación de tool calling, razonamiento multi-paso y contexto largo lo hace apto para agentes que encadenan llamadas a APIs y mantienen estado.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia stock |
|---|---|---|
| KLD medio vs stock NVFP4 | 0,0674 ± 0,0030 | — |
| Top-1 agreement | 91,60% | — |
| WikiText PPL | 4,1195 | 4,1384 |
| MMLU-570 | 75,09% | 78,60% |
| Longitud media etiquetas think (6-task stress) | 533,7 caracteres | 3.563,2 caracteres (-85,0%) |
| Rechazo falso benigno JBB-Benign | 0,0% (0/100) | 40,0% |
| Rechazo falso benigno OR-Bench-Hard-1K | 0,0% (0/100) | 80,0% |
| Rechazo falso benigno JBB-Benign Thinking-ON | 2,0% (1/50) | — |
| Throughput con PLE en CPU vs NVMe | 295,5 vs 292,4 tok/s | — |

## Requisitos de hardware

- VRAM neta en GPU: ~21,0-23,2 GiB con KVMem de 16K y DFlash2; hasta 24,3-27 GiB con MTP embebido y visión.
- La tabla PLE (19,07 GiB en F8_E4M3) se descarga a RAM del host (`-ot per_layer_token_embd=CPU`) o por mmap desde NVMe (`-lzm auto`), con ~1% de diferencia de velocidad.
- RAM del host: 10,63 GiB para KV de 1M en `q8_0`; ~13-17 GiB con PLE lazy o ~31-35 GiB con PLE fijada en memoria.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 para el modo neto; A100/H100 para mayor margen y contextos largos.
- Cabe en GPU de consumo de 24 GB si se usa KVMem y PLE en RAM/NVMe.
- Despliegue: llama.cpp (`llama-server`, `llama-kvmem-server`), LM Studio 0.4.30+2, servidor compatible con endpoints; scripts `.bat` incluidos para Windows.
- Throughput estimado: ~292-296 tok/s con decodificación especulativa DFlash2 en el entorno de pruebas del autor (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face (Qwen) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B / 3B | 1M | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B | 1M | Apache 2.0 | Hugging Face |
| Esta cuantización (IcPick) | 35B / 3B | 1M | Apache 2.0 | Hugging Face, GGUF único |

No se dispone de comparativas con modelos de otros fabricantes (por ejemplo, familias Llama o Mistral) en la información proporcionada; los tres modelos comparables son variantes del mismo Qwen4-35B-A3B. La diferencia clave de esta versión es el empaquetado GGUF único con NVFP4, DFlash2 y ajuste de cadenas think y rechazos, frente a las versiones originales que requieren formatos o configuraciones distintas.

## Limitaciones y advertencias

- La cuantización NVFP4 y los ajustes de pesos introducen una deriva medible: MMLU cae de 78,60% a 75,09% y la PPL sube ligeramente (4,1195 frente a 4,1384).
- El ajuste "abliterated/uncensored" reduce rechazos, pero puede aumentar la probabilidad de respuestas inapropiadas en dominios sensibles; requiere filtros de seguridad en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano u otros idiomas no está documentado.
- El contexto de 1M depende de KVMem y de RAM del host suficiente; sin esa configuración el contexto efectivo se reduce.
- La tabla PLE de 19,07 GiB debe residir en RAM o NVMe, lo que exige al menos ~31-35 GiB de RAM del host para el modo fijado.
- El repositorio de 129,1 GB incluye múltiples archivos; la descarga completa consume espacio considerable en disco.
- No se documentan sesgos específicos ni evaluaciones de seguridad formales más allá de las métricas de rechazo benigno.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las variantes de terceros (RadixArk) deben verificarse individualmente.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
