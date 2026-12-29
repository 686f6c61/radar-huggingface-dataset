# 1bit-MONSTER/Qwen3.6-35B-A3B-NPU

## Resumen
Qwen3.6-35B-A3B-NPU es una adaptacion del modelo Qwen3.6-35B-A3B de Qwen para ejecutarse en la NPU XDNA 2 de los procesadores AMD Ryzen AI Max (Strix Halo) mediante el runtime del proyecto 1bit engine. No se trata de un modelo nuevo, sino de un contenedor en formato Q4NX (tiles de 4 bits) del modelo MoE original de 35 000 millones de parametros totales y aproximadamente 3 000 millones activos, empaquetado para que el motor 1bit lo ejecute sobre la NPU con sus propios kernels abiertos.

El packagin permite desplegar el modelo en local sobre hardware integrado de AMD (Ryzen AI Max+ 395, con GPU Radeon 8060S y NPU XDNA 2) sin necesidad de GPU dedicada. Segun las mediciones del autor, el modelo se carga en 30 segundos y decodifica a unos 16 tok/s sobre Strix Halo. El commit exacto del reparto de pesos Q4NX es byte-identico al de FastFlowLM/Qwen3.6-35B-A3B-NPU2.

La relevancia ahora radica en que la NPU XDNA 2 se integra en portatiles y mini-PCs AMD de consumo, permitiendo ejecutar un MoE de 35B en local con licencia Apache 2.0. La contraseña critica: el autor no publica ninguna cifra de calidad para el contenedor NPU, por lo que no hay garantias de cercania al modelo original en precision global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen3_5_moe), 40 capas |
| Parametros totales | 35B (base Qwen3.6-35B-A3B) |
| Parametros activos | 3B (base Qwen3.6-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4NX (tiles de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (`model.q4nx`) mas config.json, tokenizer.json, tokenizer_config.json y chat_template.jinja de Qwen sin cambios |
| Tamanio del repo | 23.2 GB |
| Tags | 1bit-engine, npu, xdna2, strix-halo, q4nx, moe, text-generation, conversational |
| Base model | Qwen/Qwen3.6-35B-A3B |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer MoE de 35B parametros totales con unos 3B activos por token, distribuido en 40 capas. Este repositorio no entrena pesos: empaqueta los pesos de Qwen3.6-35B-A3B (produccion de Qwen, licencia Apache 2.0) en el formato Q4NX de tiles de 4 bits, con la disposicion de chunks descrita en la documentacion del motor 1bit. El empaquetado es byte-identico al de FastFlowLM/Qwen3.6-35B-A3B-NPU2 en el commit `0cad628`.

El motor 1bit ejecuta el modelo sobre la NPU XDNA 2 como full ELFs, con kernels abiertos derivados de OpenFlowLM-Next (MIT). Cada token del MoE de 40 capas se envia como una unica runlist submit. El motor valida la decodificacion contra una referencia fp64 antes de dar la salida, por lo que las operaciones aritmeticas son verificables. No se documenta sobre que datos se entreno la base Qwen3.6-35B-A3B en la informacion disponible, ni si se uso RLHF o DPO, ni el numero de tokens de entrenamiento.

## Capacidades
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento: el motor devuelve la cadena de razonamiento en el campo `reasoning_content`, es decir, el modelo expone un modo de razonamiento estructurado.
- MoE con 3B parametros activos por token, lo que reduce el coste de computo por token frente a un denso equivalente de 35B.
- Template de chat propio de Qwen (`chat_template.jinja`), lo que sugiere soporte de turnos multi-turno estilo chat.
- Capacidades especificas adicionales (codigo, matematicas, tool calling, agentes, multilingue, vision, audio) no estan documentadas en la informacion disponible.
- Restriccion de plataforma: el contenedor Q4NX solo es consumible por el motor 1bit sobre NPU XDNA 2; no es un GGUF ni safetensors estandar.

## Casos de uso
- Asistente conversacional local en portatil Strix Halo: se usa `1bit serve -m Qwen3.6-35B-A3B-NPU --port 8000` y se consume via HTTP, aprovechando que el modelo se carga en 30 s y decodifica a ~16 tok/s sobre la NPU.
- Prototipado de agentes en local sin GPU dedicada: al tratarse de un MoE de 3B activos, el coste por token es menor y permite iterar sobre prompts y cadenas de razonamiento (`reasoning_content`) en un mini-PC AMD Ryzen AI Max+ 395.
- Investigacion de inferencia en hardware heterogeneo (NPU vs GPU): el layout Q4NX y la validacion contra fp64 permiten estudiar efectos de cuantizacion de 4 bits comparando con la version completa de Qwen3.6-35B-A3B.
- Integracion en Lemonade como modelo de catalogo (`Qwen3.6-35B-A3B-NPU-1bit`) para entornos de despliegue en escritorio gestionados.
- Servicio interno de chat de baja concurrencia: a 16 tok/s con 40 capas MoE en una sola runlist submit, encaja en escenarios de un usuario por instancia.
- Evaluacion de pipelines de cuantizacion 4-bit para NPU: el repo sirve como referencia reproducible (commit `0cad628`, pesos byte-identicos a FastFlowLM) para reproducir resultados y medir la brecha frente a la base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay instrumento de medida para el formato de contenedor NPU y que la comparacion top-1 y KLD frente al modelo de precision completa esta pendiente (`#3723`).

Datos de ejecucion medidos por el autor en Ryzen AI Max+ 395 (XDNA 2), via Lemonade y `1bit serve`:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 30 s |
| Velocidad de decodificacion | ~16 tok/s |
| Comprobacion de correccion | respuesta "Paris" a "capital de Francia" con razonamiento en `reasoning_content` |
| Validacion numerica | decodificacion contrastada contra referencia fp64 |
| Benchmarks de calidad | no disponibles |

## Requisitos de hardware
- Hardware objetivo principal: NPU XDNA 2 en AMD Ryzen AI Max / Strix Halo (Ryzen AI Max+ 395, GPU Radeon 8060S + NPU XDNA 2).
- VRAM/almacenamiento: 23.2 GB de repo en disco, necesario para cargar `model.q4nx` y ficheros de configuracion; no hay cifra de VRAM definida porque el modelo corre en la NPU, no en la GPU.
- GPU recomendadas: no disponibles en la informacion; este contenedor esta pensado para la NPU XDNA 2. Para GPU hay que recurrir a la base Qwen3.6-35B-A3B en safetensors o a las variantes GGUF del autor.
- Compatibilidad con consumer GPU: no directa (el formato Q4NX es del motor 1bit para NPU); la base Qwen3.6-35B-A3B si es un modelo de consumo.
- Opciones de despliegue: motor 1bit compilado con `-DONEBIT_NPU=ON -DONEBIT_NPU_LAX=ON`, ejecutando `1bit serve -m Qwen3.6-35B-A3B-NPU --port 8000`; o Lemonade (fork con receta `onebit`, modelo de catalogo `Qwen3.6-35B-A3B-NPU-1bit`); descarga via `hf download`.
- Latencia y throughput: ~16 tok/s de decodificacion en Ryzen AI Max+ 395; latencia de arranque 30 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-NPU (este) | 35B totales / 3B activos, 40 capas | no disponible | no documentada (pendiente) | Apache 2.0 | HF, formato Q4NX para NPU XDNA 2 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en esta informacion | Apache 2.0 | HF, safetensors |
| FastFlowLM/Qwen3.6-35B-A3B-NPU2 | 35B totales / 3B activos | no disponible | no disponible en esta informacion | no disponible | HF, Q4NX (empaquetado byte-identico) |
| 1bit-MONSTER (variantes GGUF) | misma base | no disponible | comparacion top-1 y KLD publicada segun la card | Apache 2.0 | HF |

Nota: las variantes GGUF del autor si incluyen comparacion top-1 y KLD frente al modelo de precision completa; el contenedor NPU no.

## Limitaciones y advertencias
- No hay ninguna cifra de calidad publicada para este contenedor: no se puede asumir que la salida sea equivalente a la del modelo de precision completa.
- El formato Q4NX solo es utilizable por el motor 1bit sobre NPU XDNA 2; no es portatil a vLLM, llama.cpp, Ollama ni TGI.
- El uso requiere compilar el motor con flags especificos (`-DONEBIT_NPU=ON -DONEBIT_NPU_LAX=ON`) y un entorno Linux sobre Strix Halo.
- No se especifican los idiomas soportados ni la longitud de contexto en la informacion disponible; aguas abajo han de verificar el limite efectivo antes de disenar aplicaciones conversacionales.
- Licencia Apache 2.0 heredada de la base Qwen3.6-35B-A3B, sin restricciones adicionales documentadas en la card; no obstante, el autor remite al archivo LICENSE de Qwen para los terminos completos.
- Sesgos conocidos y riesgo de alucinacion: no disponibles; al ser un modelo Qwen entrenado por Qwen, se aplican las consideraciones habituales de la familia, pero no se documentan en esta card.
- El contenedor es minoritario (137 descargas, 0 likes a fecha de actualizacion), sin ecosistema de issues publico en la card.
- Etiquetas think: la card menciona que el razonamiento se expone en `reasoning_content`; no hay informacion especifica sobre el tratamiento de esas etiquetas en la aplicacion cliente.
- La validacion de decodificacion contra referencia fp64 es aritmetica, no de calidad: confirma que el calculo del motor es correcto, no que la cuantizacion 4-bit sea fiel al comportamiento semantico del modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.6-35B-A3B-NPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Empaquetado Q4NX de referencia: https://huggingface.co/FastFlowLM/Qwen3.6-35B-A3B-NPU2
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Kernels abiertos OpenFlowLM-Next: https://github.com/bong-water-water-bong/OpenFlowLM-Next
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medida: https://1bit.gg/bench.html
- Lab notes semanales (CSV entre): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familia y catalogos del autor: https://huggingface.co/1bit-MONSTER#families
- Motor (sitio): https://1bit.gg
