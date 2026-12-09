# jeremyfowers/Qwen-Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `loom-fun/Qwen4-35B-A3B-GGUF` (concretamente la cuantizacion Q4_K_M) para su ejecucion en las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). Lo publica el usuario jeremyfowers y esta pensado para el ecosistema Loom de ROCm, no como un modelo nuevo entrenado desde cero.

El modelo subyacente es un Qwen4 de 35 mil millones de parametros totales con arquitectura MoE y 3 mil millones de parametros activos (de ahi el sufijo A3B), con capacidades de vision (pipeline image-text-to-text) y una ventana de contexto nativa de 1.048.576 tokens. La contribucion de este paquete concreto no es el modelo en si, sino la configuracion de servicio: el preset `chat` para Strix Halo anade `max_sessions: 32` y `pending_requests: 64`, lo que permite atender hasta 32 secuencias en decodificacion simultanea y 64 peticiones en cola sin corromper la salida del decodificado especulativo.

Es relevante ahora porque demuestra inferencia de un MoE de 35B con vision sobre hardware AMD consumer/workstation, con decodificado especulativo (MTP), y porque publica mediciones reproducibles frente a llama.cpp ROCm b1397: en concurrencia 64 completa las 64 peticiones con salida correcta, mientras que la tarjeta original solo completaba entre 32 y 39 con corrupcion, y llama.cpp tarda practicamente el doble en latencia mediana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con vision; decodificado especulativo MTP |
| Parametros totales | 35B (35 mil millones) |
| Parametros activos | 3B (3 mil millones) |
| Longitud de contexto | 1.048.576 tokens nativos; hasta 262.144 tokens por peticion en R9700 (32 GB) con pool elastico |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete incluye unicamente esta variante |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen4-35B-A3B-Q4_K_M.gguf) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con torre de vision que le permite procesar entradas image-text-to-text. Incorpora decodificado especulativo mediante MTP (multi-token prediction), lo que el paquete Loom aprovecha para acelerar la generacion. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de este paquete reside en la capa de servicio: los programas `.loom` compilados para gfx1151 y gfx1201, el uso de `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU, y en la variante R9700 el `--pool_backing=elastic` con slabs de estado (8 MiB) y pesos (64 MiB) que permiten crecer el pool de memoria dentro de un presupuesto de 33.800.000.000 bytes. En Strix Halo el presupuesto es de 83.000.000.000 bytes. La unica diferencia respecto a la tarjeta `loom-fun/Qwen-Qwen4-35B-A3B-loom` es la adicion de `max_sessions: 32` y `pending_requests: 64` en el preset `chat`; los pesos y programas son identicos.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens por peticion en R9700).
- Procesamiento de vision: pipeline image-text-to-text, con soporte de imagenes junto a texto.
- Modo thinking opcional, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}` en la API compatible con OpenAI.
- Decodificado especulativo MTP para acelerar la generacion token a token.
- Servicio concurrente: hasta 32 secuencias decodificando a la vez y 64 peticiones adicionales en cola.
- API HTTP compatible con el endpoint `/v1/chat/completions` de OpenAI.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo gracias a su ventana nativa de 1.048.576 tokens (262.144 por peticion en R9700), lo que permite arrastrar historiales extensos y documentos de referencia sin truncar.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de facturas, formularios escaneados o capturas y responder preguntas sobre ellas dentro del mismo flujo conversacional.
- Servicio de inferencia local en estacion de trabajo AMD: con 32 secuencias concurrentes y 64 en cola, es adecuado para equipos pequenos que comparten un unico nodo Strix Halo o R9700 sin depender de la nube.
- Generacion de codigo asistida en IDE: la ventana de contexto permite incluir repositorios o fragmentos extensos; el endpoint compatible con OpenAI simplifica la integracion en plugins y herramientas existentes.
- Analisis de documentacion tecnica larga: con 32k de contexto medido a 87,6 tok/s de decodificacion y prefilling de 2.831 a 3.271 tok/s, es viable resumir o consultar manuales y especificaciones extensas.
- Prototipado de agentes con vision: la combinacion de entrada de imagenes, contexto largo y modo thinking opcional permite construir asistentes que razonan sobre capturas de pantalla o diagramas.
- Evaluacion comparativa de motores de inferencia: sus mediciones reproducibles frente a llama.cpp ROCm b1397 lo convierten en una referencia util para equipos que comparan stacks de serving sobre ROCm.

## Benchmarks y rendimiento

Rendimiento en Strix Halo (gfx1151), limite de potencia 85 W, segun la model card:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline | Margen vs Gufo (UD-Q4_K_XL) |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 96,0 | +94 % | 85 % | +15 % |
| Decode tok/s, contexto 2k | 96,3 | +97 % | 78 % | +24 % |
| Decode tok/s, contexto 32k | 87,6 | +97 % | 73 % | +8 % |
| Prefill tok/s, documento 1k | 2.882,6 | +225 % | 38 % | +11 % |
| Prefill tok/s, documento 2k | 3.037,4 | +213 % | 40 % | +8 % |
| Prefill tok/s, documento 8k | 3.271,6 | +222 % | 45 % | +27 % |
| Prefill tok/s, documento 16k | 2.980,6 | +212 % | 41 % | +6 % |
| Prefill tok/s, documento 32k | 2.831,7 | +233 % | 39 % | no disponible |

Concurrencia (peticiones de chat de una linea, thinking off, greedy, 400 tokens de salida, mediana de 3 ejecuciones):

| Peticiones concurrentes | Motor | Completadas | tok/s agregados | Latencia mediana (s) | Latencia maxima (s) |
|---|---|---|---|---|---|
| 32 | Loom, tarjeta loom-fun (antes) | 32 de 32 | 421,7 | 29,3 | 30,4 |
| 32 | Loom, esta tarjeta | 32 de 32 | 420,7 | 29,3 | 30,4 |
| 32 | llama.cpp ROCm b1397 | 32 de 32 | 225,1 | 56,9 | 56,9 |
| 64 | Loom, tarjeta loom-fun (antes) | 32–39 de 64 (algunas corruptas) | 435,0 | 31,9 | 33,1 |
| 64 | Loom, esta tarjeta | 64 de 64 | 421,7 | 44,0 | 60,7 |
| 64 | llama.cpp ROCm b1397 | 64 de 64 | 319,5 | 80,1 | 80,1 |

Correccion de salida concurrente frente a la misma peticion aislada (greedy): esta tarjeta pasa en 4, 32 y 64 peticiones concurrentes; la tarjeta anterior fallaba en 64 (33 de 64 prompts divergian fuera del top 10 de llama.cpp). Decodificado mono-stream: prompt corto 96,3 → 94,8 tok/s y contexto 2k 91,9 → 99,8 tok/s (el cambio solo afecta a partir de 32 peticiones concurrentes). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU soportadas de forma explicita: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Presupuesto de memoria configurado: 83.000.000.000 bytes en Strix Halo y 33.800.000.000 bytes en R9700.
- En R9700 (32 GB) el pool elastico permite servir hasta 262.144 tokens por peticion dentro del presupuesto; el contexto nativo es de 1.048.576 tokens.
- VRAM estimada para otras GPU: no disponible; el paquete esta compilado para las arquitecturas AMD indicadas.
- GPU consumer: no se documenta soporte para RTX 4090 ni otras GPU NVIDIA; el stack es ROCm/AMD.
- Despliegue: `lemonade pull jeremyfowers/Qwen-Qwen4-35B-A3B-loom` con Lemonade, o `loom-serve` directamente tras `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`.
- Latencia y throughput: 96,0 tok/s de decodificacion en prompt corto y 2.831–3.271 tok/s de prefilling en Strix Halo a 85 W; 421,7 tok/s agregados con 64 peticiones concurrentes.
- Alternativa de referencia medida: llama.cpp ROCm b1397 con `-ngl 99 -cram 0` y `-np 32` o `-np 64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loom (esta ficha) | 35B totales / 3B activos | 1.048.576 nativo; 262.144 por peticion en R9700 | 96,0 tok/s decode; 421,7 tok/s agregados a c=64 | MIT | Hugging Face (paquete Loom) |
| loom-fun/Qwen-Qwen4-35B-A3B-loom | 35B totales / 3B activos | 1.048.576 nativo | 96,3 tok/s decode; fallo de correccion a c=64 | MIT | Hugging Face |
| llama.cpp ROCm b1397 sobre el mismo GGUF | 35B totales / 3B activos | Configurado a 32k o 64k en las pruebas | 225,1 tok/s agregados a c=32; 319,5 a c=64 | MIT (herramienta) | Repositorio llama.cpp |
| Gufo (UD-Q4_K_XL) sobre el mismo modelo | 35B totales / 3B activos | no disponible | Inferior entre un 6 % y un 27 % en las metricas medidas | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete esta compilado exclusivamente para AMD Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no funciona en GPU NVIDIA ni en otras arquitecturas AMD sin regeneracion con el flujo loom-skills.
- Solo se distribuye la cuantizacion Q4_K_M; no hay variantes de mayor o menor precision en este paquete.
- En R9700, la ventana por peticion queda limitada a 262.144 tokens pese al contexto nativo de 1.048.576, por el presupuesto de memoria de 33,8 GB.
- Las mediciones de rendimiento y concurrencia se realizaron unicamente en Strix Halo; la model card indica explicitamente que no se midieron en R9700.
- Con 64 peticiones concurrentes el servicio funciona en dos oleadas de 32, por lo que no es mas rapido que con 32; la latencia maxima sube a 60,7 s.
- El decodificado especulativo puede corromper la salida si se superan las 32 secuencias simultaneas sin la configuracion de esta tarjeta; es un riesgo documentado del stack.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base.
- La licencia MIT del paquete cubre los artefactos de despliegue; conviene verificar la licencia del checkpoint base `loom-fun/Qwen4-35B-A3B-GGUF` antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/jeremyfowers/Qwen-Qwen4-35B-A3B-loom
- Checkpoint base: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Tarjeta de referencia: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-loom
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Logs y scripts de concurrencia: carpeta `concurrency/` del repositorio del paquete
