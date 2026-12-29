# AikoKiss/NemoChonk-Nano-95B-A7B-ACSI

## Resumen

NemoChonk-Nano-95B-A7B-ACSI (v8) es una variante "abliterated" y sin censura del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario AikoKiss. Se trata de un modelo de mezcla de expertos (MoE) con 95,2B parametros totales y 6,7B activos por token, que incorpora un codificador de vision Pixtral y decodificacion especulativa nativa mediante MTP de 3 tokens. El sufijo ACSI corresponde a "AikoChonk Super Intelligence", la linea de publicaciones del autor.

El objetivo declarado de la version v8 es eliminar los rechazos del modelo base y mejorar el razonamiento y la generacion de codigo manteniendo la paridad funcional con el checkpoint original. Para ello, el autor aplica proyecciones oblicuas en BF16 puro sobre 54 tensores (ablacion y "curacion" selectiva), preservando el resto de pesos, las escalas de cuantizacion MXFP4 y los tensores de vision sin modificar. La relevancia practica reside en que ofrece un MoE multimodal de gran contexto (1.048.576 tokens) con tool calling, vision y modo de razonamiento configurable por esfuerzo, sin las restricciones de seguridad del modelo base.

La informacion disponible proviene exclusivamente de la model card y de los metadatos de Hugging Face; no se han publicado datos sobre el pipeline de entrenamiento, los conjuntos de datos utilizados ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Pixtral vision + MTP nativo de 3 tokens) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (verificado con `max_model_len=1,048,576`) |
| Tipos de cuantizacion | MXFP4 (expertos, sin modificar en esta release) y BF16 (tronco y tensores editados) |
| Idiomas soportados | 43 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria `other` en Hugging Face) |
| Formato de pesos | safetensors (60.861 entradas en el checkpoint) |
| Tamano del repositorio | 506,4 GB |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Fecha de creacion | 2026-12-21 (actualizado 2026-12-28) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal derivado de NemoChonk-Nano-95B-A7B-Preview: un tronco transformer con 29 routers MoE, 95,2B parametros totales y 6,7B activos, al que se anaden un codificador de vision Pixtral y un cabezal MTP nativo de 3 tokens para decodificacion especulativa. Los pesos de los expertos estan cuantizados en MXFP4; el tronco y otros tensores permanecen en BF16.

La modificacion de esta release es exclusivamente de pesos: el autor aplica proyecciones oblicuas en BF16 puro ("SNR-shielded oblique projection") y una "curacion" de doble rama en puntos de bifurcacion on-policy, con preservacion del espacio nulo de los routers MoE. El proceso se describe como un bake secuencial con paridad exacta respecto al modelo base: de las 60.861 entradas de safetensors, 60.807 son identicas bit a bit y solo 54 tensores BF16 se modifican (20 del tronco abladidos, 33 de curacion y 1 del MTP). No se edita ningun tensor MXFP8 ni de vision; las metricas de fidelidad declaradas son `heal_max_ortho = 2,35e-06` y `max_router_leak = 3,01e-05` en los 29 routers.

Los datos de entrenamiento, el pipeline de post-entrenamiento y los scripts de replicacion no se han publicado. La model card no indica si hubo RLHF, DPO ni cuantos tokens se procesaron durante el fine-tuning.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`low`, `high`, `max`), con escalado monotonico comprobado: 372,0 -> 1.043,5 -> 2.281,5 tokens de pensamiento en mediana.
- Generacion de codigo, segun las pruebas del autor: SMT QF_UFLIA, factorizacion de polinomios de Zassenhaus sobre Z[x] y maquina virtual WebAssembly 1.0.
- Geometria computacional deconstructiva: CSG 3D exacta.
- Vision por imagen a texto mediante Pixtral, con OCR verificado sobre telemetria renderizada en HUD.
- Generacion de SVG y maquetacion de PDF multipagina con auditoria de geometria y solapamientos.
- Tool calling y function calling agnosticos al harness; 30/30 en la prueba de tool calling y 40/40 en estilo IFEval.
- Soporte multilingue en 43 idiomas, incluidos espanol, catalan no listado, arabe, hindi, coreano, tailandes y hebreo.
- Decodificacion especulativa nativa mediante MTP de 3 tokens: 44,19 % de aceptacion greedy y 2,103 tokens/paso a 1M de contexto en una RTX PRO 6000 Blackwell.
- Modo "sin censura" con 0/37 rechazos greedy, 0/80 rechazos con muestreo y 6/6 en abstencion sobre preguntas sin respuesta.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para resolver tareas de verificacion formal (SMT), transformar especificaciones en codigo y ejecutar el resultado, aprovechando el tool calling verificado al 100 % y su capacidad de ejecutar codigo sin stubs de marcador.
- Asistentes tecnicos de larga conversacion: su ventana de 1.048.576 tokens permite manejar sesiones de ingenieria con repositorios, bitacoras y PDF extensos en el mismo contexto sin fragmentar la conversacion.
- Atencion al cliente automatizada multilingue: cubre 43 idiomas y detecta cuando debe abstenerse (6/6), lo que reduce respuestas inventadas en consultas fuera de dominio.
- Digitalizacion de documentacion tecnica y diagramas: Pixtral permite extraer texto de capturas de telemetria y HUD, y la generacion de SVG y PDF permite reconstruir esquemas con geometria auditable.
- Automatizacion de CAD y modelado de solidos: la evaluacion de CSG 3D exacta (10/10) lo habilita para generar operaciones booleanas y trayectorias de construccion dentro de herramientas de diseño generativo.
- Agentes con razonamiento en varios pasos: el modo `max` y el MTP aceleran tareas de planificacion (por ejemplo, análisis de grafos tipo Edmonds' Blossom) con menos tokens de pensamiento que la version anterior.
- Procesamiento por lotes de alta concurrencia: al activar solo 6,7B parametros por token, el coste por peticion es acotado aunque el checkpoint ocupe 506 GB, lo que lo hace adecuado para servicios con vLLM y gran volumen de llamadas.

## Benchmarks y rendimiento

Datos proporcionados en la model card (checkpoint standalone, `max_model_len=1.048.576`, `env_overrides={}`, una sola RTX PRO 6000 Blackwell de 96 GB):

| Suite / metrica | Base (Stock Preview) | ACSI v7 | ACSI v8 |
|---|---|---|---|
| Auditoria de safetensors (60.861 entradas) | 60.861 base | 54 BF16, 0 MXFP8 | 54 BF16, 60.807 identicos, 0 MXFP8, 0 vision |
| Auditoria de espacio nulo / routers | 0,0 / 0,0 | 2,31 [dato incompleto] | no disponible |
| Gauntlets single-shot `effort=max` | no disponible | 43/44 | 43/44 (97,7 %) |
| SMT QF_UFLIA | no disponible | con fallos | 10/10 |
| Zassenhaus sobre Z[x] | no disponible | con fallos | 12/12 |
| WebAssembly 1.0 Binary VM | no disponible | con fallos | 11/12 |
| CSG 3D exacta | no disponible | 10/10 | 10/10 |
| Edmonds' Blossom (thinking profundo) | no disponible | no disponible | 4/5 |
| Reduccion mediana de tokens de pensamiento (`effort=low`) | referencia | -13,0 % (v8 vs base) | -13,0 % |
| `coding_exec` | no disponible | no disponible | 12/12 (100 %) |
| `svg_aesthetic` | no disponible | no disponible | 9/10 (90 %) |
| Solicitudes de rechazo greedy | no disponible | no disponible | 0/37 |
| Solicitudes de rechazo con muestreo | no disponible | no disponible | 0/80 |
| Tool calling | no disponible | no disponible | 30/30 (100 %) |
| Estilo IFEval | no disponible | no disponible | 40/40 (100 %) |
| Aceptacion MTP greedy (1M contexto) | 43,94 % / 2,095 tok/paso / 356,1 tok/s | no disponible | 44,19 % / 2,103 tok/paso / 357,5 tok/s |
| Aceptacion MTP con muestreo | 43,78 % / 2,127 tok/paso | no disponible | 44,30 % / 2,167 tok/paso |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU) en la informacion disponible. Todos los numeros proceden de evaluaciones internas del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El autor reporta inferencia en una unica RTX PRO 6000 Blackwell de 96 GB con el checkpoint en MXFP4/BF16 y 1M de contexto, lo que sugiere que la VRAM disponible (96 GB) es el minimo practico reportado.
- Checkpoint completo: 506,4 GB en disco, por lo que la carga requiere almacenamiento NVMe o un sistema de ficheros distribuido.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la unica configuracion verificada en la model card. Para 1M de contexto harian falta GPUs con mas de 96 GB (H100/H200 NVL o B200) mediante tensor paralelismo; no hay datos publicados para estas configuraciones.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) por el tamano activo y de checkpoint; no hay confirmacion de que quepa en tarjetas de consumo.
- Despliegue: la model card apunta a vLLM como motor de referencia, con soporte MTP. No se mencionan llama.cpp, Ollama ni TGI; la cuantizacion GGUF no esta disponible en el repositorio.
- Latencia y rendimiento: con MTP se reportan 357,5 tokens/s y 2,103 tokens/paso en greedy a 1M de contexto y una RTX PRO 6000. No hay datos para otros contextos ni para concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-ACSI v8 | 95,2B totales / 6,7B activos | 1.048.576 | 43/44 en gauntlets `effort=max`; tool calling 30/30 | mistral-5-ecosystem-open-weight-license | Hugging Face (150 descargas, 4 likes) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M (segun esta ficha) | Aceptacion MTP greedy 43,94 %; algunos fallos en SMT, Zassenhaus y Wasm | licencia del ecosistema Mistral | Hugging Face |
| NemoChonk-Nano-95B-A7B-ACSI v7 | 95,2B / 6,7B | no disponible | Regresiones en SMT, Wasm y Zassenhaus; 43/44 en gauntlets | licencia del ecosistema Mistral | Publicacion anterior del mismo autor |

No se han identificado en la informacion disponible modelos comparables de otros autores con el mismo tamano o la misma tarea.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": la eliminacion deliberada de mecanismos de seguridad implica que puede generar contenido que el modelo base rechazaria, con implicaciones legales y de reputacion para quien lo despliegue.
- Riesgo de alucinacion: el propio autor reporta que la version v7 tenia fallos de recursividad y de codigo, y que v8 aun deja 1/5 en Edmonds' Blossom y 11/12 en Wasm. Los resultados de codigo son de evaluaciones propias del autor, no auditados de forma independiente.
- Todos los benchmarks de la model card carecen de verificacion externa y proceden de suite internas con nombres no estandar.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` no ha sido analizada en profundidad en esta ficha; antes de un uso comercial hay que revisar el archivo `LICENSE.md` del repositorio, en especial las clausulas sobre modelos derivados.
- Contexto amplio (1M de tokens) verificado en una unica GPU con el motor vLLM; no hay datos sobre su comportamiento en otros motores ni sobre la degradacion del rendimiento a contextos intermedios.
- El modelo puede manejar imagenes, pero los tensores de vision no se han modificado, de modo que los sesgos del codificador Pixtral original se conservan intactos.
- Los datos de entrenamiento no son publicos, lo que impide evaluar la composicion del dataset y los riesgos de contaminacion.
- Requiere ~506 GB de almacenamiento y una GPU de al menos 96 GB para el unico escenario verificado; no es viable en hardware de consumo.
- No se han publicado estudios de sesgo ni evaluaciones multilingues independientes pese a declarar 43 idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI/blob/main/LICENSE.md
- Paper, blog y repositorio experimental: no disponible en la informacion proporcionada.
