# aikexue170/rewrite3-27b-q8_0

## Resumen

`rewrite3-27b-q8_0` es la distribucción en cuantización Q8_0 (GGUF) de rewrite3-27B, un modelo de generación de texto en chino especializado en la reescritura de novelas web. Lo publica el usuario de Hugging Face `aikexue170` y deriva del modelo base `Qwen/Qwen3.8-27B`, con 27.320.697.856 parámetros en total y un repositorio de 29,0 GB.

El modelo aborda un problema muy concreto del sector editorial chino: convertir borradores con "sabor AIGC" (texto generado por IA con muletillas y relleno reconocibles) en prosa fluida, con estilo autoral y sin copia literal del original. Para ello combina un razonamiento de reescritura especializado, un discriminador externo de puntuación por frases (denominado JEVnovel) y una cabeza MTP (multi-token prediction) afinada para decodificación especulativa, lo que incrementa los tokens por segundo.

Su relevancia actual reside en que es una de las pocas variantes Q8_0 publicadas de la familia rewrite3: al ser el nivel GGUF más cercano a BF16 sin pérdida apreciable, permite desplegar el modelo con llama.cpp en equipos con 32 GB de VRAM o en configuraciones híbridas CPU/GPU, manteniendo la calidad de reescritura del modelo original. El propio autor no ha publicado métricas de la variante Q8_0 en la tabla comparativa, por lo que su rendimiento debe inferirse de las variantes FP8 e IQ4_XS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen/Qwen3.8-27B, con cabeza MTP adicional (bloque `blk.64.nextn.*`) para decodificación especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la documentación; el ejemplo de llama-server usa `-c 16384` |
| Tipos de cuantizacion | Q8_0 (este repositorio); la familia incluye BF16, FP8 W8A8, NVFP4 W4A4, IQ4_XS, Q4_K_M y Q3_K_M |
| Idiomas soportados | Chino (zh); el tag de idioma del Hub es únicamente `zh` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers, compressed-tensors como tags del Hub); repo de 29,0 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.8-27B, un transformer denso de 27.320.697.856 parámetros. Sobre esa base, la familia rewrite3 incorpora tres elementos diferenciales según la model card: un razonamiento de reescritura especializado para mejorar la generalización, un discriminador externo (JEVnovel, con un evaluador de 0,8B) que puntúa frase a frase la probabilidad de "texto de IA" con el objetivo de reducirla, y una cabeza MTP afinada para decodificación especulativa que eleva el rendimiento en tokens por segundo. La versión Q8_0 conserva la cabeza MTP embebida (`blk.64.nextn.*`), de modo que llama.cpp puede usar `--spec-type draft-mtp`.

No se dispone de información detallada en la documentación sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre si se aplicó RLHF o DPO. La model card indica únicamente que el sistema se apoya en un conjunto personalizado de prompts y en el evaluador JEVnovel como señal de recompensa o filtrado a nivel de frase, sin cuantificar el corpus. Tampoco se detallan innovaciones como atención lineal o decodificación especulativa más allá de la MTP.

## Capacidades

- Generación de texto largo en chino, orientada a prosa de novela web.
- Reescritura de borradores generados por IA para eliminar marcadores de "estilo IA" (muletillas, relleno, frases plantilla).
- Preservación del estilo autoral del escritor original y control de la fidelidad con respecto a la fuente.
- Capacidad de "desapego" (脱稿度) controlable: puede reformular más o menos agresivamente según la instrucción de longitud en el prompt.
- Restricción explícita de no copiar literalmente: la documentación fija un límite duro de 15 caracteres contiguos copiados.
- Decodificación especulativa vía MTP integrada en el GGUF, activable con `--spec-type draft-mtp`.
- Modo conversacional (tag `conversational`) y compatibilidad con endpoints.
- No se mencionan soporte de visión, audio, tool calling, function calling ni razonamiento matemático o de código. El uso principal es la reescritura estilística.

## Casos de uso

- Reescritura editorial de novelas web: el modelo recibe un capítulo generado por IA y devuelve una versión con estilo autoral, controlada por el evaluador JEVnovel, que se integra en el flujo de producción editorial para reducir el "sabor AIGC" antes de publicación.
- Pipeline de publicación de novelas en serie: con el backend `bei-leng/rewrite`, se expone un puerto de API de reescritura para que los autores envíen capítulos y reciban versiones pulidas de forma asíncrona.
- Integración con SillyTavern (Vesta): la model card documenta el soporte de conexión directa al cliente de chat para que los usuarios reescriban fragmentos de rol en tiempo real.
- Aplicación web de reescritura interactiva: el backend oficial incluye localización del cuerpo del texto (`locate`) y puntuación frase a frase (`JEVnovel`) listos para usar, lo que permite una interfaz de edición con vista previa y puntuación de calidad.
- Control de calidad automatizado de manuscritos: usando las puntuaciones JEV (0,08 como umbral limpio, 0,12 como límite normal, 0,2 hacia arriba como claramente "IA"), se pueden filtrar capítulos de producción antes de asignarlos a revisión humana.
- Gusto de estilo literario: generación de variantes estilísticas a partir de un mismo texto fuente para que un autor evalúe diferentes enfoques de un capítulo.
- Evaluación académica de detección de IA: el par modelo/evaluador JEVnovel puede servir como banco de pruebas para medir degradación de marcas de IA en prosa china, como se documenta en la comparativa de cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para la variante Q8_0. La model card incluye una comparativa interna (seis prompts, máquina común, KV cache en bf16) de otras cuantizaciones con el evaluador JEVnovel como métrica:

| Formato | JEV medio | Desapego | Copia máxima (car.) | Copia total | Longitud media | Muestras demasiado largas | Tiempo medio |
|---|---|---|---|---|---|---|---|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |
| Q8_0 (GGUF) | — | — | — | — | — | — | — |

La propia model card indica que BF16 y Q8_0 no se han evaluado todavía en ese conjunto de seis prompts, por lo que la fila de Q8_0 aparece vacía. La jerarquía de calidad declarada por el autor es FP8 > IQ4_XS > NVFP4; Q8_0 se describe como "casi sin pérdida" respecto a BF16, sin datos numéricos que lo confirmen.

## Requisitos de hardware

- VRAM estimada: 29,0 GB de pesos en Q8_0, más KV cache; con 16.384 tokens de contexto y KV en bf16 se añaden varios GB, por lo que hacen falta aproximadamente 32-40 GB de VRAM total para un despliegue cómodo.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, RTX A6000 48 GB; en consumer, dos RTX 4090 (24 GB cada una) con offload parcial o una RTX 5090 32 GB.
- No cabe en una GPU consumer de 16 GB (la propia model card sugiere IQ4_XS de 15,5 GB para esas tarjetas, o Q3_K_M de 13,7 GB). En una RTX 4090 de 24 GB no entra completo.
- Opciones de despliegue: llama.cpp (nightly b12374 o superior) con `llama-server -m rewrite3-27b-Q8_0.gguf -c 16384 --n-gpu-layers 99 --spec-type draft-mtp --spec-draft-n-max 3`; para vLLM se recomienda cambiar a las variantes BF16/FP8/NVFP4. Compatible con endpoints.
- Latencia y rendimiento: la model card no publica TPS para Q8_0; sí indica que IQ4_XS (41 s de media) es casi el doble de rápido que FP8 (71 s) en la misma máquina con KV bf16, lo que sugiere que Q8_0 estará en algún punto intermedio, pero no hay cifra confirmada.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos equivalentes de reescritura literaria en chino con los que comparar directamente. Se compara con las demás cuantizaciones de la misma familia rewrite3:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27b-q8_0 (este) | 27,3 B | No disponible; ejemplo a 16 384 | JEV no evaluado en la tabla del autor; equivalencia con BF16 no verificada | Apache 2.0 | Hugging Face (`aikexue170/rewrite3-27b-q8_0`) y ModelScope |
| rewrite3-27b-fp8 | 27,3 B | Igual que la familia | JEV 0,0966; desapego 0,844; 71 s | Apache 2.0 | HF `beileng/rewrite3-27b-fp8`; ModelScope |
| rewrite3-27b-iq4xs | 27,3 B | Igual que la familia | JEV 0,0982; desapego 0,767; 41 s | Apache 2.0 | HF `beileng/rewrite3-27b-iq4xs`; ModelScope |
| rewrite3-27b-bf16 | 27,3 B | Igual que la familia | No evaluado en la tabla; se describe como referencia de calidad | Apache 2.0 | HF `beileng/rewrite3-27b-bf16`; ModelScope |

Los repositorios de referencia de la familia aparecen en la model card bajo el usuario `beileng`; el presente repositorio cuelga de `aikexue170`, sin que la documentación aclare la relación entre ambas cuentas.

## Limitaciones y advertencias

- Idioma: el modelo está declarado únicamente para chino (`zh`). No hay evidencia de rendimiento en castellano ni en otros idiomas.
- Sesgos inherentes al base model Qwen3.8-27B y al corpus de novelas web chinas sobre el que se afinó; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: al ser un modelo de reescritura, puede "añadir material" (加料) no presente en la fuente; la model card reconoce que ocasionalmente se supera la longitud original y recomienda fijar la restricción de longitud en el prompt.
- Copia literal: aunque la restricción de 15 caracteres continuos copiados es una norma del proyecto, el evaluador reporta 25-31 caracteres de copia máxima en las variantes medidas, por lo que la norma no es absoluta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribución y el modelo base Qwen3.8-27B mantiene su propia licencia, que debe verificarse por separado.
- Caveat de producción: la variante Q8_0 **no ha sido evaluada** en la tabla comparativa del autor, por lo que las cifras de JEV y desapego no deben extrapolarse sin hacer una validación propia. Además, no debe usarse para aplicaciones fuera del chino o para tareas de código, matemáticas o tool calling, al no estar esas capacidades declaradas ni documentadas.
- El sistema depende del backend `bei-leng/rewrite` para obtener las métricas y el flujo completo de reescritura; sin él, el modelo por sí solo no expone el evaluador ni el preprocesado.
- El backend de la model card indica que cada versión del modelo usa un **prompt de sistema distinto**, y que configurarlo mal degrada la calidad de la reescritura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aikexue170/rewrite3-27b-q8_0
- Backend oficial: https://github.com/bei-leng/rewrite
- Variante BF16: https://huggingface.co/beileng/rewrite3-27b-bf16 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16)
- Variante Q8_0 (referencia): https://huggingface.co/beileng/rewrite3-27b-q8_0 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q8_0)
- Variante FP8 W8A8: https://huggingface.co/beileng/rewrite3-27b-fp8 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8)
- Variante NVFP4 W4A4: https://huggingface.co/beileng/rewrite3-27b-nvfp4 (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4)
- Variante IQ4_XS: https://huggingface.co/beileng/rewrite3-27b-iq4xs (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs)
- Variante Q4_K_M: https://huggingface.co/beileng/rewrite3-27b-q4km (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km)
- Variante Q3_K_M: https://huggingface.co/beileng/rewrite3-27b-q3km (ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
