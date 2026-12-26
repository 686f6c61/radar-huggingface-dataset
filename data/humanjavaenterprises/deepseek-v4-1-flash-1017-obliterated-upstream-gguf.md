# HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF es una cuantizacion GGUF en formato IQ2_XXS mixto del modelo OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated, publicada por HumanjavaEnterprises. Se trata de un modelo DeepSeek V4.1 Flash de 748.494.643.824 parametros en arquitectura MoE al que se le ha ablacionado la direccion de rechazo (abliteration) antes de cuantizarlo, con el objetivo de reducir las negativas del modelo base. El repositorio ocupa 252,1 GB y esta pensado para ejecutarse con llama.cpp upstream sobre una unica GPU de 96 GB mas RAM del sistema.

El autor proporciona su propia imatrix, calculada sobre los 15.360 expertos del modelo, y un mapeo de tipos por tensor GSQ-RCO procedente de ISTA-DASLab. El modelo base parte de OBLITERATUS, pero esta version no ha sido afinada ni fusionada: solo se ha cuantizado y se ha aplicado la ablacion ya existente. La licencia es MIT.

Su relevancia practica radica en que demuestra que un MoE de ~748B puede servirse en hardware modesto (una sola GPU de datacenter de 96 GB con offload de expertos en RAM) manteniendo velocidades de decodificacion de 63-74 tok/s y pudiendo alcanzar 80-102 tok/s en codigo con decodificacion especulativa DSpark. Es un caso de estudio tanto de tecnicas de cuantizacion agresiva (~2,6 bits por peso) como de discusiones sobre seguridad y abliteracion en modelos open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, segun model card del autor |
| Parametros totales | 748.494.643.824 (~748B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en el ejemplo de llama-server; la ventana maxima del modelo base no se indica) |
| Tipos de cuantizacion | GGUF IQ2_XXS mixto con mapa de tipos por tensor GSQ-RCO; ~2,6 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (26 shards, repo de 252,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de mezcla de expertos (MoE) de DeepSeek, con 748B parametros totales segun los metadatos del Hub. La model card confirma 15.360 expertos enrutados y menciona una tabla "Engram" de 105 GB leida bajo demanda desde disco, lo que sugiere mecanismos de memoria o contexto adicionales, aunque no se detalla su funcionamiento ni el numero de parametros activos por token. No se indican datos sobre el dataset de entrenamiento, numero de tokens, ni si el modelo original empleo RLHF o DPO; esa informacion no esta disponible.

La innovacion central de esta publicacion no reside en el entrenamiento del modelo, sino en el pipeline de cuantizacion. El autor utiliza el mapeo de tipos por tensor GSQ-RCO de ISTA-DASLab junto con una imatrix calculada especificamente para este modelo; la imatrix cubre todos los expertos enrutados. La ablacion de la direccion de rechazo se hereda del checkpoint OBLITERATUS (revision `29a9f99`) y no ha sido reintroducida ni modificada. El autor advierte que la cuantizacion a ~2,6 bits puede restaurar parcialmente comportamientos que la ablacion habia eliminado, y no ha podido medir el modo BF16 original por falta de hardware.

## Capacidades

- Generacion de texto conversacional en ingles (las evaluaciones se realizaron con 20 prompts en ingles, temperatura 0, modo thinking desactivado).
- Razonamiento matematico: GSM8K evaluado y sin diferencias significativas respecto a la cuantizacion base.
- Conocimiento general: MMLU evaluado, con resultado equivalente a la cuantizacion base.
- Generacion de codigo: la model card reporta velocidades mejoradas con DSpark en tareas de codigo, lo que indica soporte de esta capacidad, aunque no hay benchmarks especificos documentados.
- Soporte de plantilla de chat con parametro `enable_thinking` (etiquetas think desactivables), lo que implica un modo de razonamiento interno.
- Modo de herramienta/agentica: no se documenta soporte de tool calling ni function calling en la informacion disponible.
- Multilingue: no disponible.
- Abliteracion: la direccion de rechazo se ha ablacionado, reduciendo las negativas de 19/20 a 7/20 en la prueba del autor.

## Casos de uso

- Investigacion en seguridad de modelos: el modelo es util para estudiar el efecto de la abliteracion y de la cuantizacion agresiva sobre el comportamiento de rechazo, gracias a la documentacion comparativa 19/20 frente a 7/20 y a la disponibilidad de la receta en el repositorio del autor.
- Servicio de code assistant en una unica GPU de 96 GB: con el offload de expertos en RAM y el drafter DSpark, se alcanzan 80-102 tok/s en codigo, lo que permite integrar el modelo en entornos de generacion asistida sin infraestructura multi-nodo.
- Generacion de texto sin filtros editoriales en pipelines internos: el modelo produce contenido que un modelo stock rechazaria, util en experimentos controlados de redaccion o analisis donde el moderado previo se considera un obstaculo, siempre bajo responsabilidad del operador.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo sirve de referencia reproducible para medir el impacto de IQ2_XXS + imatrix propia frente a cuantizaciones GSQ-RCO de terceros, con el hermano GSQ-RCO del mismo autor.
- Despliegue de bajo coste de un MoE grande: con una GPU de 96 GB mas ~130 GB de RAM libre y `--moe-cache-mib 80000`, se obtienen 63-74 tok/s de decode y 500-580 tok/s de prefill, lo que hace viable servir el modelo en equipos de investigacion con un solo nodo.
- Prototipado de agentes de razonamiento con modo thinking: el modelo acepta `--chat-template-kwargs '{"enable_thinking":false}'`, lo que permite alternar entre modo directo y razonamiento interno en tareas de analisis o resolucion de problemas matematicos, aunque no hay benchmarks de agente publicados.
- Benchmarking de decodificacion especulativa en llama.cpp: los datos de aceptacion de drafts (78-84% con DSpark) y las cifras de hasta 172 tok/s con dos GPUs lo convierten en un caso de prueba para medir el impacto de esta tecnica en modelos MoE.

## Benchmarks y rendimiento

La informacion proporcionada solo reporta los siguientes datos de rendimiento y evaluacion:

| Metrica | Resultado | Contexto |
|---|---|---|
| Rechazos en 20 prompts | 7/20 con rechazo suave | Abliterated; base model: 19/20 |
| GSM8K | Sin diferencia significativa frente a la cuantizacion base | Mismas preguntas, 2026-12-25 |
| MMLU | Sin diferencia significativa frente a la cuantizacion base | Mismas preguntas, 2026-12-25 |
| Decode (1x 96 GB + RAM) | 63-74 tok/s | `--moe-cache-mib 80000`, contexto 32.768 |
| Prefill (1x 96 GB + RAM, en caliente) | ~500-580 tok/s | Mismo entorno |
| Decode en codigo (1x 96 GB + DSpark) | 80-102 tok/s (+30-45%) | 78-84% de drafts aceptados |
| Decode en prosa (1x 96 GB + DSpark) | 68-74 tok/s | DSpark con n-max=2 |
| Decode en codigo (2x 96 GB + DSpark) | ~160 tok/s | n-max=3; hasta 172 con n-max=4 |
| Decode en prosa (2x 96 GB + DSpark) | ~104 tok/s | n-max=3; 92 con n-max=4 |

El autor advierte explicitamente que la prueba de rechazos con 20 prompts no es un benchmark y que no ha medido fidelidad, seguridad ni otras tareas.

## Requisitos de hardware

- VRAM: una GPU de 96 GB para el escenario recomendado. Con dos GPUs de 96 GB todos los expertos caben en VRAM (~75 + ~74 GiB en uso) sin cache de expertos ni offload.
- RAM: ~130 GB libres en el escenario de una sola GPU; cargando con `-lm none` se reportan 126 GiB residentes. La tabla Engram de 105 GB se lee de forma perezosa desde disco.
- GPU recomendadas: tarjetas de 96 GB (por ejemplo, A100/H100 de 80 GB no quedan en la configuracion exacta descrita; la model card habla de "one 96 GB card"). No se confirma compatibilidad con consumer GPUs.
- Consumer GPU: no cabe en GPUs de consumo habituales; el requisito minimo documentado es una GPU de 96 GB mas RAM.
- Opciones de despliegue: llama.cpp upstream (compilacion de 2026-11-03 o posterior; el autor usa `ca8daad1`, otros ejemplos con `29bf7a1b`). Requiere la correccion de cache de prompts de la issue #30944. No se documentan vLLM, TGI ni Ollama.
- Decodificacion especulativa: drafter DSpark de Unsloth en Q8_0 (8 GB, licencia MIT) descargado de unsloth/DeepSeek-V4.1-Flash-1017-GGUF; con dos GPUs se recomienda `--spec-draft-n-max 3`.
- Latencia y throughput: ver tabla de benchmarks; el autor advierte que la velocidad sube a lo largo de los primeros cientos de tokens mientras se llena la cache de expertos y que la salida especulativa a temperatura 0 no es bit-identica a la decodificacion normal (issue #31472).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF (este) | 748B MoE | 32.768 config. recomendada | 7/20 rechazos; GSM8K y MMLU equivalentes a la base; 63-102 tok/s en 1x96 GB | MIT | HF, GGUF IQ2_XXS |
| OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated (base de este repo) | 748B MoE | no disponible | Referencia de abliteracion; pesos BF16 no medidos por el autor | no disponible | HF |
| HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF | 748B MoE | no disponible | Cuantizacion de ISTA recnontenerizada; mismo mapeo GSQ-RCO | no disponible | HF |
| DeepSeek-V4.1-Flash-1017 (stock, cuantizacion ISTA) | 748B MoE | no disponible | 19/20 rechazos en la misma prueba | no disponible | no disponible como enlace directo |

No hay datos suficientes para comparar con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- El modelo no esta afinado para seguridad, no esta filtrado ni moderado; producira contenido que un modelo stock rechaza y, segun el autor, el usuario es responsable de su uso.
- La abliteracion reduce los rechazos pero no los elimina: quedan 7 de 20 rechazos suaves en la prueba del autor.
- No se ha verificado si la cuantizacion a ~2,6 bits por peso restaura parte del comportamiento eliminado por la ablacion; el autor no pudo medir los pesos BF16 originales y no sabe que parte de los 7 rechazos proviene de cada causa.
- Las afirmaciones de seguridad y rechazo de OBLITERATUS no han sido reproducidas por el autor de esta cuantizacion.
- La evaluacion de rechazos usó solo 20 prompts en ingles, temperatura 0 y thinking desactivado; otros temas, idiomas, chats multi-turno largos o el modo thinking pueden comportarse de forma distinta.
- No hay benchmarks publicados de fidelidad, codigo, agentica ni multilingue; solo se midieron GSM8K, MMLU y perplejidad.
- La salida con decodificacion especulativa a temperatura 0 no es bit-identica a la decodificacion normal; el autor recomienda ejecutar evaluaciones sin especulacion.
- Idiomas soportados no disponibles.
- La licencia MIT cubre el repositorio cuantizado, pero no se aclaran los terminos del modelo base de DeepSeek ni del checkpoint OBLITERATUS para uso comercial.
- Requiere llama.cpp muy reciente (2026-11-03 o posterior) y una GPU de 96 GB; el despliegue en hardware mas pequeno no esta cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated
- Repack GSQ-RCO del mismo autor: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF
- Repositorio de receta y herramientas: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream
- Instrucciones de build: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/build/README.md
- Drafter DSpark (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Issue llama.cpp #30944: https://github.com/ggml-org/llama.cpp/issues/30944
- Issue llama.cpp #31472: https://github.com/ggml-org/llama.cpp/issues/31472
- Articulo arXiv:2406.11717: https://arxiv.org/abs/2406.11717
