# johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF

## Resumen

Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF es una cuantizacion en formato GGUF del modelo Blackfrost-AI/Inkling-2-Mini-Derisked, un transformer de tipo Mixture-of-Experts (MoE) de aproximadamente 26.070 millones de parametros totales, derivado a su vez del modelo upstream thinkingmachines/Inkling-2-Mini. El paquete lo publica el usuario johnlockejrr y esta disenado especificamente para el runtime AMD Loom sobre hardware Strix Halo (arquitectura gfx1151), con un unico fichero de pesos de unos 16,4 GiB en cuantizacion UD-Q4_K_XL.

El modelo resuelve el problema de ejecutar localmente un MoE de ~26B parametros en hardware de consumo con memoria unificada, mediante una mezcla de cuantizaciones (Q8_0, NVFP4, BF16 y F32) alineada con el mapa de tensores de Unsloth. Su relevancia actual reside en que el tag de arquitectura `inkling2_loop` no es compatible con builds estandar de llama.cpp ni con lemonade, por lo que este paquete actua como checkpoint de referencia para el ecosistema Loom.

Se distribuye bajo licencia Apache 2.0, soporta unicamente ingles y contiene solo el backbone de texto: los tensores de vision y MTP del repositorio original no estan incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mecanismo de loop (`inkling2_loop`) |
| Parametros totales | 26.070.390.272 (~26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (mezcla de Q8_0, NVFP4 con escalas F32, BF16 y F32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (734 tensores, ~16,4 GiB) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `inkling2_loop`, un transformer de tipo Mixture-of-Experts con tensores de control de bucle (loop controllers) que el autor del paquete ha renombrado a la nomenclatura de loom-fun. El reparto de cuantizacion es el siguiente: atencion, embeddings y salida seleccionados en Q8_0; expertos MoE de las capas 0 a 19 en NVFP4 con escalas F32 (las escalas son unos y las block scales portan la magnitud); expertos de las capas 20 a 23 en Q8_0; y normas, routers, controladores de bucle y queries en F32 o BF16. El modelo base derisked parte de atencion en BF16 y expertos en NVFP4/MXFP8, que se de-cuantizaron a BF16 GGUF antes de aplicar `llama-quantize` con un fichero de tipos de tensor al estilo Unsloth.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el numero de parametros activos por token ni la longitud de contexto nativa. El paquete incluye unicamente el backbone de texto: los tensores de vision y MTP del repositorio Hugging Face original quedan excluidos.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base, no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidad especial: arquitectura con bucle iterativo (`inkling2_loop`) y compatibilidad con decodificacion especulativa mediante drafters DFlash/DSpark del repositorio `unsloth/Inkling-2-Mini-GGUF` (fichero `dspark-Inkling-2-Mini-Q8_0.gguf`).
- Vision: no incluida en este paquete (tensores de vision excluidos).

## Casos de uso

- Inferencia local en Strix Halo: el paquete esta optimizado para `loom-serve` sobre AMD gfx1151 con `--pool_backing=fixed`, permitiendo ejecutar un MoE de ~26B parametros en memoria unificada con un unico fichero de 16,4 GiB.
- Servidor de chat en ingles para uso personal o de equipo pequeno: el modelo esta etiquetado como conversacional y puede servirse mediante el runtime Loom con el companion card `johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-loom`.
- Decodificacion especulativa acelerada: combinando este checkpoint con el drafter DSpark de `unsloth/Inkling-2-Mini-GGUF` se puede reducir la latencia por token en generacion autoregresiva.
- Experimentacion con arquitecturas MoE de bucle: util para investigadores que quieran evaluar el comportamiento de `inkling2_loop` sin necesidad de convertir manualmente los pesos desde BF16.
- Integracion en pipelines de generacion de texto en ingles: el formato GGUF y la licencia Apache 2.0 permiten su uso en aplicaciones comerciales con atribucion.
- Referencia de cuantizacion para otros modelos MoE: el mapa de tipos de tensor (Q8_0/NVFP4/BF16/F32) sirve como plantilla reproducible para cuantizar modelos similares con `llama-quantize`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~16,4 GiB para el fichero UD-Q4_K_XL, mas overhead del runtime y del contexto KV.
- GPU recomendadas: AMD Strix Halo con gfx1151 es el objetivo declarado; no se especifican GPUs NVIDIA.
- Cabe en GPU de consumo: si, en equipos con memoria unificada de al menos 24-32 GiB (Strix Halo); en GPUs discretas de 24 GiB el margen es ajustado.
- Opciones de despliegue: AMD Loom (`loom-serve`, `loom-fetch`) es la via soportada. Los builds estandar de llama.cpp y lemonade no cargan la arquitectura `inkling2_loop`; se requiere un fork que la reconozca.
- Latencia y throughput: no disponible. El autor menciona que el paquete esta pensado para ahorrar VRAM y acelerar el setup local, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF | ~26,07B | no disponible | Apache 2.0 | GGUF (UD-Q4_K_XL) | Solo texto, optimizado para Loom/Strix Halo |
| Blackfrost-AI/Inkling-2-Mini-Derisked | ~26,07B | no disponible | Apache 2.0 | BF16 + NVFP4/MXFP8 (HF) | Modelo base, incluye vision y MTP |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | HF | Modelo upstream |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | GGUF | Incluye drafter DSpark para decodificacion especulativa |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No incluye tensores de vision ni de MTP: cualquier caso de uso multimodal queda fuera del alcance de este paquete.
- La arquitectura `inkling2_loop` no es compatible con llama.cpp estandar ni con lemonade; el despliegue requiere Loom o un fork especifico.
- En hrx-loom 0.3.x debe omitirse `--parameter_mode=preload` (solo valido en 0.2) y conviene usar el modo por defecto o `file` en lugar de `direct` si aparecen errores de alineacion DMA de 512 bytes.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se remite a la model card del modelo base derisked.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor recomienda revisar las notas de seguridad y uso del modelo base.
- El modelo base se denomina "derisked", pero no se detalla en la informacion proporcionada que riesgos concretos se mitigaron.

## Enlaces

- Repositorio GGUF: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF
- Modelo base derisked: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Companion card Loom: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-loom
- Pack Loom de referencia: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- GGUF de Unsloth (drafter DSpark): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
