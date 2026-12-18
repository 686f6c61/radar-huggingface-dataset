# 1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom

## Resumen

Inkling-2-Mini-NVFP4-MXFP8-loom es una ficha de cuantización publicada por 1bit-MONSTER para el modelo base thinkingmachines/Inkling-2-Mini, un modelo MoE con bucles (looped MoE) de 26.000 millones de parámetros y licencia Apache-2.0. No es un modelo nuevo, sino una "Loom card" que permite ejecutar los expertos enrutados del modelo original en sus formatos nativos de publicación (NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23) sobre kernels nativos de Loom, sin conversión a cuantizaciones ggml ni copias dequantizadas.

La relevancia de este repositorio radica en su orientación a hardware AMD, en concreto Strix Halo, mediante la librería hrx-loom y el motor loom-serve. Según las mediciones del autor con hrx-loom 0.3.0, el modelo alcanza entre 41,7 y 61,3 tokens por segundo en decodificación con un drafter de decodificación especulativa (DSpark), y entre 2.085 y 2.094 tokens por segundo en prefill a 16k tokens, con un KLD medio de 0,004583 frente a una referencia bf16 de Hugging Face.

El repositorio en sí no contiene los pesos: es una tarjeta de configuración que apunta a ficheros descargados externamente (el GGUF UD-Q4_K_XL de 17,6 GB de unsloth y los expertos MXFP8 de 4,2 GB), fijados por revisión y sha256 en `model.json.lock`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped MoE), según la model card del autor |
| Parametros totales | 26.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 256k (preset `chat`: 4 filas x 256k) |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23), GGUF UD-Q4_K_XL (pesos de referencia), Q8_0, Q5_K, Q4_K_M en el repo de cuantizaciones del autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeto además a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | Loom card (hrx-loom) + GGUF; safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un MoE con bucles de 26.000 millones de parámetros. La tarjeta Loom no modifica la arquitectura: reutiliza los programas de release r8 de loom-fun y los reempaqueta para el layout GGUF principal de unsloth. Los expertos enrutados se leen en el formato original de Thinking Machines: las capas 0-19 en NVFP4 (coincidentes byte a byte con unsloth/Inkling-2-Mini-GGUF) y las capas 20-23 en MXFP8, tomados de 1bit-MONSTER/Inkling-2-Mini-MXFP8-experts, que es byte-idéntico al checkpoint original y no una recuantización Q8_0 de unsloth.

La decodificación, el prefill y las operaciones MoE gate/up/down se ejecutan en kernels nativos NVFP4/MXFP8 de Loom. El resto de la tarjeta proviene de la release r8 de loom-fun, recartada por 1bit-MONSTER para el layout GGUF de unsloth. Se acompaña de un drafter de decodificación especulativa DSpark (`dspark-Inkling-2-Mini-Q8_0_Old.gguf`, profundidad de borrador 3). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento mediante el modelo base Inkling-2-Mini (capacidades detalladas del modelo base no disponibles en esta ficha).
- Ejecución de expertos MoE en precisión nativa NVFP4 y MXFP8 sobre kernels Loom.
- Decodificación especulativa con el drafter DSpark (profundidad 3).
- Ventana de contexto de 256k en el preset `chat`.
- Servicio HTTP local mediante loom-serve en el puerto 127.0.0.1:8080.
- Integración con 1bit OS y el motor 1bit (`1bit serve --device hrx`).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el modelo está optimizado para ejecutarse en GPU AMD mediante hrx-loom y loom-serve, con 41,7-61,3 tok/s de decodificación medidos, lo que permite usar un MoE de 26B en hardware de consumo de gama alta sin GPU NVIDIA.
- Procesamiento de documentos largos: con una ventana de 256k tokens en el preset `chat`, se pueden analizar contratos, informes o bases de código completas en una sola pasada sin troceado.
- Servicio de chat local con API compatible: loom-serve expone un endpoint HTTP en 127.0.0.1:8080 que puede integrarse en aplicaciones locales o pipelines de desarrollo.
- Evaluación de cuantizaciones en producción: el repositorio incluye mediciones de KLD (0,004583 medio frente a bf16) y top-1 (97,99 %), útiles para decidir entre esta tarjeta y la variante NVFP4-attention (KLD 0,018259, top-1 95,07 %) según el equilibrio velocidad/fidelidad requerido.
- Despliegue en 1bit OS: la imagen del sistema operativo incluye la tarjeta y basta seleccionar `Inkling-2-Mini-1bit` en Lemonade para servir el modelo.
- Prefill de prompts largos: con 2.085-2.094 tok/s a 16k tokens, es adecuado para cargas con prompts extensos donde el prefill domina la latencia.
- Investigación sobre formatos de cuantización de bajo bit: sirve como referencia reproducible para comparar NVFP4/MXFP8 nativos frente a cuantizaciones ggml (Q8_0, Q5_K, Q4_K_M) con métricas KLD publicadas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificacion (tok/s) | 41,7-61,3 | Strix Halo, hrx-loom 0.3.0, con drafter DSpark, segun carga |
| Prefill a 16k tokens (tok/s) | 2.085-2.094 | Fila de gate del 27 de noviembre; comparable solo dentro de un mismo serve |
| KLD medio vs bf16 HF | 0,004583 | Tarjeta por defecto |
| Top-1 vs bf16 HF | 97,99 % | Tarjeta por defecto |
| KLD medio (variante NVFP4-attention) | 0,018259 | Variante opt-in de atencion y cabeza de salida en NVFP4 |
| Top-1 (variante NVFP4-attention) | 95,07 % | Variante opt-in |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos descargados suman aproximadamente 21,8 GB (GGUF UD-Q4_K_XL de 17,6 GB más expertos MXFP8 de 4,2 GB), más el drafter DSpark Q8_0; el consumo real de VRAM no está especificado.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), único hardware con mediciones publicadas.
- Compatibilidad con GPU de consumo NVIDIA (RTX 4090, etc.): no disponible; la tarjeta está orientada a AMD y a la ruta Loom (`--device hrx` / `--device=amdgpu://`).
- Opciones de despliegue: loom-serve (hrx-loom 0.3.0), motor 1bit (`1bit serve --device hrx`), 1bit OS con Lemonade. Para llama.cpp existe un repo separado de cuantizaciones GGUF del mismo autor, aunque la colocación de esta arquitectura en HRX no está completa según el issue engine#3491.
- Latencia y throughput: 41,7-61,3 tok/s de decodificación y 2.085-2.094 tok/s de prefill a 16k en Strix Halo con hrx-loom 0.3.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-NVFP4-MXFP8-loom | 26B (MoE con bucles) | 256k | Loom card + GGUF UD-Q4_K_XL + MXFP8 nativo | Apache-2.0 | KLD 0,004583; 41,7-61,3 tok/s en Strix Halo |
| Inkling-2-Mini-loom | 26B (MoE con bucles) | 256k | Loom card sin kernels nativos (capas 20-23 en Q8_0) | Apache-2.0 | Mismo decode y prefill en la fila de gate; KLD 0,004571 |
| Inkling-2-Mini-GGUF-quants | 26B (MoE con bucles) | no disponible | GGUF (Q8_0, Q5_K, Q4_K_M, mixto) | Apache-2.0 | Para uso estilo llama.cpp; colocación incompleta en HRX |
| thinkingmachines/Inkling-2-Mini | 26B (MoE con bucles) | no disponible | Pesos originales (bf16 de referencia) | Apache-2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- El repositorio no contiene los pesos: es una tarjeta de configuración que descarga el GGUF de unsloth y los expertos MXFP8 de 1bit-MONSTER, fijados por revisión y sha256. El tamaño del repo es 0,0 GB.
- El uso está sujeto a la Model Acceptable Use Policy de Thinking Machines además de la licencia Apache-2.0.
- Las mediciones de rendimiento proceden exclusivamente de AMD Strix Halo con hrx-loom 0.3.0; no hay datos de rendimiento en otras GPU.
- El prefill de 2.085-2.094 tok/s proviene de una fila de gate separada y solo es comparable dentro de un mismo serve.
- La variante NVFP4-attention reduce la fidelidad (KLD 0,018259 frente a 0,004583; top-1 95,07 % frente a 97,99 %) y es opt-in.
- La colocación de esta arquitectura en HRX para uso con GGUF/llama.cpp no está completa (issue engine#3491).
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; dependen del modelo base Inkling-2-Mini.
- Idiomas soportados: no disponibles en la información proporcionada.
- La tarjeta está redactada en inglés y el README original fue truncado en la información disponible (el preset `chat` aparece cortado en "4 rows x 256k context at d").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Inkling 2 (Thinking Machines): https://huggingface.co/collections/thinkingmachines/inkling-2
- Colección de variantes de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/inkling-2-variants-1bit-monster
- Inkling-2-Mini-loom: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Inkling-2-Mini-GGUF-quants: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Inkling-2-Mini-NVFP4-attention: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Inkling-2-Mini-MXFP8-experts: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- GGUF de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Issue engine#3158 (mediciones KLD): https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7216723223
- Issue engine#3333 (variante NVFP4-attention): https://github.com/1bit-MONSTER/engine/issues/3333
- Issue engine#3491 (colocacion GGUF en HRX): https://github.com/1bit-MONSTER/engine/issues/3491
