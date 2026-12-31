# 1bit-MONSTER/Inkling-2-Mini-MXFP8-experts

## Resumen

Repositorio de datos derivado de thinkingmachines/Inkling-2-Mini (Apache-2.0, 26 000 millones de parámetros, MoE con bucle). Contiene exclusivamente el subconjunto MXFP8 de los expertos enrutados de las capas 20 a 23 del checkpoint original: 16 tensores copiados byte a byte, sin recuantizar, convertir ni reordenar, con un total de 4 204 267 656 bytes (4,2 GB) y trazabilidad SHA-256 tensor a tensor en `provenance.jsonl`.

No es un modelo autónomo: la model card indica explícitamente que es una entrada para la Loom card `Inkling-2-Mini-NVFP4-MXFP8-loom`, que lo fija por repositorio, revisión y sha256 en su `model.json.lock`. No carga ni sirve por sí solo y, bajo el filtro de publicación del motor (engine#3723), está clasificado como *declined*. El propósito es que el motor 1bit lea esas cuatro capas de expertos tal y como las publica el upstream en lugar de la recuantización Q8_0 de unsloth/Inkling-2-Mini-GGUF, y que los bytes de la Loom card sean auditables.

La relevancia es de nicho, pero significativa para quien ejecuta el motor 1bit en Strix Halo (GPU HRX con kernels nativos MXFP8): evita descargar el fichero completo de 19,5 GB del upstream cuando solo se necesitan 4,2 GB, y garantiza equivalencia bit a bit con el checkpoint original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Subconjunto de pesos (expertos enrutados de capas 20-23) de un modelo base MoE con bucle (looped MoE), según la model card del autor |
| Parámetros totales | Modelo base: 26 000 millones; este repo: no disponible (subconjunto de 4,2 GB de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP8: E4M3 (F8_E4M3) para los pesos y U8 (UE8M0) como escala, una escala por cada 32 valores; sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta además a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | safetensors (`Inkling-2-Mini-MXFP8-experts.safetensors`, safetensors de 4 204 267 656 bytes) |

## Arquitectura y entrenamiento

Este repositorio no entrena nada: es una copia literal de 16 tensores procedentes de `thinkingmachines/Inkling-2-Mini` en la revisión `b85c3cfa615fc413cc9af3379f491b963f3b586a`, fichero `model-00001-of-00001.safetensors` (sha256 `65e60f51aa1284d4fb022584908c315270334d991828bb774af60584523539d1`, 19 526 019 168 bytes). Los tensores corresponden a los pesos `w13_weight`, `w13_weight_scale`, `w2_weight` y `w2_weight_scale` de los expertos de las capas 20, 21, 22 y 23, con 128 expertos por capa (forma `[128, 2304, 2304]` y `[128, 2304, 1152]` en pesos, `[128, 2304, 72]` y `[128, 2304, 36]` en escalas).

Según la model card del autor, el modelo base es un MoE con bucle (*looped MoE*) de 26 000 millones de parámetros. La innovación técnica de este repo concreto no está en el entrenamiento, sino en la preservación del formato nativo: el motor Loom consume directamente el MXFP8 publicado, lo que según la documentación del autor reduce la divergencia frente a la referencia bf16 de Hugging Face (KLD medio 0,004583 y top-1 del 97,99 % en la Loom card que lo consume, frente a 0,004571 en la variante sin kernels nativos). No hay datos disponibles sobre el dataset, el número de tokens de entrenamiento ni si el modelo base usó RLHF o DPO.

## Capacidades

- Este repositorio no expone capacidades: no es un modelo ejecutable por sí mismo.
- El modelo base `thinkingmachines/Inkling-2-Mini` es descrito por el autor como un MoE con bucle de 26 000 millones de parámetros; la model card de este repo no detalla tareas concretas (texto, razonamiento, código, llamadas a herramientas) del modelo base.
- Capacidades del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de bytes de la Loom card: verificar mediante `provenance.jsonl` y los hashes SHA-256 que los expertos MXFP8 que consume `Inkling-2-Mini-NVFP4-MXFP8-loom` son idénticos bit a bit a los del checkpoint upstream, requisito de reproducibilidad de la configuración de despliegue.
- Servido de Inkling-2-Mini en Strix Halo con kernels nativos MXFP8: junto con la Loom card, constituye la ruta por defecto del motor 1bit en HRX; el autor reporta 52-60 tok/s en decodificación con el borrador DSpark (mediana de 53,5 en tres respuestas greedy de 256 tokens) y 2 085-2 094 tok/s de prefill a 16 000 tokens.
- Sustitución parcial para ahorrar disco y ancho de banda: sustituir el fichero completo de 19,5 GB por este de 4,2 GB en cualquier flujo que solo lea los expertos de las capas 20-23 con los nombres, dtypes y formas del upstream.
- Investigación de cuantización de expertos MoE: comparar la fidelidad de MXFP8 nativo (E4M3 + UE8M0, escala cada 32 valores) frente a Q8_0 recuantizado usando la métrica KLD contra la referencia bf16.
- Integración en pipelines de CI de motores de inferencia: comprobar de forma automática el sha256 del fichero (`3ef844b57270b474d15377aff110778f89a69db452bf7644198250adc8688367`) para detectar corrupción o cambios silenciosos en los pesos.
- Documentación de arquitectura MoE: los tensores `w13` y `w2` con 128 expertos y dimensiones `2304` sirven como referencia para validar lectores de checkpoints con escalas por bloque en formato UE8M0.
- Reproducción de experimentos con el borrador DSpark: usar la ruta Loom documentada para replicar la medición de KLD medio 0,004583 y top-1 97,99 % del gate engine#3158.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evidencia cuantitativa del autor es la mediana de 53,5 tok/s en decodificación y 2 085-2 094 tok/s de prefill a 16 000 tokens en Strix Halo con hrx-loom 0.3.0, y la KLD media de 0,004583 frente a la referencia bf16, siempre referidas a la Loom card que consume estos tensores y no a este repositorio.

| Métrica | Valor | Contexto |
|---|---|---|
| KLD media vs referencia bf16 | 0,004583 | Loom card por defecto (engine#3158) |
| KLD media vs referencia bf16 | 0,004571 | Variante sin kernels nativos (muestra Q8_0 para capas 20-23) |
| KLD media con atención recuantizada a NVFP4 | 0,018259 | Variante opt-in de velocidad (engine#3333) |
| Top-1 agreement | 97,99 % (por defecto) / 95,07 % (atención NVFP4) | Frente a referencia bf16 |
| Decodificación | 52-60 tok/s (mediana 53,5) | Strix Halo, hrx-loom 0.3.0, con borrador DSpark |
| Prefill a 16 000 tokens | 2 085-2 094 tok/s | Strix Halo, hrx-loom 0.3.0 |

## Requisitos de hardware

- Este repositorio por sí solo no se puede ejecutar: no hay requisitos de inferencia directos.
- Tamaño en disco: 4 204 267 656 bytes (4,2 GB) para los 16 tensores de expertos de las capas 20-23 más `provenance.jsonl`.
- Para ejecutar el modelo completo hay que usar `Inkling-2-Mini-NVFP4-MXFP8-loom`, que lo fija en `model.json.lock` junto con el GGUF UD-Q4_K_XL de unsloth y el borrador DSpark.
- Hardware objetivo declarado: GPU HRX con kernels nativos MXFP8 en la ruta Loom; las mediciones publicadas son en AMD Strix Halo.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles; el autor solo menciona "HRX GPU" y Strix Halo.
- Compatibilidad con GPU de consumo: no disponible (Strix Halo es el único hardware con datos medidos).
- Opciones de despliegue: motor hrx-loom (librería `hrx-loom`, versión 0.3.0 en las mediciones); para uso estilo llama.cpp existen los GGUF en `Inkling-2-Mini-GGUF-quants`, pero la model card advierte de que la colocación de esta arquitectura en HRX aún no está completa (engine#3491).
- Latencia y throughput: 52-60 tok/s en decodificación y 2 085-2 094 tok/s de prefill a 16 000 tokens en Strix Halo.

## Comparativa con modelos similares

| Modelo / repo | Tipo | Parámetros | Cuantización | Contexto | Licencia | Uso |
|---|---|---|---|---|---|---|
| 1bit-MONSTER/Inkling-2-Mini-MXFP8-experts | Subconjunto de pesos | Subconjunto de 4,2 GB del MoE de 26 000 M | MXFP8 nativo (E4M3 + UE8M0) | no disponible | Apache-2.0 | No ejecutable de forma autónoma |
| 1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom | Loom card ejecutable | Modelo base de 26 000 M | NVFP4 + MXFP8 nativo sobre GGUF UD-Q4_K_XL | no disponible | Apache-2.0 | Ruta por defecto en hrx-loom; KLD 0,004583 |
| 1bit-MONSTER/Inkling-2-Mini-loom | Loom card sin kernels nativos | Modelo base de 26 000 M | Q8_0 para capas 20-23 | no disponible | Apache-2.0 | KLD 0,004571; punto de partida de la anterior |
| 1bit-MONSTER/Inkling-2-Mini-GGUF-quants | Ficheros GGUF | Modelo base de 26 000 M | Q8_0, Q5_K, Q4_K_M, mixta | no disponible | Apache-2.0 | Uso estilo llama.cpp; colocación incompleta en HRX |
| thinkingmachines/Inkling-2-Mini | Modelo original | 26 000 M (looped MoE) | Safetensors bf16 / MXFP8 y NVFP4 publicados | no disponible | Apache-2.0 | Referencia bf16 y origen de todo lo anterior |

## Limitaciones y advertencias

- No es un modelo ejecutable: la model card afirma literalmente que no carga ni sirve por sí solo y que no debe usarse de forma aislada.
- Clasificado como *declined* bajo el filtro de publicación del motor (engine#3723): no tiene fila de medición propia, GGUF ni punto óptimo (*sweet spot*) propio; esa evidencia vive en la Loom card que lo consume.
- Solo cubre los expertos enrutados de las capas 20-23; el resto de capas, atención, embeddings, cabezal de salida y router deben proceder de otros artefactos.
- Depende de la revisión exacta `b85c3cfa615fc413cc9af3379f491b963f3b586a` del upstream; un cambio aguas arriba invalida los hashes declarados.
- Restricción de uso: aunque la licencia es Apache-2.0, la model card indica que el uso del modelo está sujeto a la Model Acceptable Use Policy de Thinking Machines, que puede imponer condiciones adicionales al uso comercial.
- Idiomas soportados, longitud de contexto y sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no hay mediciones publicadas del modelo base en esta información; la KLD de 0,004583 y el top-1 de 97,99 % solo describen la fidelidad numérica de la cuantización, no la calidad de las respuestas.
- Advertencia de obsolescencia: el motor hrx-loom y las issues citadas (engine#3158, #3333, #3491, #3723) cambian con rapidez; conviene fijar versiones y verificar las cifras antes de citarlas en producción.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Loom card que lo consume (ruta por defecto): https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Loom card sin kernels nativos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Cuantizaciones GGUF: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Atención recuantizada a NVFP4 (variante opt-in): https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Perfil del autor y familias: https://huggingface.co/1bit-MONSTER#families · https://huggingface.co/1bit-MONSTER#start-here
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Inkling 2: https://huggingface.co/collections/thinkingmachines/inkling-2
- GGUF de terceros (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Issue del motor con la medición del gate: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7216723223
- Filtro de publicación: engine#3723 (https://github.com/1bit-MONSTER/engine/issues/3723
- Variante de atención NVFP4: engine#3333 (https://github.com/1bit-MONSTER/engine/issues/3333
- Colocación de la arquitectura en HRX: engine#3491 (https://github.com/1bit-MONSTER/engine/issues/3491
