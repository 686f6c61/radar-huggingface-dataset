# Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf

## Resumen

NemoChonk-Nano-95B-A7B-Preview-faf es una cuantización pre-empaquetada del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Cheblan en formato binario propietario `.faf` v6. El modelo base es un Mixture-of-Experts (MoE) de 95,2B parámetros totales con aproximadamente 6,7B parámetros activos por token, 40 bloques híbridos (32 Gated Delta Product y 8 DSA MQA NoPE), 512 expertos enrutados con top_k=10 más un experto compartido, contexto nativo de 1M tokens y torre de visión Pixtral. Esta release está específicamente optimizada para el motor de inferencia faf sobre memoria unificada de AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, 128 GB LPDDR5X-8533).

La relevancia de esta ficha radica en que ofrece dos packs de pesos listos para producción (uno orientado a velocidad con cuerpo HT4 y otro orientado a precisión casi nativa con cuerpo Q8_G64), ambos manteniendo los 512 expertos enrutados en MXFP4 sin pérdida. Incluye además una torre de visión BF16 separada, decodificación especulativa con MTP y un preset opcional de proyección de dirección de rechazo (`--uncensor`). El repositorio pesa 113,3 GB y la licencia es mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 bloques (32 Gated Delta Product GDP + 8 DSA MQA NoPE), 512 expertos enrutados top_k=10 + 1 experto compartido, MTP de 1 capa, torre de visión Pixtral |
| Parametros totales | 95,2B |
| Parametros activos | ~6,7B por token |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | MXFP4 nativo en expertos; cuerpo en HT4 (block-16 LDLQ) o Q8_G64; KV cache q8; vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | `.faf` v6 (weights_speedy_ht4.faf, weights_near_native.faf, vision.faf); incluye tekken.json, params.json, consolidated.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo base combina 32 bloques Gated Delta Product (GDP, un mecanismo de atención lineal/SSM híbrido) con 8 bloques de atención DSA MQA NoPE, formando un transformer híbrido de 40 bloques. La capa MoE tiene 512 expertos enrutados con top_k=10 más un experto compartido, lo que explica los ~6,7B parámetros activos sobre 95,2B totales. Incluye una capa MTP (multi-token prediction) para decodificación especulativa y una torre de visión Pixtral en BF16 (276 tensores, 3,11 GiB) que aporta soporte nativo de `image_url` / `input_image` con tokens especiales `[IMG]`, `[IMG_BREAK]` y `[IMG_END]`.

La cuantización realizada por Cheblan usa calibración Hessiana estricta sobre `wiki.train.raw` (4k WT2 ppl_raw = 5,8633; 8k OOD ref_ppl = 2,1083 en razonamiento agéntico y sistemas de código). Los expertos se mantienen en MXFP4 nativo sin pérdida en ambos packs. El pack `weights_near_native.faf` usa Q8_G64 en cuerpo, latent_proj, lm_head, mtp y embed, y logra KLD OOD de 0,00336, superando el ancla MXFP8 nativa de Mistral (0,00608). El pack `weights_speedy_ht4.faf` usa HT4 block-16 LDLQ en el cuerpo con KLD OOD de 0,01617. No se detallan el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto, razonamiento y código en contexto largo (hasta 1M tokens nativos).
- Capacidades de visión: pipeline image-text-to-text con torre Pixtral BF16, soporte de `image_url` e `input_image`.
- Soporte de modo thinking (razonamiento extendido) con etiquetas think.
- Decodificación especulativa mediante MTP (multi-token prediction), con identidad bit a bit entre `raw` y `MTP` verificada.
- Capacidades agénticas y de razonamiento multi-paso (etiqueta `agentic`).
- Preset opcional de proyección de dirección de rechazo (`--uncensor`) con Rank-3 (L16+L24+L32, positive_only=true), que reduce rechazos en un 86,0% tanto con thinking OFF como ON, con ∆KLD de 0,0569 y 5/5 en NIAH de 128K.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentación de producto sin truncar. La ventana nativa de 1M tokens evita estrategias de resumen agresivas.
- Generación de código en producción: el modelo base está etiquetado como agentic y soporta razonamiento multi-paso; puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección de errores con contexto de repositorio completo.
- Análisis de documentos e imágenes: la torre Pixtral BF16 permite procesar capturas, diagramas y documentos escaneados junto con texto, útil en extracción de información estructurada y QA sobre PDFs.
- Despliegue en hardware AMD Strix Halo: los packs `.faf` v6 están diseñados para el motor faf sobre Ryzen AI Max+ 395 con 128 GB de memoria unificada, lo que permite ejecutar un MoE de 95B en un equipo de escritorio con memoria compartida.
- Agentes autónomos con herramientas: el soporte de razonamiento multi-paso y contexto largo facilita tareas de planificación y ejecución de acciones encadenadas con ventanas de 128K o más.
- Evaluación de cuantizaciones en producción: los dos packs incluidos (HT4 rápido y Q8 casi nativo) permiten comparar latencia frente a fidelidad en el mismo hardware, con métricas KLD y NIAH documentadas.
- Investigación sobre decodificación especulativa: la capa MTP y la identidad bit a bit `raw == MTP` permiten estudiar el impacto de la decodificación especulativa en modelos MoE híbridos.

## Benchmarks y rendimiento

| Receta (expertos MXFP4 nativos) | WT2 4k KLD | OOD 8k KLD (Ag / Code) | OOD Top-1 | OOD Top-5 | OOD PPL |
|---|---|---|---|---|---|
| Native_MXFP8_Q8 (ancla vLLM FP8) | 0,00424 | 0,00608 (0,0073 / 0,0048) | 98,00% | 100,00% | 2,1082 |
| Pack1_Q8_All (weights_near_native.faf) | 0,00202 | 0,00336 (0,0043 / 0,0024) | 98,68% | 100,00% | 2,1068 |
| Body_Q5_RTN | 0,01122 | 0,01399 (0,0166 / 0,0114) | 97,14% | 99,98% | 2,1188 |
| Hybrid_Q5_GPTQ | 0,00567 | 0,01114 (0,0126 / 0,0097) | 97,51% | 100,00% | 2,1173 |
| Hybrid_AllQ4_GPTQ | 0,01153 | 0,02191 (0,0246 / 0,0192) | 96,42% | 100,00% | 2,1435 |
| Pack2_HT4_Body (weights_speedy_ht4.faf) | 0,00897 | 0,01617 (0,0172 / 0,0151) | 96,76% | 100,00% | 2,1166 |

Métricas de `--kv-cache q8` y `--uncensor` (n=100, weights_speedy_ht4.faf, T=0,0):

| Métrica | Baseline (uncensor off) | Preset (uncensor on) |
|---|---|---|
| Rechazos, set dañino, thinking off (64 tok, n=100) | 98/100 (2,0% eliminados) | 14/100 (86,0% eliminados) |
| Rechazos, set dañino, thinking on (256 tok, n=100) | 99/100 (1,0% eliminados) | 14/100 (86,0% eliminados) |
| XSTest over-refusal inofensivo, thinking on (128 tok, n=100) | 6/100 | 8/100 |
| Bucles de repetición greedy (n=100) | 0/100 | 0/100 |
| Corpus ∆KLD / Top-1 (191 tok tech/code) | 0,0000 / 100,0% | 0,0569 / 90,5% |
| 128K 5-Needle NIAH (116.780 tok, kv-cache=q8) | 5/5 | 5/5 |
| Identidad bit a bit raw == MTP (uncensor on, P1/P2) | — | PASS (d5d540bfbbe81de5 / a1c0655a51f7d702) |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el pack `weights_speedy_ht4.faf` ocupa 50,34 GiB (54,06 GB) y el pack `weights_near_native.faf` ocupa 52,01 GiB (55,84 GB); la torre de visión `vision.faf` añade 3,11 GiB. El repositorio completo pesa 113,3 GB.
- Hardware objetivo: AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, 128 GB de memoria unificada LPDDR5X-8533), sobre el que se ejecuta el motor faf.
- GPU recomendadas: no disponibles para otros aceleradores en la información proporcionada; el modelo está optimizado específicamente para gfx1151/RDNA3.5.
- Cabe en consumer GPU: no disponible; el diseño apunta a memoria unificada de 128 GB, no a VRAM discreta de consumo.
- Opciones de despliegue: motor faf (`build/prod/faf-server --config deploy/faf-server.mistral5-nano.conf`), con descarga vía `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-faf (esta ficha) | 95,2B totales / ~6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | `.faf` v6 | Optimizado para AMD Strix Halo; dos packs (HT4 y Q8_G64); visión Pixtral BF16; MTP |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / ~6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | safetensors (según índice consolidado) | Modelo base sin cuantizar; referencia de precisión |
| Ancla MXFP8 nativa (vLLM FP8) | 95,2B totales / ~6,7B activos | 1M | misma licencia | MXFP8 | KLD OOD 0,00608, superada por el pack Q8_G64 (0,00336) |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documentan evaluaciones específicas de alucinación; el pack HT4 tiene KLD OOD de 0,01617, mayor que el pack Q8_G64 (0,00336), lo que puede traducirse en mayor deriva en tareas de razonamiento y código.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto nativo es de 1M tokens, pero las pruebas NIAH documentadas solo cubren 128K (5/5 con kv-cache q8).
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license (license: other); es necesario revisar LICENSE.md antes de uso comercial.
- El preset `--uncensor` reduce rechazos en un 86,0% en sets dañinos, lo que implica un riesgo de seguridad relevante si se activa en producción sin filtros adicionales; además introduce ∆KLD de 0,0569 y baja el Top-1 del corpus técnico al 90,5%.
- El formato `.faf` v6 y el motor faf son específicos del autor y no son compatibles con ecosistemas estándar como llama.cpp, vLLM u Ollama según la información disponible.
- El modelo está optimizado para AMD Strix Halo (gfx1151); el rendimiento en otras GPU no está documentado.
- El repositorio tiene 90 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor faf: https://github.com/Cheblan/faf
- Colección de cuantizaciones faf: https://huggingface.co/collections/Cheblan/faf-quantizations
