# loom-fun-staging/Qwen4-35B-A3B-Loom-gfx1150

## Resumen

Qwen4-35B-A3B-Loom-gfx1150 es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen4-35B-A3B-Q4_K_M.gguf`, publicado por el usuario `loom-fun-staging` y generado sobre una GPU AMD Radeon 890M (gfx1150) mediante el flujo de trabajo loom-skills. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de inferencia optimizado para el runtime Loom (`loom-serve`), orientado a ejecutar un modelo Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE) en hardware AMD con memoria unificada.

El problema que resuelve es concreto: el GGUF completo ocupa 33,5 GiB y no cabe en la GTT de 27 GiB de un equipo con 32 GB de RAM, por lo que llama.cpp ROCm rechaza cargarlo. Loom lo sirve transmitiendo (streaming) la tabla n-gram de 26,8 GiB desde el checkpoint y gestionando un presupuesto de memoria de 28,5 GB con pool elástico, lo que permite servir hasta 32.768 tokens por peticion en una Radeon 890M, frente a una longitud de contexto nativa de 1.048.576 tokens.

Su relevancia es de nicho pero clara para quien desarrolla sobre APUs AMD: demuestra inferencia de un MoE de 35B en un portatil con 32 GB de RAM, con decodificacion especulativa basada en MTP (multi-token prediction, profundidad 3) y un rendimiento medido de 28,0 tok/s en decodificacion de prompt corto y 655-714 tok/s en prefill de documentos de 1k a 8k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; detalles de capas no disponibles |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens nativos; 32.768 tokens por peticion en Radeon 890M con `--pool_backing=elastic` y presupuesto de 28,5 GB |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`); el checkpoint base es `Qwen4-35B-A3B-Q4_K_M.gguf` |
| Modelo base | loom-fun/Qwen4-35B-A3B-GGUF |
| Runtime | hrx-loom 0.3.0 (hrx-system e2c41a7), `loom-serve` |
| Hardware objetivo | AMD Radeon 890M (gfx1150), Ryzen AI 9 HX 375, 32 GB LPDDR5X-7500 |
| Decodificacion especulativa | Si, MTP con profundidad 3 (acceptance medida: 33 % en decode corto, 36 % a 2k de contexto) |
| Descargas en Hugging Face | 47 |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se documentan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o alguna fase de alineamiento. Lo unico que se puede afirmar es lo que indica el nombre y la model card: se trata de un Qwen4-35B-A3B, es decir, un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, distribuido como GGUF cuantizado en Q4_K_M.

La innovacion tecnica del artefacto esta en la capa de ejecucion, no en los pesos. Loom sustituye la carga residente completa del GGUF por streaming de la tabla n-gram (26,8 GiB) desde el checkpoint, con slabs de asignacion separados para estado (`--state_slab_bytes=8mib`) y pesos (`--weight_slab_bytes=64mib`), y un pool de memoria elastico dentro del presupuesto `--memory_bytes=28500000000`. Ademas activa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo pero reduce la latencia de sincronizacion. La decodificacion especulativa usa MTP con profundidad 3 en las filas de un solo flujo; en el escenario de 4 flujos paralelos, una compuerta de drafting decide si se aplica o no, y la medicion de 4 flujos se hizo sin drafting.

## Capacidades

- Generacion de texto y razonamiento conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de pensamiento opcional, controlable con `chat_template_kwargs: {"enable_thinking": false}`; la model card menciona etiquetas think en el template de chat.
- Contexto muy largo: 1.048.576 tokens nativos, con 32.768 tokens por peticion en el hardware de referencia.
- Decodificacion especulativa con MTP para acelerar la generacion en un solo flujo.
- Servicio concurrente: hasta 4 flujos en paralelo con agregado de 56,6 tok/s en el hardware medido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Vision y audio: no disponibles; no se mencionan modalidades adicionales.

## Casos de uso

- Asistente conversacional local en portatil AMD: el modelo se sirve con `loom-serve` sobre una Radeon 890M con 32 GB de RAM y atiende peticiones por API OpenAI en `127.0.0.1:8080`, lo que permite integrarlo en clientes de chat locales sin GPU dedicada.
- Procesamiento de documentos largos en el borde: con 32.768 tokens por peticion y un prefill de 660-714 tok/s en documentos de 8k a 16k tokens, es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no caben en modelos de contexto corto.
- Analisis de codigo en repositorios medianos: la ventana efectiva de 32k tokens permite cargar varios ficheros completos en una sola peticion; el modo de pensamiento opcional permite desactivar el razonamiento extendido cuando se prioriza latencia.
- Servicio multiusuario ligero: con 4 flujos concurrentes y 56,6 tok/s agregados en la Radeon 890M, puede atender a un equipo pequeno en tareas de generacion y clasificacion de texto sin salir a la nube.
- Evaluacion de modelos MoE en hardware de consumo: el paquete sirve como banco de pruebas reproducible para medir decodificacion especulativa MTP y comparar Loom frente a llama.cpp ROCm con el mismo GGUF.
- Prototipado de pipelines de IA generativa con requisitos de privacidad: al ejecutarse integramente en local sobre memoria unificada, evita enviar datos sensibles a APIs externas, algo relevante en entornos sanitarios, legales o industriales.
- Integracion en flujos de CI con presupuesto de memoria acotado: el parametro `--memory_bytes` fija un techo explicito de 28,5 GB y el pool elastico crece bajo demanda, lo que facilita ejecutar el modelo en maquinas compartidas con otros procesos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD Ryzen AI 9 HX 375 con Radeon 890M (gfx1150), 32 GB LPDDR5X-7500, Ubuntu 26.04.1, hrx-loom 0.3.0, comparadas con llama.cpp ROCm `llamacpp-rocm/b1397` usando el mismo GGUF y las mismas peticiones. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 28,0 | no disponible (llama.cpp ROCm no cabe en la GTT) | 67 % |
| Decode tok/s, contexto 2k | 26,4 | no disponible | 61 % |
| Decode tok/s, contexto 32k | no disponible | no disponible | no disponible |
| Prefill tok/s, documento 1k | 655,0 | no disponible | 16 % |
| Prefill tok/s, documento 2k | 714,6 | no disponible | 17 % |
| Prefill tok/s, documento 8k | 709,3 | no disponible | 18 % |
| Prefill tok/s, documento 16k | 660,3 | no disponible | 17 % |
| Prefill tok/s, documento 32k | no disponible | no disponible | no disponible |
| 4 flujos, decode agregado tok/s | 56,6 | no disponible | 48 % |
| Tokens redactados aceptados (speculative decoding) | 33 % (decode corto), 36 % (2k) | no aplica | no aplica |

Notas de metodologia relevantes: el roofline se calcula para este GGUF en Radeon 890M a 96 GB/s y 24 TFLOP/s; las filas de un flujo usan MTP profundidad 3 en Loom y sin drafting en llama.cpp ROCm, por lo que no son comparaciones equivalentes; llama.cpp ROCm no pudo medirse porque exige mantener residentes los 33,5 GiB del GGUF, por encima de la GTT de 27 GiB. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el presupuesto de servicio recomendado es `--memory_bytes=28500000000` (unos 26,5 GiB). El GGUF completo ocupa 33,5 GiB, de los cuales 26,8 GiB corresponden a la tabla n-gram que Loom transmite desde el checkpoint.
- Memoria del sistema: requiere una GTT de al menos 27 GiB, lo que en la practica exige un equipo con 32 GB de RAM (`sudo amd-ttm --set 27` y reinicio).
- GPU de referencia: AMD Radeon 890M (gfx1150) integrada en Ryzen AI 9 HX 375, equipo HP OmniBook Ultra 14. No hay datos de rendimiento para otras GPU.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; la model card no reporta mediciones en esas tarjetas.
- Cabe en GPU de consumo: si, en el sentido de que funciona en una APU con memoria unificada de 32 GB; no hay datos sobre GPUs de consumo con VRAM dedicada.
- Opciones de despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch huggingface:loom-fun-staging/Qwen4-35B-A3B-Loom-gfx1150:chat-gfx1150`. llama.cpp ROCm no es una alternativa valida en este hardware porque no cabe en la GTT. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 28,0 tok/s en decode de prompt corto, 26,4 tok/s a 2k de contexto, 56,6 tok/s agregados con 4 flujos y 655-714 tok/s de prefill en documentos de 1k a 8k tokens.
- Ajustes de servicio documentados: `--pool_backing=elastic`, `--state_slab_bytes=8mib`, `--weight_slab_bytes=64mib`, `--device=amdgpu://?completion_spin_ns=4294967295`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Loom-gfx1150 (este paquete) | 35B totales / 3B activos | 1.048.576 nativos; 32.768 por peticion en Radeon 890M | 28,0 tok/s decode corto; 655-714 tok/s prefill 1k-8k en Radeon 890M | MIT | Hugging Face, 47 descargas |
| loom-fun/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos | no disponible | no disponible | MIT (heredada) | Hugging Face |
| llama.cpp ROCm b1397 con el mismo GGUF | 35B totales / 3B activos | no disponible | No medible en Radeon 890M: no cabe en la GTT de 27 GiB | MIT (del modelo) | Repositorio llama.cpp |
| Otros modelos Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

La comparativa se limita al propio modelo base y al runtime alternativo, porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria ni mediciones en GPU dedicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasas de alucinacion para este checkpoint.
- Limitaciones de contexto: aunque el contexto nativo es de 1.048.576 tokens, en la Radeon 890M el paquete sirve como maximo 32.768 tokens por peticion; no hay mediciones para contexto de 32k (decode y prefill aparecen como no disponibles).
- Limitaciones de idioma: la model card no declara idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; el paquete hereda la licencia del modelo base.
- Dependencia de hardware y sistema: el paquete esta generado y medido para gfx1150 (Radeon 890M) sobre Ubuntu 26.04.1 con Linux 7.0.0-48-generic; requiere ajustar la GTT a 27 GiB con `amd-ttm`, lo que implica reinicio y permisos de administrador.
- Configuracion de espera activa: `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en vuelo en la GPU; en equipos compartidos puede ser preferible reducir ese valor a costa de latencia.
- Comparaciones no equivalentes: las cifras frente a llama.cpp ROCm usan decodificacion especulativa en Loom y no en llama.cpp, y llama.cpp no pudo medirse en este hardware por falta de memoria; no deben interpretarse como una comparacion de rendimiento entre runtimes en igualdad de condiciones.
- Madurez del artefacto: 47 descargas, 0 likes, creado y actualizado en diciembre de 2026, en un repositorio de staging (`loom-fun-staging`), lo que sugiere un estado experimental sin validacion comunitaria amplia.
- Ausencia de datos de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni de tool calling, por lo que no se recomienda su uso en produccion sin una evaluacion propia de la tarea objetivo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/Qwen4-35B-A3B-Loom-gfx1150
- Modelo base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Fichero de metricas crudas `info.json` del paquete: https://huggingface.co/loom-fun-staging/Qwen4-35B-A3B-Loom-gfx1150/blob/main/info.json
