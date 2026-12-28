# davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2

## Resumen

Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2 es una cuantización comunitaria publicada por davetha el 25 de diciembre de 2026. Parte del modelo base ukisai/Swift-Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, y lo empaqueta como contenedor Radiance con expertos cuantizados a 4 bits mediante el esquema IQ4R-V4.

El problema que aborda es doble: por un lado, reducir el sexo de los pesos para ejecutar un MoE de 35B en GPUs de consumo y en hardware AMD (ROCm/RDNA4); por otro, mejorar el multilingüismo mediante la fusión del LoRA Multilingual-Fix v3.2 de LPFchan antes de cuantizar. Además, sustituye el drafter DFlash2 por el drafter MTP nativo de Qwen, lo que permite decodificación especulativa en GPUs donde DFlash2 falla (por ejemplo, RDNA3 con Radiance 2.9.0).

Es relevante porque demuestra el flujo típico de la comunidad de modelos abiertos: un MoE grande, cuantizado agresivamente, con fusión de LoRA para corregir un fallo concreto (fugas al inglés en idiomas con alfabeto latino) y empaquetado para un runtime específico. No es un modelo "oficial" de Qwen: es una variante derivada, con calidad medida mediante divergencia KL frente a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer; el modelo base es Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B), segun el sufijo A3B |
| Longitud de contexto | 200.000 tokens (configuracion de servicio incluida, con KV en int8) |
| Tipos de cuantizacion | 4 bits, esquema IQ4R-V4 (expertos calibrados con GPTQ); KV cache en int8 |
| Idiomas soportados | No disponible en la informacion; el LoRA fusionado esta orientado a multilingüismo (correccion de fugas al ingles en idiomas de alfabeto latino y detector de turco) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`) con recetas `.recipe` y configuracion YAML; no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 43,1 GB |
| Runtime | Radiance 2.9.0 o superior (libreria `radiance`) |
| Decodificacion especulativa | Si, mediante el drafter MTP nativo de Qwen |

## Arquitectura y entrenamiento

La arquitectura base es un MoE de tipo transformer con 35B parametros totales y 3B activos por token, del que no se detallan en la informacion disponible ni el numero de expertos, ni la proporcion de expertos enrutados, ni el numero de capas. El modelo original pertenece a la familia Qwen4-A3B, por lo que se asume el diseno MoE de Qwen, pero los datos concretos no se proporcionan.

Esta ficha concreta es una reconstruccion: solo se convirtieron de nuevo la `lm_head` (con el LoRA ya fusionado) y un peso dependiente de ella; el resto de pesos se toma sin cambios de la build previa davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4. La conversion se realizo con `rad-convert` de Radiance 2.13.0. El LoRA aplicado es LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA en su version v3.2 (rank 37, solo sobre `lm_head`, fuerza 1.0), fusionado antes de la cuantizacion. Segun la card del propio LoRA, la version v3.0 anadio correccion de fugas al ingles para idiomas en alfabeto latino y un detector de turco, reduciendo las fugas al ingles en aleman del 30,2 % al 11,9 % de las respuestas; la v2.0 las habia empeorado del 23,8 % al 30,2 %.

Como innovaciones tecnicas destacables: decodificacion especulativa con el drafter MTP nativo de Qwen en lugar de DFlash2 (evitando un fallo reportado de DFlash2 en RDNA3 con Radiance 2.9.0), y cuantizacion IQ4R-V4 calibrada con GPTQ sobre expertos. No se menciona enrutamiento dinámico, atencion lineal ni otras modificaciones arquitectonicas.

## Capacidades

- Generacion de texto en el modelo base Qwen4-35B-A3B; la build concreta no anuncia capacidades adicionales.
- Multilingüismo mejorado: el LoRA fusionado esta orientado a reducir contaminacion por ingles en idiomas con alfabeto latino (datos de la card del LoRA: aleman, 30,2 % a 11,9 % de respuestas con fugas) y a detectar turco.
- Tool calling y function calling: no confirmado explicitamente en la card, aunque los datos de evaluacion KL incluyen documentos de tool calling, lo que sugiere soporte en el modelo base. No disponible como capacidad verificada.
- Razonamiento multiturno y agentes: no documentado en la build; heredado, en su caso, del modelo base.
- Generacion de codigo: la prueba de humo de la card indica que "escribe codigo que funciona" en un prompt corto de codigo.
- Aritmetica: la prueba de humo indica respuestas aritmeticas correctas.
- Decodificacion especulativa MTP activa, con 481,9 tok/s en un prompt corto de codigo en configuracion tp 2 (2x R9700), single stream.
- Vision y audio: no disponible.

## Casos de uso

- Despliegue local de un MoE de 35B en GPUs AMD RDNA4: la build esta pensada para ROCm/RDNA4 (R9700 en tp 2) y para hardware donde DFlash2 falla; se arranca con el contenedor Radiance 2.9.0 y la configuracion tp1 incluida. Adecuado si ya se usa el runtime Radiance.
- Servicio con contexto de 200.000 tokens: la configuracion YAML incluida define 200K de contexto con KV en int8, lo que permite casos de resumen de documentos largos, analisis de repositorios y preguntas sobre corpus extensos en una sola tarjeta (con las limitaciones de memoria descritas mas abajo).
- Generacion de codigo asistida en local: el modelo escribe codigo funcional segun la prueba de humo; util para autocompletado y generacion de scripts en un flujo offline sin coste por token de API.
- Traduccion y contenido multilingüe: el LoRA Multilingual-Fix esta orientado a idiomas con alfabeto latino y turco, reduciendo la deriva al ingles en respuestas en esos idiomas; aplicable a traduccion y redaccion multilingüe, con la cautela de que no se han medido las tasas de fuga sobre Swift.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL frente a bf16 (0,0437 de media, 0,351 en p99, 91,5 % de coincidencia top-1 sobre 106.780 posiciones y 48 documentos de prueba) sirven de referencia para decidir si la perdida de calidad es aceptable frente a la build sin LoRA (0,0306 / 0,298 / 93,6 %).
- Prototipado de decodificacion especulativa con MTP: el modelo sirve para estudiar el rendimiento de MTP frente a DFlash2 en rocas consumer y CDNA2, midiendo tok/s y calidad con el evaluador KL de Radiance.
- Punto de partida para fabricar variantes propias: la card incluye las recetas `mtp8.recipe` y `qwen4-35b-a3b-iq4r-v4.recipe`, de modo que un tercero puede reproducir o ajustar la conversion con `rad-convert`.

## Benchmarks y rendimiento

La card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo hay una medida de fidelidad de cuantizacion (divergencia KL frente a bf16, evaluador integrado de Radiance, top-512 + cola, 48 documentos reservados, 106.780 posiciones puntuadas, documentos de codigo, Q&A de codigo, tool calling y prosa tecnica, de unos 24K tokens) y una prueba de humo de throughput.

| Build | KL media | p99 | Coincidencia top-1 |
|---|---:|---:|---:|
| Esta build (frente a Swift bf16) | 0,0437 | 0,351 | 91,5 % |
| Swift IQ4R-V4 + MTP sin LoRA (referencia) | 0,0306 | 0,298 | 93,6 % |

La KL mayor se atribuye a que el LoRA cambia deliberadamente la distribucion de salida. La prueba de humo (Radiance 2.9.0, tp 2, single stream, MTP activo, prompt corto de codigo) da 481,9 tok/s; la propia card aclara que no es un benchmark.

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El contenedor pesa 43,1 GB y la card menciona que en una tarjeta de 24 GB hay que bajar `max-model-len` o permitir que Radiance coloque algunos expertos en RAM del host.
- GPU recomendadas: se ha probado en 2x AMD Radeon R9700 (RDNA4) con tp 2; la card apunta a GPUs AMD con ROCm, RDNA3/RDNA4 y CDNA2 (comunidad Launch80). No se citan pruebas en NVIDIA.
- Cabe en GPU de consumo: si, en GPUs AMD RDNA con suficiente memoria o con descarga parcial de expertos a RAM del host; en tarjetas de 24 GB solo con contexto reducido o offload.
- Opciones de despliegue: exclusivamente el runtime Radiance (imagen Docker `stilldeadcode/radiance:2.9.0` o superior, con `--device /dev/kfd --device /dev/dri`). No se distribuyen GGUF ni safetensors, por lo que llama.cpp, Ollama, vLLM y TGI no son opciones directas con este artefacto.
- Latencia y throughput: 481,9 tok/s en un prompt corto de codigo, single stream, MTP activo, tp 2, en Radiance 2.9.0. No hay datos de prompt processing, concurrencia ni latencia por token mas alla de esa cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2 | 35B totales / 3B activos | 200K (config incluida) | KL 0,0437; top-1 91,5 % frente a Swift bf16 | Apache 2.0 | Contenedor Radiance en Hugging Face (26 descargas, 4 likes) |
| Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4 + MTP (sin LoRA) | 35B / 3B | No disponible | KL 0,0306; top-1 93,6 % frente a Swift bf16 | Apache 2.0 | Misma plataforma |
| ukisai/Swift-Qwen4-35B-A3B (bf16, modelo base) | 35B / 3B | No disponible | Referencia bf16 | Apache 2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2 | Adapter rank 37 sobre `lm_head` | Heredado del modelo base | No disponible | No disponible | Hugging Face |

No se dispone de comparativas con alternativas MoE de terceros (por ejemplo, modelos de la familia Qwen 3/4 sin cuantizar o cuantizaciones GGUF de la misma familia) en la informacion proporcionada.

## Limitaciones y advertencias

- La card advierte de que el LoRA se entreno sobre Qwen4-35B-A3B estandar: la `lm_head` de Swift es identica a bit con la del modelo estandar y el adapter aplica limpiamente, pero no se han medido las tasas de fuga al ingles sobre Swift. No asumir las cifras del LoRA como garantizadas en esta build.
- El aumento de KL frente a la build sin LoRA (0,0437 frente a 0,0306, y top-1 91,5 % frente a 93,6 %) implica una perdida de fidelidad respecto a bf16; es esperable por el LoRA, pero es un coste de calidad a tener en cuenta.
- Solo se convirtieron de nuevo `lm_head` y un peso dependiente; el resto de pesos es identico al de la build previa. Cualquier problema o sesgo presente en la build previa se hereda.
- Dependencia fuerte de un runtime de nicho (Radiance, proyecto comunitario en Codeberg) y de ROCm; no hay pesos en safetensors ni GGUF, lo que limita el uso en stacks estandar como vLLM, llama.cpp, Ollama o TGI.
- La configuracion de 200K de contexto asume KV en int8; en tarjetas de 24 GB la card avisa de que hay que reducir contexto o hacer offload de expertos a RAM del host, con la caida de rendimiento que ello supone.
- Prueba de humo insuficiente: un prompt corto de codigo y una comprobacion aritmetica no bastan para validar calidad en produccion. Faltan benchmarks de tareas y de concurrencia.
- Idiomas: la ficha de Hugging Face marca los idiomas como no disponibles; el soporte multilingüe se infiere del LoRA fusionado y no esta documentado idioma por idioma para esta build.
- Licencia Apache 2.0 heredada del modelo base; la card enlaza el texto de licencia en el repositorio de ukisai. Conviene verificar las condiciones del modelo base Qwen4 y de las dependencias del runtime antes de uso comercial.
- No hay informacion sobre sesgos del modelo base ni sobre riesgo de alucinacion especifico; deben evaluarse en el caso de uso concreto.
- Repositorio joven (creado el 25 de diciembre de 2026, 26 descargas): poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Build previa IQ4R-V4 + MTP: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
