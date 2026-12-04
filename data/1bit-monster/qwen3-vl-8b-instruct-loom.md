# 1bit-MONSTER/qwen3-vl-8b-instruct-loom

## Resumen

Qwen3-VL-8B-Instruct-Loom es un paquete de despliegue para AMD Loom del checkpoint GGUF sin modificar Qwen3-VL-8B-Instruct (cuantizacion Q4_K_M), publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de un fine-tune: los pesos son exactamente los del modelo oficial de Qwen, empaquetados como programas `.loom` y una tarjeta `model.json` para ejecutarse con el runtime `loom-serve` sobre GPUs AMD (en concreto, el APU Ryzen AI Max+ 395 "Strix Halo", gfx1151). El interes practico esta en el rendimiento del runtime, no en el modelo en si.

El modelo subyacente es un transformer multimodal de 8 mil millones de parametros de la familia Qwen3-VL, capaz de procesar texto e imagenes (pipeline image-text-to-text) con una ventana de contexto de 208.896 tokens por peticion y soporte de tool calling al estilo OpenAI. La licencia MIT del paquete permite uso comercial sin restricciones adicionales mas alla de las del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una alternativa de inferencia en hardware AMD integrado (sin GPU discreta) que supera a llama.cpp ROCm en prefill entre un 41 % y un 84 % segun la model card; por otro, advierte de que el paquete no ha superado las puertas de correccion (kernel_tests, golden, compare, vision) declaradas por el propio autor, por lo que su uso en produccion exige validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) de la familia Qwen3-VL |
| Parametros totales | 8 mil millones (8B) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | 208.896 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en F16 (`mmproj-Qwen3VL-8B-Instruct-F16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Runtime | `hrx-loom[hf]==0.3.0`, `loom-serve` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Radeon 8060S |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-8B-Instruct, un transformer multimodal que combina un codificador de vision con un decodificador de lenguaje, tal como refleja el pipeline image-text-to-text y la presencia de un proyector multimodal separado (`mmproj-Qwen3VL-8B-Instruct-F16.gguf`). Los detalles de composicion del dataset de entrenamiento, numero de tokens y tecnicas de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada; corresponden a la model card oficial de Qwen, no a este paquete.

La innovacion de este repositorio no esta en el entrenamiento sino en el runtime: Loom compila los kernels para el backend ROCm del APU Strix Halo y emplea espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`) para reducir latencia. Segun la model card, alcanza entre el 88 % y el 94 % del roofline en decodificacion, con un techo de hardware estimado en 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP ni drafter para este modelo exacto.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes de entrada mediante partes `image_url` al estilo OpenAI, con proyector F16.
- Tool calling / function calling con esquema OpenAI (`tools` y `tool_calls`).
- API compatible con `/v1/chat/completions` de OpenAI.
- Contexto largo: hasta 208.896 tokens por peticion, adecuado para documentos extensos.
- Concurrencia de hasta 4 peticiones simultaneas.
- Sin modo de razonamiento explicito (la model card marca reasoning/thinking como no aplicable).
- Sin entrada ni salida de audio (no aplicable).
- Multilingue: no se detalla la lista de idiomas en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos en local: con 208.896 tokens de contexto se pueden ingerir manuales, contratos o informes completos y hacer preguntas sobre ellos sin trocear, en una maquina de sobremesa con APU AMD.
- Analisis de imagenes y documentos escaneados: el soporte de `image_url` permite extraer informacion de capturas, diagramas o formularios en un flujo de texto e imagen combinados.
- Asistente de escritorio con tool calling: la API compatible con OpenAI permite conectar el modelo a funciones locales (sistema de ficheros, calendario, busqueda) mediante `tools`, sin depender de la nube.
- Prototipado de agentes multi-paso: la ventana de contexto larga y el soporte de tool calling permiten cadenas de razonamiento con varias llamadas a herramientas manteniendo el historial completo.
- Servicio de inferencia en hardware AMD integrado: para equipos con Ryzen AI Max+ 395 sin GPU discreta, Loom ofrece mayor throughput de prefill que llama.cpp ROCm (hasta +84 % en documentos de 2k tokens), util para cargas con prompts largos.
- Evaluacion comparativa de runtimes: el paquete sirve como referencia reproducible para medir Loom frente a llama.cpp sobre el mismo GGUF y la misma maquina.
- Chat multi-usuario ligero: con 4 peticiones concurrentes y 169,6 tok/s agregados en decodificacion, cubre un pequeno equipo interno o un entorno de demostracion.

## Benchmarks y rendimiento

Datos de la model card, medidos el 2026-12-03 en un Ryzen AI Max+ 395 con Radeon 8060S, comparando Loom frente a llama.cpp ROCm con el mismo GGUF. Valores medianos de una sola sesion; la maquina tenia carga de fondo (load average 2,64 a 4,27 en 32 nucleos), por lo que se interpretan como suelo.

| Metrica | llama.cpp | Loom | Margen | Roofline | % roofline |
|---|---|---|---|---|---|
| Decodificacion tok/s, prompt corto | 42,5 | 44,6 | +5 % | 48,8 | 91 % |
| Decodificacion tok/s, contexto 2k | 33,7 | 40,6 | +20 % | 45,9 | 88 % |
| Decodificacion tok/s, contexto 32k | 22,3 | 22,9 | +3 % | 24,3 | 94 % |
| Prefill tok/s, documento 1k | 1048,8 | 1475,4 | +41 % | 3087,5 | 48 % |
| Prefill tok/s, documento 2k | 837,9 | 1540,5 | +84 % | 3024,6 | 51 % |
| Prefill tok/s, documento 8k | 721,8 | 1268,5 | +76 % | 2695,2 | 47 % |
| Prefill tok/s, documento 16k | 596,7 | 1061,8 | +78 % | 2353,6 | 45 % |
| Prefill tok/s, documento 32k | 471,5 | 811,0 | +72 % | 1877,5 | 43 % |
| 4 flujos, decodificacion agregada tok/s | 131,6 | 169,6 | +29 % | 189,7 | 89 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los datos anteriores son exclusivamente de rendimiento del runtime.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_M de un modelo de 8B ocupa aproximadamente 5 GB, mas el proyector de vision F16; en un APU Strix Halo se usa memoria unificada, no VRAM dedicada.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151). Es el unico hardware con mediciones en la model card.
- GPU discretas: no hay datos de rendimiento para A100, H100, RTX 4090 u otras; el paquete esta pensado para el backend ROCm del APU.
- GPU de consumo: el modelo cuantizado cabria en GPUs de consumo con 8 GB o mas de VRAM, pero Loom no documenta soporte para ellas.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar el paquete y `loom-serve` como servidor; en hosts con memlock de 8 MiB hay que lanzarlo via `systemd-run` con `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Latencia y throughput: decodificacion de 22,9 a 44,6 tok/s segun contexto; prefill de 811 a 1540 tok/s; 169,6 tok/s agregados con 4 flujos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-Loom (este) | 8B | 208.896 | GGUF + `.loom` | MIT | Paquete de despliegue para AMD Loom |
| Qwen3-VL-8B-Instruct-GGUF (base) | 8B | 208.896 (segun modelo base) | GGUF | MIT (segun modelo base) | Pesos oficiales sin empaquetar |
| llama.cpp ROCm (runtime) | no aplica | depende del modelo | GGUF | MIT | Motor de inferencia generico; referencia de rendimiento en la model card |

La comparativa relevante es de runtime, no de modelo: Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina. No se dispone de datos de otros modelos multimodales de 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos sin modificar: no aporta mejoras de calidad respecto a Qwen3-VL-8B-Instruct; solo cambia el runtime de inferencia.
- Puertas de correccion sin superar: la model card marca como "sin evidencia" los tests `kernel_tests`, `golden`, `compare` y `vision`. No hay garantia documentada de que la salida coincida token a token con la referencia de llama.cpp ni de que la entrada de imagen funcione correctamente.
- Rendimiento medido en condiciones no ideales: una sola sesion, carga de fondo en la maquina y argumentos de llama.cpp no registrados; los margenes son un suelo, no un valor estable.
- Hardware muy especifico: las mediciones solo cubren el Ryzen AI Max+ 395; extrapolar a otras GPUs AMD o NVIDIA no esta respaldado.
- Sin decodificacion especulativa ni modo de razonamiento: no hay cabeza MTP ni drafter, y la model card marca reasoning/thinking como no aplicable.
- Muestreo no determinado: la feature de sampling aparece como "?" en la model card.
- Idiomas no documentados en este paquete; consultar la model card oficial de Qwen para cobertura linguistica.
- Riesgo de alusionacion y sesgos: heredados del modelo base; no se documentan evaluaciones de sesgo en este repositorio.
- Licencia MIT declarada por el autor del paquete; conviene verificar que coincide con los terminos del modelo base Qwen3-VL-8B-Instruct antes de uso comercial.
- Popularidad muy baja (27 descargas, 0 likes) y creado en diciembre de 2026: ecosistema joven, poca validacion externa.
- Dependencia de una version concreta del runtime (`hrx-loom==0.3.0`) y de workarounds de sistema (memlock, io_uring) para arrancar en hosts estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3-vl-8b-instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
