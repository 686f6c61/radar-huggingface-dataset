# D1reW0lf/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom

## Resumen
Este paquete, publicado por el usuario D1reW0lf bajo el identificador `D1reW0lf/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom`, no es un modelo entrenado desde cero, sino una distribucion empaquetada para el runtime Loom de AMD (programas `.loom` y una tarjeta `model.json`) del checkpoint GGUF sin modificar `unsloth/Ministral-3-8B-Instruct-2512-GGUF`, en su variante de cuantizacion `UD-Q4_K_XL`. El proposito es ofrecer una via de despliegue del modelo Ministral-3-8B-Instruct-2512 de Mistral sobre GPU integradas Radeon 8060S de los procesadores AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), mediante el servidor `loom-serve` con API compatible con OpenAI.

El paquete fue generado el 2026-12-23 con el flujo `loom-skills` sobre un equipo Strix Halo y se distribuye bajo licencia MIT, heredada del modelo base. Incluye mediciones comparativas frente a llama.cpp ROCm (`llamacpp-rocm/b1416`) sobre el mismo GGUF y el mismo hardware: decode de 39,5 tok/s con prompt corto (86 % del roofline de la GPU a 85 W) y prefill de 1373,4 tok/s con documentos de 2k tokens, con margenes que oscilan entre -30 % y +22 % segun el caso.

Su relevancia es operativa mas que algoritmica: documenta el rendimiento real de un modelo instruct de 8B parametros y 131.072 tokens de contexto sobre hardware integrado AMD, con validacion de correctitud frente a la referencia de llama.cpp en tokens greedy, log-probs top-5 y divergencia KL. El paquete no incluye informacion sobre arquitectura, datos de entrenamiento ni benchmarks academicos del modelo subyacente; esos datos no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete solo distribuye artefactos Loom para un GGUF ya cuantizado) |
| Parametros totales | 8B (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens por peticion (limite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_XL (Unsloth Dynamic, `UD-Q4_K_XL`, en formato GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Ministral-3-8B-Instruct-2512-UD-Q4_K_XL.gguf`), empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento
La ficha no aporta informacion sobre la arquitectura interna del modelo Mas alla de lo deducible del nombre: se trata de un transformer de aproximadamente 8.000 millones de parametros en la familia Ministral-3 de Mistral AI, en su variante Instruct con fecha de corte 2512. No hay detalle en la informacion disponible sobre tipo de atencion, capas, dimensiones, ventana deslizante ni si se aplican tecnicas como Grouped Query Attention o atencion lineal.

Tampoco se documentan el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni las etapas de alineacion (SFT, DPO, RLHF). Lo unico resenable del proceso de produccion del artefacto es que Unsloth genero la cuantizacion dinamica `UD-Q4_K_XL` y que el autor ha generado, mediante `loom-skills`, kernels y un preset de ejecucion para `loom-serve` sobre Strix Halo, sin modificar el GGUF original. Loom emplea espera activa para completar el trabajo en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) en las mediciones publicadas. No se ha publicado ni usado un drafter ni una cabeza MTP para decodificacion especulativa (marcado como `n/a`).

## Capacidades
- Generacion de texto y chat conversacional a traves de un endpoint `/v1/chat/completions` compatible con OpenAI.
- Razonamiento paso a paso: no se ha configurado modo de pensamiento ni esfuerzo de razonamiento en Loom (`not applicable`).
- Function calling / tool calling con el esquema `tools` y `tool_calls` de OpenAI.
- Procesamiento de extremo a extremo de prompts muy largos: hasta 131.072 tokens por peticion y 4.096 tokens maximos de salida por respuesta.
- Concurrencia: hasta 4 peticiones simultaneas.
- Muestreo configurable con `temperature`, `top_p`, `top_k`, `seed`, `min_p`, `presence_penalty`, `frequency_penalty` y `repeat_penalty`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Entrada de imagenes: **no soportada en Loom**, aunque el modelo de origen si la admite.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no disponible / no aplicable en este empaquetado.

## Casos de uso
- Asistente de chat local sobre Strix Halo: con una API compatible con OpenAI y un contexto de 131.072 tokens, se puede desplegar un asistente privado en un mini-PC con Ryzen AI Max+ 395 sin GPU discreta. Loom reporta 39,5 tok/s en decodificacion con prompt corto, suficiente para respuestas interactivas.
- Analisis de documentos largos: prefill de 1373,4 tok/s en documentos de 2k y 612,3 tok/s en documentos de 32k permiten ingerir documentos extensos (informes, contratos, manuales tecnicos) dentro de un mismo prompt sin fragmentacion, siempre que la memoria del pool configurado lo permita.
- Automatizacion con tool calling: el soporte de `tools`/`tool_calls` permite construir agentes que invoquen APIs, ejecuten consultas o encadenen acciones dentro de un flujo de trabajo, con la ventaja de operar sobre hardware de bajo consumo.
- Atencion al cliente automatizada multiusuario: la concurrencia de 4 peticiones simultaneas y el contexto largo permiten mantener 4 conversaciones multi-turno con historial dilatado en un solo nodo.
- Asistente de codigo o de operaciones ligero en entornos de desarrollo aislados: para autocompletado, resumen de diffs o explicacion de codigo en redes air-gapped, la cuantizacion Q4_K_XL reduce la huella de memoria y mantiene calidad suficiente en tareas instruct.
- Validacion de despliegues Loom frente a llama.cpp: el paquete incluye `info.json` con cifras crudas, techos de roofline y metodologia, por lo que sirve como referencia reproducible para evaluar el rendimiento del runtime sobre gfx1151.
- Servidor de pruebas para prototipado de aplicaciones LLM: el endpoint compatible con OpenAI permite apuntar clientes existentes (SDKs de OpenAI, frameworks de agentes) al host local sin reescribir integraciones.

## Benchmarks y rendimiento
El paquete publica mediciones de velocidad de inferencia del GGUF sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) a 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1416`, idéntico GGUF, mismas prompts y mismo runner (AMD DevLab Dispatch). Se muestran medianas de 1-2 sesiones; el margen se calcula frente al mejor backend llama.cpp medido (ROCm o Vulkan).

| Metrica | Loom | Margen frente a mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 39,5 | -10 % | 86 % |
| Decode tok/s, 2k contexto | 28,5 | — | 66 % |
| Decode tok/s, 32k contexto | 15,4 | — | 64 % |
| Prefill tok/s, documento 1k | — (no medido) | — | — |
| Prefill tok/s, documento 2k | 1373,4 | +22 % | 48 % |
| Prefill tok/s, documento 8k | 744,4 | -30 % | 29 % |
| Prefill tok/s, documento 16k | 651,0 | -11 % | 29 % |
| Prefill tok/s, documento 32k | 612,3 | +13 % | 33 % |
| 4 streams, decode agregado | — (no medido) | — | — |
| Decodificacion especulativa (tokens aceptados) | n/a | n/a | n/a |

Roofline de referencia: 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W en gfx1151. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos de correctitud del runtime tampoco son benchmarks de calidad del modelo; se limitan a gatear la implementacion: `kernel_tests` falla en 2 de 95 pruebas (`gm_q4_k_st_128`, `gm_q4_k_st_512`), `golden` y `compare` pasan contra la referencia de llama.cpp y `kl` no difiere de la variabilidad propia de llama.cpp.

## Requisitos de hardware
- VRAM/memoria: no se especifica cifra; en Q4_K_XL un modelo de 8B ocupa aproximadamente 4-5 GB de pesos mas el KV cache, que crece con los 131.072 tokens de contexto, por lo que el total depende del pool configurado.
- Hardware objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), tambien conocido como Strix Halo; las mediciones se realizaron en runners AMD DevLab Dispatch bajo limite de 85 W.
- GPU recomendadas: la unica plataforma validada explicitamente es Strix Halo. No se mencionan NVIDIA, A100, H100 ni RTX 4090 para este paquete, aunque el GGUF subyacente es portable y puede ejecutarse con llama.cpp en otros equipos.
- Compatibilidad con GPU de consumo: la Radeon 8060S es una GPU integrada de un APU; no hay datos sobre otras GPU de consumo con Loom.
- Despliegue: `loom-serve` (instalable via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade como frontend alternativo (`lemonade pull`). Como referencia comparativa se usa llama.cpp ROCm (`llamacpp-rocm/b1416`).
- Parametros de ejecucion destacados: `completion_spin_ns=4294967295` para espera activa de GPU y `--pool_backing=fixed` para reservar el pool de memoria de golpe.
- Latencia y throughput: depende del contexto. A 85 W en Strix Halo, Loom rinde 39,5 tok/s (decode prompt corto), 15,4 tok/s a 32k de contexto, y prefill entre 612 y 1373 tok/s segun la longitud del documento. Con 4 streams no se reportan medidas.
- Nota: las medidas de Loom las toma el cliente, las de llama.cpp su propio servidor; esa diferencia de metodo debe tenerse en cuenta al comparar.

## Comparativa con modelos similares

| Aspecto | Ministral-3-8B-Instruct-2512 (UD-Q4_K_XL) en Loom | Ministral-3-8B-Instruct-2512 (GGUF) en llama.cpp ROCm | Otros modelos 7-9B Instruct de proposito general |
|---|---|---|---|
| Parametros | 8B | 8B | 7-9B |
| Contexto | 131.072 tokens | Depende del backend y la configuracion; no disponible | Variable, normalmente 32k-128k |
| Velocidad de decode (Strix Halo, prompt corto) | 39,5 tok/s | Hasta ~10 % superior al mejor backend | No comparado en esta informacion |
| Velocidad de prefill (documento 2k) | 1373,4 tok/s | Hasta 22 % inferior | No comparado en esta informacion |
| Tool calling | Si (OpenAI `tools`/`tool_calls`) | Si, sin especificar en la informacion | Depende del modelo |
| Vision | No implementada en Loom (si en el modelo de origen) | Depende del soporte del backend | Variable |
| Licencia | MIT | MIT (heredada del modelo base) | Variable |
| Plataforma de despliegue | `loom-serve`, Lemonade | llama.cpp ROCm/Vulkan y otros | vLLM, llama.cpp, TGI, etc. |

La comparativa directa que aporta el autor se limita a Loom frente a llama.cpp ROCm ejecutando exactamente el mismo GGUF. No se proporcionan modelos alternativos comparables en terminos de calidad ni benchmarks academicos, por lo que no es posible establecer una comparacion de rendimiento de la tarea.

## Limitaciones y advertencias
- Distribucion de terceros: el propietario del paquete es D1reW0lf sobre un GGUF de Unsloth, y el modelo de origen es Ministral-3-8B-Instruct-2512 de Mistral; la licencia MIT se declara en la tarjeta, pero conviene verificar las condiciones reales del modelo base antes de usos comerciales.
- Discrepancia de identificador: la model card cita `Fardilha/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom` en los comandos `lemonade pull` y `loom-fetch`, mientras que el ID publicado es `D1reW0lf/...`. Es probable que los comandos tal cual de la tarjeta fallen y deban adaptarse al ID real.
- Correctitud del runtime: `kernel_tests` falla en dos pruebas (`gm_q4_k_st_128`, `gm_q4_k_st_512`), lo cual indica diferencias en kernels concretos; aunque `golden`, `compare` y `kl` pasen, no se garantiza comportamiento identico bit a bit a llama.cpp.
- Vision no disponible: el modelo de origen admite imagenes, pero Loom no las soporta en este preset; cualquier caso de uso multimodal es inviable.
- Sin decodificacion especulativa: no hay drafter ni cabeza MTP en el GGUF, por lo que no se aprovechan tecnicas que mejorarian la decodificacion.
- Rendimiento sensible al contexto: la decodificacion baja de 39,5 tok/s a 15,4 tok/s al llegar a 32k de contexto, y el prefill cae un 30 % frente a llama.cpp en documentos de 8k.
- Concurrencia acotada: 4 peticiones simultaneas; por encima de ahi no se garantiza el rendimiento medido.
- Sesgos y alucinaciones: no hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base; deben asumirse los riesgos habituales de un modelo instruct de 8B.
- Idiomas: no se especifica la lista de idiomas soportados; el modelo se presenta en ingles en los ejemplos, pero el soporte en castellano u otros idiomas no esta documentado.
- Datos ausentes: no existen benchmarks academicos ni detalles de entrenamiento en este paquete; cualquier noción de calidad superior o inferior debe contrastarse con la ficha del modelo base.

## Enlaces
- Paquete en Hugging Face: https://huggingface.co/D1reW0lf/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom
- Repositorio de Loom (`hrx-system` de ROCm): https://github.com/ROCm/hrx-system
- Flujo `loom-skills`: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de instalacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Checkpoint base usado: https://huggingface.co/unsloth/Ministral-3-8B-Instruct-2512-GGUF
