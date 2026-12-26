# bitlamas/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de mezcla de expertos dispersa (MoE) publicado por Mistral que procesa texto e imagenes y admite una ventana de contexto nativa de 1.048.576 tokens. Esta ficha cubre la version cuantizada en GGUF que ha preparado el usuario bitlamas para su uso con llama.cpp, orientada a equipos con memoria unificada limitada, en particular el AMD Strix Halo (Ryzen AI MAX+ 395 / Radeon 8060S) bajo Windows 11.

El modelo tiene 95.192.439.439 parametros, de los cuales unos 7.000 millones se activan por token: en cada uno de sus 28 bloques MoE se activan 10 de los 512 expertos enrutados mas un experto compartido. Combina 32 bloques con capa recurrente (GDP) y 8 con atencion dispersa (DSA) que leen como maximo 2.048 tokens anteriores por cada token nuevo, lo que reduce drasticamente el coste de la atencion a contexto largo.

Es relevante ahora porque demuestra que un modelo de casi 100.000 millones de parametros con vision, tool calling y contexto de un millon de tokens puede ejecutarse en hardware de consumo de gama alta con memoria unificada de 128 GB, a cambio de cuantizacion agresiva y de algunos compromisos de presicion Web en detalles finos de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa con 40 bloques: 32 con capa recurrente GDP y 8 con atencion dispersa (DSA) de maximo 2.048 tokens previos; proyector multimodal integrado |
| Parametros totales | 95.192.439.439 (95,2 B) |
| Parametros activos | ~7 B por token (10 de 512 expertos enrutados + 1 experto compartido en cada uno de los 28 bloques MoE) |
| Longitud de contexto | 1.048.576 tokens nativos (1M) |
| Tipos de cuantizacion | GGUF: MXFP4-Q8_0-XL y MXFP4-IQ2_S; expertos en MXFP4 (4 bits), tensores grandes en Q8_0, small steering tensors en BF16/F32; proyector mmproj en Q8_0 |
| Idiomas soportados | No disponible (la model card etiqueta "french" entre los tags, pero no se detalla la lista completa) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp) + fichero proyector `mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf` |

Cache KV: solo los 8 bloques de atencion mantienen cache negociable, con 10 KiB por token a f16 (unos 10 GiB con 1M de contexto).

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos dispersa de 95 B con unos 7 B activos por token. De los 40 bloques totales, 32 emplean GDP (una capa recurrente) y 8 emplean atencion dispersa (DSA) que leen como maximo 2.048 tokens anteriores por token nuevo. Esta combinacion hibrida permite escalar a 1M de contexto con un coste de atencion acotado: solo los 8 bloques de atencion almacenan cache KV.

Mistral publica los expertos en formato MXFP4 (4 bits); esta cuantizacion lo aprovecha: en MXFP4-Q8_0-XL copia los 56 tensores de expertos en MXFP4 y en MXFP4-IQ2_S copia las 28 proyecciones up. El resto de tensores grandes va en Q8_0 y los pequenos que gobiernan el modelo (routers, indexadores de atencion, puertas recurrentes, nomas) se mantienen en BF16 o F32, sumando unos 0,5 GB. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada. Como innovacion tecnica relevante, la model card menciona un head de prediccion multi-token (draft head) del modelo original que no se incluye en este repo, y que la cuantizacion IQ2_S corrige la representacion de pesos cero (el cuantizador estandar los almacena como valores positivos pequenos) fijando el bit de signo de cada segundo cero: 2.703.050.956 bits en total, con una KLD que sin este ajuste seria de 0,44 a 0,56 frente a la referencia.

## Capacidades

- Generacion de texto y razonamiento con modo configurable `reasoning_effort` via `chat_template_kwargs` (`low`, `high` por defecto, `max`).
- Entrada multimodal de texto e imagenes mediante proyector (`mmproj`), tarea `image-text-to-text`.
- Contexto de 1.048.576 tokens nativo; la model card reporta trabajo agentico real con herramientas y ficheros hasta 324.000 tokens de contexto.
- Soporte de tool calling / function calling y agentes con pasos multiples.
- Idiomas multilingues segun etiquetas (incluido frances), aunque la lista completa no esta detallada.
- Modos de decodificacion con especificacion multi-token (draft head) no incluido en este repo por un bug abierto en llama.cpp.
- Compatible con endpoints y formato conversacional.

## Casos de uso

- Atencion al cliente automatizada con historiales extensos: el modelo mantiene conversaciones multi-turno de cientos de miles de tokens gracias al contexto de 1M y la cache KV acotada a los 8 bloques de atencion.
- Analisis de repositorios completos: puede ingerir hasta ~324k tokens de codigo y ficheros en una sesion agentica con tool calling, util para revisiones de codigo o migraciones.
- Procesamiento de documentos legales o normativos: su contexto de 1M permite comparar y resumir conjuntos documentales extensos sin trocear en fragmentos.
- Asistencia sobre documentacion tecnica con imagenes: combinacion de texto largo e imagenes con el proyector para interpretar diagramas, capturas o esquemas; conviene revisar detalles finos porque la model card senala fallos en pequenos detalles de capturas.
- Agentes de automatizacion con herramientas en entornos Windows o Linux, mediante `gatto` (harness en C#) o integracion directa con llama.cpp.
- Investigacion sobre eficiencia de cuantizacion extrema en MoE: los scripts y datos de `method/METHOD.md` permiten reproducir y evaluar la tecnica de sign bits en pesos cero.
- Traduccion y analisis multilingue de documentos extensos (con las reservas de idioma indicadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente metricas de calidad de cuantizacion (KLD frente a la conversion de referencia) y mediciones de rendimiento operativo:

| Metrica | Valor reportado |
|---|---|
| KLD MXFP4-IQ2_S sin correccion de sign bits | 0,44 a 0,56 |
| Prefill a 512k con -ub 1024 | 191 tok/s |
| Prefill con -ub 2048 a 512k (tras 263.000 tokens) | 31 a 35 tok/s |
| Codificacion de una imagen en GPU | 2,1 a 2,3 s |
| Codificacion de una imagen en CPU | 32,8 s |
| Recuperacion de cache de prompt (65.536 tokens) | 0,1 s |
| Lectura completa de 65.536 tokens | 184 s |

## Requisitos de hardware

- Memoria GPU con MXFP4-Q8_0-XL: 59,8 GiB tras llenado completo a 512k de contexto, mas ~2,5 GiB del proyector; pico de 62,2 GiB en una sesion real de 324.262 tokens (todos los procesos incluidos); 64,7 GiB a 1M de contexto sin proyector y 66,9 GiB con proyector.
- Memoria GPU con MXFP4-IQ2_S: 42,7 GiB con 64k tokens de contexto, mas ~2,5 GiB del proyector.
- El proyector debe mantenerse en GPU: la codificacion de imagen pasa de 2,1-2,3 s en GPU a 32,8 s en CPU tras 162.000 tokens de texto.
- Hardware objetivo de la cuantizacion: 128 GB de LPDDR5X unificada en AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S) con Vulkan y Windows 11. La model card indica que Linux y Mac deberian funcionar, pero no se han probado.
- Despliegue: llama.cpp (`llama-server`), builds b13468 para `MXFP4-Q8_0-XL` y b13526 para `MXFP4-IQ2_S`; `-hf` descarga tambien el proyector. Parametros recomendados: `-c 524288 -ub 1024 -np 1` para 512k; `-ub 512` por encima de 512k y `-c 1048576 -ub 512` para 1M.
- Cache de prompts: llama.cpp admite hasta 8 GiB de conversaciones anteriores en memoria RAM (`--cache-ram`); funcional con este modelo.
- Latencia y throughput: ver tabla de la seccion anterior; no hay datos de throughput de generacion (tok/s de decoding) en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria, tamano o tarea.

## Limitaciones y advertencias

- La model card reporta que el proyector de vision pierde pequenos detalles en capturas de pantalla.
- El prefill se ralentiza de forma notable en contexto profundo con `-ub` grande (de 191 a 31-35 tok/s con `-ub 2048` por encima de 263.000 tokens); se recomienda `-ub 1024` hasta 512k y `-ub 512` por encima.
- El head de prediccion multi-token (draft head) no se incluye: en llama.cpp b13526 arrastra estado de prompt anteriores (issue ggml-org/llama.cpp#34210) y la correccion sigue abierta.
- Con la build oficial de llama.cpp, las conversaciones restauradas desde la cache de prompts muestran puntuaciones ligeramente distintas que una lectura nueva (issue ggml-org/llama.cpp#34760); la build parcheada elimina esta diferencia.
- La cuantizacion IQ2_S se aparta del proceso estandar `llama-quantize` por el tratamiento de pesos cero; solo se ha probado un patron de signos.
- La licencia `mistral-5-ecosystem-open-weight-license` es "other"; hay que revisar los terminos de uso comercial antes de produccion.
- No hay datos publicados sobre sesgos, idiomas exactos soportados ni alucinacion en la informacion disponible.
- La model card no detalla volumen de tokens de entrenamiento ni proceso de alineamiento (RLHF/DPO); no se puede evaluar su calidad de entrenamiento a partir de esta informacion.
- Rendimiento de cuantizacion y despliegue medido solo en Windows; Linux y Mac sin probar.

## Enlaces

- Hugging Face: https://huggingface.co/bitlamas/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Harness gatto: https://github.com/bitlamas/gatto
- Issue llama.cpp #35179 (cuantizacion de pesos cero): https://github.com/ggml-org/llama.cpp/issues/35179
- Issue llama.cpp #34760 (cache de prompts): https://github.com/ggml-org/llama.cpp/issues/34760
- Issue llama.cpp #34210 (draft head): https://github.com/ggml-org/llama.cpp/issues/34210
