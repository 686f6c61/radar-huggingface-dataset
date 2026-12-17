# johnlockejrr/Flint-v1.1-loom

## Resumen

Flint-v1.1-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por johnlockejrr a partir del checkpoint GGUF sin modificar `ggml-org/Flint-v1.1-GGUF`, en su cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune propio: es un empaquetado optimizado para ejecutar el modelo base Flint-v1.1 sobre GPUs AMD, concretamente en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151), usando el runtime Loom (`hrx-loom`).

El modelo subyacente es un transformer de arquitectura mixture-of-experts (MoE), segun indican las etiquetas del repositorio y las referencias a enrutamiento de expertos en la metodologia de rendimiento. El interes practico del paquete es el rendimiento: frente a llama.cpp ROCm sobre la misma maquina y el mismo GGUF, Loom reporta incrementos de entre el 19 % y el 31 % en decodificacion y de hasta el 129 % en prefill, con una ventana de contexto de 262.144 tokens por peticion y hasta 4 peticiones concurrentes.

Es relevante ahora porque demuestra una via alternativa de inferencia local para hardware AMD integrado con memoria unificada, con API compatible con OpenAI y soporte de tool calling, sin necesidad de recompilar ni recalibrar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programa Loom (`.loom` + `model.json`) |
| Modelo base | ggml-org/Flint-v1.1-GGUF |
| Libreria / runtime | loom (`hrx-loom==0.3.0`) |
| Concurrencia | 4 peticiones simultaneas |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico que se puede afirmar es que Flint-v1.1 es un modelo MoE, inferido de las etiquetas `moe` y de la roofline del paquete, que asume que las cuatro secuencias concurrentes enrutan a los mismos expertos.

En cuanto a la innovacion tecnica, el valor anadido esta en el runtime Loom, no en el modelo. El paquete incluye un preset de ejecucion con dos opciones destacadas: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y que es la configuracion usada en las mediciones publicadas; y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto con API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling / function calling con el esquema OpenAI de `tools` y `tool_calls`.
- Modo de razonamiento siempre activo: el modelo emite etiquetas think de forma permanente; no existe control de "reasoning effort".
- Contexto de 262.144 tokens por peticion.
- Concurrencia de 4 peticiones simultaneas.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Sin entrada de imagen ni de audio; sin salida de audio.
- Sin decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesado de documentos extensos en local: con 262.144 tokens de contexto por peticion, el modelo puede ingerir contratos, expedientes o bases de codigo completas en una sola pasada, sin troceado ni recuperacion externa. El prefill medido (2.074-2.861 tokens/s segun el tamano del documento) hace viable el analisis de documentos de decenas de miles de tokens en hardware de escritorio.
- Asistente de programacion con acceso a herramientas: el soporte de `tools` y `tool_calls` permite conectar el modelo a un ejecutor de comandos, un sistema de ficheros o una API de repositorio, de modo que resuelva tareas de varios pasos (leer, editar, ejecutar tests) en un bucle de agente.
- Atencion al cliente automatizada: la ventana de 262.144 tokens permite mantener historiales de conversacion muy largos y adjuntar manuales o politicas de la empresa en el mismo prompt, con 4 conversaciones concurrentes por instancia.
- Analisis de codigo y revision de pull requests: el modo de razonamiento siempre activo es adecuado para tareas que requieren justificar decisiones, y el contexto largo permite comparar el diff con el resto del repositorio.
- Generacion aumentada por recuperacion (RAG) de alta precision: al caber decenas de fragmentos recuperados en un unico prompt, se reduce la dependencia de un reranker y se simplifica el pipeline.
- Despliegue en estaciones de trabajo AMD sin GPU dedicada: al ejecutarse sobre Strix Halo con memoria unificada, el paquete sirve para entornos de desarrollo o laboratorio donde no hay acceso a CUDA ni a GPUs de centro de datos.
- Evaluacion comparativa de runtimes: el paquete sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-02 en un AMD Ryzen AI Max+ 395 con Radeon 8060S, Pop!_OS 24.04, con `hrx-loom` 0.3.0, frente a llama.cpp ROCm `llamacpp-rocm/b1387` con los argumentos `-ngl 99 -cram 0 -c 35024 -kvu -np 4`. Valores en tokens por segundo; la columna de margen es Loom frente al mejor backend medido de llama.cpp.

| Metrica | llama.cpp | Loom | Margen | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode, prompt corto | 58,3 | 76,2 | +31 % | 100,7 | 76 % |
| Decode, contexto de 2k | 54,8 | 71,3 | +30 % | 96,7 | 74 % |
| Decode, contexto de 32k | 46,8 | 55,5 | +19 % | 70,8 | 78 % |
| Prefill, documento de 1k | 1332,2 | 2351,6 | +77 % | 9092,9 | 26 % |
| Prefill, documento de 2k | 1280,6 | 2795,8 | +118 % | 8868,0 | 32 % |
| Prefill, documento de 8k | 1282,0 | 2860,8 | +123 % | 7783,6 | 37 % |
| Prefill, documento de 16k | 1107,7 | 2537,8 | +129 % | 6692,4 | 38 % |
| Prefill, documento de 32k | 910,5 | 2074,5 | +128 % | 5226,9 | 40 % |
| 4 flujos, decode agregado | 154,8 | 194,7 | +26 % | 387,0 | 50 % |
| Decodificacion especulativa | n/a | n/a | n/a | n/a | n/a |

Notas de metodologia: mismos prompts, misma maquina y misma sesion; Loom servido con espera activa; medianas de 1-2 sesiones (4 flujos: mediana de 1); sin barrido de ajuste en ninguno de los dos motores; roofline calculada para Strix Halo (gfx1151) a 228 GB/s y 44 TFLOP/s sostenidos a 85 W. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: no se indica el tamano del fichero Q4_K_M en la informacion disponible. El modelo se ejecuta sobre memoria unificada en Strix Halo, por lo que no hay una cifra de VRAM dedicada publicada.
- GPU de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S Graphics (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W. Es el unico hardware con mediciones publicadas.
- GPU consumer: el paquete esta orientado a AMD; no hay datos de ejecucion en GPUs NVIDIA ni en tarjetas consumer discretas.
- Opciones de despliegue: `hrx-loom` (instalacion con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch` y servicio con `loom-serve --model=Flint-v1.1 '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. El GGUF base es compatible con llama.cpp, pero las cifras de rendimiento superiores corresponden exclusivamente a Loom.
- Latencia y throughput: decode de 76,2 tokens/s con prompt corto y 55,5 tokens/s con 32k de contexto; prefill de 2.074 a 2.861 tokens/s; 194,7 tokens/s agregados con 4 flujos concurrentes.
- La espera activa (`completion_spin_ns`) consume CPU mientras hay trabajo en vuelo en la GPU; en entornos con CPU compartida conviene valorar su coste.

## Comparativa con modelos similares

No hay datos suficientes para comparar con modelos de la misma categoria, ya que no se publican parametros totales ni activos de Flint-v1.1. La unica comparativa disponible es de runtime, no de modelo:

| Aspecto | Flint-v1.1-loom (Loom) | Flint-v1.1-GGUF en llama.cpp ROCm | Flint-v1.1-GGUF en llama.cpp Vulkan |
|---|---|---|---|
| Modelo | Flint-v1.1 Q4_K_M | Flint-v1.1 Q4_K_M | Flint-v1.1 Q4_K_M |
| Decode, prompt corto | 76,2 tok/s | 58,3 tok/s | no disponible |
| Prefill, 8k | 2860,8 tok/s | 1282,0 tok/s | no disponible |
| 4 flujos agregados | 194,7 tok/s | 154,8 tok/s | no disponible |
| Licencia | MIT | MIT (heredada del base) | MIT (heredada del base) |
| Formato | Paquete Loom | GGUF | GGUF |

## Limitaciones y advertencias

- El paquete depende de un runtime concreto (`hrx-loom==0.3.0`) y de un dispositivo AMD (`amdgpu://`); no es un checkpoint portable mas alla del GGUF base que empaqueta.
- Las mediciones de rendimiento proceden de una unica maquina nombrada (Ryzen AI Max+ 395) y, en el caso de 4 flujos, de una sola sesion; no hay datos en otras GPUs.
- No se publican parametros, datos de entrenamiento, idiomas soportados ni resultados de benchmarks de calidad del modelo base, lo que impide evaluar su precision frente a alternativas.
- El modo de razonamiento esta siempre activo y no es configurable, lo que incrementa el consumo de tokens de salida en tareas simples.
- No hay decodificacion especulativa disponible: no existe cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; al ser un modelo de generacion de texto sin datos de evaluacion, deben asumirse los riesgos habituales y validarse en el caso de uso concreto.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base `ggml-org/Flint-v1.1-GGUF`, ya que el paquete la hereda y no se detalla en la informacion disponible.
- La espera activa de finalizaciones de GPU consume CPU de forma continua durante la inferencia; en servidores con cargas concurrentes puede degradar otras tareas.
- La roofline de 4 flujos asume que las cuatro secuencias enrutan a los mismos expertos; es una cota superior, no un rendimiento garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnlockejrr/Flint-v1.1-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
