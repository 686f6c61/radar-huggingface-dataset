# 1bit-MONSTER/qwen2.5-vl-3b-instruct-loom

## Resumen

qwen2.5-vl-3b-instruct-loom es un paquete de despliegue para el motor Loom (ecosistema ROCm de AMD) que empaqueta el checkpoint GGUF sin modificar `Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf` de ggml-org, junto con un fichero `model.json` que describe la configuracion de servicio. Lo publica el usuario 1bit-MONSTER y esta orientado a GPUs integradas AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), donde Loom sirve el modelo mediante una API compatible con OpenAI.

El modelo subyacente es Qwen2.5-VL-3B-Instruct, un modelo vision-lenguaje de 3.000 millones de parametros de la familia Qwen2.5-VL de Alibaba, capaz de procesar imagen y texto y generar respuestas en modo instruct. Este paquete no modifica los pesos: su valor anadido es el formato `.loom`, el preset de servicio (contexto de 128.000 tokens por peticion, 4 peticiones concurrentes, `max_tokens` de 4.096) y las mediciones de rendimiento frente a llama.cpp ROCm en el mismo hardware.

Es relevante porque documenta una alternativa de inferencia para hardware AMD de consumo con memoria unificada, con ganancias medidas de entre el 12 % y el 62 % en decode y prefill respecto a llama.cpp en el mismo equipo, aunque el propio autor advierte que las pruebas de correccion (kernels, golden, vision, consistencia) no tienen evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 3B (aproximadamente 3.000 millones, segun el nombre del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en f16 (`mmproj-Qwen2.5-VL-3B-Instruct-f16.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | `qwen-research` (etiqueta `license: other` en el repo) |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El checkpoint base es Qwen2.5-VL-3B-Instruct en cuantizacion Q4_K_M, un modelo multimodal que combina un codificador de vision con un modelo de lenguaje transformer y un proyector que alinea las representaciones visuales con el espacio de tokens de texto. El paquete Loom no reentrena ni modifica los pesos: genera programas `.loom` y una tarjeta `model.json` a partir del GGUF original mediante el flujo `loom-skills`, y anade el proyector `mmproj-Qwen2.5-VL-3B-Instruct-f16.gguf` para la entrada de imagen.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. En el plano de despliegue, el paquete incluye un preset con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`), que son los ajustes usados en las mediciones de rendimiento. La decodificacion especulativa no esta disponible: el GGUF no incluye cabeza MTP ni hay drafter para este modelo exacto.

## Capacidades

- Generacion de texto y razonamiento en modo instruct.
- Entrada de imagen mediante partes `image_url` al estilo OpenAI, con el proyector f16 indicado.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 128.000 tokens por peticion.
- Concurrencia de 4 peticiones simultaneas.
- Limite de salida de 4.096 tokens (preset `max_tokens`).
- Tool calling / function calling: no aplicable segun la model card.
- Modo de razonamiento o thinking: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Muestreo: no determinado.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo acepta imagenes via `image_url` y puede generar descripciones, extraer texto visible o responder preguntas sobre el contenido, todo en una GPU integrada AMD Strix Halo sin depender de la nube.
- Procesamiento de documentos largos con imagen: con 128.000 tokens de contexto por peticion, es adecuado para tareas que combinan capturas o paginas escaneadas con texto extenso, como resumenes de informes o extraccion de datos de formularios.
- Asistente de vision para escritorio o estacion de trabajo: al ejecutarse sobre Ryzen AI Max+ 395 con memoria unificada, puede servir como backend local de un chat multimodal en herramientas de desarrollo o productividad.
- Clasificacion y etiquetado de imagenes por lotes: con 4 peticiones concurrentes y un throughput agregado medido de 372,5 tok/s en decode, es viable procesar colas de imagenes en tareas de catalogacion o moderacion.
- Prototipado de aplicaciones multimodales: la API compatible con OpenAI permite sustituir un endpoint remoto por uno local sin cambiar el codigo cliente, util para pruebas de integracion y desarrollo offline.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia y cifras frente a llama.cpp ROCm en el mismo equipo, lo que lo convierte en un banco de pruebas reproducible para medir decode, prefill y concurrencia en gfx1151.
- Analisis de capturas de pantalla en pipelines de QA: el modelo puede recibir capturas y responder preguntas sobre el estado de una interfaz, integrable en flujos de verificacion automatizada siempre que se validen antes las pruebas de correccion.

## Benchmarks y rendimiento

Rendimiento medido por el autor el 2026-12-03 en un AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Puppy 26.04, comparando Loom con llama.cpp ROCm sobre el mismo GGUF y las mismas prompts (mediana de 1 sesion, carga de caja con load average entre 4,44 y 7,67 en 32 nucleos):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 91,3 | 102,0 | +12 % | 118,5 | 86 % |
| Decode tok/s, contexto de 2k | 76,5 | 91,6 | +20 % | 114,1 | 80 % |
| Decode tok/s, contexto de 32k | — | — | — | 73,5 | — |
| Prefill tok/s, documento de 1k | 2647,5 | 3596,6 | +36 % | 7688,9 | 47 % |
| Prefill tok/s, documento de 2k | 2259,9 | 3653,3 | +62 % | 7494,9 | 49 % |
| Prefill tok/s, documento de 8k | 2123,2 | 3176,8 | +50 % | 6509,4 | 49 % |
| Prefill tok/s, documento de 16k | 1666,1 | 2591,6 | +56 % | 5538,4 | 47 % |
| Prefill tok/s, documento de 32k | 1211,9 | 1764,4 | +46 % | 4265,8 | 41 % |
| 4 streams, decode agregado tok/s | 243,3 | 372,5 | +53 % | 465,8 | 80 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

El roofline se calcula para este GGUF en Strix Halo a 228 GB/s y 44 TFLOP/s sostenidos a 85 W. Los argumentos del servidor llama.cpp ROCm no se registraron. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_M de un modelo de 3B, mas el proyector de vision f16, y esta pensado para memoria unificada de Strix Halo.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151); no se documentan otras GPU.
- GPU consumer: si, en equipos con esa APU; no hay datos para RTX 4090, A100, H100 u otras.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; el flujo de la model card usa `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. No se documenta soporte de vLLM, Ollama o TGI.
- Latencia y throughput: 102,0 tok/s en decode con prompt corto, 91,6 tok/s tras 2k de contexto, 3596,6 tok/s en prefill de 1k y 372,5 tok/s agregados con 4 streams, medidos en el equipo citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-vl-3b-instruct-loom (este) | 3B | 128.000 tokens | 102 tok/s decode en Strix Halo; sin benchmarks de calidad publicados | qwen-research | Paquete Loom en Hugging Face |
| ggml-org/Qwen2.5-VL-3B-Instruct-GGUF (base) | 3B | No disponible en la informacion | 91,3 tok/s decode en llama.cpp ROCm en el mismo equipo | No disponible en la informacion | GGUF en Hugging Face |
| Otros modelos de 3B con vision | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos es frente al propio GGUF base ejecutado en llama.cpp, donde Loom obtiene entre un 12 % y un 62 % mas de rendimiento segun la metrica. No hay datos para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Las pruebas de correccion del paquete no tienen evidencia registrada: `kernel_tests`, `golden`, `compare`, `vision` y `consistency` figuran como "no evidence", por lo que la fidelidad de la salida frente a llama.cpp no esta verificada.
- Las mediciones de rendimiento son la mediana de 1 sesion y se tomaron con carga en la maquina (load average de hasta 7,67 en 32 nucleos); el autor las describe como un suelo, no como una cifra en maquina en reposo.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que limita la reproducibilidad exacta de la comparativa.
- Licencia `qwen-research`: restringe el uso comercial; conviene revisar los terminos antes de desplegar en produccion.
- Tool calling, modo de razonamiento y muestreo no estan soportados o no estan determinados, lo que limita su uso en pipelines de agentes.
- No hay datos sobre sesgos, riesgo de alucinacion, cobertura de idiomas ni calidad del modelo subyacente en la informacion proporcionada.
- El paquete esta orientado a un unico dispositivo (AMD Ryzen AI Max+ 395, gfx1151) y a un motor concreto (Loom 0.3.0); fuera de ese entorno no hay garantias de funcionamiento.
- El limite de salida del preset es de 4.096 tokens, inferior al contexto maximo de 128.000 tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-vl-3b-instruct-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/Qwen2.5-VL-3B-Instruct-GGUF
- Repositorio del motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

Nota: los resultados de busqueda web devueltos corresponden a manuales de un equipo HYDAC FAM 10/15 y no guardan relacion con el modelo; no se han incluido.
