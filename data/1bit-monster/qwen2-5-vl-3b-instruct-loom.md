# 1bit-MONSTER/qwen2.5-vl-3b-instruct-loom

## Resumen

Qwen2.5-VL-3B-Instruct-Loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf` de ggml-org, generado por el usuario 1bit-MONSTER sobre una maquina AMD Ryzen AI Max+ 395 "Strix Halo". No es un modelo nuevo ni un fine-tune: es un artefacto de empaquetado que permite servir el modelo base Qwen2.5-VL-3B-Instruct con el runtime Loom sobre GPU AMD integrada (gfx1151), con una API compatible con OpenAI.

El modelo subyacente es Qwen2.5-VL-3B-Instruct, un transformer multimodal vision-lenguaje de 3.000 millones de parametros desarrollado por Alibaba Qwen, capaz de procesar imagenes y texto y generar respuestas en modo instruct. El paquete Loom anade una capa de servicio que, segun la model card, ofrece ventajas medibles frente a llama.cpp ROCm en la misma maquina: +12 % en decodificacion con prompt corto, +20 % con contexto de 2k y hasta +62 % en prefill de documentos de 2k tokens.

La relevancia actual del artefacto es de infraestructura mas que de modelado: demuestra que un VLM de 3B cuantizado a Q4_K_M puede servirse con 128.000 tokens de contexto y 4 peticiones concurrentes en hardware consumer AMD (Strix Halo), con un rendimiento que alcanza el 80-86 % del roofline de la GPU en decodificacion. Es util para quien quiera evaluar el ecosistema Loom o desplegar Qwen2.5-VL en un mini-PC AMD sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (modelo base Qwen2.5-VL-3B-Instruct); paquete de despliegue Loom con kernels generados |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | 128.000 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en f16 (`mmproj-Qwen2.5-VL-3B-Instruct-f16.gguf`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint) empaquetado como `.loom` + `model.json`; proyector `mmproj` en f16 |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`) |
| Hardware de referencia | AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s, 44 TFLOP/s sostenidos a 85 W |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-3B-Instruct, un transformer denso de 3.000 millones de parametros con encoder de vision y proyector multimodal, disenado por Alibaba Qwen para tareas image-text-to-text. La model card del paquete Loom no aporta detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card original de Qwen2.5-VL, no incluida en la informacion proporcionada.

La innovacion tecnica del artefacto esta en el runtime: Loom genera kernels especificos para la GPU AMD objetivo y los sirve con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), lo que segun las mediciones mejora el rendimiento frente a llama.cpp ROCm. El paquete incluye un preset con contexto de 128k, 4 slots de concurrencia y 4.096 tokens maximos de salida. No hay cabecera MTP ni drafter para decodificacion especulativa en este GGUF, por lo que esa funcion figura como no aplicable.

## Capacidades

- Generacion de texto conversacional en modo instruct (modelo base Qwen2.5-VL-3B-Instruct).
- Entrada de imagenes mediante partes `image_url` en formato OpenAI, con proyector `mmproj-Qwen2.5-VL-3B-Instruct-f16.gguf`.
- Respuestas multimodal image-text-to-text: descripcion de imagenes, respuesta a preguntas sobre contenido visual y conversaciones que combinan texto e imagen.
- Contexto largo de hasta 128.000 tokens por peticion, adecuado para documentos extensos o historiales de conversacion prolongados.
- Servicio concurrente de hasta 4 peticiones simultaneas.
- API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Tool calling: no aplicable segun la model card.
- Razonamiento o modo thinking: no aplicable segun la model card.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter para este modelo).
- Muestreo (sampling): no determinado en la informacion proporcionada.

## Casos de uso

- Servicio local de VLM en mini-PC AMD: desplegar Qwen2.5-VL-3B con `loom-serve` sobre un Ryzen AI Max+ 395 permite tener un endpoint compatible con OpenAI en hardware consumer sin GPU NVIDIA; el modelo cabe en la memoria unificada del sistema y ofrece 128k de contexto.
- Analisis de documentos con imagenes: enviar capturas de facturas, formularios o graficos junto con preguntas en texto aprovechando las partes `image_url`; el contexto de 128k permite incluir varias imagenes y texto de referencia en una sola peticion.
- Asistente de accesibilidad: describir imagenes o responder preguntas sobre su contenido para usuarios con discapacidad visual, sirviendo el modelo en local para evitar enviar datos a la nube.
- Procesamiento por lotes de imagenes etiquetadas: con 4 peticiones concurrentes y un throughput agregado de 372,5 tok/s en decodificacion (medido en la maquina de referencia), es viable clasificar o describir lotes moderados de imagenes en local.
- Prototipado de aplicaciones multimodales: usar la API OpenAI-style para desarrollar y probar integraciones (chat con imagenes, RAG visual) antes de migrar a infraestructura mayor, gracias a la licencia MIT y a la ausencia de dependencias CUDA.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm en la misma maquina, por lo que sirve como banco de pruebas para decidir entre Loom y llama.cpp en hardware Strix Halo.
- Extraccion de informacion de capturas de pantalla: pedir al modelo que lea y resuma el contenido de imagenes de interfaz o documentacion, con contexto suficiente para incluir instrucciones extensas.

## Benchmarks y rendimiento

La model card incluye mediciones del runtime (no del modelo en tareas de calidad) comparando Loom con llama.cpp ROCm sobre el mismo GGUF y la misma maquina (AMD Ryzen AI Max+ 395, Radeon 8060S, Puppy 26.04), medidas el 2026-12-03:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 91,3 | 102,0 | +12 % | 118,5 | 86 % |
| Decode tok/s, contexto 2k | 76,5 | 91,6 | +20 % | 114,1 | 80 % |
| Decode tok/s, contexto 32k | no medido | no medido | no medido | 73,5 | no medido |
| Prefill tok/s, documento 1k | 2647,5 | 3596,6 | +36 % | 7688,9 | 47 % |
| Prefill tok/s, documento 2k | 2259,9 | 3653,3 | +62 % | 7494,9 | 49 % |
| Prefill tok/s, documento 8k | 2123,2 | 3176,8 | +50 % | 6509,4 | 49 % |
| Prefill tok/s, documento 16k | 1666,1 | 2591,6 | +56 % | 5538,4 | 47 % |
| Prefill tok/s, documento 32k | 1211,9 | 1764,4 | +46 % | 4265,8 | 41 % |
| 4 streams, decode agregado tok/s | 243,3 | 372,5 | +53 % | 465,8 | 80 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas metodologicas de la model card: valores medianos de 1 sesion (4 streams: mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ningun motor; la carga de la maquina era alta (load average 4,44 al inicio y 7,67 al final sobre 32 nucleos), por lo que las cifras son un suelo y no una medicion en maquina tranquila. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 3B parametros en Q4_K_M; el paquete esta disenado para memoria unificada de un Ryzen AI Max+ 395, no se especifica un requisito minimo de VRAM en la informacion proporcionada.
- GPU de referencia: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151), con 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.
- GPU recomendadas: el runtime Loom apunta a GPU AMD; la model card solo documenta la Radeon 8060S. No hay datos para A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU consumer: si, en el hardware de referencia (APU AMD con memoria unificada); no se confirma compatibilidad con otras GPU consumer.
- Opciones de despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0`; el checkpoint GGUF subyacente es compatible con llama.cpp (usado como referencia comparativa), pero el paquete `.loom` esta pensado para el runtime Loom.
- Latencia y throughput: decodificacion de 102,0 tok/s con prompt corto y 91,6 tok/s con contexto de 2k; prefill de 3.596,6 tok/s en documento de 1k y 1.764,4 tok/s en 32k; 372,5 tok/s agregados con 4 streams (mediciones en la maquina de referencia con carga alta).
- Configuracion de servicio: `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`; contexto de 128k, 4 slots, 4.096 tokens maximos de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen2.5-VL-3B-Instruct-Loom (este paquete) | 3B | 128k | Vision + texto | MIT | Hugging Face (25 descargas) | Empaquetado Loom para AMD Strix Halo; runtime propio |
| Qwen2.5-VL-3B-Instruct (GGUF original, ggml-org) | 3B | 128k (segun modelo base) | Vision + texto | MIT (modelo base) | Hugging Face | Mismo checkpoint; sirve con llama.cpp u otros runtimes GGUF |
| llama.cpp ROCm (runtime de referencia) | no aplica | no aplica | no aplica | MIT | GitHub | Motor generico; en la comparativa rinde entre un 12 % y un 62 % menos que Loom en la misma maquina |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de la misma categoria (por ejemplo, otros VLM de 3B como PaliGemma o SmolVLM) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El paquete no incluye evidencias de correccion: las puertas `kernel_tests`, `golden`, `compare`, `vision`, `consistency` y `spec` figuran como "no evidence" en la model card, por lo que no hay garantia documentada de que las salidas coincidan con la referencia de llama.cpp.
- Las mediciones de rendimiento son de una sola sesion (mediana de 1), con carga alta en la maquina (load average 4,44-7,67 sobre 32 nucleos) y sin barrido de ajuste; deben tratarse como un suelo orientativo, no como cifras de produccion.
- El runtime Loom esta especializado en GPU AMD (gfx1151); no hay datos de funcionamiento en NVIDIA u otras GPU AMD.
- No se documentan sesgos conocidos del modelo base ni tasas de alucinacion en la informacion proporcionada.
- Idiomas soportados: no disponible; la model card no detalla cobertura linguistica.
- Tool calling, modo thinking, audio y decodificacion especulativa no estan disponibles en este paquete.
- El muestreo figura como "no determinado", lo que puede afectar a la reproducibilidad de las respuestas.
- La licencia MIT se aplica al paquete; conviene verificar la licencia del modelo base Qwen2.5-VL-3B-Instruct antes de uso comercial, ya que la model card no la detalla.
- El ecosistema Loom es muy reciente y poco adoptado (25 descargas, 0 likes); la dependencia de `hrx-loom` 0.3.0 y de la version del runtime puede suponer riesgo de mantenimiento.
- El limite de 4.096 tokens de salida por peticion puede ser insuficiente para generaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-vl-3b-instruct-loom
- Checkpoint GGUF base: https://huggingface.co/ggml-org/Qwen2.5-VL-3B-Instruct-GGUF
- Repositorio del runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
