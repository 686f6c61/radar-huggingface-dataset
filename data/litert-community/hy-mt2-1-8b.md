# litert-community/Hy-MT2-1.8B

## Resumen

Hy-MT2-1.8B es un modelo de traduccion multilingue desarrollado por Tencent, publicado originalmente en formato nativo bajo el identificador `tencent/Hy-MT2-1.8B`. La ficha que nos ocupa, `litert-community/Hy-MT2-1.8B`, es la conversion de ese modelo al formato LiteRT-LM (`.litertlm`) realizada por la comunidad LiteRT para ejecucion local en dispositivos (on-device / edge) con el runtime LiteRT-LM de Google.

El modelo es un transformer denso de la familia `hunyuan_v1_dense` con 2.040 millones de parametros, 32 capas, dimension oculta de 2048, 16 cabezas de consulta y 4 de clave/valor (GQA), head_dim 128 y vocabulario de 120.818 tokens con embeddings atados. Cubre 33 idiomas y esta afinado especificamente para seguir instrucciones de traduccion en lugar de mantener conversacion libre.

Su relevancia actual radica en que demuestra que se puede llevar un modelo de traduccion de 2B a moviles y portatiles mediante cuantizacion int8 dinamica en tiempo de exportacion (pesos de 1,83 GB), con velocidades medidas de 150,7 tokens/s en un Mac Studio M4 Max y 27,4 tokens/s en un Galaxy S26. La model card incluye ademas un aviso relevante sobre un fallo conocido en prompts largos en GPU y proporciona una variante corregida del fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`), 32 capas, hidden 2048, GQA (16 cabezas query / 4 KV) con QK-norm, head_dim 128, embeddings atados |
| Parametros totales | 2,04 B (2.040 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (segun la model card) |
| Tipos de cuantizacion | int8 dinamica en tiempo de exportacion (lineares y embedding); activaciones fp16 por defecto o fp32 |
| Idiomas soportados | 33: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), 1,83 GB por fichero |

Ficheros publicados:

| Fichero | Receta | Tamano |
|---|---|---|
| `Hy-MT2-1.8B_int8.litertlm` | int8 dinamica en exportacion (lineares + embedding) | 1,83 GB |
| `Hy-MT2-1.8B_int8_long_prompt_fix.litertlm` | mismos pesos que el anterior; recomendado para prompts de mas de aproximadamente 2.048 tokens en GPU | 1,83 GB |

## Arquitectura y entrenamiento

Hy-MT2-1.8B es un transformer denso de 32 capas con atencion por grupos de consultas (16 cabezas query, 4 cabezas key/value), head_dim de 128, normalizacion QK y embeddings atados con un vocabulario de 120.818 tokens. La model card solo describe la arquitectura y las cifras de parametros; no se especifican en la informacion disponible ni el volumen de tokens de entrenamiento ni la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion principal de esta ficha comunitaria no reside en el entrenamiento del modelo, sino en su exportacion a LiteRT-LM para inferencia en dispositivo con cuantizacion int8 dinamica aplicada en tiempo de exportacion. La version del 6 de octubre de 2026 incluye una reescritura del grafo de prefill/decode para GPU: las dos escrituras `DYNAMIC_UPDATE_SLICE` de KV-cache por capa se consolidan en una unica `odml.cache_update` (STABLEHLO_COMPOSITE), los productos de atencion `BATCH_MATMUL(adjY)` pasan a `odml.runtime_bmm`, se anade una entrada de firma `param_tensor` de tipo INT32[1,1,1,7] que el runtime rellena con inicio y fin, y se incorpora una firma `prefill_16` (copia de `prefill_128` que comparte todos los buffers de pesos). Segun la model card, estos cambios no alteran las respuestas: en GPU sobre Mac las respuestas resultaron identicas byte a byte entre versiones.

## Capacidades

- Traduccion multilingue entre 33 idiomas, incluyendo chino, ingles, espanol, frances, portugues, aleman, japones, coreano, arabe, ruso, hindi, turco y un largo etcetera de idiomas de distintos alfabetos y familias.
- Seguimiento de instrucciones de traduccion: admite instrucciones en el prompt, texto de contexto y listas de terminos dados (glosarios) que deben respetarse en la traduccion.
- Modelo de traduccion, no de chat: la instruccion y el texto a traducir se envian en un unico mensaje y cada texto requiere una conversacion nueva.
- Ejecucion en dispositivo (edge) mediante el runtime LiteRT-LM, con delegacion de operaciones a GPU (1518 operaciones delegadas segun las mediciones de la model card) o ejecucion en CPU.
- Inferencia web: la model card enlaza una demo de chat LiteRT-LM que carga el fichero int8 y lo ejecuta con WebGPU.
- No se documentan capacidades de razonamiento general, generacion de codigo, uso de herramientas (tool calling), vision, audio ni agentes multi-paso; el pipeline declarado es `translation`.

## Casos de uso

- Traduccion offline en movil: el modelo cabe en un telefono con una huella de 1,83 GB y ofrece 27,4 tokens/s en decode sobre GPU (Galaxy S26) y 14,4 tokens/s en CPU, lo que permite subtitular o traducir textos sin conexion y sin salida de datos del dispositivo.
- Localizacion de productos e interfaces en 33 idiomas: con soporte para instrucciones de traduccion y glosarios, se pueden mantener terminos de marca y cadenas de interfaz consistentes entre idiomas dentro de un pipeline de localizacion.
- Traduccion con terminologia controlada: la capacidad de recibir una lista de terminos en el prompt permite forzar traducciones especificas de terminologia tecnica o legal, un requisito habitual en documentacion regulatoria.
- Procesamiento por lotes en portatiles sin GPU dedicada: las cifras medidas en Mac Studio M4 Max (prefill 2.332 tokens/s, decode 150,7 tokens/s, TTFT de 31 ms con prefill de 16 tokens) lo hacen apto para traducir volumenes medios de texto en equipos de escritorio.
- Traduccion en navegadores mediante WebGPU: la demo oficial de LiteRT-LM permite ejecutar el modelo cliente-side, util para herramientas web de traduccion sin backend ni coste de servidor.
- Traduccion en dispositivos industriales o embebidos: la ejecucion sobre Raspberry Pi 5 tambien esta documentada en la model card (aunque las cifras corresponden al fichero anterior), lo que abre el uso en kioscos, terminales o equipos con conectividad limitada.
- Preprocesado multilingue en pipelines RAG o de analisis de datos cuando no se necesita un LLM general: un traductor pequeno y rapido puede normalizar contenidos a un idioma comun antes de pasarlos a otro modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, FLORES, WMT, etc.) en la informacion disponible. La model card si incluye mediciones de rendimiento en dispositivo y una evaluacion cualitativa:

| Plataforma | Modo | Prefill (tok/s) | Decode (tok/s) | TTFT | Notas |
|---|---|---|---|---|---|
| Mac Studio M4 Max (fichero nuevo) | GPU, fp16 | 2.332 | 150,7 | 31 ms (prefill 16 tokens) | 1.518 operaciones delegadas; 6/8 respuestas finales correctas |
| Mac Studio M4 Max (fichero anterior) | GPU, fp16 | 2.014 | 103,5 | 76 ms (prefill 16 tokens) | 6/8 respuestas finales correctas |
| Galaxy S26 | GPU | 579 | 27,4 | 1,80 s | 1.518 operaciones delegadas |
| Galaxy S26 | CPU | 237 | 14,4 | 4,43 s | — |

Prueba cualitativa de prompts largos (Mac Studio M4 Max, LiteRT-LM 0.21.0, 2026-12-24): con 9 prompts de entre 2.300 y 3.500 tokens, la variante `long_prompt_fix` devolvio intactos el numero de 48 digitos y el de 12 digitos en las 9 pruebas, mientras que `Hy-MT2-1.8B_int8.litertlm` no acerto el numero de 48 digitos en ninguna y el de 12 en una. En 9 textos largos (2.300-2.500 tokens, demasiado largos para traducirse completos dentro del contexto de 4.096 tokens), la variante corregida mostro incoherencias en el nombre de una persona en 4 de los 302 parrafos terminados por ambos ficheros, frente a 23 con la variante original.

## Requisitos de hardware

- VRAM/espacio de almacenamiento para inferencia: cada fichero `.litertlm` ocupa 1,83 GB en int8. El repo completo pesa 9,1 GB (incluye ambos ficheros y otros artefactos).
- GPU de escritorio y workstation: Mac Studio M4 Max es la referencia medida (GPU, 150,7 tokens/s en decode). No hay cifras publicadas para A100, H100 o RTX 4090.
- GPU de movil: Galaxy S26 con delegacion completa de 1.518 operaciones y 27,4 tokens/s en decode.
- CPU: Galaxy S26 en CPU alcanza 14,4 tokens/s en decode; tambien hay mediciones en Raspberry Pi 5 con el fichero anterior (sin cifras en la informacion disponible).
- Cabe en GPU consumer y en telefonos: si, con 1,83 GB de pesos en int8; las cifras reales medidas son moviles de gama alta y Mac con M4 Max.
- Opciones de despliegue: runtime LiteRT-LM (`.litertlm`), demo web con WebGPU, y conversiones derivadas del modelo base `tencent/Hy-MT2-1.8B` si se opta por el formato nativo.
- Latencia y throughput: TTFT de 31 ms a 76 ms en Mac (prefill de 16 tokens) y 1,80 s en Galaxy S26 con GPU; prefill de 2.332 tokens/s en Mac GPU.
- Nota: la model card advierte de que en Mac CPU sin cache de pesos el fichero nuevo tarda mas en cargar y usa mas memoria que el anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Ejecucion en dispositivo | Benchmarks publicados en la ficha |
|---|---|---|---|---|---|---|
| Hy-MT2-1.8B (LiteRT-LM, esta ficha) | 2,04 B densos | 4.096 | 33 | Apache-2.0 | Si (LiteRT-LM, WebGPU, Android) | No disponibles |
| tencent/Hy-MT2-1.8B (original) | 2,04 B densos | No disponible | 33 | Apache-2.0 | Requiere conversion | No disponibles en esta informacion |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos sobre traductores comparables (NLLB, MADLAD, Tower, SeamlessM4T u otros) que permitan una comparativa numerica rigurosa; unicamente se confirma que el modelo base y esta conversion comparten arquitectura y licencia.

## Limitaciones y advertencias

- Fallo conocido en GPU con prompts largos: `Hy-MT2-1.8B_int8.litertlm` puede alterar nombres y numeros largos, sin lanzar error, cuando el prompt (instruccion, texto de fondo, terminos y texto a traducir) supera aproximadamente 2.048 tokens. Para esos casos hay que usar `Hy-MT2-1.8B_int8_long_prompt_fix.litertlm`.
- Incluso la variante corregida mostro incoherencias en nombres propios en 4 de 302 parrafos con textos de 2.300 a 2.500 tokens; la coherencia de entidades en textos largos no es perfecta.
- Contexto limitado a 4.096 tokens: los textos largos no pueden traducirse completos en una sola pasada y requieren troceado.
- No es un modelo de chat: un segundo mensaje en la misma conversacion falla; cada texto requiere una conversacion nueva y la instruccion y el texto deben ir en un unico mensaje.
- Riesgo de alucinacion y de errores en cifras y nombres propios, documentado explicitamente por el autor en el aviso de la model card.
- Las mediciones de rendimiento corresponden a plataformas concretas (Galaxy S26, Mac Studio M4 Max, Raspberry Pi 5) y a versiones concretas del runtime (LiteRT-LM 0.17.1, 0.21.0, prebuilt-adac974b); no hay garantia de extrapolacion a otros hardware o versiones.
- No se han publicado benchmarks academicos; la idoneidad frente a otras opciones debe validarse con una evaluacion propia en el dominio objetivo.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene verificar los terminos del modelo base `tencent/Hy-MT2-1.8B` y del runtime LiteRT-LM antes de distribuir productos.
- Las dos entradas de la tabla de ficheros tienen el mismo tamano (1,83 GB) pero distinto sha256; hay que fijar el hash en despliegue reproducible. El fichero actual (2026-10-06) tiene sha256 `275ff52bf04c4d577e1bf48733daa77d873d78b0637841574d7a10e1560a011a` y 1.827.026.224 bytes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Hy-MT2-1.8B
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Hy-MT2-1.8B
- Ficha de compatibilidad en dispositivo (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/hy-mt2-1.8b-int8/CARD.md
