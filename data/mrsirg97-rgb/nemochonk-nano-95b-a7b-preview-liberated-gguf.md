# mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-liberated-GGUF es una coleccion de conversiones GGUF v3 y derivados con entrenamiento consciente de cuantizacion (QAT) del modelo NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario mrsirg97-rgb y derivado a su vez del checkpoint original de Mistral. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de aproximadamente 95.200 millones de parametros totales con unos 7.000 millones activos por token, orientado a tareas conversacionales y de imagen-texto, y distribuido bajo la licencia Mistral 5 Ecosystem Open-Weight License.

La relevancia de esta ficha radica en que el repositorio no contiene un unico archivo, sino dos variantes optimizadas para hardware muy distinto: una build MXFP4 casi sin perdida (54,50 GiB) pensada para Strix Halo, Apple Silicon de 64 GB o dos GPU de 32 GB, y una build IQ1_M con QAT triple precision (28,86 GiB, reducible a 25,31 GiB con overlay Q5_K) disenada para caber al 100 % en una unica RTX 5090 de 32 GB. El autor reporta una reduccion del 70,6 % en la divergencia KL de cuantizacion respecto a la cuantizacion naive, manteniendo decodificacion especulativa MTP inline con una tasa de aceptacion del 50-62 %.

El modelo soporta 46 idiomas, vision mediante un codificador Pixtral de 30 capas compartido entre ambas builds, y contexto extensible hasta 1M de tokens en la variante IQ1_M con cache KV cuantizada a Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura nativa `mistral5`, con atencion DSA y torre de vision Pixtral de 30 capas) |
| Parametros totales | ~95.200 millones (95,2B) |
| Parametros activos | ~7.000 millones (A7B, segun nombre del modelo; cifra no verificada en la model card) |
| Longitud de contexto | Hasta 1M tokens en la build IQ1_M con cache KV Q4_0 (contexto nativo no disponible) |
| Tipos de cuantizacion | MXFP4 (bit-exact OCP), MXFP8, BF16, Q8_0, Q5_K, Q4_K, Q4_0 (cache KV), Q2_0, IQ1_M |
| Idiomas soportados | 46 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | GGUF v3 (multi-shard), con archivo `mmproj` separado para vision |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE de 28 bloques de tronco con 14.336 expertos enrutados y 8 capas de atencion DSA, con un codificador de vision Pixtral de 30 capas en BF16/F32 que se distribuye como archivo `mmproj` independiente y compartido por ambas builds. La build MXFP4 conserva el tronco en MXFP4 bit-exacto con proyecciones densas en MXFP8/BF16, mientras que la build IQ1_M aplica un mapa de precision por bloques derivado de un barrido de sensibilidad KL por bloque (captura imatrix estratificada de 524K tokens): 2 bloques en MXFP4 sin perdida (B13, B14), 4 bloques en Q2_0 con QAT STE por experto (B10, B12, B17, B22) y 22 bloques en IQ1_M (1,75 bpw), mas MTP inline en IQ1_M.

El entrenamiento QAT de la variante IQ1_M se realizo en 288 pasos sobre 2,62M tokens con destilacion de logprobs top-32 del profesor `kl3`, incluyendo entrenamiento consciente de cache KV Q4_0 (fake-quant STE sobre K y V en las 8 capas DSA) y QAT denso de profundidad completa sobre 312 modulos (rank=32, alpha=64, 65,2M parametros). El autor reporta que la divergencia KL del paso 0 de cuantizacion se reduce un 70,6 % (PPL `kl_text` de 8,96 a 6,23; KL `held` de 0,642 a 0,264). Los routers, normas, `lm_head` y la torre de vision permanecen sin tocar. La decodificacion especulativa MTP inline de 3 tokens se preserva con una aceptacion del 50-62 %.

## Capacidades

- Generacion de texto conversacional multi-turno en 46 idiomas.
- Razonamiento y matemáticas (capacidad inferida de la arquitectura; sin benchmarks publicados en la informacion disponible).
- Generacion y comprension de codigo (capacidad inferida; sin datos especificos).
- Vision multimodal imagen-texto mediante el codificador Pixtral de 30 capas (`mmproj` en BF16).
- Decodificacion especulativa MTP inline de 3 tokens con aceptacion del 50-62 %.
- Contexto largo extensible hasta 1M tokens en la build IQ1_M con cache KV Q4_0.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: la build IQ1_M cabe entera en una RTX 5090 de 32 GB (25,76 GiB en vivo con contexto de 32K) y procesa imagenes con el `mmproj` Pixtral, lo que permite desplegar un asistente que responde a capturas de pantalla o documentos escaneados sin salir del equipo.
- Analisis de documentos largos con contexto extendido: con cache KV Q4_0 y hasta 1M tokens de contexto, el modelo puede resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada, algo inviable en modelos de contexto corto.
- Atencion al cliente multilingue: los 46 idiomas soportados permiten atender consultas en espanol, ingles, arabe, hindi, tailandes, etc. desde un unico checkpoint, reduciendo el coste de mantener varios modelos por idioma.
- Generacion de codigo asistida en estaciones de trabajo: al ejecutarse en una GPU consumer con decodificacion especulativa MTP, es viable integrarlo en editores o CLIs locales para autocompletado y refactorizacion sin depender de APIs externas.
- Investigacion en cuantizacion y QAT: el repositorio documenta el mapa de sensibilidad KL por bloque y la progresion de entrenamiento, lo que lo convierte en una referencia practica para estudiar cuantizacion extrema (1,75 bpw) con destilacion de profesor.
- Despliegue en hardware de memoria unificada: la build MXFP4 (50,9-51,9 GiB con overlay) esta pensada para Strix Halo de 64-128 GB y Apple Silicon de 64 GB o mas, escenarios donde no hay GPU dedicada pero si memoria compartida amplia.
- Procesamiento por lotes en servidor con dos GPU: la variante MXFP4 puede repartirse en 2x 32 GB, permitiendo servir peticiones concurrentes con fidelidad casi identica al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de la progresion del QAT medida contra el profesor `kl3`:

| Etapa | `kl_text` PPL [Q4-KV] / [FP-KV] | `kl_text` KL | `held` PPL [Q4-KV] | `held` KL [Q4-KV] / [FP-KV] |
|---|---:|---:|---:|---:|
| `kl3` sin perdida (54,50 GiB) | 5,6321 | 0,0000 | 9,0209 | 0,0000 |
| Step 0 PTQ | 8,9595 / 8,9537 | 0,5199 | 10,4535 | 0,6423 / 0,6404 |

La model card indica que la build IQ1_M reduce el KL del paso 0 en un 70,6 % (`kl_text` PPL de 8,96 a 6,23; `held` KL de 0,642 a 0,264), pero la tabla detallada de etapas posteriores no aparece completa en la informacion proporcionada.

## Requisitos de hardware

- VRAM para la build MXFP4: 54,50 GiB en base; 51,9 GiB con overlay Q8_0; 50,9 GiB con overlay Q5_K. El `mmproj` de vision anade 3,11 GiB si se usa multimodalidad.
- VRAM para la build IQ1_M: 28,86 GiB en base; 25,31 GiB con overlay Q5_K (25,76 GiB en vivo en RTX 5090 con contexto de 32K); 26,32 GiB con overlay Q8_0.
- GPU recomendadas: 1x RTX 5090 (32 GB) para la build IQ1_M al 100 % residente; 2x RTX 5090 (32 GB cada una) para la build MXFP4; Strix Halo de 64-128 GB y Apple Silicon de 64 GB o mas para MXFP4.
- Cabe en GPU consumer: si, en RTX 5090 para la variante IQ1_M; no en GPU de 24 GB sin offloading.
- Opciones de despliegue: `libosmos` v0.32.2+ (runtime nativo del autor para GGUF `mistral5`); no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP inline de 3 tokens con aceptacion del 50-62 % reduce el numero de pasos de decodificacion, pero no se publican tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de este modelo ni de cifras de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, las alternativas de la misma categoria serian otros modelos MoE de ~95B totales con ~7B activos bajo licencia abierta, pero no se aportan mediciones que permitan contrastarlos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-liberated-GGUF | ~95,2B totales / ~7B activos | hasta 1M (IQ1_M, KV Q4_0) | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La build IQ1_M usa cuantizacion de 1,75 bpw en 22 de los 28 bloques del tronco: aunque el QAT mitiga la perdida, se trata de una compresion extrema y la fidelidad frente al modelo original no es total (PPL `kl_text` de 6,23 frente a 5,63 del `kl3` sin perdida).
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones adicionales (`license: other`): es obligatorio revisar `LICENSE.md` antes de cualquier uso comercial, y no es una licencia permisiva tipo Apache 2.0.
- El repositorio es un derivado de terceros (mrsirg97-rgb) sobre un checkpoint de Mistral; el autor del modelo original no avala estas conversiones.
- El despliegue depende de `libosmos` v0.32.2+, un runtime especifico del autor; la compatibilidad con llama.cpp, vLLM u Ollama no esta confirmada, lo que limita la portabilidad.
- El contexto de 1M tokens solo se alcanza en la variante IQ1_M con cache KV Q4_0; el contexto nativo del modelo base no se documenta.
- El recuento de parametros aparece marcado como "sin verificar" en los metadatos de Hugging Face, por lo que las cifras de tamano deben tratarse con cautela.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinacion en la informacion disponible.
- El soporte de tool calling y de agentes no esta documentado; no debe asumirse en produccion sin validacion previa.
- El repositorio ocupa 103,1 GB por incluir ambas builds y overlays; el espacio en disco necesario para descargarlo completo es elevado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-GGUF
- Modelo base (derivado `kl3`): https://huggingface.co/mrsirg97-rgb/NemoChonk-Nano-95B-A7B-Preview-liberated-kl3
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime `libosmos` (GitHub): https://github.com/mrsirg97-rgb/libosmos
- Licencia: `LICENSE.md` dentro del repositorio de Hugging Face
