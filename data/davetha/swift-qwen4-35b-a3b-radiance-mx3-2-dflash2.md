# davetha/Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 es una cuantizacion de precision mixta del modelo Swift-Qwen4-35B-A3B (a su vez derivado de Qwen4-35B-A3B), publicada por el usuario davetha en un contenedor propietario del runtime Radiance. El objetivo es reducir el peso del modelo hasta que quepa en una GPU de consumo con 20 GiB de VRAM manteniendo una fidelidad cercana al modelo original en bf16: segun la model card, la divergencia KL media frente a Swift bf16 es de 0,0466 con un 92,1% de coincidencia top-1 y un incremento de perplejidad de solo +0,59%.

Arquitectonicamente es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, con atencion hibrida que combina proyecciones de atencion y capas delta-net (lineales). La build integra el drafter DFlash2 de RadixArk en lugar de la cabeza MTP original para decodificacion especulativa, y esta verificada en una Radeon AI PRO R9700 con contexto de 128K y 4 secuencias concurrentes, alcanzando 289,0 tok/s de decodificacion media en un solo flujo.

Su relevancia actual radica en que demuestra una via practica para servir modelos MoE de 35B en hardware RDNA4 de consumo, con cuantizacion por capa guiada por divergencia KL medida y un formato de pesos trellis IQR-V4 calibrado con GPTQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (self-attention + delta-net/linear attention) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, A3B) |
| Longitud de contexto | 128K (verificado en la configuracion de servicio) |
| Tipos de cuantizacion | Precision mixta por capa: expertos IQR-V4 trellis (4-bit en down_proj de capas 4-19 y 24-31, 3-bit en el resto; gate_up a 3-bit), entradas del tronco attn_qg/ssm_inz en trellis 5-bit, resto int8 rotado, mixers y tabla n-gram en E4M3, vision tower en bf16, drafter en int8 rotado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales con 3B activos por token. El tronco combina proyecciones de atencion estandar (`self_attn.{q,k,v,o}_proj`) con proyecciones de atencion lineal delta-net (`linear_attn.{in_proj_qkv,in_proj_z,out_proj}`), lo que da lugar a una atencion hibrida. Incluye expertos enrutados, expertos compartidos, routers, una tabla n-gram y un modulo de vision (vision tower), segun se deduce de los tensores y del formato descrito en la model card.

Respecto al Qwen4-35B-A3B original, la variante Swift difiere en 161 de 1.466 tensores: 130 proyecciones de atencion y delta-net (con aproximadamente un 0,1% de cambio relativo cada una) y 31 tensores de la cabeza MTP. Los expertos enrutados, expertos compartidos, routers, tabla n-gram, embeddings y `lm_head` son identicos bit a bit al modelo original. Esta build reutiliza los expertos cuantizados de la build MX3.2 original y reconvierte los 100 pesos que leen tensores modificados de Swift con las mismas recetas y calibracion.

La cuantizacion se realiza con GPTQ-calibrated IQR-V4 trellis experts con rotacion fwht128 y act order, y la seleccion de precision por capa se guia por divergencia KL medida. DFlash2 sustituye a la cabeza MTP, por lo que los cambios de Swift en MTP no estan presentes en el contenedor; el drafter se entreno sobre el Qwen4-35B-A3B original. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, con verificacion de aritmetica y prosa en la model card.
- Generacion de codigo y respuesta a preguntas sobre codigo (documentos de evaluacion KL incluyen codigo fuente y Q&A de codigo).
- Tool calling / function calling, verificado en las comprobaciones de correctitud.
- Razonamiento de multiples pasos y soporte de agentes (implicito en tool calling y en el contexto de 128K).
- Capacidades de vision (el contenedor incluye un vision tower en bf16).
- Contexto largo: verificacion con needle a 73K tokens y servicio configurado a 128K.
- Decodificacion especulativa integrada mediante el drafter DFlash2, con aceptacion medida sobre Swift.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y revisar codigo en una GPU de consumo con 20 GiB de VRAM, aprovechando los 128K de contexto para trabajar sobre repositorios completos o archivos extensos.
- Atencion al cliente automatizada: con 128K de contexto y tool calling, puede gestionar conversaciones multi-turno con historial extenso e invocar funciones para consultar pedidos o bases de conocimiento.
- Agentes autonomos en pipelines de desarrollo: la combinacion de tool calling, razonamiento multi-paso y decodificacion especulativa (289 tok/s) permite integrarlo en flujos de CI/CD o entornos de desarrollo asistido con latencia interactiva.
- Analisis de documentos largos: la ventana de 128K y la verificacion con needle a 73K lo hacen adecuado para resumen y extraccion sobre contratos, informes tecnicos o documentacion extensa.
- Asistencia multimodal: el vision tower en bf16 permite tareas de descripcion de imagenes o extraccion de informacion de capturas y diagramas, aunque la model card no detalla el alcance de esta capacidad.
- Servicio multi-usuario en hardware RDNA4: la configuracion de servicio soporta 4 secuencias concurrentes en 20 GiB, adecuada para un pequeno equipo o un entorno de prototipado sobre una Radeon AI PRO R9700.
- Evaluacion e investigacion de cuantizacion: los ficheros de receta (`qwen4-35b-a3b-mix-overrides.recipe`, `iq4r-v4.recipe`, `df2.recipe`) permiten reproducir y estudiar el metodo de precision mixta guiada por KL.

## Benchmarks y rendimiento

La model card reporta calidad de cuantizacion medida con el evaluador KL de Radiance (top-512 + cola) frente a un contenedor bf16 de Swift, sobre 48 documentos retenidos y 106.780 posiciones puntuadas (codigo fuente, Q&A de codigo, tool calling, prosa tecnica y documentos de contexto largo de ~24K tokens):

| Build | KL media | Mediana | p99 | p99.9 | Coincidencia top-1 | PPL vs bf16 |
|---|---:|---:|---:|---:|---:|---:|
| Swift MX3.2 (este repo, vs Swift bf16) | 0,0466 | 0,0123 | 0,465 | 1,86 | 92,1% | +0,59% |
| Stock MX3.2 (vs stock bf16, referencia) | 0,0493 | 0,0123 | 0,480 | 2,42 | 92,0% | +0,68% |

Rendimiento de inferencia: BetterBench quick, flujo unico, 289,0 tok/s de decodificacion media (40/40 tareas) en una Radeon AI PRO R9700 con Radiance 2.6.0, frente a 280,5 tok/s de la build MX3.2 estandar en Radiance 2.5.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20 GiB para servicio con 128K de contexto y 4 secuencias (configuracion `swift-qwen4-35b-mx32-df2-20gb.radiance.yaml`).
- RAM de host: aproximadamente 21 GiB libres, porque la tabla n-gram (19 GiB en E4M3) y el embedding de tokens residen en RAM fijada (pinned host RAM); requiere `memlock` ilimitado.
- GPU recomendadas: Radeon AI PRO R9700 (verificada). El stack es ROCm sobre RDNA4 (`/dev/kfd`, `/dev/dri`), por lo que no se indica soporte para GPUs NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs con al menos 20 GiB de VRAM y soporte ROCm/RDNA4.
- Opciones de despliegue: runtime Radiance 2.5.0 o superior (probado en 2.6.0) mediante contenedor Docker (`stilldeadcode/radiance:2.6.0`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 289,0 tok/s de decodificacion media en flujo unico con decodificacion especulativa DFlash2 y 4 secuencias configuradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 (este) | 35B totales / 3B activos | 128K | Apache 2.0 | Contenedor Radiance | KL media 0,0466 vs Swift bf16; 289,0 tok/s en R9700 |
| Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 (davetha) | 35B totales / 3B activos | 128K | Apache 2.0 | Contenedor Radiance | Build de referencia sobre el modelo original; KL media 0,0493 vs stock bf16; 280,5 tok/s |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Modelo sin cuantizar del que deriva esta build |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL media de 0,0466 y cola p99.9 de 1,86 frente a bf16, con un 92,1% de coincidencia top-1; no es equivalente al modelo en bf16.
- El drafter DFlash2 se entreno sobre Qwen4-35B-A3B original, no sobre Swift; la aceptacion especulativa puede diferir de la optima para Swift.
- Los cambios MTP de Swift no estan incluidos, ya que DFlash2 reemplaza la cabeza MTP.
- Dependencia de un runtime no estandar (Radiance) y de ROCm/RDNA4: no hay soporte documentado para vLLM, llama.cpp, Ollama o GPUs NVIDIA.
- Requiere aproximadamente 21 GiB de RAM de host con `memlock` ilimitado, ademas de los 20 GiB de VRAM.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el contenedor y las recetas dependen del runtime Radiance, cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Build de referencia Qwen4-35B-A3B MX3.2 + DFlash2: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-MX3.2-DFlash2
- Drafter Qwen4-35B-A3B-Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
