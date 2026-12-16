# 1bit-MONSTER/minicpm-v-4.5-loom

## Resumen

`1bit-MONSTER/minicpm-v-4.5-loom` es un paquete de despliegue para el runtime AMD Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `OpenBMB/MiniCPM-V-4_5-gguf`, en su variante `MiniCPM-V-4_5-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tuning: es un empaquetado de inferencia optimizado para GPUs AMD, producido con el flujo `loom-skills` sobre un Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interes practico esta en el rendimiento y en la portabilidad: el autor publica una comparativa frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina, con mejoras de hasta +21 % en decodificacion con 2k de contexto, +82 % en prefill de 16k y +28 % en decodificacion agregada con 4 streams. El modelo subyacente (MiniCPM-V 4.5 de OpenBMB) es multimodal, pero esta integracion concreta expone unicamente texto, tool calling y modo de razonamiento opcional, con 40.960 tokens de contexto por peticion y 4 peticiones concurrentes.

Es relevante ahora porque demuestra una via alternativa a llama.cpp para servir GGUF en hardware AMD consumer y de gama alta integrada, con API compatible con OpenAI y sin recompilar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MiniCPM-V 4.5); en este paquete solo se expone la parte de texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (empaquetado como paquete Loom con `model.json` y programas `.loom`) |
| Modelo base | OpenBMB/MiniCPM-V-4_5-gguf |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Entrada de imagen | No soportada en Loom (el modelo upstream si la soporta) |
| Tool calling | Si, estilo OpenAI (`tools` / `tool_calls`) |
| Modo razonamiento | Si, desactivado por defecto (`chat_template_kwargs: {"enable_thinking": true}`) |
| Decodificacion especulativa | No aplicable (sin cabeza MTP en el GGUF ni drafter para este modelo) |
| API | `/v1/chat/completions` compatible con OpenAI |
| Fecha de medicion | 2026-12-03 |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se detallan tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo que si se describe es la arquitectura de despliegue: Loom ejecuta el GGUF Q4_K_M mediante kernels generados y un preset de configuracion (`llm_config.json`) que fija el pool de memoria, el contexto y los slots de concurrencia.

Los detalles tecnicos relevantes del runtime son: backend `amdgpu://` con espera activa de finalizacion (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en GPU), `--pool_backing=fixed` para reservar el pool de memoria por adelantado, y una ruta de ejecucion sobre IREE. En hosts con `memlock` de 8 MiB es necesario lanzar el servidor con `systemd-run` y filtrar `io_uring_setup` para que IREE caiga a su proactor POSIX, o bien elevar `ulimit -l`. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter para este modelo exacto.

## Capacidades

- Generacion de texto conversacional con plantilla de chat.
- Tool calling y function calling con esquema estilo OpenAI (`tools` y `tool_calls`).
- Modo de razonamiento opcional mediante `enable_thinking` en los kwargs de la plantilla de chat; desactivado por defecto.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos.
- Concurrencia de 4 peticiones simultaneas con pool de memoria fijo.
- API HTTP compatible con OpenAI en `/v1/chat/completions`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el modelo base la soporta, pero esta integracion Loom no la expone.
- Audio: no aplicable.

## Casos de uso

- Servicio de chat local en estaciones de trabajo AMD: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"` y se sirve con `loom-serve`, ofreciendo un endpoint OpenAI sin dependencias de CUDA, util para entornos de desarrollo con GPU AMD.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 1.075-1.578 tok/s en documentos de 1k-16k, es viable resumir o extraer informacion de contratos, informes o expedientes en una sola pasada.
- Agentes con tool calling: el soporte de `tools`/`tool_calls` permite integrar el modelo en orquestadores que consulten APIs externas, bases de datos o busquedas, con el modo de razonamiento activado solo en los pasos que lo requieran.
- Asistente de codigo en local: generacion y explicacion de fragmentos de codigo con contexto amplio, sin enviar codigo propietario a servicios en la nube, sobre hardware AMD.
- Evaluacion comparativa de runtimes: la tabla de rendimiento frente a llama.cpp ROCm lo convierte en una referencia util para decidir motor de inferencia en Strix Halo y GPUs AMD similares.
- Atencion al cliente automatizada en intranet: conversaciones multi-turno con 4 streams concurrentes y decodificacion agregada de 168,2 tok/s, suficiente para un equipo pequeno de usuarios internos.
- Despliegue en contenedores o servicios de usuario sin root: el arranque con `systemd-run --user` y el filtro de `io_uring_setup` permiten ejecutarlo en hosts con `memlock` bajo sin privilegios de administrador.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-03 en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s y 44 TFLOP/s sostenidos a 85 W, mismo GGUF y mismas prompts que llama.cpp ROCm:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,5 | 45,0 | +6 % | 48,8 | 92 % |
| Decode tok/s, contexto 2k | 33,8 | 41,0 | +21 % | 45,9 | 89 % |
| Decode tok/s, contexto 32k | 22,4 | 23,1 | +3 % | 24,3 | 95 % |
| Prefill tok/s, documento 1k | 885,9 | 1498,0 | +69 % | 3087,5 | 49 % |
| Prefill tok/s, documento 2k | 918,1 | 1578,1 | +72 % | 3024,6 | 52 % |
| Prefill tok/s, documento 8k | 764,1 | 1266,6 | +66 % | 2695,2 | 47 % |
| Prefill tok/s, documento 16k | 591,2 | 1075,3 | +82 % | 2353,6 | 46 % |
| Prefill tok/s, documento 32k | 473,9 | 802,2 | +69 % | 1877,5 | 43 % |
| 4 streams, decode agregado tok/s | 131,9 | 168,2 | +28 % | 189,7 | 89 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas de metodologia: valores medianos de 1 sesion (4 streams: mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; la build de llama.cpp ROCm no se registro y sus argumentos de servidor tampoco; carga de la maquina 2,66 al inicio y al final sobre 32 nucleos. Un margen dentro de +-3 % se considera empate.

Calidad: las puertas de verificacion (`kernel_tests`, `golden`, `compare`, `vision`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la medicion se realizo en una GPU integrada Radeon 8060S con memoria compartida del Ryzen AI Max+ 395.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es la plataforma de referencia; el backend es `amdgpu://` via ROCm, por lo que se orienta a GPUs AMD compatibles.
- GPU consumer: si, en Strix Halo; no hay datos para GPUs NVIDIA ni para GPUs AMD discretas concretas.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; el modelo base tambien esta disponible como GGUF para llama.cpp.
- Throughput: 45,0 tok/s en decodificacion con prompt corto, 41,0 tok/s con 2k de contexto, 23,1 tok/s con 32k; prefill de 802 a 1.578 tok/s segun longitud; 168,2 tok/s agregados con 4 streams.
- Latencia: no disponible de forma desagregada; el prefill de 32k a 802,2 tok/s implica del orden de 40 s para procesar esa longitud.
- Nota de configuracion: `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU; `--pool_backing=fixed` reserva memoria por adelantado.

## Comparativa con modelos similares

| Aspecto | MiniCPM-V-4_5-loom (este paquete) | OpenBMB/MiniCPM-V-4_5-gguf | llama.cpp ROCm sobre el mismo GGUF |
|---|---|---|---|
| Naturaleza | Paquete Loom de despliegue | Checkpoint GGUF oficial | Motor de inferencia |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | 40.960 tokens | no disponible en esta ficha | depende de la configuracion del servidor |
| Vision | No soportada | Si (modelo multimodal) | Si, segun build |
| Tool calling | Si, estilo OpenAI | depende del runtime | depende del runtime |
| Licencia | Apache-2.0 | Apache-2.0 | MIT (llama.cpp) |
| Rendimiento | 45,0 tok/s decode corto; 1498 tok/s prefill 1k | no aplica (pesos) | 42,5 tok/s decode corto; 885,9 tok/s prefill 1k |
| Disponibilidad | Paquete Loom en Hugging Face | GGUF en Hugging Face | Ampliamente disponible |

No se dispone de datos para comparar con otros modelos multimodales de tamano similar (por ejemplo, variantes de Qwen-VL o Llama 3.2 Vision) en esta plataforma; no disponible.

## Limitaciones y advertencias

- Sin vision: aunque el modelo base es multimodal, esta integracion Loom no admite entrada de imagen.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `vision` no tienen resultados registrados, por lo que la fidelidad frente a llama.cpp no esta verificada.
- Rendimiento medido en una sola sesion y una sola maquina, sin barrido de ajuste y con la build de llama.cpp sin registrar; los margenes deben tomarse como indicativos.
- El prefill alcanza solo el 43-52 % del roofline, frente al 89-95 % de la decodificacion: el cuello de botella esta en el procesamiento de prompts largos.
- El modo de razonamiento esta desactivado por defecto; hay que activarlo explicitamente en los kwargs de la plantilla de chat.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter para este modelo.
- Dependencia de ROCm y de IREE: en hosts con `memlock` bajo requiere `systemd-run` o elevar `ulimit -l`, y el filtro de `io_uring_setup` es un workaround, no una configuracion ideal.
- La espera activa (`completion_spin_ns`) incrementa el consumo de CPU durante la inferencia.
- Idiomas soportados no documentados en esta ficha; conviene validar el comportamiento en castellano antes de produccion.
- Licencia Apache-2.0: permite uso comercial, pero el paquete no incluye garantias ni evaluaciones de seguridad; los sesgos del modelo base no estan documentados aqui.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-v-4.5-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM-V-4_5-gguf
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
