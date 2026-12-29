# 1bit-MONSTER/Zamba2-7B-Instruct-GGUF

## Resumen

Zamba2-7B-Instruct-GGUF es la conversion a formato GGUF del modelo Zamba2-7B-Instruct de Zyphra, publicada por el usuario 1bit-MONSTER como parte de su coleccion de ficheros cuantizados para su motor de inferencia propio y para la ruta GGUF de llama.cpp. Se trata de un modelo de 7.000 millones de parametros nominales (10.976.879.952 parametros en los pesos completos segun los metadatos del Hub) con arquitectura hibrida Mamba-2 y bloques transformer compartidos, disenado para generacion de texto conversacional e instrucciones.

El repositorio publica un unico fichero cuantizado en Q8_0 de 7.515 MiB, seleccionado por criterio de maxima fidelidad frente al BF16 de referencia (KLD medio de 0,001669 y 98,60 % de coincidencia en top-1 sobre ventanas de wikitext-2). La relevancia practica de esta ficha radica en que documenta una ruta de despliegue concreta en hardware AMD Strix Halo (Radeon 8060S), con mediciones reales de velocidad y con advertencias explicitas sobre el estado de soporte en el motor 1bit.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales siempre que se respeten los terminos de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: capas Mamba-2 con bloques transformer compartidos (Zamba2) |
| Parametros totales | 10.976.879.952 (metadatos del Hub; el modelo se denomina Zamba2-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado); se menciona Q6_K como "sweet spot" de la familia, no publicado en este repo |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Zamba2-7B-Instruct-Q8_0.gguf`, 7.515 MiB) |

## Arquitectura y entrenamiento

El modelo base es Zyphra/Zamba2-7B-Instruct, que combina capas Mamba-2 (state space model) con bloques de atencion transformer compartidos entre capas. Esta hibridacion reduce el coste de memoria de la cache KV frente a un transformer puro al mismo tamano, manteniendo calidad conversacional. El convertidor de Zamba2 escribe un tensor adaptador denominado `ffn_gate_up_adapter`, que conviene mantener en F16 durante la cuantizacion (`--tensor-type ffn_gate_up_adapter=f16`) para no degradar la calidad.

El proceso de produccion de este repositorio parte de los pesos originales, se ejecuta `convert_hf_to_gguf.py --outtype f16` y despues `llama-quantize` con Q8_0. La validacion se hizo con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2 frente a un GGUF BF16 de referencia (16.094 MiB) construido desde la revision `Zyphra/Zamba2-7B-Instruct@3146688c5286`. El autor corrigio en su fork un error del convertidor que asignaba puntuacion -1000 a todos los tokens, de modo que la tokenizacion coincide con la del tokenizador original. No se informa sobre datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo chat e instrucciones, segun los tags del repositorio ("conversational").
- Razonamiento y respuesta a instrucciones genericas propios de un modelo Instruct de 7B; no se detallan capacidades especificas por tarea.
- Compatibilidad con endpoints por el tag `endpoints_compatible` del Hub.
- Multilingue: no disponible (no se declaran idiomas).
- Vision y audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo Linux con GPU integrada AMD: el fichero Q8_0 de 7.515 MiB cabe en los 64-128 GB de memoria unificada de plataformas Strix Halo, y el autor reporta 17,1 tok/s de decodificacion y 523 tok/s de prefill (pp256) en Radeon 8060S, suficiente para uso interactivo de un solo usuario.
- Servidor de chat monousuario con el motor 1bit: lanzando `1bit serve -m Zamba2-7B-Instruct-Q8_0.gguf --device hrx` se obtiene un endpoint OpenAI-compatible, aunque debe tenerse en cuenta la advertencia de error de computo en la version 2026.49-rc1.
- Evaluacion de arquitecturas hibridas Mamba-2: el repositorio sirve como punto de partida reproducible para comparar perplejidad y KLD frente a transformers puros de tamano similar en tareas de wikitext.
- Prototipado de aplicaciones de generacion de texto en entornos sin GPU dedicada NVIDIA, aprovechando la ruta Vulkan de llama.cpp.
- Benchmarking de cuantizacion: el fichero permite medir con `llama-bench` y `llama-perplexity` la perdida de calidad de Q8_0 frente a BF16 en modelos de estado hibrido, con cifras de referencia ya publicadas por el autor.
- Despliegue en laboratorios con hardware AMD: la documentacion del autor incluye guias especificas para Ryzen AI MAX+ 395 que facilitan la puesta en marcha sin depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del tipo MMLU, HumanEval o GSM8K en la informacion disponible. Las unicas metricas publicadas son de fidelidad de cuantizacion y de velocidad en hardware concreto:

| Criterio | Valor |
|---|---|
| Tamano del fichero Q8_0 | 7.515 MiB |
| KLD medio frente a BF16 (16 x 512 tokens, wikitext-2) | 0,001669 |
| Coincidencia top-1 con BF16 | 98,60 % |
| Prefill pp512 (HRX, Q8_0) | 140,64 tok/s |
| Prefill pp4096 (HRX, Q8_0) | 10,22 tok/s |
| Decodificacion tg128 (HRX, Q8_0) | 13,08 tok/s |
| Temperatura Tctl | 66 C |
| Prefill pp256 (Vulkan, Radeon 8060S) | 523 tok/s |
| Decodificacion tg64 (Vulkan, Radeon 8060S) | 17,1 tok/s |

Como referencia interna, el autor indica que el punto dulce de la familia seria Q6_K (5.829 MiB, KLD 0,01043 y 96,59 % de coincidencia top-1), aunque no esta publicado en este repositorio.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 7,5 GB para el fichero Q8_0, mas overhead del runtime; el GGUF BF16 de referencia ocupa 16.094 MiB.
- GPU objetivo documentada: Radeon 8060S integrada en AMD Ryzen AI MAX+ 395 (Strix Halo), con memoria unificada y ruta Vulkan.
- Cabe en GPUs de consumo con 8 GB o mas de VRAM si el runtime soporta la arquitectura; no obstante, el autor advierte de un error de computo en el motor 1bit sobre la GPU HRX en la version 2026.49-rc1, por lo que la decodificacion por esa ruta no funciona en esas fechas.
- GPUs NVIDIA no documentadas en la informacion disponible; el soporte depende de la implementacion de Zamba2 en llama.cpp.
- Opciones de despliegue: motor 1bit (`1bit serve ... --device hrx`) y fork de llama.cpp del autor, que incorpora soporte de Zamba2, un scan Vulkan de Mamba-2 para el tamano de estado del modelo y la correccion del convertidor. No se documenta soporte en vLLM, Ollama ni TGI.
- Rendimiento medido: 17,1 tok/s de decodificacion en Vulkan con tg64 y 13,08 tok/s en la ruta HRX con tg128; el prefill cae de 140,64 tok/s (pp512) a 10,22 tok/s (pp4096).

## Comparativa con modelos similares

No hay datos de benchmarks de calidad que permitan comparar este modelo con alternativas de la misma categoria, por lo que la comparativa se limita a caracteristicas estructurales y de licencia.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/Zamba2-7B-Instruct-GGUF (Q8_0) | 10.976.879.952 | no disponible | Apache 2.0 | GGUF | Publicado en este repo, 515 descargas |
| Zyphra/Zamba2-7B-Instruct (base) | 10.976.879.952 | no disponible | Apache 2.0 | safetensors | Referencia original, 3 shards |
| Zamba2-7B-Instruct en Q6_K (mencionado en la model card) | 10.976.879.952 | no disponible | Apache 2.0 | GGUF | No publicado en este repo |

## Limitaciones y advertencias

- En la version 2026.49-rc1 del motor 1bit la GPU HRX no puede servir esta arquitectura: todas las peticiones devuelven "Compute error" por un nodo de copia de estado no soportado (issue engine#3491, medido el 2026-11-27 sobre Zamba2-2.7B/7B-Instruct). La solucion para esa clase de nodo existe despues de rc1, pero no se ha re-testado con Zamba2.
- El repositorio publica un solo fichero; no hay escalera de cuantizaciones para elegir segun presupuesto de memoria.
- El tensor adaptador `ffn_gate_up_adapter` debe mantenerse en F16 al cuantizar; ignorarlo degrada la calidad.
- El F16 intermedio del que derivan los ficheros no se publica; la trazabilidad depende de los hashes de `SHA256SUMS-SOURCE`.
- La model card no declara idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- No se declara soporte de tool calling, agentes ni modo de razonamiento explicito.
- El proyecto se presenta como un borrador para engine#3741, lo que indica un estado de integracion incompleto.
- No hay datos de sesgos ni de tasas de alucinacion; aplican las advertencias habituales de un modelo de 7B sin evaluacion publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-7B-Instruct
- Motor 1bit (GitHub): https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Notas tecnicas de la familia Zyphra: https://github.com/1bit-MONSTER/engine/blob/main/docs/zyphra.md
- Issue del error de computo en HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- PR de soporte de Zamba2 en llama.cpp: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Space de notas semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Referencia al PR upstream de Zamba2 en ggml-org/llama.cpp: https://github.com/ggml-org/llama.cpp/pull/21412
