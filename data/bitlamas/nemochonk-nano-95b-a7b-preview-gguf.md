# bitlamas/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de mezcla de expertos dispersa (MoE) desarrollado por Mistral, con 95.000 millones de parametros totales y unos 7.000 millones activos por token. Procesa texto e imagenes de forma nativa y admite una ventana de contexto de 1.048.576 tokens. Esta ficha documenta la version cuantizada a GGUF publicada por bitlamas, orientada a ejecucion en llama.cpp sobre hardware AMD (Strix Halo) con Windows 11, aunque tambien es utilizable en Linux y macOS (no probado por el autor).

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 95B con contexto de 1M de tokens en equipos con 64-128 GB de memoria unificada, algo fuera del alcance de las cuantizaciones convencionales. La ficha incluye dos variantes: MXFP4-Q8_0-XL (49,85 GiB) y MXFP4-IQ2_S (40,99 GiB), con datos de divergencia KLD frente a la referencia y mediciones reales de agentes, tool calling y comprension de frances.

El modelo base pertenece al ecosistema Mistral con licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa, 40 bloques; 28 bloques MoE, 32 capas recurrentes GDP y 8 capas de atencion dispersa (DSA) |
| Parametros totales | 95.192.439.439 (95B) |
| Parametros activos | ~7B por token; 10 de 512 expertos enrutados + 1 experto compartido en cada uno de los 28 bloques MoE |
| Longitud de contexto | 1.048.576 tokens nativo (1M); solo las 8 capas de atencion mantienen KV cache (10 KiB/token a f16, 10 GiB a 1M) |
| Tipos de cuantizacion | MXFP4 (expertos), IQ2_S (expertos down), Q8_0 (XL), imatrix |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en frances; no declara lista oficial) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp) |

Variantes publicadas:

| Variante | Tamano descarga (GiB) | Expertos | KLD wiki | KLD agentic | Memoria a 1M |
|---|---|---|---|---|---|
| MXFP4-Q8_0-XL | 49,85 | MXFP4, tal como se publica | 0,0014 | 0,0018 | 64,2 GiB |
| MXFP4-IQ2_S | 40,99 | up MXFP4, down IQ2_S con signos de cero reparados | 0,0240 | 0,0159 | 55,3 GiB |

## Arquitectura y entrenamiento

La arquitectura combina 40 bloques: 28 son bloques MoE con 512 expertos enrutados (10 activos por token) mas un experto compartido, 32 bloques usan GDP (capa recurrente) y 8 bloques usan atencion dispersa (DSA) que lee como maximo 2.048 tokens anteriores por cada token nuevo. Esta mezcla reduce drasticamente el coste de atencion sobre 1M de tokens: solo las 8 capas DSA mantienen KV cache (10 KiB/token a f16). La entrada multimodal se gestiona mediante un unico proyector (`mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf`).

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO. La model card original de Mistral contiene mas informacion. El modelo base ofrece un parametro `reasoning_effort` (`low`, `high` por defecto, `max`) a traves de `chat_template_kwargs`, y los archivos GGUF incorporan temperatura 1.0, top-p 1.0, min-p 0.005 y top-k 0 por defecto.

## Capacidades

- Generacion de texto de forma conversacional multi-turno.
- Razonamiento con tres niveles de esfuerzo configurables (`low`, `high`, `max`).
- Vision: entrada de texto e imagenes mediante un proyector multimodal (`mmproj-...Q8_0.gguf`). En las pruebas del autor, el proyector perdio detalles pequenos en una captura de pantalla.
- Tool calling y function calling (BFCL v3 evaluado: 83,3% en `MXFP4-Q8_0-XL`).
- Razonamiento agentico de multiples pasos con manejo de archivos y herramientas; el autor lo probo con hasta 324.000 tokens de contexto en tareas reales.
- Contexto nativo de 1.048.576 tokens.
- Capacidades en frances evaluadas en la model card (QFrBLiMP y EU-MMLU).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline `image-text-to-text`.

## Casos de uso

- Agentes de analisis de repositorios: con 1M de contexto y tool calling verificado (83,3% en BFCL v3), el modelo puede revisar codigo de varios archivos, ejecutar herramientas y responder sin perder la ventana de 324.000 tokens medida por el autor. Requiere disponer de 62-64 GiB de memoria en GPU para `MXFP4-Q8_0-XL` a 512k.
- Atencion al cliente de largo recorrido: conversaciones de decenas de miles de tokens se recuperan desde memoria principal con `--cache-ram` en 0,1 s (frente a ~3 minutos de relectura) en una conversacion de 65.536 tokens, lo que hace viable mantener el historial completo en produccion.
- Analisis de documentos con imagenes: el pipeline `image-text-to-text` permite extraer informacion de capturas, diagramas o escaneos. Advertencia: el proyector Q8_0 straps detalles finos segun el autor.
- Asistentes de programacion en IDE con contexto de proyecto completo: combinando tool calling y ventana de 1M, el modelo puede responder sobre codigo ya presente en la peticion; el autor midio 15 de 83 ejecuciones que re-buscaron en lugar de responder (empate con la referencia).
- Procesamiento de lenguaje en frances: QFrBLiMP gramatical 87,9% y EU-MMLU 79,0% en `MXFP4-Q8_0-XL`, ligeramente por encima de la referencia en gramatica. Adecuado para aplicaciones francoparlantes.
- Despliegue local en equipos Strix Halo (128 GB LPDDR5X) con Windows 11 y Vulkan: es el escenario principal del autor con nombres de cuantizacion y comandos `llama-server` publicados.
- Evaluacion de modelos en investigacion: la publicacion incluye recetas de cuantizacion (TECHNICAL.md), checksums y logs (`method/`) que permiten reproducir las mediciones KLD.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluados contra la conversion de referencia del autor, con `reasoning_effort=low` en las pruebas de tool calls):

| Prueba | Referencia | MXFP4-Q8_0-XL | MXFP4-IQ2_S |
|---|---:|---:|---:|
| Quebec French grammar, 1.743 pares (QFrBLiMP) | 87,7% | 87,9% | 88,3% |
| Preguntas de examen en frances, 1.031 (EU-MMLU) | 79,5% | 79,0% | 79,5% |
| Tool calls, 3.000 (BFCL v3) | 82,6% | 83,3% | 83,8% |
| Tool calls donde no se pedia, 720 (BFCL v3) | 15,4% | 16,4% | 15,8% |
| Tareas agenticas propias, aprobadas de 8 | 7 | 8 | 6 |
| Pregunta sobre codigo ya presente: ejecuciones que rebuscaron | 15 de 86 | 15 de 83 | 15 de 59 |

KLD frente a la referencia (wikitext-2 / transcripciones agenticas): `MXFP4-Q8_0-XL` 0,0014 / 0,0018; `MXFP4-IQ2_S` 0,0240 / 0,0159 (9 a 17 veces mas lejos que la XL). En comparacion, Q2_K de ggml-org (0,2 GiB mas grande) da 0,0327 / 0,0201.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - `MXFP4-Q8_0-XL`: 62,0 GiB con proyector a 512k de contexto; 64,2 GiB a 1M (texto).
  - `MXFP4-IQ2_S`: 45,4 GiB con proyector a 64k; 55,3 GiB a 1M.
- GPU/equipos recomendados: el autor lo valido en AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S, 128 GB LPDDR5X, Windows 11, Vulkan). `MXFP4-IQ2_S` apunta a equipos de 64 GB o GPUs de 48 GB.
- Caben en GPU consumer: las variantes con mas de 45 GiB no caben en una RTX 4090 de 24 GiB. Si cabe en sistemas Apple Silicon de 64-128 GB y en GPUs de 48 GB solo con IQ2_S (no probado por el autor en estos casos).
- Opciones de despliegue: llama.cpp con `llama-server -hf bitlamas/NemoChonk-Nano-95B-A7B-Preview-GGUF -c 524288 -ub 1024 -np 1` (y `:MXFP4-IQ2_S` para la variante reducida). El proyector se descarga automaticamente con `-hf`; dejarlo en GPU (una imagen tarda ~2 s en GPU frente a ~33 s en CPU).
- Latencia y throughput: con `-ub 2048` a 512k, el prefill cae a 31-35 tok/s pasado 263.000 tokens; el autor recomienda `-ub 512` por encima de 512k (1M: `-c 1048576 -ub 512`). La cache de prompt `--cache-ram` devuelve un contexto de 65.536 tokens en 0,1 s desde memoria principal con los scores de lectura fresca. Existe un bug documentado (#34760) por el que prompts de hasta 1.089 tokens vuelven con scores ligeramente desplazados tras un prompt mas largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (referencia GGUF del autor) | 95B totales / ~7B activos | 1M | linea base KLD 0; BFCL v3 82,6% | mistral-5-ecosystem-open-weight-license | no disponible como cifra, compilacion propia via TECHNICAL.md |
| bitlamas NemoChonk-Nano-95B-A7B-Preview GGUF MXFP4-Q8_0-XL (esta ficha) | 95B / ~7B activos | 1M | KLD 0,0014; BFCL 83,3%; QFrBLiMP 87,9% | mistral-5-ecosystem-open-weight-license | Hugging Face, 49,85 GiB |
| bitlamas NemoChonk-Nano-95B-A7B-Preview GGUF MXFP4-IQ2_S | 95B / ~7B activos | 1M | KLD 0,0240; BFCL 83,8%; QFrBLiMP 88,3% | mistral-5-ecosystem-open-weight-license | Hugging Face, 40,99 GiB |
| Cuantizaciones Q2_K de ggml-org (~51,05 GiB) | 95B / ~7B activos | 1M | KLD wiki 0,0327 / agentic 0,0201 | mistral-5-ecosystem-open-weight-license | Hugging Face; expertos identicos en los ~50 GiB; difiere en tensores pequenos (BF16/F32 en las de bitlamas) |

Los archivos de ~50 GiB de ggml-org, Unsloth y LM Studio tienen expertos byte-identicos a los de bitlamas y solo difieren en tensores pequenos. El autor mide la diferencia KLD pero no ha evaluado su impacto en uso real.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado pruebas especificas; el modelo re-busco en 15 de 83 peticiones donde la respuesta estaba en el contexto (mismo ratio que la referencia).
- Vision: el proyector pierde detalles pequenos en capturas de pantalla segun el autor.
- Prefill a contexto profundo: degradacion hasta 31-35 tok/s con `-ub 2048` pasado 263.000 tokens; obliga a bajar a `-ub 512` en el rango alto.
- Prompt cache: bug conocido (#34760) con scores ligeramente desplazados en prompts cortos tras usar una cache mas larga.
- Idioma: la model card no declara lista oficial de idiomas (campo "no disponible"); las pruebas en frances no implican cobertura equivalente en otros idiomas.
- Licencia: mistral-5-ecosystem-open-weight-license; revisar sus terminos antes de uso comercial. El autor no confirma escenarios comerciales.
- La cuantizacion IQ2_S esta 9-17 veces mas lejos de la referencia en KLD y el autor no la ha probado en equipos de 64 GB ni en GPUs de 48 GB. Recomienda usar XL siempre que quepa.
- Solo hay mediciones en Windows 11 con AMD Strix Halo; Linux y macOS no han sido probados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bitlamas/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Harness de evaluacion gatto: https://github.com/bitlamas/gatto
- Issue de llama.cpp sobre prompt cache: https://github.com/ggml-org/llama.cpp/issues/34760
