# kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF de 8 bits del modelo JetBrains/Mellum2-12B-A2.5B-Thinking, un modelo de lenguaje de arquitectura MoE (mezcla de expertos) orientado a generacion de codigo y texto, con 12.149.923.072 parametros totales y aproximadamente 2.500 millones activos por token. La cuantizacion ha sido realizada por el usuario kingjones777 mediante el formato propietario ROCmFPX, orientado especificamente a las GPU integradas AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo).

El archivo principal, Mellum2-12B-A2.5B-Thinking-Q8_0_ROCMFPX.gguf, ocupa 11,70 GiB con una media de 8,27 bits por peso y se suma a una familia de tres variantes (4 bits, 8 bits "plain" y 8 bits "AGENT"). Es relevante porque permite ejecutar un modelo MoE de 12B en una APU consumer de AMD a velocidades de entre 74 y 105 tokens por segundo, pero con una advertencia importante: requiere un fork especifico de llama.cpp que implementa tanto la arquitectura Mellum como los tipos tensoriales ROCmFP4/ROCmFPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mellum (MoE, mezcla de expertos; no fusionada en llama.cpp upstream) |
| Parametros totales | 12.149.923.072 (~12,15B) |
| Parametros activos | A2.5B (~2,5B, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ftype 111) en expertos y atencion; Q8_0 en embedding y output head; FP32 en routers, normas y escalas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ROCmFPX; 11,70 GiB / 12.560.021.568 bytes, 8,27 BPW) |

## Arquitectura y entrenamiento

El modelo base, JetBrains/Mellum2-12B-A2.5B-Thinking, emplea una arquitectura MoE con routers en FP32 y un modo de razonamiento explicito (etiquetas think). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineamiento como RLHF o DPO en la informacion disponible. No se ha declarado la presencia de multi-token prediction (MTP): la model card indica explicitamente que este modelo carece de cabeza MTP.

La cuantizacion aqui publicada parte de un GGUF BF16 de 24.311.969.856 bytes verificado byte a byte contra el blob original. Los expertos y tensores de atencion se almacenan en formato ROCmFPX de 8 bits (8,25 BPW), la cabecera de salida y el embedding de entrada en Q8_0 (8,5 BPW), y los routers, normas y escalas en FP32. El tipo tensorial Q8_0_ROCMFPX (111) no existe en llama.cpp oficial, lo que obliga a compilar un fork con los tipos ROCmFP4 y el soporte de la arquitectura Mellum (PR upstream #23966 pendiente).

## Capacidades

- Generacion de texto en ingles y completado de codigo (el modelo base esta etiquetado como "code" y "code-completion").
- Modo de razonamiento explicito mediante etiquetas think; hace falta un presupuesto de al menos 1024 tokens de salida para evitar respuestas vacias por gastar el presupuesto dentro del bloque de razonamiento.
- Conversacion multiturno (tag conversational).
- Compatible con endpoints de inferencia (endpoints_compatible).
- Soporte de tool calling y function calling: no evaluado en esta cuantizacion (no disponible).
- Capacidades agenticas y de razonamiento multi-paso: existen variantes "AGENT" en la familia, pero sin evaluacion publicada para este checkpoint.
- Idiomas: limitado al ingles.
- Vision, audio o multimodalidad: no disponible.

## Casos de uso

- Autocompletado de codigo en IDE local: el modelo base esta orientado a code-completion en ingles y su volumen activo (~2,5B) permite esperar latencias bajas en APUs AMD; esta variante concreta no ha sido evaluada en esta tarea.
- Asistente de programacion offline en una maquina con Ryzen AI MAX+ 395: el archivo cabe en los recursos de una Strix Halo y produce ~75 tok/s en decodificacion, adecuado para sesiones interactivas sin conexion a la nube.
- Experimentacion con razonamiento step-by-step en ingles: el modelo base incorpora modo thinking; conviene fijar un limite de generacion de al menos 1024 tokens para que el bloque de razonamiento no deje vacia la respuesta.
- Prototipado de pipelines de inferencia MoE en ROCm: util para desarrolladores que quieran probar la arquitectura Mellum sobre GPU integradas AMD con un runtime personalizado.
- Evaluacion comparativa entre cuantizaciones (4 bits vs 8 bits plain vs 8 bits AGENT): la familia de repositorios ofrece tres variantes medidas con el mismo binario (105, 75,7 y 74,4 tok/s respectivamente), lo que permite estudiar el compromiso precision-rendimiento.
- Desarrollo de servidores compatibles con API OpenAI sobre llama-server: el modelo se distribuye como GGUF para llama-server, con soporte de endpoints compatibles en los metadatos del Hub.
- Generacion de texto conversacional en ingles sobre hardware de escritorio sin GPU discreta: la cuantizacion de 8 bits reduce el peso a 11,70 GiB, apropiada para sistemas con memoria unificada de 128 GB.

## Benchmarks y rendimiento

| Metric | Resultado |
|---|---|
| Decodificacion (8-bit plain, median de 3, Ryzen AI MAX+ 395, ROCm 7.2.4) | 75,72 tok/s (rango 75,72 – 75,73) |
| Decodificacion (8-bit AGENT, misma configuracion) | 74,41 tok/s (rango 74,36 – 74,42) |
| Decodificacion (4-bit COHERENT, referencia de la familia) | 104,99 tok/s (rango 104,96 – 105,73) |
| Pruebas de hechos memorizados (17x23 = 391, capital de Japon = Tokio, dias en 2024 = 366) | Correctas con presupuesto de 1024 tokens |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica explicitamente que no se ha medido perplejidad, ni comparacion cualitativa frente al modelo fuente, ni evaluacion de contexto largo, ni evaluacion de tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia: ~11,70 GiB para la cuantizacion de 8 bits presentada; ~6,49 GiB para la variante de 4 bits de la misma familia. El valor de VRAM con contexto adicional no esta calculado.
- GPU recomendadas: Ryzen AI MAX+ 395 con gfx1151 (Strix Halo), unica plataforma verificada en la model card; compilacion con -DGPU_TARGETS=gfx1151.
- GPU consumer: el archivo no cabe con comodidad en tarjetas de 8 GB o 12 GB; en una tarjeta de 16 GB habria que valorar el espacio para la cache KV, dato no disponible.
- Opciones de despliegue: solo llama.cpp con el fork kingjones30/ROCmFPX (rama main); vLLM, Ollama y TGI no tienen soporte documentado para los tipos Q8_0_ROCMFPX ni para la arquitectura Mellum.
- Flujo de compilacion verificado: git clone del fork, cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release, y compilacion de llama-server y llama-quantize. La carga se verifico el 2026-08-27 con 0 errores.
- Latencia y rendimiento medidos: 75,72 tok/s de decodificacion median en Ryzen AI MAX+ 395; no se ha medido tiempo de prefill ni throughput con contexto largo.
- Requisito critico: llama.cpp upstream falla con "invalid ggml type 103" tanto por los tipos ROCmFPX como por la arquitectura Mellum no fusionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Rendimiento conocido |
|---|---|---|---|---|---|
| Mellum2-12B-A2.5B-Thinking (8-bit ROCmFPX, este repo) | 12,15B / ~2,5B | no disponible | Apache 2.0 | GGUF para fork ROCmFPX en gfx1151 | 75,72 tok/s en Ryzen AI MAX+ 395 |
| Mellum2-12B-A2.5B-Thinking (4-bit ROCmFP4, misma familia) | 12,15B / ~2,5B | no disponible | Apache 2.0 | GGUF para fork ROCmFPX en gfx1151 | 104,99 tok/s, calidad no comparada |
| JetBrains/Mellum2-12B-A2.5B-Thinking (modelo fuente BF16) | 12,15B / ~2,5B | no disponible | Apache 2.0 | Hub (BF16 GGUF 24,3 GB) | no medida en esta ficha |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | mencionado como referencia de otro caso (MTP head) |

Los unicos modelos directamente comparables en la informacion disponible son las otras dos variantes de la misma familia ROCmFPX; no hay datos suficientes para confrontar esta cuantizacion con modelos de terceros.

## Limitaciones y advertencias

- No funciona con llama.cpp oficial ni con la mayoria de herramientas que dependen de el (Ollama, lmstudio, etc.) sin el fork especifico kingjones30/ROCmFPX; el modelo falla al cargar con "invalid ggml type 103".
- La arquitectura Mellum no esta fusionada en llama.cpp upstream (PR #23966 pendiente), por lo que la longevidad del soporte depende de forks comunitarios.
- Solo soporta ingles.
- La cuantizacion no ha sido evaluada frente al modelo fuente: sin perplejidad, sin A/B de calidad, sin evaluacion de contexto largo y sin evaluacion de tool calling.
- Con presupuestos de generacion inferiores a 1024 tokens el modelo puede consumir todo el presupuesto dentro del bloque de razonamiento y devolver respuestas vacias.
- La variante 8-bit AGENT es ligeramente mas lenta (74,41 vs 75,72 tok/s) que la 8-bit plain, y las ventajas del formato AGENT dependen de la existencia de una cabeza MTP, ausente en este modelo.
- Las pruebas de sanitidad publicadas son de hechos memorizados; no demuestran calidad compleja en razonamiento ni en codigo.
- Riesgo de alucinacion intrinseco a los modelos de lenguaje: no hay datos especificos de evaluacion publicados.
- Licencia Apache 2.0 heredada del modelo base; restricciones adicionales no documentadas, pero el uso comercial debe verificarse frente a la model card de JetBrains.
- Plataforma validada unicamente en gfx1151 con ROCm 7.2.4; otros targets AMD pueden requerir ajustes no documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking
- Variante 4-bit: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFP4-GGUF
- Variante 8-bit AGENT: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-AGENT-GGUF
- Fork de llama.cpp con soporte Mellum + ROCmFPX: https://github.com/kingjones30/ROCmFPX
- Repositorio ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Pull request de la arquitectura Mellum en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/23966
