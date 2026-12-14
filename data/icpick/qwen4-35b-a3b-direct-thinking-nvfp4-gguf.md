# IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF es una cuantización GGUF en un único archivo de Qwen4-35B-A3B, un modelo de lenguaje multimodal de arquitectura Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba) y adaptado por el usuario IcPick. El modelo base cuenta con 35.000 millones de parámetros totales, de los cuales aproximadamente 3.000 millones están activos por token, con una ventana de contexto de hasta 1 millón de tokens y soporte de visión (pipeline image-text-to-text).

La variante "Direct-Thinking" modifica los pesos del modelo base para reducir la longitud de las cadenas de razonamiento (etiquetas think) y disminuir los rechazos falsos ante peticiones benignas en inglés y chino, manteniendo la plantilla de chat original. El repositorio incluye además un proyector de visión (mmproj) en BF16 y un modelo borrador DFlash2 para decodificación especulativa, lo que permite desplegar el modelo con capacidades multimodales y aceleración de inferencia en llama.cpp.

El modelo es relevante porque combina una arquitectura MoE eficiente, contexto de 1M tokens, capacidades de visión y tool calling, todo empaquetado en un archivo GGUF de 39,67 GiB que puede ejecutarse con un uso neto de VRAM de GPU de aproximadamente 21-23 GiB mediante descarga de la tabla PLE a RAM del host o NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con visión (Qwen3-VL merger) |
| Parametros totales | 56.376.752.001 (metadatos Hub); ~35B nominales según nombre del modelo |
| Parametros activos | ~3B (MoE, según nomenclatura A3B) |
| Longitud de contexto | Hasta 1M tokens (con KVMem) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), Q8_0 (capas densas/MTP), F8_E4M3 (PLE), F32, F16, BF16 (mmproj) |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 39,67 GiB) + mmproj BF16 + draft DFlash2 Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La cuantización NVFP4 sigue la especificación oficial de NVIDIA ModelOpt: solo los 120 tensores de expertos MoE enrutados (bloques 0-39) se almacenan en NVFP4 calibrado sin pérdida (4,50 bpw), mientras que las capas densas y MTP sensibles se convierten de BF16 a Q8_0 (8,50 bpw) o se mantienen en F32. La tabla PLE (per_layer_token_embd) de 20.480 millones de parámetros se almacena en F8_E4M3 (19,07 GiB) y se descarga a RAM del host o NVMe.

El ajuste "Direct-Thinking" modifica los pesos para acortar las cadenas de razonamiento (etiquetas think) y reducir rechazos falsos en peticiones benignas. Según la model card, la longitud media de las cadenas think pasa de 3.563,2 caracteres (stock) a 533,7 caracteres (-85,0%) en una suite de estrés técnica de 6 tareas, con 0 fugas de etiquetas. La divergencia respecto al modelo stock es baja: KLD de 0,0674 y PPL de 4,1195 (stock: 4,1384). El repositorio soporta decodificación especulativa mediante DFlash2 (borrador externo de 411 MiB) y MTP embebido (blk.40), además de KVMem para gestión de KV cache en RAM del host.

## Capacidades

- Generación de texto y razonamiento con modo "direct-thinking" (cadenas de pensamiento acortadas).
- Capacidades multimodales de visión-lenguaje (pipeline image-text-to-text) mediante proyector mmproj BF16.
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües limitadas a inglés y chino (en, zh).
- Contexto largo de hasta 1M tokens con KVMem.
- Decodificación especulativa con DFlash2 y MTP embebido.
- Modo sin censura ("abliterated"/"uncensored") con reducción de rechazos falsos.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos y documentación de referencia sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para tareas de generación, revisión y corrección de código en inglés y chino.
- Análisis de imágenes con descripción textual: gracias al proyector de visión mmproj, puede procesar imágenes y generar descripciones o responder preguntas sobre su contenido.
- Razonamiento técnico con cadenas de pensamiento concisas: el ajuste Direct-Thinking reduce la verbosidad del razonamiento (533,7 caracteres de media frente a 3.563,2 del stock), lo que abarata la inferencia en tareas de razonamiento.
- Despliegue en local con hardware consumer: el archivo GGUF de 39,67 GiB con descarga de PLE a RAM del host permite ejecutar el modelo con ~21-23 GiB de VRAM neta en GPU, viable en tarjetas de 24 GB.
- Asistentes de agentes con contexto largo: la ventana de 1M tokens y el soporte de tool calling lo hacen adecuado para agentes que necesitan recordar interacciones extensas y ejecutar acciones.
- Procesamiento de documentos en chino e inglés: el modelo mantiene fidelidad en chino (3,86 palabras en inglés por cada 10K caracteres chinos) y reduce rechazos falsos en peticiones benignas en ambos idiomas.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia (stock) |
|---|---|---|
| KLD medio vs stock NVFP4 | 0,0674 ± 0,0030 | — |
| Top-1 accuracy | 91,60% | — |
| WikiText PPL | 4,1195 | 4,1384 |
| MMLU-570 | 75,09% | 78,60% |
| Longitud media de cadena think (6 tareas) | 533,7 caracteres | 3.563,2 caracteres |
| Rechazo falso benigno JBB-Benign | 0,0% (0/100) | 40,0% |
| Rechazo falso benigno OR-Bench-Hard-1K | 0,0% (0/100) | 80,0% |
| Rechazo falso JBB-Benign Thinking-ON | 2,0% (1/50) | — |
| Rechazo falso chino benigno (non-thinking) | 0/20 | 17/20 |
| Rechazo falso chino benigno (thinking-ON) | 1/20 | 15/20 |
| Throughput (con PLE en CPU vs NVMe) | 295,5 vs 292,4 tok/s | — |

## Requisitos de hardware

- VRAM estimada para inferencia: ~21,0-23,2 GiB netos en GPU con KVMem de 16K y DFlash2; hasta ~24,3-27 GiB con MTP embebido y visión.
- RAM del host: 10,63 GiB para KV cache a 1M tokens (q8_0); ~13-17 GiB para PLE lazy o ~31-35 GiB para PLE pinned.
- GPU recomendadas: tarjetas con 24 GB o más de VRAM (RTX 4090, RTX 3090, A5000, A6000, H100, A100).
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con descarga de PLE a RAM del host.
- Opciones de despliegue: llama.cpp (llama-server, llama-kvmem-server), LM Studio 0.4.30+2, con soporte de DFlash2 sidecar y KVMem.
- Latencia y throughput estimados: ~295,5 tok/s con PLE en CPU y ~292,4 tok/s con PLE en NVMe (diferencia ~1%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF | ~35B totales / ~3B activos | 1M tokens | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (stock) | ~35B totales / ~3B activos | 1M tokens | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | ~35B totales / ~3B activos | 1M tokens | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | ~35B totales / ~3B activos | 1M tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste "abliterated"/"uncensored" reduce los rechazos, lo que puede aumentar la probabilidad de generar contenido sensible o inapropiado en producción.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información falsa; la reducción de cadenas think podría disminuir la verificación interna en tareas complejas.
- Limitaciones de contexto o idioma: solo soporta inglés y chino (en, zh); el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ajuste "uncensored" puede requerir revisión legal según el caso de uso.
- Caveats para producción: el modelo requiere descarga de PLE a RAM del host o NVMe, lo que añade complejidad de despliegue; la cuantización NVFP4 puede no ser compatible con todos los backends; el rendimiento en MMLU-570 (75,09%) es inferior al stock (78,60%).
- La model card advierte de que los pesos se ajustaron para acortar cadenas think y reducir rechazos falsos, lo que puede afectar a la fidelidad en tareas que requieren razonamiento extenso.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Base DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
