# kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF

## Resumen

Qwen3.8-Flash-Next-MTP-Heads-GGUF es un artefacto de investigación publicado por el usuario kingjones777 que contiene las cabezas de predicción multi-token (MTP) del modelo Qwen/Qwen3.8-Flash-Next, extraídas, convertidas a GGUF y cuantizadas en varios niveles de precisión. No es un modelo autónomo: se trata de un bloque auxiliar de speculative decoding que se consume mediante `--spec-type draft-mtp -md …` en forks de llama.cpp (concretamente ROCmFPX) para acelerar la generación ofreciendo borradores que el modelo principal verifica. El autor lo distribuye porque el convertidor anterior descartaba este bloque y la comunidad lo había solicitado.

La relevancia de este repositorio es doble. Por un lado, documenta una brecha real: todos los números de velocidad publicados en las fichas de Flash-Next son sin MTP, y en la familia Qwen3.8 el beneficio puede ser sustancial (2,03–2,46× medidos en Qwen3.8-27B sobre ROCm en cargas de razonamiento). Por otro lado, el autor advierte de forma explícita de que **ninguno de los archivos carga**: todos fallan con `missing tensor 'blk.0.hc_attn_norm.weight'` en cada build público conocido, incluido su propio fork. Es, en palabras del autor, un artefacto de investigación y no una release.

El repositorio ocupa 22,4 GB e incluye seis archivos GGUF de la cabeza MTP (BF16, Q8_0, Q6_K, Q4_K_M y dos variantes ROCmFP4), parches para ROCmFPX y mediciones de rendimiento sobre gfx1151 (AMD Strix Halo) con ROCm 7.2.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de predicción multi-token (MTP) extraídas del bloque MTP de Qwen3.8-Flash-Next, en formato GGUF; la arquitectura interna del bloque no se detalla más allá de los tensores de draft head, input embedding y output head |
| Parametros totales | No disponible (el recuento de parámetros del hub es no verificado y el autor advierte de no inferir tamaño de los pesos a partir de él) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada para la cabeza; el autor recomienda mantener `draft-mtp` en ≤32K de contexto y solo lo ha probado a contexto corto (`-c 2048`) |
| Tipos de cuantizacion | BF16 (16,01 bits/parámetro), Q8_0 (8,51 bits), Q6_K mixto 6/8 bits (~7 bits), Q4_K_M mixto 4/6/8 bits (5,72 bits), ROCmFP4 (variantes FAST y STRIX con Q6_K) |
| Idiomas soportados | No disponibles |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el hub) |
| Formato de pesos | GGUF (ftype 32 BF16, 7 Q8_0, 18 Q6_K, 15 Q4_K_M, 103 y 105 ROCmFP4) |

Desglose de archivos:

| Archivo | Cuantización | Bytes por peso (media) | Tamaño |
|---|---|---:|---:|
| `mtp-Qwen3.8-Flash-Next-BF16.gguf` | 16 bits | 16,01 | 7,24 GiB (7.770.801.344 B) |
| `mtp-Qwen3.8-Flash-Next-Q8_0.gguf` | 8 bits | 8,51 | 3,85 GiB (4.135.934.112 B) |
| `mtp-Qwen3.8-Flash-Next-Q6_K.gguf` | mixto 6 y 8 bits | ~7 | 3,17 GiB (3.404.798.752 B) |
| `mtp-Qwen3.8-Flash-Next-Q4_K_M.gguf` | mixto 4, 6 y 8 bits | 5,72 | 2,59 GiB (2.786.245.792 B) |
| `mtp-Qwen3.8-Flash-Next-Q4_0_ROCMFP4_FAST.gguf` | ROCmFP4 | no disponible | 1,94 GiB (2.083.139.232 B) |
| `mtp-Qwen3.8-Flash-Next-Q4_0_ROCMFP4_STRIX.gguf` | ROCmFP4 / Q6_K | no disponible | 2,11 GiB (2.266.977.952 B) |

El BF16 es el archivo maestro, el único que `gguf-py` de serie puede reescribir. Las dos variantes ROCmFP4 corresponden a los niveles FAST y STRIX del modelo principal.

## Arquitectura y entrenamiento

El repositorio no entrena nada: extrae el bloque de predicción multi-token que incluye el modelo base Qwen/Qwen3.8-Flash-Next y lo convierte a GGUF. Dentro de cada archivo se almacenan tres componentes: la draft head integrada, el input embedding y el output head, con precisiones distintas según el archivo (por ejemplo, en Q4_K_M la draft head integrada y el input embedding van en Q4_K, otro tramo de draft head en Q8_0 y el output head en Q6_K).

El mecanismo de funcionamiento es el de speculative decoding con draft MTP: la cabeza propone tokens candidatos y el modelo principal verifica cada uno, de modo que la salida final no cambia. Para hacerlo operativo se incluye `qwen4exp-mtp-graph.patch`, que debe aplicarse al fork `kingjones30/ROCmFPX` y recompilarse; existe también `qwen4exp-mtp-graph-d3ca537.patch` para la ruta de compilación sobre `charlie12345/ROCmFPX` en el commit `d3ca537` más el parche de arquitectura. La actualización del 17 de septiembre de 2026 añadió los hunks de `models.h` y `llama-model.cpp` necesarios al parche principal.

El fallo de carga conocido se resume en un tensor ausente: `llama_model_load: error loading model: missing tensor 'blk.0.hc_attn_norm.weight'`. El autor indica que las cabezas parecen completas y que la brecha restante es lo bastante concreta como para que otro desarrollador la cierre, pero no hay ejecución funcional hoy.

## Capacidades

- Generación de borradores de tokens para speculative decoding en el modelo base Qwen/Qwen3.8-Flash-Next, con verificación posterior por parte del modelo principal (la salida no se altera).
- Compatibilidad con decodificación especulativa de tipo `draft-mtp` en forks de llama.cpp orientados a ROCm (`--spec-type draft-mtp -md …`).
- Parámetro `--spec-draft-n-max` para controlar cuántos borradores se proponen por paso; el autor recomienda `1` frente a `4`.
- Aceleración medida en cargas de razonamiento, salida JSON, código y resumen de documentos largos, con tasas de aceptación de 0,945 en razonamiento con `n-max 1`.
- No es un modelo conversacional por sí mismo: no genera respuestas completas sin el modelo principal y no tiene capacidades propias de visión, audio o tool calling documentadas.
- No disponible: soporte multilingüe, modo pensamiento propio, capacidad de agentes o multi-step reasoning independiente.

## Casos de uso

- Aceleración de inferencia local en AMD Strix Halo (gfx1151): aplicar el parche a ROCmFPX, recompilar y usar `mtp-Qwen3.8-Flash-Next-Q8_0.gguf` con `--spec-type draft-mtp` para reducir la latencia de generación en el modelo principal; utilizable solo cuando el fallo de carga del tensor `hc_attn_norm` esté resuelto.
- Servicio de razonamiento con respuestas cortas: en el escenario de razonamiento medido, `n-max 1` pasa de 23,91 a 31,94 tok/s (+34 %) con aceptación de 0,945, lo que lo hace adecuado para asistentes de razonamiento con salidas predecibles.
- Generación de JSON estructurado en pipelines de extracción de datos: el perfil JSON con `n-max 1` rinde 27,24 tok/s frente a 23,99 sin borrador (+14 %, aceptación 0,758), útil en servicios que devuelven esquemas fijos.
- Generación de código asistida en el editor: con `n-max 1` el perfil de código mejora un 11 % (26,80 frente a 24,09 tok/s, aceptación 0,711), siempre que se evite `n-max 4`, que pierde un 10 % en esta carga.
- Resumen de documentos largos en local: el único escenario donde `n-max 1` apenas mejora (+1 %, 24,14 frente a 23,80 tok/s, aceptación 0,641); sirve para evaluar el compromiso coste/beneficio del borrador MTP en cargas de baja previsibilidad.
- Investigación y reproducción de resultados: el repositorio incluye todo lo necesario (archivos GGUF, parches, tabla de mediciones y rutas de compilación) para que terceros completen la integración del tensor faltante y reproduzcan los números del autor.
- Evaluación de cuantizaciones de la cabeza MTP: comparar Q4_K_M, Q6_K, Q8_0 y BF16 (de 2,59 a 7,24 GiB) para estudiar el impacto de la precisión del borrador en la tasa de aceptación, una vez que la carga sea funcional.

## Benchmarks y rendimiento

Mediciones del autor (mediana de 3 por celda, un solo binario, greedy, `cache_prompt:false`, 256 tokens generados, `-c 2048`, cabeza Q8_0, pesos principales STRIX_LEAN-imatrix sin censura, gfx1151 con ROCm 7.2.4, 17 de septiembre de 2026) en tok/s:

| Carga | Sin borrador | `--spec-draft-n-max 4` | `--spec-draft-n-max 1` |
|---|---:|---:|---:|
| Razonamiento | 23,91 | 30,94 (+29 %, acept. 0,680) | 31,94 (+34 %, acept. 0,945) |
| Salida JSON | 23,99 | 28,31 (+18 %, acept. 0,597) | 27,24 (+14 %, acept. 0,758) |
| Código | 24,09 | 21,56 (−10 %, acept. 0,422) | 26,80 (+11 %, acept. 0,711) |
| Resumen de documento largo | 23,80 | 20,36 (−14 %, acept. 0,352) | 24,14 (+1 %, acept. 0,641) |

Otras cifras reportadas: 31,80 tok/s frente a 24,9 tok/s sin borrador (+27,7 %, aceptación 0,94) en una segunda compilación Flash-Next Uncensored FAST a contexto corto con calentamiento de 160 tokens. En Qwen3.8-27B con ROCm, MTP alcanzó 2,03–2,46× en cargas de razonamiento (13,46 → 33,06 tok/s). No se han publicado benchmarks de la cabeza MTP sobre benchmarks estándar (MMLU, HumanEval, GSM8K): la tabla anterior mide velocidad, no calidad.

## Requisitos de hardware

- VRAM: la cabeza MTPañade de 2,27 GB (ROCmFP4 STRIX) a 7,76 GB (BF16) sobre el modelo principal. Con Q8_0 son 4,12 GB adicionales.
- Los archivos están orientados a AMD gfx1151 (Strix Halo con memoria unificada) y a libcalls ROCmFP4 de los forks ROCmFPX; las dos variantes ROCmFP4 casan con los niveles FAST y STRIX del modelo principal.
- GPUs NVIDIA y CUDA: no disponible; el autor solo ha probado sobre ROCm.
- Consumer GPU: no disponible para GPU de consumo estándar; el entorno validado es Strix Halo (gfx1151) con ROCm 7.2.4.
- 隹 Despliegue: forks de llama.cpp (`kingjones30/ROCmFPX` o `charlie12345/ROCmFPX` en `d3ca537`) con los parches incluidos; no funciona con llama.cpp de serie ni con vLLM, Ollama o TGI según la información disponible.
- Velocidad: +34 % en razonamiento y +11 % en código con `n-max 1`; penalizaciones de −10 % y −14 % con `n-max 4` en código y documentos largos. El autor advierte de que MTP también penaliza la velocidad de prefill, porque la cabeza procesa el prompt.
- Estabilidad: mantener `draft-mtp` en ≤32K de contexto; el autor informa de un bloqueo de GPU en contexto ≥64K en un caso reportado en el repositorio hermano.
- Estado actual: los archivos no cargan en ningún build público conocido, por lo que el rendimiento efectivo hoy es inexistente.

## Comparativa con modelos similares

| Artefacto | Base | Tamaño | Función | Licencia | Estado |
|---|---|---:|---|---|---|
| kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF | Qwen/Qwen3.8-Flash-Next | 22,4 GB (repo); 2,07–7,76 GB por archivo | Cabezas MTP para speculative decoding | qwen-community-1.0 | No carga (`missing tensor 'blk.0.hc_attn_norm.weight'`) |
| kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF | Qwen/Qwen3.8-Flash-Next | no disponible | Pesos principales ROCmFP4, sin MTP | qwen-community-1.0 (según referencia al modelo base) | Funcional según las mediciones del autor |
| Qwen/Qwen3.8-Flash-Next | — | no disponible | Modelo principal | qwen-community-1.0 | Referencia oficial |

No se dispone de datos sobre otras cabezas MTP GGUF comparables ni sobre modelos de la misma categoría en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Advertencia principal: todos los archivos fallan al cargar con `llama_model_load: error loading model: missing tensor 'blk.0.hc_attn_norm.weight'` en cada build público conocido, incluido el fork del autor. Es un artefacto de investigación, no una release.
- El rendimiento reportado solo se ha medido a contexto corto (`-c 2048`) y con la cabeza Q8_0; las demás cabezas no se han incluido en las mediciones.
- Con `--spec-draft-n-max 4` se pierde rendimiento en código (−10 %) y en resumen de documentos largos (−14 %) por el coste de cuatro pasos de borrador; el autor recomienda `1`.
- MTP penaliza la velocidad de prefill, un factor no cuantificado en la tabla y que convierte en incierto el beneficio en cargas con prompts muy largos.
- Riesgo de bloqueo de GPU en contexto ≥64K; limitar a ≤32K hasta que se valide.
- Restricciones de licencia: `qwen-community-1.0` (etiquetada como `other`); el uso comercial puede estar restringido por los términos de la licencia de la comunidad de Qwen, que no se detallan en la información disponible.
- Cualquier uso en producción está desaconsejado: no hay ejecución verificada, no hay benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) y los únicos datos son de velocidad en una configuración concreta de hardware y software.
- Sesgos, riesgo de alucinación y cobertura de idiomas: no disponibles específicamente para la cabeza MTP; la salida final depende del modelo base, que verifica cada token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio hermano ROCmFP4 STRIX: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF
- Discusión #5 del repositorio hermano (bloque MTP descartado por el convertidor): https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF/discussions/5
- Discusión #6 del repositorio hermano (bloqueo de GPU ≥64K): https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF/discussions/6
- Fork ROCmFPX del autor: https://github.com/kingjones30/ROCmFPX
- Parche incluido en el repo: `./qwen4exp-mtp-graph.patch`
- Parche alternativo para `d3ca537`: `./qwen4exp-mtp-graph-d3ca537.patch`
