# gostar77/NemoChonk-Nano-95B-A7B-Preview-radiance

## Resumen

NemoChonk-Nano-95B-A7B-Preview-radiance es una conversion nativa y sin perdidas del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` al contenedor `.rad` (RAD2) del motor de inferencia Radiance, bajo la arquitectura `mistrallarge5`. El modelo original pertenece a la familia Mistral 5 Nano y es un transformer de tipo mixture-of-experts (MoE) con 95B parametros totales y 7B activos por token, orientado a tareas de imagen-texto (vision) y conversacion.

La relevancia de este repositorio es de despliegue: redistribuye el checkpoint en un formato optimizado para Radiance con cuantizacion MXFP4 en los expertos enrutados, cabecera LM en int8 con escala bf16 y el resto de pesos en BF16, manteniendo una ventana de contexto de 1.048.576 tokens. Incluye decodificacion especulativa acoplada (MTP, depth=3) con un shortlist de vocabulario de borrador, y benchmarks medidos sobre GPUs AMD Radeon AI PRO R9700 con ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arch `mistrallarge5`): 28 capas MoE en tronco + 1 capa MoE MTP, atencion linear GDP (32L), Sparse MQA + Lightning Indexer (8L), FFN densas (4L), torre de vision Pixtral de 30 capas |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | 7B (A7B, segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 nativo OCP (`fp4_e2m1*e8m0[1x32]`) en expertos enrutados; LM head `i8*bf16[1x128]`; resto en BF16 (router_biases en F32); KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (otra) |
| Formato de pesos | `.rad` (RAD2), contenedor nativo de Radiance; tamano del repo 126.3 GB; fichero principal `nemochonk-nano-95b-a7b-preview-native-i8head.rad` (58.05 GiB, 30.744 pesos) |

## Arquitectura y entrenamiento

El modelo sigue un diseno MoE con 512 expertos por capa en las 28 capas MoE del tronco mas la capa MTP, combinado con atencion linear GDP en 32 capas y atencion Sparse MQA con Lightning Indexer y `topk=2048` en 8 capas. Incorpora expertos compartidos, proyecciones latentes, residual ancho y una torre de vision Pixtral de 30 capas, lo que habilita el pipeline `image-text-to-text`. El tokenizador es Mistral Tekken v15 con 262.144 tokens, 1.000 tokens especiales y 532.391 merges, con plantilla Jinja v15 incluida en el contenedor.

La innovacion principal de esta publicacion es la conversion sin perdidas a `.rad` con cuantizacion selectiva: los expertos enrutados se copian byte a byte en MXFP4 desde los shards originales, la cabecera LM se cuantiza a int8 con grupo 128 y escala bf16 (error de Frobenius relativo 7.005e-03), y el resto de componentes permanece en BF16. Ademas se anade decodificacion especulativa con cabecera MTP (depth=3) y un shortlist de 49.152 tokens frecuentes (`draft-vocab.txt`) que reduce las lecturas de la cabecera durante el borrador; el tronco verifica cada token con la cabecera BF16 completa, por lo que la salida greedy es identica a la de `--num-speculative-tokens 0`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de hasta 1.048.576 tokens.
- Razonamiento y matematicas (segun las categorias evaluadas en los benchmarks: reasoning, math).
- Generacion y edicion de codigo (categorias code y file edit en los benchmarks).
- Vision: pipeline `image-text-to-text` con torre Pixtral de 30 capas.
- Decodificacion especulativa con cabecera MTP (depth=3) y shortlist de vocabulario de borrador.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens y a la cache de prefijos del motor Radiance (`--prefix-cache-mib`, `--prefix-resume nearest`), reutilizando el historial entre peticiones.
- Generacion de codigo en produccion: las categorias `code` y `file edit` de los benchmarks (hasta 254.5 tok/s en TP4 para json y 239.1 tok/s para file edit) lo hacen adecuado para asistentes de edicion de ficheros y pipelines de CI/CD con latencias p50 de 54 ms en TP4.
- Analisis de documentos e imagenes: al soportar imagen-texto con torre Pixtral de 30 capas, puede extraer informacion de capturas, diagramas o documentos escaneados combinados con texto largo.
- Procesamiento de repositorios completos: la ventana de 1M tokens permite cargar ficheros y contextos extensos para revision de codigo, summarization y busqueda semantica en una sola pasada.
- Razonamiento matematico y resolucion de problemas: la categoria `math` alcanza 237.5 tok/s en TP4, adecuada para tutoria o generacion de soluciones paso a paso.
- Despliegue en infraestructura AMD: el motor Radiance con ROCm y soporte `amd-rdna4` permite servir el modelo en GPUs Radeon AI PRO R9700 (32 GiB) con TP1/TP2/TP4, util en entornos sin NVIDIA.
- Generacion de resumenes de documentos largos: la categoria `summarization` (227.8 tok/s en TP4) junto con el contexto de 1M tokens permite resumir contratos, informes o transcripciones extensas.

## Benchmarks y rendimiento

Medidos el 2026-12-18 sobre AMD Radeon AI PRO R9700 (32 GiB, `gfx1201`, peer-to-peer por switch PCIe), con corpus v1.0, 5 pasadas por categoria, temperatura 1.0, cache de prefijos fria y contexto de 65.536 tokens.

| Metrica | TP1 | TP2 | TP4 |
|---|---:|---:|---:|
| Decode combinado, flujo unico (tok/s) | 77.2 | 150.2 | 214.7 |
| Throughput total con 4 peticiones concurrentes (tok/s) | 92.7 | 330.1 | 485.0 |
| Prefill a 64.000 tokens (tok/s, mediana) | 3.222 | 6.032 | 7.797 |
| Time to first token, p50 (ms, flujo unico) | 374 | 73 | 54 |
| Intervalo entre actualizaciones de stream, p99 (ms) | 45.2 | 19.0 | 13.2 |
| Peticiones completadas con 4 concurrentes | 48 / 48 | 48 / 48 | 48 / 48 |

Decode mediano por categoria en flujo unico (tok/s):

| Categoria | TP1 | TP2 | TP4 |
|---|---:|---:|---:|
| json | 85.2 | 172.0 | 254.5 |
| file edit | 87.3 | 163.6 | 239.1 |
| math | 84.7 | 158.2 | 237.5 |
| summarization | 79.9 | 163.2 | 227.8 |
| code | 77.9 | 153.5 | 208.9 |
| reasoning | 69.8 | 142.9 | 210.0 |
| chat | 67.0 | 137.8 | 189.1 |
| prose | 68.9 | 114.1 | 167.8 |

El throughput total en TP1 alcanzo un maximo de 94.6 tok/s con 2 peticiones concurrentes; TP2 y TP4, con 4. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor `.rad` ocupa 58.05 GiB; con 4 tarjetas R9700 (32 GiB cada una) el modelo completo cabe en VRAM (TP4). Con 2 tarjetas se usa `--placement expert_tiered` y un `--host-pool-mib 24000` (24 GiB de pool en RAM de host). Con 1 tarjeta es necesario un pool de host mayor.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GiB, `gfx1201`, ROCm, `amd-rdna4`), en configuracion TP1, TP2 o TP4 con peer-to-peer por PCIe. No se documentan GPUs NVIDIA en la informacion disponible.
- Cabe en GPU consumer: no disponible; el modelo requiere 58 GiB de pesos, por encima de una GPU consumer de 24 GiB sin offload a RAM de host.
- Opciones de despliegue: motor Radiance (rama `main` con PR #1530 o rama `feat/nemochonk`), con flags `--tp`, `--kv-cache-dtype fp8`, `--placement expert_tiered`, `--vision-tower-placement ram`, `--max-num-seqs 4`, `--max-model-len 262144`, `--num-speculative-tokens 4`, `--draft-coupling on`, `--draft-depth adaptive`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT p50 de 374 ms (TP1), 73 ms (TP2) y 54 ms (TP4) en flujo unico; decode de 77.2 a 214.7 tok/s segun TP; prefill de 3.222 a 7.797 tok/s a 64.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-radiance | 95B totales / 7B activos (MoE) | 1.048.576 | mistral-5-ecosystem-open-weight | Hugging Face (formato `.rad`, motor Radiance) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (MoE) | no disponible | mistral-5-ecosystem-open-weight | Hugging Face (checkpoint original) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight` es de tipo "other"; es necesario revisar el texto de la licencia enlazado antes de cualquier uso comercial.
- El formato `.rad` (RAD2) solo es compatible con el motor Radiance; requiere compilar Radiance desde `main` con el PR #1530 o usar la rama `feat/nemochonk`, lo que limita la portabilidad frente a safetensors o GGUF.
- Los benchmarks se han medido exclusivamente en GPUs AMD Radeon AI PRO R9700 con ROCm; el rendimiento en otras plataformas no esta documentado.
- Los idiomas soportados no estan declarados, por lo que no se puede garantizar calidad multilingue.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones academicas (MMLU, HumanEval, GSM8K).
- El contexto maximo de 1.048.576 tokens es nativo, pero la configuracion de servicio de ejemplo limita `--max-model-len` a 262.144 tokens; usar el maximo completo requiere ajustar los parametros del motor.
- La decodificacion especulativa sin perdidas depende de usar la cabecera BF16 completa en la verificacion; configuraciones que alteren ese paso pueden cambiar la salida.
- El despliegue en TP1 o TP2 exige offload de expertos a RAM de host (`--host-pool-mib 24000` o mayor), lo que anade latencia y requisitos de memoria del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/gostar77/NemoChonk-Nano-95B-A7B-Preview-radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- PR de Radiance #1530: https://codeberg.org/StillDeadcode/radiance/pulls/1530
- Rama de benchmarks de Radiance: https://github.com/constantix/radiance-nemochonk
