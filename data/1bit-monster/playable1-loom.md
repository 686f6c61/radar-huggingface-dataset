# 1bit-MONSTER/playable1-loom

## Resumen

Playable1-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `playable/Playable1-GGUF` (concretamente el archivo `Playable1-q4_k_m.gguf`) para su ejecución sobre GPUs AMD mediante el runtime Loom/IREE. Lo publica el usuario 1bit-MONSTER y está orientado específicamente a hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), donde el autor generó el paquete con el flujo de trabajo loom-skills.

El interés de esta ficha no reside en un modelo nuevo, sino en una receta de inferencia optimizada para una APU con memoria unificada. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta tool calling, una ventana de contexto de 32.768 tokens por petición, hasta 4 peticiones concurrentes y un máximo de 4.096 tokens de salida, con métricas publicadas frente a llama.cpp ROCm en la misma máquina.

La relevancia es práctica: demuestra que en Strix Halo se pueden alcanzar entre el 87 % y el 92 % del techo roofline en decodificación y mejoras de entre +23 % y +114 % en decodificación y prefill respecto a llama.cpp, sin reentrenar ni modificar el GGUF original. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint base `playable/Playable1-GGUF`; el paquete es un envoltorio Loom) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (archivo `Playable1-q4_k_m.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como `.loom` con `model.json`) |
| Concurrencia | 4 peticiones simultáneas |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Tool calling | sí, estilo OpenAI (`tools` y `tool_calls`) |
| Decodificación especulativa | no aplicable (sin cabeza MTP en el GGUF ni drafter para este modelo) |
| Entrada de imagen | no aplicable |
| Entrada/salida de audio | no aplicable |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `playable/Playable1-GGUF`: no se indica si es un transformer denso, un MoE o un modelo híbrido, ni el número de parámetros, capas o cabezas de atención. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

Lo que sí se documenta es la capa de ejecución. Playable1-loom es un paquete Loom que contiene programas `.loom` y una tarjeta `model.json` generados con loom-skills sobre un Ryzen AI Max+ 395. El runtime `hrx-loom` (versión 0.3.0 en el ejemplo de inicio rápido) sirve el GGUF a través de IREE, con opciones como `completion_spin_ns=4294967295` para espera activa de finalizaciones en GPU y `--pool_backing=fixed` para reservar el pool de memoria de forma anticipada. En hosts con `memlock` de 8 MiB se recomienda lanzar `loom-serve` mediante `systemd-run --user` con `SystemCallFilter=~io_uring_setup` para que IREE use su proactor POSIX, o bien elevar `ulimit -l`. No hay innovaciones de arquitectura del modelo propiamente dichas; la innovación está en el motor de inferencia y en el ajuste al roofline de la APU.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI.
- Tool calling y function calling en formato OpenAI (`tools` y `tool_calls`).
- Ventana de contexto de 32.768 tokens por petición, adecuada para documentos largos.
- Concurrencia de hasta 4 peticiones simultáneas con un máximo de 4.096 tokens de salida por petición.
- Modo de razonamiento o thinking: no aplicable según la tabla de características del autor.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter para este modelo).
- Visión: no aplicable. Audio: no aplicable.
- Capacidades multilingües: no disponibles (el campo de idiomas no está declarado).
- Muestreo: no determinado según la documentación del paquete.

## Casos de uso

- Asistente conversacional local en un equipo Strix Halo: el paquete permite levantar un servidor compatible con OpenAI en `127.0.0.1:8080` y consumirlo desde cualquier cliente que hable el protocolo de OpenAI, con 32.768 tokens de contexto y 4 hilos concurrentes, sin depender de la nube.
- Procesamiento de documentos largos en local: con 32.768 tokens de contexto y un prefill medido de 1.140,8 tok/s en documentos de 32k (frente a 561,4 tok/s de llama.cpp), resulta viable resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes que no deben salir de la máquina.
- Agentes con herramientas: el soporte de `tools` y `tool_calls` permite integrar el modelo en bucles de agente que consultan APIs internas, bases de datos o sistemas de ficheros, con la ventaja de que el modelo y las herramientas conviven en el mismo host.
- Generación de código asistida en estación de trabajo: al exponer un endpoint OpenAI, se puede conectar a extensiones de editor o scripts de automatización; la ventana de 32k cubre ficheros y contextos de repositorio medianos.
- Servicio multiusuario ligero: las 4 peticiones concurrentes con 178,9 tok/s agregados en decodificación (frente a 142,4 tok/s de llama.cpp) permiten atender a un pequeño equipo de desarrollo sobre una única APU, sin GPU dedicada.
- Evaluación y benchmarking de motores de inferencia: el paquete incluye metodología reproducible (misma máquina, mismo GGUF, mismos prompts) y una tabla comparativa con llama.cpp ROCm, lo que lo convierte en una referencia útil para comparar runtimes en hardware AMD.
- Prototipado de aplicaciones RAG locales: la combinación de contexto de 32k, API OpenAI y ejecución en memoria unificada facilita montar pipelines de recuperación aumentada sin coste de API externa.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento frente a llama.cpp ROCm en la misma máquina (AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, carga del sistema entre 2,96 y 4,12 en 32 núcleos). Los valores son la mediana de una sesión y la comparación usa el mismo GGUF y los mismos prompts.

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 46,1 | 47,7 | +3 % | 52,2 | 91 % |
| Decode tok/s, contexto 2k | 36,4 | 44,9 | +23 % | 50,8 | 88 % |
| Decode tok/s, contexto 32k | 20,9 | 33,6 | +61 % | 36,7 | 92 % |
| Prefill tok/s, documento 1k | 1161,7 | 1921,7 | +65 % | 3305,3 | 58 % |
| Prefill tok/s, documento 2k | 1126,6 | 1994,1 | +77 % | 3256,0 | 61 % |
| Prefill tok/s, documento 8k | 1018,6 | 1818,9 | +79 % | 2988,5 | 61 % |
| Prefill tok/s, documento 16k | 747,7 | 1598,1 | +114 % | 2693,4 | 59 % |
| Prefill tok/s, documento 32k | 561,4 | 1140,8 | +103 % | 2249,3 | 51 % |
| 4 streams, decode agregado tok/s | 142,4 | 178,9 | +26 % | 206,2 | 87 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas de metodología: el roofline se calcula para este GGUF en Strix Halo (gfx1151) a 228 GB/s y 44 TFLOP/s sostenidos a 85 W. La decodificación especulativa está desactivada en ambos motores porque no hay cabeza MTP en el GGUF ni drafter para este modelo. Los argumentos del servidor llama.cpp ROCm no se registraron. La medición se realizó el 2026-12-03. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete está pensado para memoria unificada de una APU Strix Halo y usa un pool de memoria fijo (`--pool_backing=fixed`). El tamaño exacto del GGUF Q4_K_M no aparece en la información proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151). El paquete se generó y midió en esa plataforma.
- Cabe en GPU de consumo: sí, en el sentido de que corre sobre una APU de consumo de gama alta con memoria unificada; no hay datos de ejecución en RTX 4090, A100, H100 u otras GPU dedicadas.
- Opciones de despliegue: `hrx-loom` (versión 0.3.0 en el ejemplo) con `loom-fetch` y `loom-serve`, sobre IREE. No se mencionan vLLM, TGI, Ollama ni llama.cpp como motores de este paquete, aunque llama.cpp se usa como referencia comparativa.
- Latencia y throughput: decodificación de 47,7 tok/s en prompt corto y 33,6 tok/s con 32k de contexto; prefill de 1.921,7 tok/s en 1k y 1.140,8 tok/s en 32k; 178,9 tok/s agregados con 4 streams. Todo medido en la máquina de referencia con espera activa (`completion_spin_ns=4294967295`).
- Consideraciones de sistema: en hosts con `memlock` de 8 MiB hay que lanzar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS`, o elevar `ulimit -l`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría. La comparación publicada es de motores de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo GGUF, no de modelos distintos.

| Aspecto | Playable1-loom | llama.cpp ROCm sobre el mismo GGUF |
|---|---|---|
| Formato | Paquete `.loom` + `model.json` | GGUF directo |
| Contexto | 32.768 tokens por petición | no disponible en la información |
| Concurrencia | 4 peticiones | 4 hilos en la medición de 4 streams |
| Decode corto | 47,7 tok/s | 46,1 tok/s |
| Decode 32k | 33,6 tok/s | 20,9 tok/s |
| Prefill 32k | 1.140,8 tok/s | 561,4 tok/s |
| Licencia | Apache 2.0 | no aplicable (motor) |
| Disponibilidad | paquete en Hugging Face, 57 descargas | proyecto ampliamente disponible |

## Limitaciones y advertencias

- El paquete es específico de AMD Strix Halo (gfx1151) y del runtime Loom/IREE; no hay evidencia de funcionamiento en otras GPU o en CPU.
- No se han publicado resultados de las puertas de corrección (`kernel_tests`, `golden`, `compare`, `consistency`): la documentación indica "sin evidencia" en todas ellas, por lo que la fidelidad numérica frente a llama.cpp no está verificada.
- El muestreo no está determinado según la tabla de características, lo que introduce incertidumbre sobre el comportamiento reproducible de la generación.
- No hay decodificación especulativa disponible para este modelo, lo que limita el techo de velocidad en decodificación.
- Los datos de arquitectura, parámetros, idiomas y calidad del modelo base no están disponibles en esta ficha; cualquier evaluación de capacidades lingüísticas o de razonamiento debe consultarse en la ficha de `playable/Playable1-GGUF`.
- Riesgo de alucinación y sesgos: no documentados para este paquete; al ser un envoltorio de un GGUF ajeno, hereda los del modelo base.
- Las mediciones se tomaron con carga del sistema (load average 2,96 a 4,12 en 32 núcleos), por lo que los valores publicados son un suelo y no una cifra de máquina en reposo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del checkpoint base `playable/Playable1-GGUF` antes de desplegar en producción.
- El número de descargas (57) y de likes (0) indica un paquete muy reciente y poco contrastado por la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/playable1-loom
- Checkpoint base: https://huggingface.co/playable/Playable1-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
