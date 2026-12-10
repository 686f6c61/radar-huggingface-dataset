# Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw

## Resumen

Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw es una compilacion cuantizada y optimizada del modelo multimodal Qwen4-35B-A3B, publicada por el usuario Gerombo bajo licencia Apache-2.0. Parte de la variante sin censura nokeepai/Qwen4-35B-A3B-Unbound, que a su vez deriva del modelo oficial Qwen/Qwen4-35B-A3B. El resultado es un artefacto orientado a un caso de uso muy concreto: ejecutar un modelo MoE de gran tamano en una unica GPU de consumo NVIDIA RTX 3090 (24 GB, arquitectura Ampere sm_86) con 64-96 GB de RAM de sistema.

El modelo emplea una arquitectura Mixture-of-Experts (tag qwen4_moe) con atencion dispersa de contexto largo, soporte multimodal de vision mediante un proyector Qwen3-VL y un cabezal de prediccion multi-token (MTP v6) integrado para decodificacion especulativa. El formato de pesos es FITQ 1.0 a 4.0 bits por peso, un formato propietario del ecosistema Project Maya, con un peso de repositorio de 41.9 GB. La ventana de contexto declarada alcanza 256K tokens, con extension hasta 512K-1M mediante streaming de paginas KV a RAM.

Su relevancia radica en la ingenieria de despliegue: mantiene los 10.240 expertos enrutados residentes en VRAM, delega la tabla PLE n-gram de 20.80 GiB a RAM de sistema y ejecuta la torre de vision en CPU, de modo que el modelo completo cabe en 24 GB de VRAM. Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para el motor de inferencia maya-qwen4moe y no para pipelines estandar de Hugging Face Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (qwen4_moe) con atencion dispersa, cabezal MTP y torre de vision Qwen3-VL |
| Parametros totales | 446.571.248 (dato de safetensors del repo; la denominacion comercial es 35B-A3B) |
| Parametros activos | 3B (segun denominacion A3B; no se detalla el desglose exacto en la informacion disponible) |
| Longitud de contexto | 256K tokens nativos; 512K-1M con streaming de KV a RAM |
| Tipos de cuantizacion | FITQ 1.0 a 4.0 bpw; int8row para PLE; BF16 exacto para 168 matrices HC/PLE; KV cache F16 o Q8 |
| Idiomas soportados | Ruso (ru), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ (model.fitq), con mmproj en GGUF (Q8_0 y BF16) para vision |

## Arquitectura y entrenamiento

La base es un transformer MoE con atencion dispersa de contexto largo. El modelo incorpora 10.240 expertos enrutados, todos residentes en VRAM en esta compilacion, y una tabla de embeddings PLE (per-layer token embedding) de 160.003.584 x 128 elementos almacenada como int8row en 128 shards. La variante Unbound procede de un ajuste fino del modelo oficial Qwen4-35B-A3B; la model card no detalla el volumen de tokens de preentrenamiento ni la composicion exacta del dataset, aunque menciona datos de calibracion y trayectorias on-policy para el drafter.

La innovacion principal es el drafter MTP v6, afinado on-policy sobre aproximadamente 3.240 trayectorias (ruso, codigo C++20/Python/Rust, etiquetas think, tool_call, matematicas y prompts tecnicos), con vocabulario completo de 248.320 tokens y capacidad centrada en K=4. Se empaqueta en formato packed4 t4:1x:constrained con Fisher H_out bilateral. Ademas, 168 matrices Hyper-Connection y PLE se promocionan a BF16 exacto (324 MiB) para activar la ruta DP4A INT8 del motor Maya, y el proyector de vision Qwen3-VL se ejecuta en CPU. No se documentan fases de RLHF o DPO especificas en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multilingue en ruso, ingles y chino.
- Razonamiento con modo thinking (etiquetas think) y control de esfuerzo de razonamiento (reasoning_effort).
- Generacion de codigo en C++20, Python y Rust.
- Razonamiento matematico.
- Tool calling y function calling con formato tool_call validado al 100% en las pruebas del autor.
- Vision image-text-to-text mediante proyector Qwen3-VL ejecutado en CPU.
- Contexto largo de hasta 256K tokens nativos, con extension a 512K-1M por streaming de KV.
- Decodificacion especulativa integrada (MTP v6, K=4) con aceptacion del 80% en posicion 1.
- Variante sin censura (uncensored/Heretic) con rechazo moralizante reducido segun auditoria del autor.

## Casos de uso

- Asistencia de codigo en produccion sobre hardware de consumo: el modelo genera C++20, Python y Rust a 263 tok/s con MTP K=3 en una RTX 3090, lo que permite integrarlo en bucles de autocompletado o revision de parches sin GPU de datacenter.
- Analisis de repositorios con contexto largo: con 256K tokens nativos y extension a 512K-1M, puede procesar arboles de codigo completos o historiales de incidencias extensos en una sola pasada.
- Atencion al cliente multilingue en ruso, ingles y chino: la ventana de contexto permite conversaciones multi-turno largas, y la tabla PLE int8 preserva terminologia rara y gramatica limpia en ruso.
- Procesamiento de documentos con imagenes: la torre de vision Qwen3-VL en CPU (0,68 s por imagen, 0 MiB de VRAM) permite extraer informacion de capturas, diagramas o formularios sin consumir memoria de GPU.
- Agentes con tool calling: el 100% de tool_call validos reportado por el autor lo hace apto para orquestacion de agentes multi-paso con APIs externas.
- Despliegue en estaciones de trabajo con una sola GPU: el footprint de ~17,1 GiB en VRAM deja margen para KV cache de 128K F16 o 256K Q8, lo que encaja en equipos con RTX 3090 y 64-96 GB de RAM.
- Generacion de JSON estructurado: 247,3 tok/s con MTP K=4 y 85,7% de aceptacion en tareas de salida estructurada, util para pipelines de extraccion de datos.

## Benchmarks y rendimiento

Los datos publicados por el autor son de velocidad de inferencia en 1x RTX 3090 (24 GB GDDR6X, 350 W, Ryzen 7 5700X, 96 GB DDR4-3200, contexto 256K) con el motor maya-qwen4moe y PP2048:

| Carga de trabajo | Velocidad (tok/s) | Aceptacion MTP | Notas |
|---|---:|---:|---|
| Decodificacion simple (K=0, C++20) | 139,6 | — | +166% frente a baseline T_FITQ HC (52,4 tok/s) |
| Codigo C++20 (T=0.0, K=3) | 263,0 | 75,5% (312/413) | Igual al pico sm_86 e76abb81 |
| JSON estructurado (T=0.0, K=4) | 247,3 | 85,7% | 100% residente en 24 GB VRAM (23.273 MiB) |
| C++20 + ruso (T=0.6, K=4) | 193,3 | 64,3% (292/454) | Muestreo estocastico, presence_penalty=0.12 |
| Prefill en frio ~7,4K tokens (kv q8) | 3.447,2 | — | Hasta 7.000-10.000 tok/s con kv f16 |
| Prefill en frio ~14,5K tokens (kv q8) | 3.043,5 | — | Decodificacion posterior a 14,5K: 226,6 tok/s |
| Codificacion de vision (PNG 128x128, CPU) | 0,68 s por imagen | — | 0 MiB de VRAM usada por la torre de vision |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~17,1 GiB de footprint de pesos en GPU, con ~6,5-7,2 GiB libres para KV cache y buffers CUDA Graph y prefill.
- GPU objetivo: 1x NVIDIA RTX 3090 (24 GB, Ampere sm_86). El autor menciona tambien una compilacion hermana para AMD Ryzen AI Max+ 395 (gfx1151, 128 GB UMA).
- RAM de sistema: 64-96 GB recomendados; la tabla PLE int8row ocupa 20,80 GiB en RAM y el proyector de vision se ejecuta en CPU.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB; no se documenta soporte para GPUs con menos VRAM.
- Opciones de despliegue: motor maya-qwen4moe (rama qwen4moe-fitq de Project Maya); no se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks (139,6 tok/s en decodificacion simple, hasta 263 tok/s con MTP en codigo, prefill de 3.000-3.400 tok/s con KV Q8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw (este) | 35B-A3B (MoE) | 256K nativo, 512K-1M extendido | 139,6-263 tok/s en RTX 3090 (datos del autor) | Apache-2.0 | Hugging Face, formato FITQ |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B-A3B (MoE) | no disponible | no disponible | no disponible | Hugging Face, BF16 |
| Qwen/Qwen4-35B-A3B | 35B-A3B (MoE) | no disponible | no disponible | Apache-2.0 | Hugging Face, oficial |
| peasantsmith/Qwen4-35B-A3B-FITQ | 35B-A3B (MoE) | no disponible | no disponible | no disponible | Hugging Face, FITQ de referencia |

No se dispone de datos de benchmarks de calidad para establecer una comparacion cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de nicho: requiere el motor maya-qwen4moe y el formato FITQ; no es cargable directamente en Transformers, vLLM o llama.cpp.
- Cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion independiente por la comunidad.
- El dato de parametros totales de safetensors (446.571.248) no concuerda con la denominacion 35B-A3B; conviene verificar el desglose real antes de planificar recursos.
- Los benchmarks publicados son de velocidad, no de calidad; no hay resultados de MMLU, HumanEval o GSM8K.
- La variante Unbound/Heretic reduce rechazos, lo que puede aumentar el riesgo de contenido inapropiado o inseguro en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Idiomas soportados limitados a ruso, ingles y chino; el castellano no figura entre los idiomas declarados.
- El rendimiento depende de hardware muy concreto (RTX 3090, sm_86); en otras GPUs el comportamiento no esta documentado.
- La licencia Apache-2.0 cubre los pesos, pero el motor Project Maya usa Project Maya Attribution License 1.0 y el formato FITQ tiene especificacion CC BY 4.0, lo que puede imponer condiciones adicionales en despliegues comerciales.
- El contexto extendido a 512K-1M depende de streaming de KV a RAM y puede degradar la latencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo oficial Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Compilacion hermana para AMD Ryzen AI Max+ 395: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF
- Compilacion hermana 122B DGX Spark NVFP4: https://huggingface.co/Gerombo/Qwen3.8-Flash-Next-NVFP4-rvn
- Motor de inferencia Project Maya: https://github.com/mw00/project-maya
- Formato FITQ y verificador: https://github.com/Morrowmake/fitq
- Layout FITQ de referencia: https://huggingface.co/peasantsmith/Qwen4-35B-A3B-FITQ
