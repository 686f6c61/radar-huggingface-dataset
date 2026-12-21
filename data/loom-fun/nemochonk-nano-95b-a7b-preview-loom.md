# loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom

## Resumen

NemoChonk-Nano-95B-A7B-Preview-loom es un paquete de despliegue para el runtime Loom de AMD, desarrollado por loom-fun, que empaqueta el checkpoint GGUF `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` en su cuantizacion `UD-Q4_K_XL` junto con un `model.json` y programas `.loom` listos para ejecutar. El modelo subyacente es un transformer de tipo Mixture-of-Experts con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, orientado a tareas de imagen-texto-a-texto (vision y lenguaje) y con soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP).

El paquete esta pensado para hardware AMD Ryzen AI Max+ 395 "Strix Halo" (GPU integrada Radeon 8060S) y se distribuye bajo licencia MIT. Su relevancia actual radica en que demuestra inferencia de un MoE de 95B en cuantizacion 4 bits sobre una APU de consumo con hasta 1 millon de tokens de contexto nativo (`chat-1m`), con mejoras medidas frente a llama.cpp en ROCm HIP y Vulkan de entre el 71 % y el 394 % segun la metrica.

El repositorio tiene 704 descargas y 4 likes en el momento de la consulta, con un tamano de repo de 0,0 GB (los pesos se referencian desde el modelo base, no se duplican). La ficha se centra en el paquete Loom y en las prestaciones que documenta su model card; los datos del modelo base que no aparecen en la informacion proporcionada se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); decodificacion especulativa con Multi-Token Prediction (MTP) |
| Parametros totales | 95B (segun el nombre del checkpoint) |
| Parametros activos | A7B, aproximadamente 7B activos por token |
| Longitud de contexto | 1M tokens nativo en el preset `chat-1m`; benchmarks a 128K y 256K |
| Tipos de cuantizacion | `UD-Q4_K_XL` (Unsloth Dynamic) para el modelo; `Q8_0` para el modulo MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` para Loom |
| Pipeline | image-text-to-text (vision + lenguaje) |
| Modelo base | unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF |
| Runtime objetivo | Loom (hrx-loom 0.3.0) sobre AMD Strix Halo / ROCm; tambien via Lemonade |
| Tamano del repo | 0,0 GB (referencia al modelo base) |

## Arquitectura y entrenamiento

El checkpoint base es un transformer Mixture-of-Experts con 95B de parametros totales y unos 7B activos por token, lo que permite ejecutar un modelo de gran tamano nominal con el coste computacional de un modelo de 7B en cada paso de decodificacion. El paquete anade decodificacion especulativa basada en Multi-Token Prediction (MTP): se usa un modulo adicional `mtp-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf` como modelo borrador, con profundidad de borrador 7 en Loom frente a `--spec-draft-n-max 3` en llama.cpp. Tambien incorpora prompt-lookup para cargas de copia y edicion.

El paquete Loom no modifica los pesos: empaqueta el GGUF `UD-Q4_K_XL` en dos ficheros (`-00001-of-00002.gguf`) y anade planificacion de memoria elastica por defecto, una opcion de pool fijo (`--pool_backing=fixed`, no soportada para `chat-1m` en Windows 64/64) y planificacion mixta con cota de ITL (`decode-itl-v3`) que mantiene flujos de decodificacion activos mientras se hace prefill de prompts largos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo mediante el parametro `reasoning_effort` (la model card muestra `low`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con soporte de vision declarado en los tags.
- Generacion de codigo, con cargas de benchmark especificas para 4 prompts de generacion de codigo.
- Resolucion de problemas matematicos con soluciones desarrolladas (4 prompts de benchmark).
- Tool calling / function calling: la model card reporta pruebas con 4 esquemas OpenAI.
- Cargas de copia y edicion de texto mediante prompt-lookup combinado con MTP.
- Contexto largo nativo de hasta 1M tokens en el preset `chat-1m`, con mediciones a 128K y 256K.
- Servicio concurrente: 4 flujos en paralelo y planificacion mixta que mantiene la latencia entre tokens acotada durante prefills largos.
- Decodificacion especulativa con MTP como mecanismo de aceleracion.
- Servidor compatible con la API `/v1/chat/completions` de estilo OpenAI en `http://127.0.0.1:8080`.

## Casos de uso

- Asistente local con vision sobre PC de sobremesa o mini-PC con Strix Halo: el paquete se instala con `lemonade pull` o `loom-fetch` y sirve un endpoint compatible con OpenAI, de modo que cualquier cliente existente puede enviar imagenes y texto sin infraestructura de servidor dedicada.
- Generacion de codigo asistida en local: la model card mide 77,7 tok/s en modo greedy sobre 4 prompts de codigo, lo que lo hace adecuado para autocompletado y generacion de funciones en un IDE sin depender de la nube.
- Razonamiento matematico con soluciones paso a paso: con 88,5 tok/s en greedy sobre 4 prompts de soluciones desarrolladas, es viable para tutoria o verificacion de ejercicios en un flujo interactivo.
- Agentes con tool calling: el soporte de 4 esquemas OpenAI y 86,6-87,7 tok/s en esas cargas permite orquestar herramientas locales (ficheros, shell, APIs internas) con latencias de decenas de milisegundos por token.
- Analisis de documentos largos: con 1M de contexto nativo y 2.551 tok/s de prefill a 128K, se pueden cargar manuales, contratos o bases de codigo completas y hacer preguntas sobre ellas en una sola pasada.
- Edicion y reescritura de texto masiva: la carga de copia y edicion alcanza 104,4-106,7 tok/s gracias a prompt-lookup, util para reescribir plantillas, normalizar documentos o aplicar cambios repetitivos sobre ficheros largos.
- Servicio multiusuario en una sola maquina: 4 flujos concurrentes con 149,1 tok/s agregados en muestreo recomendado permiten atender a varios usuarios o agentes en paralelo sobre una unica APU.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ejecutarse completamente en local sobre hardware AMD de consumo, evita enviar datos a servicios externos.

## Benchmarks y rendimiento

Rendimiento frente a llama.cpp en Strix Halo (Ryzen AI Max+ 395, Radeon 8060S) a 123 W con el mismo GGUF `UD-Q4_K_XL`:

| Metrica | Loom | Margen vs mejor llama.cpp | Loom % del roofline |
|---|---:|---:|---:|
| Decode tok/s, prompt corto, muestreo recomendado | 62,0 | +96 % | — |
| Decode tok/s, prompt corto, greedy | 68,6 | +127 % | 118 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 71,7 | +134 % | — |
| Decode tok/s, contexto 2k, greedy | 79,6 | +114 % | 106 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 67,8 | +115 % | — |
| Decode tok/s, contexto 32k, greedy | 78,0 | +157 % | 117 % |
| Prefill tok/s, documento 1k | 2169,3 | +254 % | 46 % |
| Prefill tok/s, documento 2k | 2495,4 | +297 % | 54 % |
| Prefill tok/s, documento 8k | 2640,2 | +320 % | 59 % |
| Prefill tok/s, documento 16k | 2757,7 | +356 % | 65 % |
| Prefill tok/s, documento 32k | 2738,1 | +394 % | 70 % |
| 4 flujos, decode agregado, muestreo recomendado | 149,1 | +71 % | — |
| 4 flujos, decode agregado, greedy | 164,9 | +86 % | 116 % |

Decode en prompts estructurados con MTP adaptativo (tok/s):

| Carga | Loom greedy | Loom muestreo recomendado | llama.cpp ROCm HIP (MTP n=3) | llama.cpp Vulkan (MTP n=3) |
|---|---:|---:|---:|---:|
| Generacion de codigo (4 prompts) | 77,7 | 76,2 | 35,7 (greedy) / 31,1 (sampled) | 31,4 (greedy) / 28,0 (sampled) |
| Soluciones matematicas (4 prompts) | 88,5 | 85,1 | 38,7 (greedy) / 38,7 (sampled) | 35,4 (greedy) / 35,6 (sampled) |
| Tool calling (4 esquemas OpenAI) | 86,6 | 87,7 | 36,5 (greedy) / 34,0 (sampled) | 35,4 (greedy) / 29,7 (sampled) |
| Copia / edicion (prompt-lookup + MTP) | 104,4 | 106,7 | 46,1 (greedy) / 44,7 (sampled) | 43,0 (greedy) / 38,8 (sampled) |

Rendimiento en contexto largo con `chat-1m` (mediana de 3 ejecuciones, `--pool_backing=elastic`):

| Profundidad de contexto | Prefill tok/s | Decode tok/s |
|---|---:|---:|
| 128K | 2551,2 | 72,8 |
| 256K | 2360,9 | 66,9 |

Responsividad concurrente durante prompts largos: con planificacion mixta `decode-itl-v3` y 3 flujos de decode simultaneos a un prefill de 128K (137,6K tokens), la latencia mediana entre tokens fue de 250 ms (maximo 276 ms) frente a 2.328 ms en Main #3, es decir, 8,3 veces menor ITL, manteniendo 2.144 tok/s de prefill.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; las cifras anteriores son de rendimiento de inferencia, no de exactitud.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con GPU integrada Radeon 8060S y memoria unificada; las mediciones se hicieron en un GMKtec EVO-X2 a 123 W (los runners de DevLab usan 85 W).
- VRAM estimada: no disponible de forma explicita; el peso en `UD-Q4_K_XL` de un MoE de 95B se situa en el rango de decenas de GB y el paquete usa memoria elastica por defecto, con opcion `--pool_backing=fixed` para reservar el pool por adelantado en Linux.
- GPU recomendadas: Strix Halo / Radeon 8060S es el objetivo declarado. No se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en APUs con memoria unificada como Strix Halo; no hay datos para GPUs discretas de consumo.
- Opciones de despliegue: `lemonade pull loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom`; `pipx install "hrx-loom[hf]==0.3.0"` seguido de `loom-fetch` y `loom-serve --device=amdgpu://?completion_spin_ns=4294967295`. La comparativa usa llama.cpp ROCm HIP (PR #35028, `14e7c7ad`, ROCm 7.13.0 / AMD Clang 23.0.0) y llama.cpp Vulkan.
- Latencia y throughput: 62,0-79,6 tok/s en decodificacion de un flujo segun contexto y muestreo; 149,1-164,9 tok/s agregados con 4 flujos; 2.169-2.758 tok/s de prefill entre 1k y 32k; ITL mediana de 250 ms con 3 flujos de decode concurrentes durante un prefill de 128K.
- Ajuste de rendimiento: `completion_spin_ns=4294967295` activa espera activa en las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo); las mediciones de la model card usan ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-loom (este) | 95B totales / ~7B activos | 1M nativo | 62,0-79,6 tok/s decode (1 flujo) en Strix Halo a 123 W | MIT | Hugging Face, via Loom / Lemonade |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B totales / ~7B activos | no disponible | Mismo checkpoint; sirve de base y se ejecuta en llama.cpp | no disponible en esta ficha | Hugging Face |
| llama.cpp ROCm HIP (PR #35028) sobre el mismo GGUF | 95B totales / ~7B activos | hasta 32k en las pruebas | 31,1-46,1 tok/s en prompts estructurados con MTP n=3 | MIT (llama.cpp) | GitHub |
| llama.cpp Vulkan (PR #35028) sobre el mismo GGUF | 95B totales / ~7B activos | hasta 32k en las pruebas | 28,0-43,0 tok/s en prompts estructurados con MTP n=3 | MIT (llama.cpp) | GitHub |

La comparativa disponible es de motores de inferencia sobre el mismo checkpoint, no frente a otros modelos de la misma categoria; no se dispone de datos de modelos alternativos de 95B MoE con vision en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones de exactitud (MMLU, HumanEval, GSM8K) que permitan acotarlo; las cifras de la model card miden velocidad, no calidad.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M tokens en el preset `chat-1m`, pero las mediciones solo cubren hasta 256K; no se especifican los idiomas soportados.
- Restricciones de licencia: MIT en el paquete y en el modelo base declarado, lo que permite uso comercial con atribucion; conviene verificar la licencia del checkpoint original de Unsloth antes de produccion.
- Dependencia de hardware: el paquete esta optimizado para AMD Strix Halo y ROCm; no hay datos de funcionamiento en GPUs NVIDIA ni en otras arquitecturas.
- Opciones de memoria: `--pool_backing=fixed` no esta soportado para `chat-1m` en Windows 64/64; el modo elastico es el valor por defecto.
- Ajuste de rendimiento: las cifras publicadas usan `completion_spin_ns=4294967295`, que consume CPU de forma activa; sin ese ajuste el rendimiento puede ser inferior.
- Metodologia de benchmark: las mediciones son la mediana de una sesion (mediana de 3 para 4 flujos), con un solo equipo y sin barrido de ajustes en ninguno de los dos motores; la comparacion es frente a una PR concreta de llama.cpp, no frente a una version estable.
- El paquete no incluye los pesos (tamano de repo 0,0 GB): requiere descargar el GGUF base de Unsloth.
- Naturaleza "Preview": el nombre del checkpoint indica una version preliminar, sin garantias de estabilidad de la API ni de los presets.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom
- Modelo base GGUF: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server (instalacion): https://lemonade-server.ai/docs/guide/install/
- Paper referenciado (arXiv:2402.13516): https://arxiv.org/abs/2402.13516
- Paper referenciado (arXiv:1401.7662): https://arxiv.org/abs/1401.7662
