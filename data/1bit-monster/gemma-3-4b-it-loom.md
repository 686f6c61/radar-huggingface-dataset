# 1bit-MONSTER/gemma-3-4b-it-loom

## Resumen

`gemma-3-4b-it-loom` es un paquete de despliegue para AMD Loom (el runtime de inferencia del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `gemma-3-4b-it-Q4_K_M.gguf` de `ggml-org`, es decir, la version instruction-tuned de 4 mil millones de parametros de la familia Gemma 3 de Google. Lo publica el usuario `1bit-MONSTER` y no es un modelo nuevo ni un fine-tune: es una distribucion en formato `.loom` (programas y una tarjeta `model.json`) generada con el flujo `loom-skills` sobre un equipo AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

La relevancia del paquete es de infraestructura, no de modelado: pretende ofrecer una ruta de inferencia alternativa a llama.cpp en GPUs integradas AMD, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`). El autor reporta ventajas de decodificacion de entre +4 % y +38 % frente a llama.cpp ROCm en el mismo hardware, aunque el propio README advierte de que esas cifras no son una comparacion justa todavia.

El estado actual es critico para cualquier evaluacion: la model card declara explicitamente que el paquete **no supera sus propias puertas de correccion** (fallan `compare` y `sampling`), que no reproduce el forward pass de referencia y que **no debe usarse en produccion** hasta que se cierre la incidencia engine#3755. Para usar Gemma 3 4B IT de forma fiable, el propio autor recomienda la ruta llama.cpp con el GGUF original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), con RoPE lineal escalado en capas globales (factor 8.0); pesos en GGUF Q4_K_M |
| Parametros totales | 4 mil millones (aproximado, segun el nombre del checkpoint base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32k tokens medidos en el benchmark del paquete; limite maximo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B instruction-tuned de Google, un transformer decoder-only con atencion por capas alternando ventanas locales y globales, y escalado RoPE lineal en las capas globales (factor 8.0). El paquete no modifica los pesos: toma el GGUF `gemma-3-4b-it-Q4_K_M.gguf` de `ggml-org` y lo envuelve en el formato de ejecucion de Loom. No hay entrenamiento, fine-tune ni RLHF adicional por parte de `1bit-MONSTER`; el alineamiento por instrucciones procede del checkpoint original de Google, cuyos detalles de dataset y numero de tokens no se recogen en la informacion proporcionada.

La innovacion tecnica del paquete es el runtime: `loom-serve` expone un endpoint compatible con OpenAI, soporta `completion_spin_ns` para espera activa de finalizacion en GPU y `pool_backing=fixed` para preasignar el pool de memoria. El README reconoce dos defectos conocidos en el motor: el escalado RoPE lineal de las capas globales se ignoraba (corregido en loom-skills#3) y, tras esa correccion, persiste un error residual en bisseccion por capas que provoca divergencia del forward pass respecto a la referencia de llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno en el rol de asistente (checkpoint `-it`).
- Razonamiento basico y respuesta a instrucciones heredados de Gemma 3 4B IT.
- Generacion de codigo y matematicas a nivel de modelo pequeno (sin cifras verificadas en este paquete).
- Servidor HTTP con esquema OpenAI `/v1/chat/completions`, lo que permite integrarlo con clientes y SDKs existentes.
- Ejecucion concurrente: el benchmark reporta 4 streams en paralelo con 271,3 tok/s agregados.
- Capacidades multimodales, tool calling, modo thinking o soporte de audio: no disponibles en la informacion proporcionada (el paquete sirve el checkpoint de texto; no se documenta ninguna extension).

## Casos de uso

- Evaluacion de motores de inferencia en hardware AMD: el paquete sirve para reproducir el benchmark Loom frente a llama.cpp ROCm en Strix Halo, comparando decodificacion y prefill con el mismo GGUF y las mismas peticiones.
- Pruebas de integracion con la API de OpenAI: al exponer `/v1/chat/completions`, permite apuntar clientes existentes al endpoint local y validar contratos de peticion/respuesta sin cambiar codigo.
- Laboratorio de correccion numerica: las puertas `consistency`, `golden`, `compare` y `sampling` documentadas convierten el paquete en un banco de pruebas para depurar kernels y el escalado RoPE en gfx1151.
- Prototipado de asistentes conversacionales en local sobre una iGPU unificada: con Q4_K_M y contexto corto, el consumo de memoria es contenido y cabe en un equipo de escritorio con memoria compartida.
- Procesamiento por lotes de prompts cortos en un solo equipo: los 74,7 tok/s de decodificacion en prompt corto permiten generar respuestas breves en tareas de clasificacion o resumen simple, siempre fuera de produccion.
- Docencia y experimentacion con cuantizacion GGUF: permite observar el efecto de Q4_K_M en calidad y velocidad sin montar infraestructura de GPU dedicada.

Ninguno de estos casos debe llevarse a produccion mientras la incidencia engine#3755 permanezca abierta.

## Benchmarks y rendimiento

Datos del README, medidos el 2026-12-02 en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s y 44 TFLOP/s sostenidos a 85 W. Comparacion Loom frente a llama.cpp ROCm con el mismo GGUF, misma maquina y mismas peticiones; mediana de una sola sesion.

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 71,7 | 74,7 | +4 % |
| Decodificacion tok/s, contexto 2k | 52,8 | 70,0 | +33 % |
| Decodificacion tok/s, contexto 32k | 47,2 | 60,0 | +27 % |
| Prefill tok/s, documento 1k | 1910,1 | 2124,1 | +11 % |
| Prefill tok/s, documento 2k | 1786,0 | 2096,5 | +17 % |
| Prefill tok/s, documento 8k | 1784,1 | 1723,7 | -3 % |
| Prefill tok/s, documento 16k | 1693,7 | 1418,9 | -16 % |
| Prefill tok/s, documento 32k | 1632,4 | 1001,2 | -39 % |
| 4 streams, decodificacion agregada tok/s | 196,0 | 271,3 | +38 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Advertencia del propio autor: las filas de prefill por encima de 1k pierden frente a llama.cpp por el defecto de RoPE no corregido del todo, por lo que la tabla **no mide lo que el paquete puede llegar a hacer**. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint es Q4_K_M de 4B, por lo que el peso ronda los 2,5-3 GB; el paquete se midio con `pool_backing=fixed` sobre memoria unificada de un Ryzen AI Max+ 395, sin cifra exacta de reserva publicada.
- GPU validadas: AMD Radeon 8060S (gfx1151) en Ryzen AI Max+ 395 "Strix Halo". Otras GPU AMD no estan documentadas en la informacion proporcionada.
- GPU de consumo: el objetivo declarado es una iGPU de memoria unificada; no se documenta soporte para RTX 4090, A100 ni H100 en este paquete, que es especifico de Loom/ROCm.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar el paquete y `loom-serve` para servir; alternativa recomendada por el autor: llama.cpp con el GGUF original.
- Latencia y throughput: 74,7 tok/s en decodificacion corta, 60,0 tok/s a 32k de contexto y 2124,1 tok/s de prefill a 1k; el paquete alcanza el 81-86 % del roofline en decodificacion y solo el 17-32 % en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| gemma-3-4b-it-loom (este paquete) | 4B | hasta 32k medidos | gemma | Loom + GGUF Q4_K_M | No apto para produccion (falla sus puertas de correccion) |
| ggml-org/gemma-3-4b-it-GGUF | 4B | no disponible | gemma | GGUF | Referencia estable; ruta recomendada por el autor |
| Gemma 3 4B IT original (Google) | 4B | no disponible | gemma | safetensors y otros | Checkpoint de origen, sin empaquetado Loom |

La comparacion relevante no es de calidad de modelo (los tres comparten pesos) sino de runtime: Loom ofrece API OpenAI y ventajas de decodificacion en Strix Halo, pero incumple la correccion numerica; llama.cpp es la opcion fiable hoy. No se dispone de datos para comparar con otras familias de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- **No usar en produccion**: el README declara que el paquete no supera sus puertas de correccion; `compare` falla en 9 de 24 prompts (hueco maximo de 3,8 nats) y `sampling` falla con una variacion total del primer token de 0,698 frente a un limite de 0,2.
- Divergencia del forward pass: la salida greedy se separa de la referencia de llama.cpp tras unos pocos tokens y 8 de 13 sondas de logits difieren en 3-7 nats desde el primer token generado.
- Defecto conocido de RoPE lineal (factor 8.0) en capas globales, corregido parcialmente en loom-skills#3, con error residual en investigacion.
- Sin evidencia en `logits` ni `kernel_tests` para esta compilacion.
- Rendimiento de prefill degradado a partir de 8k (-3 %) y muy degradado a 32k (-39 %), atribuido al mismo defecto.
- Riesgo de alucinacion y sesgos: propios de Gemma 3 4B IT; no se documentan evaluaciones de sesgo en este paquete.
- Licencia Gemma: uso comercial sujeto a los terminos de Google; revisar obligaciones de atribucion y restricciones antes de desplegar.
- Idiomas soportados no documentados en la informacion proporcionada.
- Dependencia de una version concreta del runtime (`hrx-loom 0.3.0`) y de hardware AMD especifico.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-4b-it-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Incidencia de correccion engine#3755: https://github.com/1bit-MONSTER/engine/issues/3755
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
