# Animateus/gemma-3-1b-pt-fr-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-fr-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No es una release oficial de Google: es un derivado comunitario que aplica una modificacion sustancial al vocabulario del modelo original.

El cambio principal consiste en recortar la tabla de embeddings del tokenizador de 262.144 tokens a 94.992, conservando unicamente aquellos que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) en frances e ingles estadounidense. Esto reduce el tamano del archivo cuantizado a 0,80 GB (Q6_K) o 0,64 GB (Q5_K_M), frente a 1,01 GB de la version completa. El modelo esta pensado para las sugerencias de texto en dispositivo de TypeSeer.

Es relevante porque demuestra una tecnica practica de compresion de vocabulario para modelos pequenos en entornos con recursos muy limitados, aunque introduce una degradacion severa en idiomas distintos del frances y el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), checkpoint base sin ajuste de instrucciones |
| Parametros totales | 807.326.848 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (0,80 GB) y Q5_K_M (0,64 GB), ambas con importance matrix |
| Idiomas soportados | Frances e ingles estadounidense (vocabulario recortado para estos); otros idiomas funcionan degradados |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de aproximadamente 807 millones de parametros en su configuracion base (pre-entrenado, sin ajuste de instrucciones). Alrededor de un tercio de los parametros corresponde a la tabla de embeddings asociada al vocabulario de 262.144 tokens.

El proceso de derivacion realizado por Animateus y TypeSeer fue: conversion a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorte de la tabla `token_embd` y del tokenizador (eliminando entradas y merges, renumerando IDs y remapeando tokens especiales), y cuantizacion posterior a Q6_K y Q5_K_M con la misma importance matrix usada en `Animateus/gemma-3-1b-pt-GGUF`. Las capas y el resto de pesos no se modifican.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre tecnicas de RLHF o DPO, ya que se trata de un checkpoint base pre-entrenado.

## Capacidades

- Generacion y continuacion de texto en formato de prompt libre (modelo base, no instruccional).
- Sugerencia de texto y autocompletado en dispositivo, caso de uso principal declarado (TypeSeer).
- Buen rendimiento en frances e ingles estadounidense gracias al vocabulario conservado.
- Capacidad residual en otros idiomas mediante tokenizacion por subtokens o bytes, con calidad notablemente inferior.
- No soporta tool calling ni function calling de forma nativa (checkpoint base sin ajuste).
- No dispone de modo de razonamiento explicito ni capacidades multimodales en esta variante.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Autocompletado en dispositivo para editores de texto en frances e ingles: el modelo esta optimizado para continuar texto con prompts sin formato de chat, con un consumo de 256 MB de pico y 0,3 s de CPU en 120 pulsaciones segun las mediciones del autor.
- Sugerencias predictivas en teclados moviles o aplicaciones de escritura: el recorte de vocabulario reduce el tamano a 0,64-0,80 GB, viable en dispositivos con poca memoria.
- Prototipado de continuacion de texto en local con llama.cpp: se puede lanzar con `llama-cli -hf Animateus/gemma-3-1b-pt-fr-en-GGUF:Q5_K_M` para experimentar con generacion base.
- Evaluacion de tecnicas de compresion de vocabulario: util como referencia para investigadores que quieran medir el impacto del recorte en calidad frente al modelo completo.
- Generacion de texto en entornos con restricciones de almacenamiento (contenedores, firmware, demos web): el archivo Q5_K_M de 0,64 GB cabe en espacios muy reducidos.
- Filtrado o clasificacion simple de texto en frances e ingles: al ser un modelo base, puede usarse para scoring de continuaciones o perplejidad en tareas de seleccion.
- No es adecuado para tareas de instrucciones, agentes o tool calling sin un ajuste posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones propias de su prueba de continuacion de texto (longitud media, temperatura 0) comparando con el modelo completo `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| fr | si | 100,0% | 96,0% | 1,79 → 1,79 | 47,0% → 46,7% |
| en | si | 97,6% | 77,4% | 2,26 → 2,29 | 55,3% → 55,3% |
| pl | no | 0,0% | 12,8% | 1,27 → 0,29 | 35,9% → 10,1% |

Para Q5_K_M frente al modelo completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| fr | si | 100,0% | 70,6% | 1,79 → 1,78 | 47,0% → 46,7% |
| en | si | 97,6% | 60,2% | 2,26 → 2,26 | 55,3% → 54,9% |
| pl | no | 0,0% | 12,1% | 1,27 → 0,29 | 35,9% → 9,8% |

Mediciones de rendimiento en 120 pulsaciones: modelo completo 1,3 s (0,6 s de CPU, 337 MB de pico); recortado 1,1 s (0,3 s de CPU, 256 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,8 GB para Q6_K y 0,64 GB para Q5_K_M, mas el overhead de contexto.
- GPU recomendadas: no se especifican en la documentacion; por tamano, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 1 GB o mas de VRAM; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), con compatibilidad con endpoints del Hub; el autor documenta el uso via `llama-cli`.
- Latencia y throughput estimados: 1,1 s para 120 pulsaciones con 0,3 s de CPU y 256 MB de pico en la prueba de continuacion del autor (equipo no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-fr-en-GGUF | 807 M | No disponible | Degradado fuera de fr/en (ver tabla) | Gemma Terms | GGUF en HF |
| Animateus/gemma-3-1b-pt-GGUF | 807 M | No disponible | Referencia completa, 1,01 GB en Q6_K | Gemma Terms | GGUF en HF |
| google/gemma-3-1b-pt | 807 M | No disponible | Modelo original de Google | Gemma Terms | Pesos originales en HF |

La comparativa se limita al propio modelo base y a su version completa, ya que no se dispone de datos de benchmarks frente a otras familias (Llama, Qwen, Phi) en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada severamente el rendimiento en idiomas distintos del frances y el ingles estadounidense: en polaco, la tasa de primera palabra correcta cae del 35,9% al 10,1%.
- Es un checkpoint base (no instruction-tuned): no debe usarse con prompts en formato de chat ni para seguir instrucciones.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- La licencia Gemma Terms of Use impone restricciones de uso recogidas en la Gemma Prohibited Use Policy (Seccion 3.2); es obligatorio revisarlas antes de uso comercial.
- Riesgo de alucinacion propio de un modelo de 807 M parametros pre-entrenado y sin ajuste.
- La longitud de contexto no esta documentada en la informacion disponible.
- Los IDs de tokens estan renumerados y los tokens especiales remapeados: cualquier integracion que asuma el tokenizador original de Gemma 3 fallara.
- En Q5_K_M la coincidencia de sugerencia baja al 60-70% frente al modelo completo, aunque la metrica de caracteres ahorrados se mantiene practicamente igual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-fr-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
