# 1bit-MONSTER/qwen2.5-coder-32b-instruct-loom

## Resumen

`qwen2.5-coder-32b-instruct-loom` no es un modelo nuevo, sino un paquete de despliegue para el checkpoint GGUF oficial `Qwen/Qwen2.5-Coder-32B-Instruct-GGUF` en cuantizacion Q4_K_M, empaquetado por el autor 1bit-MONSTER para el runtime Loom de AMD. El modelo subyacente es Qwen2.5-Coder-32B-Instruct, un transformer denso de 32.000 millones de parametros desarrollado por Alibaba Qwen, especializado en generacion y razonamiento de codigo, con una ventana de contexto de 131.072 tokens.

La relevancia de esta publicacion es el empaquetado en si: incluye programas `.loom` y un `model.json` generados con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), y expone el modelo mediante una API compatible con OpenAI (`/v1/chat/completions`) con soporte de tool calling. El autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, con mejoras de hasta +131 % en prefill de 32k y +86 % en decodificacion con contexto de 32k.

El interes practico esta en servir un modelo de codigo de 32B en hardware de consumo AMD con memoria unificada, sin GPU discreta de datacenter, manteniendo contexto largo y concurrencia de 4 peticiones. La licencia del paquete es MIT y la del modelo base tambien es Apache-2.0 segun Qwen (el paquete declara MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder), decodificador con RoPE; empaquetado para runtime Loom (IREE) |
| Parametros totales | 32.000 millones (32B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete); el GGUF base admite otras cuantizaciones estandar de llama.cpp |
| Idiomas soportados | no disponible en la informacion proporcionada (Qwen2.5-Coder esta orientado a codigo e ingles principalmente) |
| Licencia | MIT (paquete); modelo base Qwen2.5-Coder-32B-Instruct bajo Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como `.loom` + `model.json` |
| Max tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Radeon 8060S |
| API | OpenAI-compatible `/v1/chat/completions` con `tools`/`tool_calls` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2.5-Coder-32B-Instruct, es un transformer denso de tipo decoder-only de la familia Qwen2.5, entrenado por Alibaba Qwen sobre un corpus masivo centrado en codigo y texto tecnico. La model card del paquete no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion corresponde a la model card original de Qwen, no incluida aqui. El checkpoint se distribuye en cuantizacion Q4_K_M, que reduce el peso a aproximadamente 19-20 GB en disco.

La innovacion de esta publicacion no esta en el modelo sino en el runtime: Loom (basado en IREE, del ecosistema ROCm/hrx-system) compila y sirve el GGUF sobre la GPU integrada de Strix Halo. El paquete incluye un preset con pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`). No se aplica decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter para este modelo exacto). Las mediciones del autor se realizaron sin barrido de ajustes en ninguno de los dos motores, comparando el preset del paquete contra los valores por defecto de llama.cpp ROCm.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, con especial enfasis en Python, JavaScript, TypeScript, Java, C++, Go y Rust (heredado de Qwen2.5-Coder).
- Razonamiento sobre codigo: explicacion, refactorizacion, depuracion y generacion de tests.
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`).
- Conversacion multi-turno con contexto de hasta 131.072 tokens por peticion.
- Concurrencia de 4 peticiones simultaneas en el servidor Loom.
- API compatible con OpenAI para integracion directa con SDKs existentes.
- No soporta modo de razonamiento/thinking (marcado como no aplicable en la model card).
- No soporta entrada de imagen ni audio (no aplicable).
- No soporta decodificacion especulativa en este paquete.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en IDE o CLI: el modelo puede completar, explicar y refactorizar fragmentos de codigo con contexto de hasta 131k tokens, suficiente para incluir varios ficheros de un repositorio en una sola peticion.
- Generacion de tests automatizados: dado un modulo y su documentacion, el modelo produce suites de pruebas unitarias; el tool calling permite integrarlo en pipelines que ejecuten los tests y devuelvan resultados al modelo para iterar.
- Revision de codigo en CI/CD: servir el modelo en un runner con GPU Strix Halo y exponerlo via API OpenAI permite lanzar revisiones automaticas de pull requests con contexto del diff completo.
- Migracion y traduccion entre lenguajes: convertir codigo de un lenguaje a otro o actualizar APIs obsoletas, aprovechando la ventana de contexto para procesar ficheros completos sin truncar.
- Agente de automatizacion de tareas de desarrollo: con tool calling, el modelo puede encadenar llamadas a herramientas (lectura de ficheros, ejecucion de comandos, consulta de documentacion) en flujos multi-paso.
- Documentacion tecnica automatica: generar docstrings, READMEs y comentarios a partir del codigo fuente, con contexto suficiente para cubrir modulos enteros.
- Servicio local para equipos pequenos: desplegado en una estacion de trabajo con Ryzen AI Max+ 395, ofrece 4 peticiones concurrentes y contexto largo sin depender de la nube ni de GPU de datacenter.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime (no de calidad del modelo) comparando Loom frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 10,9 | 11,6 | +6 % | 11,7 | 99 % |
| Decode tok/s, contexto 2k | 8,6 | 11,0 | +28 % | 11,4 | 96 % |
| Decode tok/s, contexto 32k | 4,2 | 7,8 | +86 % | 8,2 | 95 % |
| Prefill tok/s, documento 1k | 268,4 | 421,0 | +57 % | 694,5 | 61 % |
| Prefill tok/s, documento 2k | 237,5 | 437,5 | +84 % | 687,4 | 64 % |
| Prefill tok/s, documento 8k | 217,6 | 379,7 | +74 % | 647,4 | 59 % |
| Prefill tok/s, documento 16k | 170,3 | 322,5 | +89 % | 600,8 | 54 % |
| Prefill tok/s, documento 32k | 112,1 | 259,1 | +131 % | 525,3 | 49 % |
| 4 streams, decode agregado tok/s | 35,6 | 43,8 | +23 % | 46,4 | 94 % |

Metodologia declarada: misma maquina (AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04), misma sesion, mismos prompts, mediana de 1 sesion, sin barrido de ajustes en ninguno de los dos motores. El roofline se calcula a 228 GB/s y 44 TFLOP/s sostenidos a 85 W. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_M ocupa aproximadamente 19-20 GB; en Strix Halo se usa memoria unificada, por lo que el modelo cabe en la memoria del sistema compartida con la GPU.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S (gfx1151). Es el hardware en el que se genero y midio el paquete.
- GPU discretas: no disponible en la informacion proporcionada; el paquete esta orientado a la GPU integrada de Strix Halo via Loom/IREE.
- Cabe en GPU de consumo: si, en equipos con memoria unificada de al menos 32 GB (Strix Halo); en GPU discretas de consumo no hay datos.
- Despliegue: runtime Loom (`hrx-loom[hf]==0.3.0`), servido con `loom-serve`; el GGUF base tambien puede servirse con llama.cpp u otros motores compatibles GGUF, aunque las mediciones del autor son contra llama.cpp ROCm.
- En hosts con memlock bajo (8 MiB), el autor recomienda lanzar `loom-serve` via `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Latencia y throughput: decode de 11,6 tok/s en contexto corto y 7,8 tok/s a 32k; prefill de 421 tok/s en 1k y 259 tok/s en 32k; 43,8 tok/s agregados con 4 streams (datos del autor en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen2.5-coder-32b-instruct-loom (este) | 32B denso | 131.072 | MIT (paquete) / Apache-2.0 (base) | GGUF Q4_K_M empaquetado `.loom` | Optimizado para Loom en Strix Halo; tool calling; 4 streams |
| Qwen2.5-Coder-32B-Instruct (GGUF oficial) | 32B denso | 131.072 | Apache-2.0 | GGUF | Checkpoint base sin empaquetar; se sirve con llama.cpp, Ollama, etc. |
| DeepSeek-Coder-V2-Lite-Instruct | 16B totales (2,4B activos, MoE) | 128k | DeepSeek License | safetensors, GGUF | Menor huella de computo por ser MoE; requiere revision de licencia para uso comercial |
| Codestral 22B | 22B denso | 32k | Mistral Non-Production License | safetensors, GGUF | Contexto menor; licencia restrictiva para produccion |

La comparativa de rendimiento de calidad entre estos modelos no esta disponible en la informacion proporcionada; solo se dispone de las mediciones de runtime del autor frente a llama.cpp con el mismo GGUF.

## Limitaciones y advertencias

- El paquete no incluye evidencia de los tests de correctitud (`kernel_tests`, `golden`, `compare`) segun la propia model card; no hay verificacion publicada de que las salidas coincidan token a token con la referencia de llama.cpp.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo en BF16/FP16; para tareas de codigo sensibles puede degradar ligeramente la calidad.
- No hay datos publicados de benchmarks de calidad (HumanEval, MMLU, etc.) en esta publicacion; no se puede evaluar el rendimiento real del modelo a partir de la ficha del paquete.
- El modelo esta orientado principalmente a codigo e ingles; el soporte multilingue no esta documentado en la informacion disponible.
- No soporta modo thinking, vision ni audio.
- La licencia del paquete es MIT, pero el modelo base Qwen2.5-Coder-32B-Instruct se distribuye bajo Apache-2.0; conviene verificar los terminos del checkpoint original para uso comercial.
- El rendimiento medido corresponde a un unico hardware (Strix Halo) y a una sola sesion (mediana de 1); la variabilidad entre ejecuciones no esta cuantificada mas alla de la tolerancia de +-3 % declarada.
- El despliegue requiere el runtime Loom y ajustes especificos del host (memlock, io_uring); no es un paquete plug-and-play en cualquier entorno.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs y librerias poco comunes; conviene validar el codigo generado.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/1bit-MONSTER/qwen2.5-coder-32b-instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
