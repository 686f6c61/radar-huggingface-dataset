# Honkware/Inkling-2-Mini-MATE-8.3GB

## Resumen

Inkling-2-Mini-MATE-8.3GB es una cuantizacion de 3 bits (2,50 bits por peso efectivos) del modelo base thinkingmachines/Inkling-2-Mini, publicada por Honkware bajo el metodo propio MATE (CPTC-TQIR). El modelo base es un transformer MoE con arquitectura "looped": 26.600 millones de parametros totales y 3.300 millones activos por token, con 128 expertos y enrutamiento top-8 sobre 24 capas fisicas que se visitan 48 veces. La cuantizacion reduce el checkpoint a 7,82 GB, lo que permite ejecutarlo en GPUs de consumo con 12-16 GB de VRAM a 32K de contexto.

La relevancia de esta ficha es doble. Por un lado, demuestra que un MoE de 26,6B puede comprimirse agresivamente manteniendo una perplejidad razonable en wikitext-2 (5,813 frente a 5,431 del modelo de referencia, un incremento de 0,382). Por otro, introduce un ecosistema de inferencia poco habitual: la libreria `mate-llm` con backend CUDA nativo y un runtime C++20 (`mate-serve`), ademas de un drafter MTP (DSpark/DFlare) empaquetado para decodificacion especulativa con verificacion exacta en modo greedy.

El modelo esta pensado para generacion de texto y conversacion en ingles, con licencia Apache 2.0 y un enfoque claro hacia despliegues con VRAM limitada. No obstante, la cuantizacion a 2,50 bpw introduce una perdida medible de fidelidad (KLD de 0,1201 y top-1 del 86,78 % frente al base), por lo que su uso en produccion debe sopesarse frente a la variante de 13 GB del mismo autor, que conserva mejor la distribucion original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (looped MoE): 24 capas fisicas, 48 visitas logicas |
| Parametros totales | 26,6B |
| Parametros activos | 3,3B (128 expertos, top-8) |
| Longitud de contexto | 32K (segun desglose de memoria del autor) |
| Tipos de cuantizacion | MATE CPTC-TQIR mixta: expertos enrutados a 2/3/4 bits, 2,50 bpw efectivos; embeddings y drafter MTP en BF16/FP16 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.mate.safetensors`, `inkling_buffers.safetensors`, `mtp_drafter.safetensors` (formato MATE, no GGUF) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con reutilizacion de capas: un nucleo de 24 capas fisicas que se recorren 48 veces (visitas logicas), con fijacion en L2, una rejilla fusionada `inkling_ctrl` y buffers de anillo `dyn_conv4` por visita. El enrutamiento activa 8 de 128 expertos por token, lo que da 3,3B parametros activos sobre 26,6B totales. La cuantizacion MATE aplica un esquema mixto denominado LoopQuant/LoopVQ que asigna 2, 3 o 4 bits a los expertos enrutados segun su sensibilidad, mientras mantiene embeddings y el drafter MTP en BF16/FP16.

El checkpoint incluye un drafter MTP nativo (DSpark/DFlare) empaquetado en `mtp_drafter.safetensors`, disenado para decodificacion especulativa con paridad exacta en modo greedy y verificacion por bloques conjunta (Joint Block Verification). La cache KV se comprime en tiempo de ejecucion con el esquema `r4k_r2v`: 4 bits para las claves y 2 bits para los valores en la atencion global, con cache deslizante en FP8/BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y codigo: la model card incluye ejemplos de generacion de C++20 (ring buffer lock-free), lo que sugiere soporte para codigo de sistemas.
- Decodificacion especulativa integrada mediante drafter MTP, con paridad exacta en modo greedy.
- Cache KV comprimida (`r4k_r2v`) que permite contexto de 32K en GPUs de 12-16 GB.
- Servidor compatible con las APIs de OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Soporte de batching (`--max-batch 64`) y paginacion de KV (`--max-kv-pages 1024`) en el runtime C++20.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en estaciones de trabajo con GPU de 12-16 GB: el checkpoint de 7,82 GB y la cache KV comprimida permiten cargar el modelo completo en una RTX 4070 Ti o similar, manteniendo 32K de contexto para pegar varios ficheros y generar codigo C++ o Python.
- Servicio de chat self-hosted con API compatible OpenAI: `mate run --serve --port 8000` expone `/v1/chat/completions`, lo que permite sustituir un endpoint remoto por inferencia local sin cambiar el cliente.
- Procesamiento de documentos largos en ingles: con 32K de contexto y cache `r4k_r2v`, se pueden resumir o extraer informacion de contratos, papers o informes sin truncar.
- Prototipado de agentes conversacionales: el modo especulativo con paridad greedy facilita la reproducibilidad en pruebas automatizadas, aunque no se documenta tool calling nativo.
- Despliegue en entornos con VRAM ajustada frente a la variante de 13 GB: cuando el objetivo es maximizar el numero de instancias por GPU, el formato de 2,50 bpw permite dos instancias en una GPU de 24 GB (con contexto reducido).
- Evaluacion de tecnicas de cuantizacion: investigadores que comparen MATE frente a GGUF o AWQ pueden usar este checkpoint como referencia reproducible con metricas publicadas (PPL, KLD, top-1).
- Inferencia en CPU x86-64 o ARM64: el backend Mojo/MAX (`mate/libmate.so`) permite ejecutar sin GPU, util para pruebas de integracion en CI.

## Benchmarks y rendimiento

Metricas de calidad publicadas por el autor sobre `wikitext-2-raw-v1:test` (`seq_len=2048`, PPL de referencia del base: 5,431):

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| Base (referencia) | 16,00 | no disponible | 5,431 | 0,0000 | 100,00% |
| MATE 13GB | 3,50 | 13,09 GB | 5,473 (+0,042) | 0,0139 | 95,21% |
| MATE 8.3GB (esta) | 2,50 | 7,82 GB | 5,813 (+0,382) | 0,1201 | 86,78% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 12-16 GB para 32K de contexto con la cache `r4k_r2v`; el propio autor indica 12-16 GB como rango.
- Pesos cuantizados: 8,37 GB incluyendo el drafter MTP.
- GPUs recomendadas por backend:
  - NVIDIA Blackwell (`sm_120a`): ruta CUDA nativa completa (DP4A, PDL, Stream-K, R4KV de 128 splits).
  - NVIDIA Ada/Hopper (`sm_89`/`sm_90`): CUDA nativa con decodificacion MoE en CUDA-Graph.
  - NVIDIA Ampere (`sm_80`/`sm_86`): CUDA nativa con GEMV DP4A y KV comprimida.
  - CPU x86-64/ARM64: backend Mojo 1.2/MAX 26.7 (AVX-512 VNNI, AVX2, NEON).
- Cabe en GPUs de consumo: si, en RTX 4070 Ti, RTX 4080, RTX 4090 y equivalentes con 12-16 GB o mas.
- Opciones de despliegue: `mate run` (CLI), API Python (`mate.load_checkpoint`), servidor C++20 `mate-serve`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MATE-8.3GB | 26,6B totales / 3,3B activos | 32K | Apache 2.0 | MATE | Hugging Face, 447 descargas |
| Inkling-2-Mini-MATE-13GB | 26,6B totales / 3,3B activos | 32K | Apache 2.0 | MATE | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,6B totales / 3,3B activos | no disponible | no disponible | safetensors | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar con modelos de la misma categoria; la comparacion se limita a la familia Inkling-2-Mini y sus variantes cuantizadas.

## Limitaciones y advertencias

- Perdida de fidelidad medible: KLD de 0,1201 y top-1 del 86,78 % frente al base, con un incremento de perplejidad de 0,382 en wikitext-2. Para tareas sensibles a la distribucion original, la variante de 13 GB es mas adecuada.
- Solo ingles: la model card declara `language: en`; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de robustez frente a alucinaciones.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Ecosistema de inferencia propietario: requiere la libreria `mate-llm` y el formato MATE; no hay conversion a GGUF ni soporte en vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en esta ficha.
- Dependencia de CUDA nativa para maximo rendimiento; el backend CPU existe pero se desconoce su throughput.
- Contexto de 32K: insuficiente para casos que requieran ventanas mayores (por ejemplo, analisis de repositorios completos).
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Inkling-2-Mini-MATE-8.3GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante 13GB: https://huggingface.co/Honkware/Inkling-2-Mini-MATE-13GB
- Repositorio MATE: https://github.com/Honkware/mate-llm
- Coleccion MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
