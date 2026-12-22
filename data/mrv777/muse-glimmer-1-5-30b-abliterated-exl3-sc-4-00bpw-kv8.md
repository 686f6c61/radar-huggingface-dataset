# mrv777/Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-4.00bpw-KV8

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-4.00bpw-KV8 es una cuantizacion EXL3 de 4.00 bits por peso del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `mrv777`. El checkpoint combina una edicion de "abliteration" (eliminacion de mecanismos de rechazo mediante ortogonalizacion de proyecciones residuales) aplicada sobre los pesos BF16 originales, seguida de una cuantizacion auto-calibrada con ExLlamaV3 que fija todas las proyecciones de atencion `k_proj`/`v_proj` a 8.0 bpw (KV8) y mantiene el codificador de vision de 50 capas, los embeddings y las layer norms en BF16 literal.

El resultado ocupa 18.8 GiB en disco (20.2 GB, cinco shards de safetensors) y segun la model card iguala la puntuacion de evaluacion determinista de 24 tareas del build de 5.00 bpw, con una tasa de rechazo de 0/30 y verificaciones multimodales de imagen y video 5/5. Esta pensado para despliegue con ExLlamaV3 y cuantizacion KV a 8 bits, lo que permite ejecutar un modelo de vision-lenguaje de 30B en GPUs de consumo de gama alta con VRAM limitada.

La relevancia practica es doble: por un lado reduce aproximadamente 3 GiB respecto al checkpoint de 5.00 bpw sin perder puntuacion en las pruebas frontier; por otro, la abliteration elimina las negativas del modelo base, algo que interesa a quienes necesitan un asistente sin filtros de contenido para investigacion o aplicaciones creativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + codificador de vision de 50 capas), GQA con 2 cabezas KV por capa |
| Parametros totales | 10.074.702.720 (pesos completos segun metadatos del Hub; el modelo base se denomina 30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC `mul1` a 4.0028 bpw de media; distribucion por tensor: 12 a 3.0 bpw, 48 a 3.5 bpw, 189 a 4.0 bpw, 63 a 5.0 bpw, 104 a 8.0 bpw (KV8); `lm_head` en EXL3 de 6 bits; embeddings, layer norms y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 18.77 GiB / 20.15 GB), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con un decodificador de texto de 52 capas que emplea GQA agresivo (2 cabezas KV por capa, lo que hace que las 104 proyecciones `k_proj`/`v_proj` combinadas ocupen apenas unos 90 MB extra en 8 bits) y un codificador de vision de 50 capas. La model card menciona `use_ij_pos_encoding` y `video_compression_ratio=4` como caracteristicas del codificador visual, lo que indica soporte de codificacion posicional especifica y compresion de video.

Sobre los pesos BF16 originales se aplico primero una abliteration con la tecnica OpenUncensored `(1+w)` sandwich-norm, calculada en FP32 y convertida de vuelta a BF16, sobre las 104 proyecciones de escritura residual (`o_proj` y `down_proj` en las 52 capas). El codificador de vision, `embed_tokens`, `lm_head` y las layer norms no se tocaron. Frente a `meepen/heretic-v2`, la model card reporta una divergencia mucho menor: KL medio en WikiText-2 de 0.00749 frente a 0.07502, KL medio en chat de codigo y matematicas de 0.1019 frente a 0.3878, y Top-1 en chat del 83.4% frente al 69.1%.

La cuantizacion se hizo con ExLlamaV3 v1.7.4 (flujo `sc_trace` -> `sc_measure --shaped` -> `sc_optimize` -> receta ponderada KV8/NAX -> `convert.py`), auto-calibrada sobre los pesos BF16 ya abliterated. Los anchos de bit se ajustaron con pesos de sensibilidad por tensor para que los 416 tensores lineales cuantizados del texto cayeran en anchos nativos acelerados en Metal 4 ({3.0, 3.5, 4.0, 5.0, 8.0}), sin anchos de medio bit por encima de 4.0 bpw. Se incluyen artefactos de procedencia y verificacion (`PROVENANCE.json`, `calibration/recipe.yaml`, `eval_metrics.json`, `eval_hard_10.json`, `eval_refusals_exl3.json`, `SHA256SUMS`).

## Capacidades

- Generacion de texto conversacional en modo multimodal imagen-texto-a-texto (pipeline `image-text-to-text`).
- Comprension de imagen y video: la model card reporta 5/5 en las comprobaciones de imagen y video.
- Razonamiento con esfuerzo configurable (`reasoning_effort`), evaluado en el modo `medium`.
- Salida estructurada JSON y uso de herramientas: 4/4 en las pruebas de JSON/Tools.
- Modo agente y razonamiento multi-paso: se menciona compatibilidad con borradores de decodificacion especulativa DFlash-2, con tasa de aceptacion equivalente al build de 5.00 bpw.
- Multilingue: no disponible (no se especifican idiomas).
- Sin filtros de rechazo: tasa de rechazo 0/30 tras la abliteration.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto en la misma conversacion, por lo que puede gestionar consultas de soporte donde el usuario envia capturas de pantalla, fotos de producto o recibos, manteniendo el contexto de la conversacion en el decodificador de 52 capas.
- Analisis de documentos y capturas: al mantener el codificador de vision completo en BF16, la extraccion de informacion de imagenes (tablas, formularios, graficos) no sufre la perdida de precision de la cuantizacion aplicada al texto.
- Procesamiento de video con compresion: el parametro `video_compression_ratio=4` del codificador visual permite resumir o etiquetar clips cortos en pipelines de moderacion de contenido o indexacion automatica.
- Automatizacion de agentes con herramientas: la puntuacion 4/4 en JSON/Tools y el soporte de decodificacion especulativa DFlash-2 lo hacen adecuado para flujos de function calling en los que la latencia importa, desplegado con ExLlamaV3 y KV en 8 bits.
- Generacion de codigo y matematicas sin restricciones: la abliteration y la preservacion de la calidad en chat de codigo/matematicas (KL 0.1019 frente a BF16) permiten usarlo en entornos de investigacion donde se necesita que el modelo no rechace peticiones tecnicas legitimas.
- Despliegue en estacion de trabajo con GPU de consumo: con 18.8 GiB de pesos y KV8, cabe en GPUs de 24 GB (RTX 3090/4090) con margen para contexto moderado, lo que facilita prototipado local de aplicaciones de vision-lenguaje sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: los artefactos de procedencia y las metricas incluidas (KL, PPL, Top-1, Hard-10) permiten reproducir el analisis de sensibilidad por tensor y comparar recetas EXL3 en un caso real.

## Benchmarks y rendimiento

Los datos de la model card comparan el checkpoint con la fuente BF16 abliterated y con otros builds de la misma serie. Las metricas de WikiText-2 se miden sobre `wikitext-2-raw-v1` (16 x 2048) contra la fuente BF16 abliterated; la PPL de WikiText-2 del BF16 stock es 6.5752.

| Checkpoint | Tamano safetensors | Wiki2 PPL | Delta PPL vs BF16 ablit. | KL medio | Top-1 | Hard-10 | 24 tareas frontier (T=0) | Imagen+Video | JSON/Tools | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 abliterated (fuente) | ~60 GiB | 6.6175 | — | — | — | 8/10 (10/10*) | — | — | — | — |
| 5.00 bpw | 21.69 GiB | 6.6303 | +0.0128 (+0.19%) | 0.00524 | 97.23% | — | 24/24 | 5/5 | 4/4 | 0/30 |
| 4.00 bpw (+KV8) | 18.77 GiB | 6.6871 | +0.0696 (+1.05%) | 0.01503 | 95.50% | 7/10 (9/10*) | 24/24 | 5/5 | 4/4 | 0/30 |
| 3.50 bpw (+KV8) | 17.30 GiB | 6.7626 | +0.1451 (+2.19%) | 0.02632 | 93.75% | 7/10 (9/10*) | 22/24 (24/24 a T=0.6) | 5/5 | 4/4 | 0/30 |

Desglose de KL del checkpoint 4.00 bpw + KV8 frente a BF16 abliterated: KL medio 0.01503, mediana 0.00465, p95 0.05052, Top-1 95.50%. El delta de PPL combinado frente al BF16 stock es +0.1119 (+1.70%). La nota sobre Hard-10 (`eval_hard_10.json`) queda truncada en la model card, por lo que no se dispone del detalle completo del asterisco.

## Requisitos de hardware

- VRAM estimada: 18.77 GiB para los pesos en safetensors; en inferencia real hay que sumar la cache KV en 8 bits y el overhead del runtime de ExLlamaV3. Con contexto moderado, el total se situa por encima de los 20 GB.
- GPU recomendadas: tarjetas de 24 GB o mas para el checkpoint completo con contexto util (RTX 3090, RTX 4090, A6000, L40S); A100/H100 de 40/80 GB para contexto largo y mayor concurrencia.
- GPU de consumo: si cabe en RTX 3090 y RTX 4090 (24 GB) siempre que se limite la longitud de contexto; en tarjetas de 16 GB no cabe sin reducir bpw (existe el build de 3.50 bpw con 17.30 GiB, que tampoco cabe en 16 GB).
- Opciones de despliegue: ExLlamaV3 (libreria nativa del checkpoint, con cuantizacion KV a 8 bits); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput: no disponible (no se publican cifras de tokens por segundo). La model card menciona que la tasa de aceptacion del borrador DFlash-2 es equivalente a la del build de 5.00 bpw, pero sin valores numericos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-4.00bpw-KV8 (este) | 10.074.702.720 pesos totales | no disponible | EXL3-SC, 18.77 GiB | Apache 2.0 | 24/24 frontier, 0/30 rechazos, vision BF16 |
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-5.00bpw | mismo base | no disponible | EXL3-SC, 21.69 GiB | Apache 2.0 | Misma puntuacion 24/24, +3 GiB, KL menor (0.00524) |
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-3.50bpw-KV8 | mismo base | no disponible | EXL3-SC, 17.30 GiB | Apache 2.0 | 22/24 a T=0, 24/24 a T=0.6, PPL +2.19% |
| Muse-Glimmer-1.5-30B-EXL3-SC-5.00bpw (stock) | mismo base | no disponible | EXL3-SC, 21.69 GiB | Apache 2.0 | Sin abliteration, conserva los rechazos del base |
| `meepen/heretic-v2` (referencia de la model card) | no disponible | no disponible | BF16 | no disponible | Abliteration con mayor divergencia: KL Wiki2 0.07502, chat 0.3878, Top-1 69.1% |

No se dispone de comparativas con modelos de la misma categoria fuera de la serie del autor; los datos de `heretic-v2` provienen exclusivamente de la model card y no se han verificado de forma independiente.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base: la tasa de rechazo es 0/30, lo que implica que el modelo puede producir contenido que el base rechazaria. Es responsabilidad del desplegador aplicar filtros externos si el caso de uso lo requiere.
- La edicion de abliteration introduce una divergencia medible respecto al BF16 stock: KL medio de 0.00749 en WikiText-2 y 0.1019 en chat de codigo/matematicas. Aunque es menor que en alternativas como `heretic-v2`, no es nula.
- La cuantizacion a 4.00 bpw anade un delta de PPL de +1.05% frente al BF16 abliterated (y +1.70% frente al stock), con KL p95 de 0.05052; en tareas de recuperacion de contexto largo la precision puede degradarse respecto al build de 5.00 bpw.
- El checkpoint esta en formato EXL3 y depende de ExLlamaV3; no es portable a vLLM, llama.cpp, Ollama ni TGI sin reconvertir.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible; no se debe asumir un contexto concreto sin verificarlo.
- El numero de parametros de los metadatos del Hub (10.074.702.720) no coincide con la denominacion "30B" del modelo base; conviene verificar el conteo real antes de planificar el despliegue.
- La model card contiene una nota sobre Hard-10 truncada, por lo que las cifras marcadas con asterisco no se pueden validar completamente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un checkpoint reciente y sin validacion comunitaria amplia.
- La licencia Apache 2.0 permite uso comercial, pero la abliteration puede afectar a las obligaciones de uso responsable del modelo base; conviene revisar los terminos del modelo original `meta-models/Muse-Glimmer-1.5-30B`.

## Enlaces

- Hugging Face: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-4.00bpw-KV8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build de 5.00 bpw abliterated: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-5.00bpw
- Build de 3.50 bpw abliterated: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-EXL3-SC-3.50bpw-KV8
- Build de 5.00 bpw stock: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-EXL3-SC-5.00bpw
- Referencia de abliteration alternativa: https://huggingface.co/meepen/heretic-v2
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
