# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-26B-A3B-Inkling2-Unslop-v3, derivado del modelo base thinkingmachines/Inkling-2-Mini. El autor, mr-andrey-isachenko, lo describe como un laboratorio de investigacion independiente de una sola persona que aplica su motor "Lancet" para eliminar comportamientos de rechazo (de-refusal) y de "slop" (respuestas genericas o de relleno) mediante cirugia de subespacios en los pesos. El resultado es un modelo conversacional, orientado a codigo y a uso agentico con tool calling, que conserva la torre de vision del modelo original.

El modelo tiene 26.070.385.152 parametros totales (arquitectura MoE con aproximadamente 3B activos, segun la nomenclatura A3B) y se distribuye exclusivamente en formato GGUF para llama.cpp, Ollama, LM Studio y Jan. La cuantizacion no es uniforme: emplea una receta mixta protegida por CKA que mantiene los tensores de enrutamiento del MoE (ffn_gate_inp) y los expertos compartidos en BF16/Q8_0, y ciertas capas quirurgicas en Q8_0 y Q6_K, para evitar que el comportamiento de rechazo reaparezca a 4-6 bits.

Es relevante para desarrolladores que necesitan un modelo MoE multimodal de ~26B con requisitos de VRAM moderados (desde 14,27 GB en IQ3_M) y sin las restricciones de rechazo del modelo base, aunque conviene tratar con cautela las afirmaciones de rendimiento del autor, ya que no se aportan resultados de benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), identificador de arquitectura `inkling2_loop` en llama.cpp; incluye torre de vision (image-text-to-text) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 16384`) |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, UD-Q4_K_XL; proyector multimodal mmproj F16 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); existe variante MLX 4-bit en otro repositorio |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, un transformer con mezcla de expertos de 26B parametros totales y unos 3B activos por token, con capacidad multimodal (image-text-to-text) gracias a un proyector de vision independiente que en este repositorio se distribuye como `mmproj-model-f16.gguf` (0,64 GB). La arquitectura requiere builds recientes de llama.cpp (b5000+), LM Studio u Ollama actualizados, ya que las versiones antiguas no cargan el identificador `inkling2_loop`.

Sobre el modelo base, el autor aplica su pipeline "Tenet Lancet": una cirugia de subespacios con proyeccion biyectiva que preserva la norma, orientada a eliminar rechazos y respuestas de relleno, seguida de una cuantizacion mixta guiada por CKA. La receta (`cka_quant_recipe.json`) protege las capas 11 a 18: las capas 11-14 en Q8_0 y las 15-18 en Q6_K, ademas de congelar los tensores de enrutamiento de expertos y los expertos compartidos en BF16/Q8_0. El autor menciona calibracion con `imatrix`, soporte de pesos de drafter para decodificacion especulativa (MTP) y evaluacion sobre 3.566 prompts de OpenEvals con vLLM, pero no se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Los datasets citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento y generacion de codigo, con etiquetas declaradas de coding y agentic.
- Tool calling y function calling para integracion en agentes.
- Razonamiento multi-paso orientado a flujos agenticos.
- Vision: entrada de imagen y texto combinados mediante el proyector multimodal.
- Comportamiento "abliterated" y "unslop": supresion de rechazos y de respuestas genericas, segun el autor.
- Compatible con decodificacion especulativa (pesos de drafter MTP preservados donde aplica).
- Soporte declarado de endpoints compatibles (`endpoints_compatible`).

## Casos de uso

- Asistente de codigo en local: con Q4_K_M (15,35 GB) cabe en GPUs de consumo de 16-24 GB y permite autocompletado, refactorizacion y explicacion de codigo sin depender de APIs externas.
- Agente con tool calling: las etiquetas agentic y tool-use y la preservacion de los tensores de enrutamiento hacen que sea adecuado para pipelines de agentes que invocan funciones, consultan APIs o ejecutan pasos encadenados.
- Procesamiento de documentacion con imagenes: gracias al proyector mmproj F16 puede extraer texto y estructura de capturas, diagramas o formularios en flujos de digitalizacion.
- Atencion al cliente multilingue: cubre conversaciones en ingles, chino y ruso con contexto amplio (los ejemplos usan 16.384 tokens), util para soporte en mercados de esas tres lenguas.
- Generacion de SQL y analisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en consultas SQL; puede emplearse para generar y revisar consultas en herramientas de analitica interna.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: con IQ3_M (14,27 GB) o IQ4_XS (16,14 GB) se puede ejecutar en Ollama, LM Studio o Jan en equipos con 16-24 GB de VRAM o en Apple Silicon mediante la variante MLX 4-bit.
- Prototipado de investigación sin restricciones de rechazo: para experimentos de red teaming, generacion de contenido adversarial controlado o evaluacion de robustez, siempre dentro de los limites legales y eticos aplicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona evaluaciones sobre 3.566 prompts de OpenEvals con vLLM y un dataset propio (Tenet-Unslop-Arena-Bench), pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni de otras pruebas estandar en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ3_M 14,27 GB; Q4_K_M 15,35 GB; IQ4_XS 16,14 GB; UD-Q4_K_XL 17,63 GB; Q5_K_M 20,45 GB; Q6_K 23,50 GB; Q8_0 27,82 GB. El proyector de vision anade 0,64 GB.
- GPU recomendadas: para Q4_K_M o IQ4_XS, tarjetas de 16-24 GB como RTX 4080, RTX 4090 o RTX 5090; para Q6_K y Q8_0, A100 40 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M, Q5_K_M o Q6_K; en GPUs de 16 GB con IQ3_M o Q4_K_M ajustando el contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para vision), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio y Jan. El autor menciona evaluaciones con vLLM para el checkpoint original, aunque este repositorio es GGUF.
- Latencia y throughput: no disponibles. Al ser MoE con unos 3B activos, el coste por token es inferior al de un denso de 26B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3 | 26B | ~3B | no disponible | Apache-2.0 | GGUF, MLX | Fine-tune sin rechazos, multimodal, orientado a codigo y agentes |
| thinkingmachines/Inkling-2-Mini (base) | 26B | ~3B | no disponible | no disponible en la informacion | safetensors | Modelo original con comportamiento de rechazo estandar |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo "abliterated" y "unslop": la supresion de rechazos implica que puede generar contenido que el modelo base rechazaria; es responsabilidad del desplegador aplicar filtros y politicas de uso.
- Riesgo de alucinacion: no se aportan evaluaciones de factualidad; al ser un fine-tune quirurgico sin benchmarks publicos, la fiabilidad factual no esta verificada.
- Cobertura idiomatica limitada a ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada; los ejemplos usan 16.384 tokens, pero no se confirma el maximo real.
- Requiere versiones recientes de llama.cpp (b5000+), LM Studio u Ollama; runtimes antiguos fallan al cargar la arquitectura `inkling2_loop`.
- Las afirmaciones de rendimiento y de preservacion del subespacio quirurgico proceden del propio autor y no estan respaldadas por benchmarks independientes en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets empleados.
- El repositorio ocupa 153,9 GB por incluir toda la escalera de cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Checkpoint original del fine-tune: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante MLX 4-bit: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Codigo del CLI Tenet: https://github.com/mrAndreyIsachenko/tenet-lab
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
