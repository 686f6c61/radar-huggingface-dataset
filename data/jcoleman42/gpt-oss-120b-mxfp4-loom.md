# jcoleman42/gpt-oss-120b-MXFP4-loom

## Resumen

gpt-oss-120b-MXFP4-loom es un paquete de despliegue para Loom (el runtime de ROCm para aceleradores AMD) que sirve el modelo gpt-oss-120b de OpenAI a partir del checkpoint GGUF sin modificar publicado por ggml-org. No es un modelo nuevo ni un fine-tuning: es un artefacto de empaquetado (programas `.loom`, un `model.json` y el tokenizer, unos 16 MB en total) que permite ejecutar el modelo de 120.000 millones de parámetros sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, 128 GB de memoria unificada). El autor es jcoleman42 y el paquete se generó con el flujo loom-skills partiendo del kit de referencia de gpt-oss-20b.

El interés del artefacto es de rendimiento e ingeniería de kernels, no de capacidades del modelo. El autor documenta tres optimizaciones sobre los kernels generados por defecto: atención de decodificación en contexto largo con carga única de K/V por grupo de cabezas, chunks de prefill de 8192 tokens y GEMMs de expertos MXFP4 con tiles de 128 filas. Con ellas, el paquete supera a llama.cpp ROCm en throughput de prefill (entre +74 % y +140 % según la longitud del documento) y empata o mejora ligeramente en decodificación.

El modelo subyacente, gpt-oss-120b, es un transformer disperso (MoE) de OpenAI con licencia Apache 2.0, contexto nativo de 131.072 tokens y modo de razonamiento configurable. Este paquete concreto está pensado exclusivamente para hardware AMD Strix Halo con el runtime hrx-loom 0.3.0 y requiere unos 85 GB de memoria libre para GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (MoE) del modelo base gpt-oss-120b; paquete de despliegue Loom sobre GGUF |
| Parametros totales | 120.000 millones (modelo base; no disponible el desglose exacto de parametros activos en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens por peticion (nativo) |
| Tipos de cuantizacion | MXFP4 en expertos (E2M1 con escalas E8M0), Q8_0 en atencion, embedding y cabeza; checkpoint GGUF de 63 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint `gpt-oss-120b-MXFP4.gguf` de ggml-org); el repo contiene programas `.loom`, `model.json` y tokenizer |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos: consume el GGUF `gpt-oss-120b-MXFP4.gguf` de ggml-org en una revision fijada, con verificacion de sha256 mediante `loom-fetch`. La cuantizacion mezcla MXFP4 para los expertos (dequantizacion E2M1 x E8M0 que el autor describe como bit-exacta para todas las escalas del checkpoint) y Q8_0 para atención, embedding y cabeza. El modelo base es un transformer MoE de OpenAI; los detalles de composicion del dataset de entrenamiento, numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

Las innovaciones documentadas son de implementacion de kernels sobre AMD gfx1151. La atencion de decodificacion split-K carga cada clave y valor una sola vez para las 8 cabezas de consulta de un grupo KV (cabezas de 64 dimensiones), reduciendo la atencion de 9,7 a 6,6 ms por token a 32k de contexto. Los GEMMs de expertos usan tiles de 128 filas con dequantizacion por carril directamente en fragmentos WMMA y solo ejecutan MMAs sobre fragmentos vivos de 16 filas. El autor probó y descartó 128 splits de decodificacion (-3 % a 32k) y bloques de 4 o 16 claves por bloque K/V-once (-2 a -3 %).

## Capacidades

- Generacion de texto y razonamiento con modo thinking siempre activo, devuelto en el campo `reasoning_content`.
- Esfuerzo de razonamiento configurable mediante `reasoning_effort`: low, medium (por defecto) y high.
- Tool calling estilo OpenAI (`tools` y `tool_calls`) en formato harmony.
- Bucles de agente multi-turno: la suite de validacion incluye una prueba de 7 turnos con renderizado exacto del prompt, reutilizacion de historial y llamadas a herramientas validas.
- Contexto largo de hasta 131.072 tokens por peticion, con buen rendimiento medido hasta 32k.
- Concurrencia de 4 peticiones simultaneas con salida identica a la ejecucion aislada (gate de consistencia superado).
- API compatible con OpenAI (`/v1/chat/completions`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 131.072 tokens de contexto y un prefill de 1458-1767 tok/s en documentos de 8k-32k, es adecuado para resumir o extraer informacion de contratos, informes o bases de codigo en una sola pasada sobre un equipo Strix Halo.
- Asistente de codigo en estacion de trabajo: el modelo base rinde bien en generacion de codigo y el paquete expone tool calling estilo OpenAI, lo que permite integrarlo en editores o CLI que ya hablan la API de OpenAI sin cambios de cliente.
- Agentes multi-paso locales: el gate `agent` valida un bucle de 7 turnos con herramientas, por lo que sirve para automatizaciones que encadenan busquedas, ejecucion de comandos y sintesis de resultados con historial reutilizado.
- Razonamiento con esfuerzo ajustable: para tareas de clasificacion o extraccion se puede usar `reasoning_effort: low` y reservar `high` para problemas de matematicas o planificacion, controlando el coste de tokens de razonamiento.
- Servicio de inferencia para un equipo pequeno: con 4 peticiones concurrentes y 111,9 tok/s agregados en decodificacion, puede atender a un grupo reducido de desarrolladores o investigadores sin GPU dedicada de datacenter.
- Evaluacion y desarrollo de kernels AMD: al ser un paquete Loom reproducible con gates de correccion frente a llama.cpp, sirve como referencia para medir cambios en kernels ROCm sobre gfx1151.
- Prototipado de producto sin coste de API: al ejecutarse en hardware de escritorio con licencia Apache 2.0, permite iterar sobre prompts y flujos de agente sin dependencia de servicios externos.

## Benchmarks y rendimiento

Rendimiento medido por el autor el 2026-12-04 con hrx-loom 0.3.0 en un Ryzen AI Max+ 395 (gfx1151), BIOS por defecto (85 W), mismo GGUF y mismos prompts, en tok/s:

| Metrica | Loom | llama.cpp ROCm | Margen |
|---|---|---|---|
| Decodificacion, prompt corto | 52,9 | 51,0 | +4 % |
| Decodificacion, contexto 2k | 50,2 | 47,2 | +6 % |
| Decodificacion, contexto 32k | 39,7 | 40,1 | -1 % (empate) |
| Prefill, documento 1k | 1348 | 775 | +74 % |
| Prefill, documento 2k | 1621 | 805 | +101 % |
| Prefill, documento 8k | 1767 | 823 | +115 % |
| Prefill, documento 16k | 1730 | 735 | +136 % |
| Prefill, documento 32k | 1458 | 607 | +140 % |
| 4 streams, decodificacion agregada | 111,9 | 90,8 | +23 % |

El autor indica que un margen dentro de +-3 % es ruido de medida entre ejecuciones. La referencia llama.cpp es el build b1396 de lemonade-sdk/llamacpp-rocm con `-ngl 99 -np 4 -kvu`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: unos 85 GB libres para la GPU (pesos 59 GiB, cache KV 11 GiB, workspace 8,4 GiB). El checkpoint GGUF ocupa 63 GB en disco.
- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con 128 GB de memoria unificada. No se documenta soporte para otras GPU.
- GPU de consumo: no cabe en GPU consumer discretas convencionales por el tamano de pesos y cache; el diseno depende de la memoria unificada de 128 GB del APU.
- Runtime: hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar y verificar el GGUF y `loom-serve` para servir.
- Despliegue alternativo: llama.cpp ROCm es la referencia comparada y funciona con el mismo GGUF en el mismo hardware.
- Ajustes relevantes: `completion_spin_ns=4294967295` para espera activa de finalizaciones GPU (consume un nucleo de CPU) y `--pool_backing=fixed` para reservar el pool por adelantado. Si la primera peticion falla con `RESOURCE_EXHAUSTED`, hay que elevar `ulimit -l` (en systemd, `LimitMEMLOCK=infinity`).
- Throughput: 52,9 tok/s en decodificacion con prompt corto y 111,9 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gpt-oss-120b-MXFP4-loom | 120.000 M (MoE) | 131.072 | Apache 2.0 | Paquete Loom para AMD Strix Halo | Prefill 1348-1767 tok/s; decodificacion 39,7-52,9 tok/s en gfx1151 |
| gpt-oss-120b (GGUF de ggml-org) | 120.000 M (MoE) | 131.072 | Apache 2.0 | GGUF generico para llama.cpp y otros runtimes | Mismo checkpoint; en llama.cpp ROCm sobre el mismo hardware: prefill 607-823 tok/s, decodificacion 40,1-51,0 tok/s |
| gpt-oss-20b | 20.000 M (MoE) | no disponible en la informacion proporcionada | Apache 2.0 | Multiples runtimes; sirvio de kit de referencia | Mucho menor, cabe en hardware mas modesto; sin datos comparativos de rendimiento en esta informacion |

La comparacion relevante es entre el paquete Loom y llama.cpp ROCm sobre el mismo GGUF y hardware: la ganancia se concentra en prefill (hasta +140 %) y concurrencia (+23 %), con decodificacion practicamente igual. Frente a otros modelos de la misma categoria no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo documentado para AMD Ryzen AI Max+ 395 (gfx1151) con 128 GB; no hay garantia de funcionamiento en otras GPU AMD o NVIDIA.
- Requiere hrx-loom 0.3.0 exacto y unos 85 GB de memoria libre; el ajuste de `ulimit -l` es un paso necesario en produccion.
- Sin decodificacion especulativa: el paquete no la implementa, lo que limita la latencia de decodificacion frente a configuraciones que si la usan.
- Limite de salida de 4096 tokens por peticion (preset `max_tokens`), aunque el contexto de entrada sea de 131.072.
- Solo 4 peticiones concurrentes; no es una solucion para servir a muchos usuarios simultaneos.
- El gate de correccion `golden` no es coincidencia exacta con llama.cpp en todos los prompts: 10 coincidencias exactas de 24 y divergencias en empates cercanos (diferencia maxima de log-probabilidad de 0,24). Los resultados pueden diferir ligeramente de otras implementaciones.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan evaluaciones de sesgo ni de seguridad en la informacion proporcionada; deben asumirse los del modelo gpt-oss-120b original.
- Idiomas soportados no declarados en la model card; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy pequeno, sin validacion independiente de las cifras del autor.
- Licencia Apache 2.0 permite uso comercial, pero el paquete depende de componentes (hrx-loom, Loom) cuyos terminos deben revisarse por separado.

## Enlaces

- Repositorio del paquete: https://huggingface.co/jcoleman42/gpt-oss-120b-MXFP4-loom
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Checkpoint GGUF de referencia: https://huggingface.co/ggml-org/gpt-oss-120b-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Build de llama.cpp ROCm usado como referencia: https://github.com/lemonade-sdk/llamacpp-rocm
