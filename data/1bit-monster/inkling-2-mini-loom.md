# 1bit-MONSTER/Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini-loom es una tarjeta de despliegue (card) del paquete `hrx-loom` creada por el usuario 1bit-MONSTER, orientada a ejecutar el modelo Inkling-2-Mini de Thinking Machines sobre GPUs AMD mediante el motor Loom. No se trata de un modelo entrenado desde cero, sino de una reempaquetado de cuantizaciones GGUF de terceros (concretamente el UD-Q4_K_XL de unsloth) reorganizadas para el formato nativo de Loom.

El modelo subyacente, Inkling-2-Mini, es un modelo de 26 B de parámetros con arquitectura MoE con bucles (looped MoE) publicado bajo licencia Apache-2.0, que según su model card upstream soporta hasta 1M tokens de contexto y entrada de imagen. Esta tarjeta concreta es solo texto y está limitada al contexto que fija su preset.

Su relevancia actual reside en que demuestra la portabilidad de este tipo de modelos híbridos MoE a hardware AMD (específicamente Strix Halo / Ryzen AI Max+ 395) mediante el motor Loom, con datos medidos de velocidad de decodificación, prefill y divergencia KLD frente a la referencia en bf16. Las modificaciones respecto a la release r8 de loom-fun son únicamente de renombrado y reagrupamiento de tensores, sin cambios de programa, kernel ni datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE) del modelo base Inkling-2-Mini |
| Parámetros totales | 26 B (según model card del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 1M tokens según el modelo base; esta tarjeta es solo texto y está limitada al contexto de su preset |
| Tipos de cuantización | UD-Q4_K_XL (material base), Q8_0 (drafter DSpark y capas 20-23 en esta tarjeta), NVFP4/MXFP8 en la tarjeta nativa asociada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (leído por el motor `hrx-loom`) |

## Arquitectura y entrenamiento

La tarjeta no es un modelo entrenado sino una reempaquetado para el motor Loom. El modelo base Inkling-2-Mini emplea una arquitectura MoE con bucles (looped MoE) de 26 B de parámetros. Esta tarjeta lee el fichero `Inkling-2-Mini-UD-Q4_K_XL.gguf` (17.629.760.736 bytes, SHA-256 `e64276656f072e9b2197a61723667cbdb71da66a716ffd966e572c21088f3cd3`) en su layout `inkling2_loop`, junto con el drafter DSpark `dspark-Inkling-2-Mini-Q8_0_Old.gguf`.

Respecto a la release r8 de loom-fun (`loom-fun/unsloth-Inkling-2-Mini-loom`), esta tarjeta introduce cambios de "binding" únicamente: 48 tensores de control de bucle se renombran (`loop_{attn,k,v,mlp}_*` → `loop_{q,k,v,ffn}_ctrl_*`) con bytes idénticos, y los dos tensores globales de consulta de bucle se separan en 12 tensores por bloque `loop_msg_query`. No cambia ningún programa, kernel ni fichero de datos. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO, al no figurar en la información proporcionada.

## Capacidades

- Generación de texto en formato chat mediante `loom-serve`.
- Decodificación especulativa con drafter DSpark (en la tarjeta nativa de la familia; esta tarjeta usa el mismo drafter Q8_0).
- Capacidades de visión e imagen mencionadas en el modelo base (40–4096 px por lado), pero **no disponibles** en esta tarjeta, que es solo texto.
- Contexto declarado de hasta 1M tokens en el modelo base, limitado al del preset en esta tarjeta.
- Soporte para motores Loom mediante `hrx-loom` y el comando `loom-serve --model=... --device=...`.
- No se dispone de información sobre tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas en la información proporcionada.

## Casos de uso

- **Inferencia local en AMD Strix Halo**: ejecutar el modelo en una GPU integrada Radeon 8060S (gfx1151) con `loom-serve`, aprovechando los datos medidos de 52–60 tok/s de decodificación con drafter y 2.085–2.094 tok/s de prefill a 16k tokens. Es adecuado porque la tarjeta está optimizada para este hardware y el motor Loom.
- **Evaluación de cuantizaciones**: comparar la calidad de esta tarjeta (KLD medio 0,004571 frente a referencia bf16) con la tarjeta nativa NVFP4/MXFP8 (KLD 0,004583) y la variante NVFP4-attention (KLD 0,018259) para decidir qué variante usar en producción según calidad frente a velocidad.
- **Despliegue de modelos de 26 B en memoria unificada**: usar la cuantización UD-Q4_K_XL (~17,6 GB) para ajustar el modelo en los 128 GB de memoria compartida del Ryzen AI Max+ 395. Es adecuado por el tamaño reducido de la cuantización.
- **Servicio de chat vía API HTTP**: levantar `loom-serve` con el endpoint de chat (`huggingface:1bit-MONSTER/Inkling-2-Mini-loom:chat`) y usar el modelo a través de una interfaz de completado. Adecuado porque la tarjeta está preparada para servido directo.
- **Prototipado de investigación en arquitecturas MoE con bucles**: usar el modelo para experimentar con arquitecturas looped MoE en investigaciones locales sin necesidad de GPU NVIDIA, dado el soporte en AMD.
- **Base para portar cuantizaciones a Loom**: servir como referencia y plantilla para crear tarjetas Loom de otros modelos a partir de GGUF de terceros, dado que el repositorio documenta la línea de procedencia y las modificaciones de binding.

## Benchmarks y rendimiento

Datos medidos en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, hrx-loom 0.3.0). Los datos se presentan únicamente para la variante nativa y para esta tarjeta; no hay comparaciones con modelos de terceros.

| Variante | KLD medio | Top-1 coincidente | Medición adicional |
|---|---|---|---|
| Inkling-2-Mini-loom (esta tarjeta) | 0,004571 | no disponible | Referencia HF bf16 |
| Inkling-2-Mini-NVFP4-MXFP8-loom (nativa) | 0,004583 | 97,99 % | 52–60 tok/s decode con drafter (mediana 53,5; ~91 tok/s en respuestas cortas), 2.085–2.094 tok/s prefill a 16k |
| Inkling-2-Mini-NVFP4-attention | 0,018259 | 95,07 % | Variante opt-in de velocidad |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero UD-Q4_K_XL ocupa 17,63 GB, más el drafter Q8_0 y el estado de atención, por lo que se estima que encaja en memoria unificada de 128 GB del Strix Halo.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151). No hay datos sobre NVIDIA u otras GPUs para esta tarjeta.
- Cabe en consumer GPU: hardware integrado AMD Strix Halo; no hay datos sobre ninguna GPU de consumo NVIDIA.
- Opciones de despliegue: `hrx-loom` 0.3.0 (`loom-fetch`, `loom-serve`). No hay fallback a llama.cpp en esta ruta (según la model card, la ruta Loom no tiene brazo de fallback GGUF).
- Latencia y throughput: datos de la variante nativa son 52–60 tok/s decode con drafter (mediana 53,5) y 2.085–2.094 tok/s prefill a 16k tokens; para esta tarjeta solo se indica que la decodificación y el prefill en la fila de gate son "los mismos", sin cifra propia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Inkling-2-Mini-loom (esta) | 26 B (base) | limitado al preset; base hasta 1M | Apache-2.0 | HF, 207 descargas | Tarjeta Loom sin kernels nativos |
| Inkling-2-Mini-NVFP4-MXFP8-loom | 26 B (base) | limitado al preset | Apache-2.0 | HF (misma familia) | Tarjeta por defecto del motor, kernels nativos |
| Inkling-2-Mini-GGUF-quants | 26 B (base) | limitado al preset | Apache-2.0 | HF (misma familia) | GGUF plano para llama.cpp |
| thinkingmachines/Inkling-2-Mini | 26 B | hasta 1M | Apache-2.0 | HF (modelo base) | Modelo original, con visión |

## Limitaciones y advertencias

- Esta tarjeta es **solo texto**: aunque el modelo base admite imagen, la tarjeta la descarta según su propia model card.
- El contexto está limitado al del preset de la tarjeta, no a los 1M tokens del modelo base.
- No tiene fallback GGUF en Loom: depende de kernels nativos del motor `hrx-loom`.
- Requiere `hrx-loom==0.3.0` o superior; las instrucciones de inicio rápido usan `pipx install "hrx-loom[hf]==0.3.0"`.
- El uso está sujeto a la **Model Acceptable Use Policy de Thinking Machines**, enlazada en la model card del modelo base, además de la licencia Apache-2.0.
- No se dispone de información sobre sesgos, riesgo de alucinación ni rendimiento en idiomas distintos del inglés.
- Los datos de benchmarks proceden de una única configuración de hardware (Strix Halo); no hay validación en otras GPUs.
- El repositorio tiene tamaño 0,0 GB y pocas descargas (207) y 0 likes; es un proyecto comunitario, no oficial, con el correspondiente riesgo de mantenimiento.

## Enlaces

- Repositorio HF de esta tarjeta: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Autor / familia: https://huggingface.co/1bit-MONSTER#families
- Tarjeta nativa recomendada: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Variante GGUF plana: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Variante NVFP4-attention: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Variante MXFP8-experts: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Inkling 2: https://huggingface.co/collections/thinkingmachines/inkling-2
- GGUF de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Tarjeta origen r8 de loom-fun: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Repositorio de issues del motor: https://github.com/1bit-MONSTER/engine/issues
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
