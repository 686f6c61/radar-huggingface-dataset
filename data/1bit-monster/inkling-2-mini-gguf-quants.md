# 1bit-MONSTER/Inkling-2-Mini-GGUF-quants

## Resumen

Inkling-2-Mini-GGUF-quants es un repositorio de cuantizaciones en formato GGUF del modelo Inkling-2-Mini, desarrollado originalmente por Thinking Machines y publicado bajo licencia Apache-2.0. El modelo base tiene 26.070.385.152 parámetros (aproximadamente 26,07 B) y emplea una arquitectura MoE con mecanismo de bucle (looped MoE), según la model card del cuantizador. Este repositorio, mantenido por 1bit-MONSTER, ofrece los pesos convertidos a GGUF para su uso con llama.cpp y motores compatibles.

La relevancia de este repositorio radica en que proporciona cuantizaciones con métricas de calidad medidas de forma reproducible: cada archivo incluye valores de divergencia KL (KLD) y coincidencia top-1 frente a los logits de los pesos originales en BF16, evaluados sobre 16 ventanas de 512 tokens de wikitext-2 (4.080 posiciones). Esto permite elegir el archivo según el compromiso calidad/tamaño con datos objetivos, algo poco habitual en repositorios de cuantizaciones.

El repositorio ocupa 82,9 GB e incluye archivos como Q8_0, Q5_K, Q4_K_M y una asignación mixta denominada alloc24. Todas las cuantizaciones derivan de una única conversión q8_0 del checkpoint BF16 (27,8 GB, 704 tensores), de modo que la única variable entre archivos es la asignación de bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), según la model card del cuantizador |
| Parametros totales | 26.070.385.152 (26,07 B); desglose: 16,31 B en expertos gate/up + 8,15 B en expertos down (94 % de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan ventanas de 512 tokens) |
| Tipos de cuantizacion | Q8_0, Q5_K, Q4_K_M, alloc24 (asignación mixta); el modelo base usa NVFP4 y MXFP8 en capas 20-23 según la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeto además a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp); el checkpoint original en safetensors BF16 |

## Arquitectura y entrenamiento

La model card del cuantizador describe Inkling-2-Mini como un modelo MoE con bucle (looped MoE) de 26 B parámetros. El desglose de pesos indica que el 94 % de los parámetros corresponde a expertos: 16,31 B en expertos gate/up y 8,15 B en expertos down. El checkpoint original de Thinking Machines almacena los expertos en NVFP4 y las capas 20-23 en MXFP8, con factores por experto en f32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del cuantizador menciona un drafter DSpark asociado a las tarjetas Loom del mismo modelo, lo que sugiere soporte de decodificación especulativa, aunque no se detallan sus características. Todas las cuantizaciones de este repositorio derivan de una conversión q8_0 del checkpoint BF16 (27,8 GB, 704 tensores), garantizando comparabilidad entre archivos.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como "conversational" y "endpoints_compatible".
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Capacidades especiales: la model card menciona un drafter DSpark para decodificación especulativa en las tarjetas Loom del mismo modelo; no se detalla si el modelo base tiene modo de razonamiento explícito.

## Casos de uso

- Inferencia local en GPU de consumo: con Q5_K (17,84 GiB) el modelo cabe en una tarjeta de 24 GB con margen para contexto, lo que permite ejecutar un MoE de 26 B en equipos de escritorio con RTX 4090 o similares usando llama.cpp.
- Evaluación de compromiso calidad/tamaño: los valores de KLD y top-1 medidos permiten a un equipo elegir entre Q8_0 (0,00467 de KLD, 25,91 GiB) y Q5_K (0,00651, 17,84 GiB) según la VRAM disponible y el umbral de calidad exigido.
- Despliegue en servidores con llama.cpp: el formato GGUF es compatible con llama.cpp y motores derivados, adecuado para endpoints de chat conversacional en infraestructura propia.
- Integración con motores de cuantización específicos: la model card describe el uso con el motor 1bit (ruta llama.cpp) y las tarjetas Loom, orientadas a hardware como Strix Halo con kernels nativos NVFP4/MXFP8.
- Investigación reproducible sobre cuantización: el repositorio documenta referencia, instrumento y hashes SHA256 del proceso de medición, útil para estudiar el impacto de distintas asignaciones de bits en un MoE de 26 B.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" y la compatibilidad con endpoints sugieren su uso en prototipos de chat, aunque sin datos publicados de benchmarks de tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona métricas de fidelidad de cuantización medidas con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2 (4.080 posiciones) frente a los logits del checkpoint BF16 original:

| Archivo | Tamano (GiB) | KLD medio vs original | Coincidencia top-1 |
|---|---|---|---|
| Inkling-2-Mini-Q8_0.gguf | 25,91 | 0,00467 | 97,47 % |
| Inkling-2-Mini-Q5_K.gguf (recomendado del repo) | 17,84 | 0,00651 | 97,13 % |
| Inkling-2-Mini-alloc24.gguf | 17,21 | 0,00823 | 96,45 % |
| Inkling-2-Mini-Q4_K_M.gguf | 16,28 | no disponible en el extracto | 94,90 % (no alcanza el umbral del 95 %) |

El criterio de recomendación del autor es KLD medio ≤ 0,03 y coincidencia top-1 ≥ 95 %. La referencia empleada es `ref-mini-f32factors-512x16.kld` (sha256 `b9c2ddf518f9782c3edf3fab4fc193c124267fb9f7093c3289a51f5bfa6e4e60`), generada con transformers 5.24.0 sobre el checkpoint BF16. Para comparar, la model card cita que Unsloth UD-Q4_K_XL (16,42 GiB) es la mejor opción de 4 bits, y que las tarjetas Loom obtienen KLD 0,004583 con 97,99 % de top-1 usando kernels nativos.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 requiere unos 25,91 GiB; Q5_K unos 17,84 GiB; alloc24 unos 17,21 GiB; Q4_K_M unos 16,28 GiB (tamaños de archivo, sin contar contexto ni overhead del runtime).
- GPU recomendadas: para Q5_K, tarjetas de 24 GB como RTX 4090 o RTX 3090 con margen para contexto; Q8_0 requiere GPUs de 32 GB o más (A100 40 GB, H100, RTX 6000 Ada). No se especifican GPU recomendadas por el autor.
- Cabe en GPU de consumo: sí, Q5_K y Q4_K_M caben en 24 GB; Q8_0 no cabe en 24 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), motores compatibles con GGUF y el motor 1bit (ruta llama.cpp). En el motor 1bit, la colocación HRX para esta arquitectura está incompleta (issue engine#3491), por lo que buena parte del grafo se ejecuta en CPU.
- Latencia y throughput: no disponibles para este repositorio. La model card cita para la tarjeta Loom en Strix Halo (hrx-loom 0.3.0) 52-60 tok/s de decodificación con drafter y 2.085-2.094 tok/s de prefill a 16k tokens, pero son datos de otra variante y otro motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-GGUF-quants (este repo) | 26,07 B (MoE con bucle) | no disponible | GGUF | Apache-2.0 | KLD medido por archivo; Q5_K recomendado (0,00651) |
| unsloth/Inkling-2-Mini (UD-Q4_K_XL) | 26,07 B (mismo base) | no disponible | GGUF | Apache-2.0 | 16,42 GiB; citado como mejor opción de 4 bits por el autor |
| 1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom | 26,07 B (mismo base) | no disponible | Loom | Apache-2.0 | KLD 0,004583, top-1 97,99 %; 52-60 tok/s en Strix Halo |
| thinkingmachines/Inkling-2-Mini (original) | 26,07 B | no disponible | safetensors BF16 | Apache-2.0 | Checkpoint de referencia; expertos NVFP4, capas 20-23 MXFP8 |

No se dispone de información sobre modelos comparables de otros fabricantes con la misma arquitectura o tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de tarea; el KLD mide fidelidad respecto al checkpoint, no corrección factual.
- Limitaciones de contexto o idioma: los idiomas no están declarados y la longitud de contexto no está especificada; las evaluaciones usan ventanas de 512 tokens.
- Restricciones de licencia: Apache-2.0, pero el uso está sujeto además a la Model Acceptable Use Policy de Thinking Machines, que puede imponer condiciones adicionales al uso comercial.
- Caveats de producción: en el motor 1bit la colocación HRX para esta arquitectura está incompleta (engine#3491), lo que degrada el rendimiento al ejecutar parte del grafo en CPU. Q4_K_M no alcanza el umbral de calidad del autor (94,90 % de top-1, por debajo del 95 %). Las métricas de calidad se midieron en CPU con `--no-repack`, por lo que pueden variar en otras configuraciones de ejecución.
- El repositorio ocupa 82,9 GB, lo que exige espacio en disco considerable si se descargan todos los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini
- Colección Inkling 2 de Thinking Machines: https://huggingface.co/collections/thinkingmachines/inkling-2
- Colección de variantes de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/inkling-2-variants-1bit-monster
- Tarjeta Loom NVFP4/MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Tarjeta Loom: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Variante NVFP4 attention: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Expertos MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Issue del motor 1bit sobre colocación HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Issue del motor 1bit con mediciones Loom: https://github.com/1bit-MONSTER/engine/issues/3158
- Issue del motor 1bit sobre NVFP4 attention: https://github.com/1bit-MONSTER/engine/issues/3333
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
