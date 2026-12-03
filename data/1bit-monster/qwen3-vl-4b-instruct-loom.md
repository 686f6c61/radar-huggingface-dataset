# 1bit-MONSTER/qwen3-vl-4b-instruct-loom

## Resumen

qwen3-vl-4b-instruct-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar Qwen/Qwen3-VL-4B-Instruct-GGUF, en su cuantizacion Q4_K_M, para su ejecucion sobre GPUs AMD mediante el runtime Loom. Lo publica el usuario 1bit-MONSTER y se genera con el flujo de trabajo loom-skills sobre una maquina AMD Ryzen AI Max+ 395 "Strix Halo" (iGPU Radeon 8060S, gfx1151). No es un modelo nuevo ni un fine-tune: es una distribucion de inferencia optimizada del modelo base de Qwen.

El modelo subyacente es Qwen3-VL-4B-Instruct, un transformer multimodal de 4 mil millones de parametros de la familia Qwen3-VL de Alibaba Qwen, capaz de procesar imagen y texto y generar texto. Este empaquetado anade un proyector multimodal `mmproj-Qwen3VL-4B-Instruct-F16.gguf` y expone una API compatible con OpenAI (`/v1/chat/completions`) con soporte de tool calling e imagenes.

Su relevancia es practica: ofrece una via de servir un VLM de 4B en hardware AMD consumer/edge con mediciones publicadas frente a llama.cpp ROCm, con mejoras de hasta el 121 % en prefill y del 34 % en decodificacion con contexto de 2k, y con un contexto por peticion de 228.352 tokens. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) del modelo base Qwen3-VL-4B-Instruct; empaquetado Loom sobre GGUF |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 228.352 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); proyector vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3VL-4B-Instruct-Q4_K_M.gguf) + paquete Loom (`.loom`, `model.json`); proyector mmproj F16 |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL que combina un codificador visual con un decoder de lenguaje para tareas image-text-to-text. Este repositorio no aporta entrenamiento propio: distribuye el checkpoint GGUF oficial de Qwen sin modificaciones (Q4_K_M) junto con un proyector multimodal F16 y los programas Loom necesarios para ejecutarlo en el runtime.

La innovacion del paquete esta en el motor de inferencia, no en los pesos. Loom compila kernels especificos para gfx1151 y usa un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El autor declara verificacion de correctitud mediante una puerta "golden" contra la referencia de llama.cpp sobre el mismo GGUF (tokens greedy y top-5 log-probs en prompts cortos y documentos de 1k a 32k), y una puerta "compare" token a token donde toda divergencia es un empate cercano. La puerta `kernel_tests` figura como "sin evidencia". No se documentan datos de entrenamiento, tokens ni etapas de RLHF/DPO, ya que corresponden al modelo base y no se detallan en esta ficha.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno mediante API compatible con OpenAI.
- Entrada de imagenes en formato OpenAI `image_url`, con proyector multimodal F16 dedicado (image-text-to-text).
- Tool calling / function calling con esquema OpenAI (`tools` y `tool_calls`).
- Parametros de muestreo: `temperature`, `top_p`, `top_k`, `seed`.
- Contexto largo por peticion de hasta 228.352 tokens, adecuado para documentos extensos y conversaciones largas.
- Concurrencia de 4 peticiones simultaneas en el preset publicado.
- Sin modo de razonamiento/thinking (figura como no aplicable), sin "reasoning effort", sin decodificacion especulativa y sin audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas o fotos adjuntas por el usuario junto con texto y responder en el mismo turno, gracias al soporte `image_url` y a la API compatible con OpenAI que facilita la integracion con frontends existentes.
- Analisis de documentos largos: con 228.352 tokens de contexto por peticion se pueden procesar informes, contratos o expedientes completos en una sola llamada, extrayendo resumenes y respuestas sobre el contenido.
- Extraccion de datos de imagenes en pipelines internos: servir el modelo en una iGPU Strix Halo permite desplegar OCR ligero o clasificacion visual en estaciones de trabajo sin GPU discreta, usando el proyector F16 incluido.
- Asistente con herramientas en agentes: el soporte de `tool_calls` estilo OpenAI permite encadenar el modelo con busquedas, calculadoras o APIs internas en flujos multi-paso.
- Prototipado rapido en hardware AMD: el paquete Loom con `loom-fetch` y `loom-serve` permite levantar un endpoint compatible con OpenAI en minutos sobre Ryzen AI Max+ 395, util para validar productos antes de escalar a infraestructura mayor.
- Procesamiento por lotes de imagenes y texto: con 4 peticiones concurrentes y un throughput agregado medido de 276,7 tok/s en decodificacion (4 streams), es viable para tareas de etiquetado o moderacion de contenido a escala moderada.
- Evaluacion comparativa de motores de inferencia: al incluir mediciones frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina, sirve como referencia para decidir el stack de serving en hardware AMD.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del motor Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina (AMD Ryzen AI Max+ 395, Radeon 8060S, gfx1151, 228 GB/s y 44 TFLOP/s sostenidos a 85 W). No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 73,2 | 78,5 | +7 % | 91,5 | 86 % |
| Decode tok/s, contexto 2k | 50,0 | 67,0 | +34 % | 81,8 | 82 % |
| Decode tok/s, contexto 32k | 28,4 | 29,5 | +4 % | 31,6 | 93 % |
| Prefill tok/s, documento 1k | 1686,6 | 3060,0 | +81 % | 5792,5 | 53 % |
| Prefill tok/s, documento 2k | 1373,1 | 3030,4 | +121 % | 5575,0 | 54 % |
| Prefill tok/s, documento 8k | 1202,4 | 2159,2 | +80 % | 4550,2 | 47 % |
| Prefill tok/s, documento 16k | 823,4 | 1702,3 | +107 % | 3654,5 | 47 % |
| Prefill tok/s, documento 32k | 614,8 | 1084,3 | +76 % | 2622,2 | 41 % |
| 4 streams, decode agregado tok/s | 203,5 | 276,7 | +36 % | 347,2 | 80 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas de metodologia del autor: misma maquina y sesion, mismos prompts, Loom con espera activa; medianas de una sola sesion (4 streams: mediana de 1); sin barrido de tuning en ningun motor; la carga del equipo era de 4,23 al inicio y 6,77 al final sobre 32 nucleos, por lo que son cotas inferiores. Los argumentos del servidor llama.cpp ROCm no se registraron.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 4B, por lo que el peso ronda los 2,5 GB y el proyector F16 anade aproximadamente 1 GB adicional. Requiere validacion en el hardware objetivo.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (iGPU Radeon 8060S, gfx1151). El paquete esta generado y medido en ese hardware.
- GPU discretas (A100, H100, RTX 4090): no disponible; el paquete esta orientado al runtime Loom y a gfx1151, sin datos de compatibilidad con otras GPUs.
- En consumer GPU: el tamano del GGUF sugiere que cabria en GPUs consumer con 8 GB o mas de VRAM, pero no hay confirmacion del autor para ese escenario.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:1bit-MONSTER/qwen3-vl-4b-instruct-loom:chat --materialize=copy --output=...`, `loom-serve --model=... '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. En hosts con memlock de 8 MiB hay que lanzar bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` y `SystemCallErrorNumber=ENOSYS` (sin root, IREE cae a su proactor POSIX) o subir `ulimit -l`.
- Latencia y throughput medidos: decode de 78,5 tok/s con prompt corto, 67,0 tok/s a 2k y 29,5 tok/s a 32k; prefill de 3060 tok/s en 1k y 1084 tok/s en 32k; 276,7 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-vl-4b-instruct-loom (este) | 4B | 228.352 tokens | imagen + texto | MIT | Hugging Face, runtime Loom |
| Qwen/Qwen3-VL-4B-Instruct-GGUF (base) | 4B | no disponible en esta ficha | imagen + texto | MIT (heredada del base) | Hugging Face, GGUF estandar |
| llama.cpp ROCm (motor) | n/a | configurable | n/a | MIT | Referencia de rendimiento del autor |
| Otros VLM de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa de calidad con otros VLM de tamano similar no esta disponible en la informacion proporcionada. La unica comparacion cuantitativa publicada es de motor (Loom frente a llama.cpp ROCm) sobre el mismo GGUF, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son el GGUF oficial de Qwen3-VL-4B-Instruct Q4_K_M sin modificar; las mejoras declaradas son de motor de inferencia, no de calidad del modelo.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos en BF16/FP16; no hay evaluacion de calidad publicada para esta cuantizacion.
- La puerta de correctitud `kernel_tests` figura como "sin evidencia"; solo se declaran las puertas `golden` y `compare` contra llama.cpp.
- Las mediciones son medianas de una sola sesion y con el equipo cargado (load average 4,23 a 6,77 sobre 32 nucleos); el propio autor las califica de cota inferior y los argumentos de llama.cpp no se registraron, lo que limita la reproducibilidad exacta.
- Sin modo de razonamiento/thinking, sin decodificacion especulativa y sin soporte de audio.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingue mas alla de lo que ofrezca el modelo base.
- Dependencia del runtime Loom y de `hrx-loom==0.3.0`; el paquete esta orientado a gfx1151 (Strix Halo) y no hay datos de compatibilidad con otras GPUs o backends.
- En hosts con memlock bajo puede requerir configuracion adicional (`systemd-run` o `ulimit -l`) para arrancar el servidor.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los inherentes al modelo base Qwen3-VL-4B-Instruct.
- La licencia MIT del paquete aplica al empaquetado; conviene verificar la licencia del modelo base Qwen3-VL-4B-Instruct para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3-vl-4b-instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
