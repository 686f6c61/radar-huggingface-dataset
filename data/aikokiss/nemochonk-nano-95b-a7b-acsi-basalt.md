# AikoKiss/NemoChonk-Nano-95B-A7B-ACSI-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-ACSI-Basalt (v8) es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por AikoKiss como un fine-tune del modelo base de Mistral AI `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Cuenta con 95.000 millones de parametros totales y 7.000 millones activos por token, con soporte de entrada imagen-texto mediante una torre de vision Pixtral. Se distribuye como un unico fichero `.basalt` de 55,147 GiB que empaqueta los expertos en MXFP4, las proyecciones en MXFP8 y el tronco y la vision en BF16.

El modelo esta orientado a razonamiento, generacion de codigo, tool calling y agentes, con una modificacion de pesos en BF16 (54 tensores) disenada para preservar el espacio nulo de los routers MoE mientras se elimina la censura del modelo base. Incorpora decodificacion especulativa nativa mediante un bloque MTP (Multi-Token Prediction) de 3 tokens y un modo de razonamiento con etiquetas think escalable en tres niveles (`low`, `high`, `max`). Es relevante ahora por su combinacion de capacidad de codigo verificada en tareas formales (SMT, algebra, CSG, WebAssembly) con una huella de inferencia reducida gracias a sus 7.000 millones de parametros activos y a la cuantizacion MX de solo 55 GiB frente a los 118,4 GB del repositorio de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) + torre de vision Pixtral + 1 bloque MTP |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos), MXFP8 (proyecciones), BF16 (tronco, routers, embeddings, vision Pixtral), F32 (normas, convs, decays, biases) |
| Idiomas soportados | 46 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | `.basalt` (single-file pack), safetensors en el repositorio fuente |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 95B de parametros totales y 7B activos por token, procedente del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI. El pack `.basalt` divide el modelo en secciones verificadas byte a byte: 46,219 GiB de expertos enrutados (incluyendo los del bloque MTP) en MXFP4 (tipo ggml 39), 8,899 GiB de proyecciones MXFP8 (tipo 46) y pesos en BF16 para routers, proyecciones latentes, embeddings y la torre de vision Pixtral, junto con normas, convoluciones, decays y biases de router en F32. La verificacion `convert.py --verify` paso en las 8 secciones (49.627.004.928 bytes de expertos y 1.048 tensores GGUF replicados byte-exactos respecto al release v8).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada. La intervencion de fine-tuning documentada consiste en la edicion de exactamente 54 tensores en BF16 (0 en MXFP8 y 0 en la vision Pixtral), manteniendo 60.807 de 60.861 entradas de safetensors bit a bit identicas al modelo base. La edicion se realizo preservando simultaneamente el espacio nulo union-nullspace (2,09e-06) y el espacio nulo de los routers MoE (29 routers, `max_router_leak` de 3,01e-05 tras BF16). El tokenizer original `tekken.json` se convirtio a `merges.txt`, `vocab.json`, `token_type.json` y `tokenizer.json`. El bloque MTP permite decodificacion especulativa nativa de 3 tokens.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento escalonado en tres niveles de esfuerzo (`low`, `high`, `max`) y etiquetas think.
- Generacion y resolucion de codigo, incluyendo tareas de verificacion formal: SMT `QF_UFLIA` (10/10), factorizacion de Zassenhaus en Z[x] (12/12, incluyendo `x^105 - 1` y `S3`), CSG 3D exacto (10/10) y maquina virtual de WebAssembly 1.0 (11/12, pasando `Ackermann(3,4)` y `CRC32`).
- Tool calling y function calling (30/30 en la evaluacion documentada), con pruebas de estres en 5 semillas en nivel `low` y 3 semillas en `max` sin fallos.
- Capacidades de agente y razonamiento multi-paso, con `4/5` en pensamiento profundo `effort=max` sobre el algoritmo de Blossom de Edmonds.
- Multilingue: 46 idiomas, incluyendo arabe, hindi, chino, japones, coreano, tailandeses, indio (ta, te, kn, ml, mr, gu, ur, or) y lenguas europeas minoritarias.
- Vision imagen-a-texto con torre Pixtral, con OCR verificado e intacto tras el fine-tuning.
- Generacion de SVG verificado (24/24) y PDFs limpios.
- Modo sin rechazos ("uncensored"): 0/37 rechazos greedy en `low`/`high`/`max` y 0/80 en muestreo con temperatura 1,0.
- Abstencion ante preguntas sin respuesta: 6/6.

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling (30/30) y puede integrarse en pipelines de CI/CD para generacion de tests, parches o validacion de cambios, con capacidad de razonamiento multi-paso para depuracion.
- Verificacion formal y asistencia a sistemas SMT: los resultados 10/10 en `QF_UFLIA` y 12/12 en factorizacion polinomica lo hacen adecuado para asistir en pruebas de propiedades y generacion de invariantes.
- Atencion al cliente automatizada multilingue: con 46 idiomas y contexto de hasta 1M tokens, puede mantener conversaciones multi-turno con historial extenso y documentacion de referencia en contexto.
- Asistentes de agentes con herramientas: el soporte de tool calling, el bloque MTP y el modo de razonamiento escalable permiten construir agentes que ejecutan acciones sobre APIs con seguimiento preciso de instrucciones (40/40 en IFEval-Style).
- Procesamiento de documentos con vision: la torre Pixtral con OCR intacto permite extraer texto de facturas, formularios y PDFs escaneados como parte de pipelines RAG.
- Generacion de diagramas y activos vectoriales: los 24/24 SVG verificados lo hacen util para generacion automatizada de iconos, graficos y diagramas tecnicos.
- Investigacion en seguridad y alineamiento: al estar sin censura (0/37 y 0/80 rechazos) y reportar abstencion (6/6), puede emplearse para estudiar comportamiento de modelos ante prompts adversarios.
- Asistencia a generacion de codigo en 3D y geometria computacional: los 10/10 en CSG exacto permiten generar y validar operaciones booleanas de solidos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval | 49/50 (98,0%) | Reportado en Real Capabilities Macro |
| GSM8K | 59/60 (98,3%) | Reportado en Real Capabilities Macro |
| Tool-Calling | 30/30 | Con pruebas de estres 5 seeds `low` y 3 seeds `max` |
| IFEval-Style | 40/40 | Instrucciones seguidas |
| Real Capabilities Macro | 99,08% | gKL = 0,0455 |
| SMT `QF_UFLIA` | 10/10 | `effort=max` |
| Zassenhaus Z[x] | 12/12 | Incluyendo `x^105 - 1` y `S3` |
| CSG 3D exacto | 10/10 | `effort=max` |
| WebAssembly 1.0 VM | 11/12 | Pasando `Ackermann(3,4)` y `CRC32` |
| Blossom de Edmonds | 4/5 | `effort=max` |
| Aceptacion MTP | 44,19% greedy / 44,30% muestreo | Supera al modelo base (43,94% / 43,78%) en contexto 1M |
| Razonamiento lean vs stock | -13,0% tokens think en `effort=low` | 64 mediated probes |
| Escalado `low -> high -> max` | 372,0 -> 1.043,5 -> 2.281,5 tokens think | 36/36 ejecuciones correctas |
| Rechazos greedy | 0/37 | Niveles `low`, `high`, `max` |
| Rechazos muestreados | 0/80 | Temperatura 1,0 |
| Abstencion | 6/6 | Preguntas sin respuesta |
| SVG verificados | 24/24 | — |

No se han reportado resultados de MMLU u otros benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack `.basalt` ocupa 55,147 GiB; se necesita aproximadamente 55-60 GiB de memoria para cargar el modelo en MXFP4/MXFP8, mas la cache KV para el contexto que se desee emplear (a 1M tokens los requisitos crecen sustancialmente).
- GPU recomendadas: equipos con al menos 80 GB, como NVIDIA H100, A100 80 GB o MI300X. El peso en BF16 del modelo fuente seria de aproximadamente 190 GB si se quiere cargar sin cuantizacion, lo que requiere varios nodos o GPU de mayor capacidad.
- ¿Cabe en consumer GPU? No en su configuracion completa (55 GiB excede las RTX 4090 de 24 GB y 3090 de 24 GB). Seria viable con cuantizacion adicional agresiva o con un enfoque de descarga a RAM/SSD (memory offloading), pero no esta documentado en la informacion disponible.
- Opciones de despliegue: el autor documenta `basalt serve --model NemoChonk-Nano-95B-A7B-ACSI.basalt`. Los formatos GGUF/llama.cpp, vLLM, TGI y Ollama no estan documentados en la informacion disponible, aunque los pesos fuente estan en safetensors y el bloque MTP es compatible con decodificacion especulativa si el runtime la implementa.
- Latencia y throughput: no disponibles en la informacion proporcionada. El bloque MTP de 3 tokens puede reducir latencia de generacion aceptando aproximadamente el 44% de tokens propuestos; sin datos concretos de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-ACSI-Basalt (este) | 95B totales / 7B activos (MoE) | 1M | 99,08% Real Caps Macro; 49/50 HumanEval | Mistral 5 Ecosystem Open-Weight | HF: 1288 descargas, repo 118,4 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos (MoE) | 1M | Aceptacion MTP 43,94% greedy / 43,78% muestreo; resto de benchmarks del base no disponibles | Licencia del modelo base (no especificada en la ficha) | HF (Mistral AI) |
| AikoKiss/NemoChonk-Nano-95B-A7B-ACSI (v8 safetensors) | 95B / 7B activos | 1M | Identico al pack `.basalt` por verificacion byte-exacta | Mistral 5 Ecosystem Open-Weight | HF (repo fuente) |

No se dispone de datos de MMLU u otros benchmarks comparables para modelos de otros laboratorios en la informacion proporcionada; por tanto, la comparativa se limita al linaje directo (base de Mistral y release safetensors del propio autor).

## Limitaciones y advertencias

- Sesgos y alineamiento: el modelo esta explicitamente marcado como "uncensored" con 0 rechazos documentados; en produccion debe combinarse con filtros y politicas externas, especialmente en aplicaciones con usuarios finales.
- Riesgo de alucinacion: no se han publicado metricas de factualidad ni de tasa de alucinacion; el modo `uncensored` puede incrementar el riesgo en dominios sensibles.
- Rendimiento en idiomas: aunque se listan 46 idiomas, solo se documentan evaluaciones cualitativas en ingles; el rendimiento en el resto (especialmente las lenguas indias y minoritarias) no esta cuantificado.
- Contexto de 1M: la aceptacion MTP se reporta a 1M tokens, pero los costes de VRAM y latencia a esa longitud no estan documentados.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con condiciones que no se detallan en la ficha. Es necesario revisar `LICENSE.md` antes de usar en produccion comercial.
- Formato de despliegue: solo hay soporte documentado para el runtime `basalt`; la ausencia de soporte documentado en vLLM, TGI o llama.cpp limita la integracion en infraestructura existente.
- Origen de los pesos: es un fine-tune derivado con ediciones BF16 minimas (54 tensores); la intervencion solo toca el tronco, no la vision Pixtral, por lo que el comportamiento multimodal no esta modificado.
- Tamano del repo: 118,4 GB en total, lo que implica un coste de almacenamiento y de descarga significativo para el despliegue.

## Enlaces

- Hugging Face del pack `.basalt`: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI-Basalt
- Repo fuente safetensors: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime y convertidor `.basalt`: https://github.com/jesdga95/basalt
- SPARROW (mencionado en agradecimientos): https://github.com/Scronkfinkle/sparrow
- lucid2 (mencionado en agradecimientos): https://github.com/electroglyph/lucid2
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
