# litert-community/Hy-MT2-1.8B

## Resumen
Hy-MT2-1.8B es un modelo de traduccion automatica multilingue desarrollado por Tencent, distribuido como base `tencent/Hy-MT2-1.8B` y convertido aqui por la comunidad `litert-community` al formato LiteRT-LM (`.litertlm`) para inferencia on-device con el runtime LiteRT-LM de Google. Cubre 33 idiomas y esta afinado para seguir instrucciones de traduccion en lugar de mantener conversacion, por lo que su uso previsto es traducir un texto con una instruccion concreta en un unico turno.

Arquitectonicamente es un transformer denso de la familia `hunyuan_v1_dense`: 32 capas, dimension oculta 2048, 16 cabezas de consulta y 4 de clave/valor (GQA) con QK-norm, `head_dim` 128, vocabulario de 120.818 tokens y embeddings atados, con 2,04.000 millones de parametros totales. La version publicada en este repositorio aplica cuantizacion int8 dinamica en el momento de la exportacion (capas lineales y embedding), reduciendo los pesos a un fichero de 1,83 GB.

Su relevancia ahora es que lleva un modelo de traduccion de calidad a dispositivos con recursos limitados (telefonos, portatiles, CPUs) sin depender de servidores, con licencia Apache 2.0 y dos variantes de fichero: una generica y otra con correccion para prompts largos en GPU. La model card documenta metricas reales de velocidad en Galaxy S26 (GPU: 27,4 tok/s de decodificacion, 579 tok/s de prefill, TTFT de 1,80 s) y Mac Studio M4 Max (GPU: 150,7 tok/s de decodificacion, 2.332 tok/s de prefill, TTFT de 116 ms).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`): 32 capas, hidden 2048, 16 query / 4 KV heads (GQA) con QK-norm, `head_dim` 128, embeddings atados |
| Parametros totales | 2,04.000 millones (2,04 B segun la model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (mencionado en la model card) |
| Tipos de cuantizacion | int8 dinamica en exportacion (capas lineales + embedding); en este repositorio solo se publican ficheros `.litertlm` int8 |
| Idiomas soportados | 33: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base en Hugging Face es `tencent/Hy-MT2-1.8B` |

Ficheros disponibles en el repositorio:

| Fichero | Receta | Tamano |
|---|---|---|
| `Hy-MT2-1.8B_int8.litertlm` | int8 dinamica en exportacion; GPU de telefono, prompts de hasta 2.048 tokens, o CPU | 1,83 GB |
| `Hy-MT2-1.8B_int8_long_prompt_fix.litertlm` | mismos pesos, tokenizador y plantilla de chat; recomendado en GPU de Mac con prompts largos | 1,83 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer denso `hunyuan_v1_dense` de 2,04 B de parametros con 32 capas, hidden size 2048, atencion GQA (16 cabezas de consulta, 4 de clave/valor), QK-norm y `head_dim` 128. El vocabulario tiene 120.818 tokens y los embeddings estan atados a la capa de salida. La model card lo describe como un modelo de traduccion "fast-thinking": esta afinado para seguir instrucciones de traduccion, no para conversacion general, y recomienda iniciar un chat nuevo por cada traduccion.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Si se documenta la conversion a LiteRT-LM: los pesos se exportan con cuantizacion int8 dinamica en lineales y embedding, y el 2026-10-06 se aplico una reescritura del grafo GPU (`--apply_gpu_composites`) que sustituye las dos escrituras `DYNAMIC_UPDATE_SLICE` de cache KV por capa por un `STABLEHLO_COMPOSITE odml.cache_update`, convierte los productos de atencion `BATCH_MATMUL(adjY)` en `odml.runtime_bmm`, anade una entrada de firma `param_tensor` INT32[1,1,1,7] y una firma de prefill de 16 tokens (`prefill_16`) reutilizando los mismos buffers de pesos. Todos los demas bytes del bundle son identicos al fichero anterior.

La diferencia entre las dos variantes reside en el manejo de prompts largos en GPU: con el fichero generico, en pruebas sobre Mac Studio M4 Max con LiteRT-LM 0.21.0, un numero de 48 digitos no se conservo en ninguna de 9 pruebas de aproximadamente 2.300 a 3.500 tokens, y un numero de 12 digitos se conservo en 1 de 9; con `Hy-MT2-1.8B_int8_long_prompt_fix.litertlm` ambos numeros se conservaron sin cambios en 9 de 9. En nueve textos largos de 2.300 a 2.500 tokens, el fichero corregido escribio un nombre de persona de dos formas distintas en 4 de 302 parrafos, frente a 23 con el generico.

## Capacidades
- Traduccion automatica multilingue en 33 idiomas, incluidos chino, ingles, espanol, frances, portugues, japones, coreano, arabe, tailandes, vietnamita, hindi, urdu, bengali, tamil, persa, hebreo, ucraniano, tibetano, kazajo, mongol y uigur.
- Seguimiento de instrucciones de traduccion con contexto y listas de terminos dados (glosarios) en el prompt.
- Procesamiento de un unico turno con instruccion y texto en el mismo mensaje; inicia un chat nuevo por cada traduccion.
- Preservacion de numeros largos y nombres en prompts de hasta aproximadamente 2.048 tokens con el fichero generico, y con correccion documentada hasta 3.500 tokens con la variante `long_prompt_fix` en GPU.
- Ejecucion on-device via LiteRT-LM en GPU y CPU de telefono y ordenador, y demo web con WebGPU.
- Sin soporte documentado de tool calling, function calling, agentes, vision ni audio.
- No es un modelo de chat: un segundo mensaje en el mismo chat falla segun la model card.

## Casos de uso
- Traduccion en el telefono sin conexion: app movil que traduce textos de hasta 2.048 tokens usando `Hy-MT2-1.8B_int8.litertlm` en la GPU del dispositivo (27,4 tok/s de decodificacion y TTFT de 1,80 s en Galaxy S26), sin enviar datos a servidores.
- Traduccion de documentos tecnicos con glosario: el modelo sigue instrucciones que incluyen una lista de terminos obligatorios, lo que permite mantener terminologia coherente en manuales y fichas de producto.
- Traduccion asistida en portatiles: ejecucion en la GPU de un Mac con LiteRT-LM 0.21.0 (150,7 tok/s en M4 Max) para traducir articulos o correos en lote, empleando la variante `long_prompt_fix` cuando el prompt supere 2.048 tokens.
- Localizacion de interfaz y cadenas cortas: traduccion de tuits, mensajes de UI o notificaciones en 33 idiomas dentro de una app movil, con una llamada por texto.
- Traduccion en entornos con CPU: despliegue en dispositivos sin GPU (14,4 tok/s y TTFT de 4,43 s en Galaxy S26 con CPU), adecuado para traducir fragmentos breves en segundo plano.
- Procesamiento de correspondencia multilingue con datos sensibles: traduccion local de identificadores, numeros de referencia o datos personales sin salida a la red; la variante `long_prompt_fix` conserva numeros de 48 y 12 digitos sin cambios en pruebas de 2.300 a 3.500 tokens.
- Demo y evaluacion rapida: uso del chat web de LiteRT-LM con WebGPU para probar traducciones en navegador con una descarga de 1,83 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (BLEU, COMET, MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si documenta mediciones de rendimiento en dispositivo:

| Dispositivo | Runtime y hardware | Decode (tok/s) | Prefill (tok/s) | TTFT | Notas |
|---|---|---:|---:|---:|---|
| Galaxy S26 | LiteRT-LM prebuilt 2026-09-18, GPU | 27,4 | 579 | 1,80 s | 1.518 ops delegadas (2026-10-05) |
| Mac Studio M4 Max | LiteRT-LM 0.17.1, GPU | 150,7 | 2.332 | 116 ms | 1.518 ops delegadas (2026-10-05) |
| Galaxy S26 | LiteRT-LM prebuilt 2026-09-18, CPU | 14,4 | 237 | 4,43 s | (2026-10-05) |

Pruebas de robustez en prompts largos (Mac Studio M4 Max, LiteRT-LM 0.21.0, 2026-12-24; no ejecutadas en telefono, sin medir velocidad):

| Prueba | `_int8.litertlm` | `_int8_long_prompt_fix.litertlm` |
|---|---:|---:|
| Numero de 48 digitos conservado (9 prompts de 2.300 a 3.500 tokens) | 0/9 | 9/9 |
| Numero de 12 digitos conservado (9 prompts de 2.300 a 3.500 tokens) | 1/9 | 9/9 |
| Nombre de persona escrito de dos formas en un parrafo (9 textos de 2.300 a 2.500 tokens) | 23 de 302 parrafos | 4 de 302 parrafos |

Verificacion de equivalencia tras la reescritura del grafo GPU del 2026-10-06: respuestas identicas byte a byte entre ficheros con activaciones fp32 y fp16 (8/8 preguntas y 9/9 prompts en GPU de Mac; 9/9 prompts en CPU), y `prefill_16` da salida identica bit a bit a `prefill_128` en 2 de 2 casos. El nuevo fichero ocupa 1.827.026.224 bytes (sha256 `275ff52bf04c4d577e1bf48733daa77d873d78b0637841574d7a10e1560a011a`) frente a 1.815.622.960 bytes del anterior (sha256 `529e6d378df5869d89a5a08717c06604105a32d8a4dab4800175d6baabc4da50`). En CPU de Mac sin cache de pesos, el fichero nuevo tarda mas en cargar y usa mas memoria.

## Requisitos de hardware
- VRAM o memoria necesaria: los ficheros int8 pesan 1,83 GB (1.827.026.224 bytes en la revision del 2026-10-06); la memoria total en ejecucion sera mayor por la cache KV y las activaciones, aunque la model card no da una cifra exacta.
- GPU recomendadas: cualquier GPU movil o de sobremesa soportada por LiteRT-LM. Se documentan Galaxy S26 (GPU y CPU) y Mac Studio con M4 Max (GPU y CPU).
- Cabe en GPU de consumo: si, al tratarse de un fichero de 1,83 GB compatible con telefono; la model card no lista tarjetas concretas como RTX 4090.
- Opciones de despliegue: runtime LiteRT-LM (binario prebuilt o version 0.21.0 para GPU de Mac), demo web de LiteRT-LM con WebGPU, y el modelo base `tencent/Hy-MT2-1.8B` para otros runtimes no detallados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput documentados: Galaxy S26 GPU 27,4 tok/s decode, 579 tok/s prefill, TTFT 1,80 s; Galaxy S26 CPU 14,4 tok/s decode, 237 tok/s prefill, TTFT 4,43 s; Mac Studio M4 Max GPU 150,7 tok/s decode, 2.332 tok/s prefill, TTFT 116 ms. No se midio velocidad en las pruebas de prompts largos.
- Caveat de hardware: en CPU de Mac sin cache de pesos, la revision con reescritura del grafo GPU tarda mas en cargar y consume mas memoria.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables (mismo tamano o misma tarea) en la informacion disponible; no hay cifras de calidad que permitan comparar con alternativas de traduccion multilingue.

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy-MT2-1.8B (`litert-community/Hy-MT2-1.8B`) | 2,04 B (denso) | 4.096 | `.litertlm` int8, 1,83 GB | Apache 2.0 | 27,4 tok/s en Galaxy S26 GPU; 150,7 tok/s en M4 Max GPU | Hugging Face, demo web |
| `tencent/Hy-MT2-1.8B` (modelo base) | 2,04 B (denso) | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo de chat: la model card indica que un segundo mensaje en el mismo chat falla; debe iniciarse un chat nuevo por cada traduccion.
- El fichero `Hy-MT2-1.8B_int8.litertlm` puede alterar nombres y numeros largos sin dar error en GPU cuando el prompt (instruccion, contexto o terminos y texto a traducir) supera aproximadamente 2.048 tokens. Para prompts mas largos debe usarse `Hy-MT2-1.8B_int8_long_prompt_fix.litertlm`.
- Incluso con la variante corregida se observaron inconsistencias en nombres propios: 4 de 302 parrafos con un nombre escrito de dos formas, frente a 23 con el fichero generico.
- El contexto maximo es de 4.096 tokens; textos de 2.300 a 2.500 tokens ya no pueden traducirse completos dentro de esa ventana.
- La model card no documenta sesgos, tasas de alucinacion ni calidad por par de idiomas; el riesgo de error en numeros y nombres esta evidenciado en las pruebas citadas.
- La variante `long_prompt_fix` se probo solo en Mac Studio M4 Max con LiteRT-LM 0.21.0; los resultados en telefono no estan verificados.
- En CPU de Mac sin cache de pesos, la revision nueva carga mas despacio y usa mas memoria.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos correspondientes; el repositorio no anade restricciones documentadas adicionales.
- El fichero y algunos resultados de prueba son recientes (diciembre de 2026) y las cifras de velocidad corresponden a versiones concretas de LiteRT-LM (0.17.1 y binario prebuilt de 2026-09-18), por lo que pueden variar entre versiones.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/Hy-MT2-1.8B
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Demo web de LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Hy-MT2-1.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro de pruebas edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/hy-mt2-1.8b-int8/CARD.md
- Fichero `Hy-MT2-1.8B_int8_long_prompt_fix.litertlm`: https://huggingface.co/litert-community/Hy-MT2-1.8B/blob/main/Hy-MT2-1.8B_int8_long_prompt_fix.litertlm
- Fichero `Hy-MT2-1.8B_int8.litertlm`: https://huggingface.co/litert-community/Hy-MT2-1.8B/blob/main/Hy-MT2-1.8B_int8.litertlm
