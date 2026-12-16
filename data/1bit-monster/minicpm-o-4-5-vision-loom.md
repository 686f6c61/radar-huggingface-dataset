# 1bit-MONSTER/minicpm-o-4.5-vision-loom

## Resumen

MiniCPM-o-4_5-vision-loom es un paquete de despliegue para AMD Loom del checkpoint GGUF `MiniCPM-o-4_5-Q4_K_M.gguf` del modelo multimodal MiniCPM-o 4.5 de OpenBMB. No es un modelo nuevo ni un fine-tuning: es un empaquetado (programas `.loom` y una tarjeta `model.json`) que permite servir el GGUF sin modificar sobre GPUs AMD mediante el runtime Loom. Lo publica el usuario 1bit-MONSTER y se generó con el flujo `loom-skills` en un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Su relevancia es de infraestructura: ofrece una alternativa a llama.cpp ROCm para ejecutar MiniCPM-o 4.5 en hardware AMD integrado, con mejoras medidas de hasta +87 % en prefill y +26 % en decodificación agregada con 4 streams. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), tool calling y modo de razonamiento, aunque la capa Loom no soporta todavía entrada de imagen ni audio, pese a que el modelo base sí las tiene.

El modelo base es MiniCPM-o 4.5, un modelo multimodal de OpenBMB; esta ficha describe el paquete de despliegue y las capacidades efectivamente disponibles a través de Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base MiniCPM-o 4.5; el paquete sirve el GGUF Q4_K_M) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`MiniCPM-o-4_5-Q4_K_M.gguf`), empaquetado como `.loom` + `model.json` |
| Modelo base | OpenBMB/MiniCPM-o-4_5-gguf |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Runtime | hrx-loom 0.3.0, dispositivo `amdgpu://` |
| Hardware de referencia | AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo, gfx1151) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, RLHF/DPO). Lo que si se detalla es la arquitectura de despliegue: Loom compila y ejecuta el GGUF mediante kernels generados y un runtime con pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El preset usa 40.960 tokens de contexto, 4 ranuras concurrentes y 4.096 tokens de salida maxima.

No hay cabeza MTP en el GGUF ni drafter para este modelo exacto, por lo que la decodificacion especulativa no aplica en ninguna de las dos comparativas. El paquete declara compatibilidad con modo de razonamiento activado por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`. Las pruebas de correccion (`kernel_tests`, `golden`, `compare`) figuran como "sin evidencia" en la model card, un caveat relevante para produccion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`).
- Modo de razonamiento (thinking) activado por defecto; se desactiva por peticion.
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia de 4 peticiones simultaneas.
- Salida limitada a 4.096 tokens por respuesta en el preset.
- Entrada de imagen: no soportada por Loom (el modelo base si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo base si la tiene).
- Decodificacion especulativa: no aplicable en este paquete.
- Ajuste de esfuerzo de razonamiento: no aplicable.
- Muestreo: no determinado en la model card.

## Casos de uso

- Servicio de chat en hardware AMD integrado: desplegar un asistente conversacional con contexto de 40.960 tokens en un Ryzen AI Max+ 395 sin GPU dedicada, usando `loom-serve` y la API OpenAI.
- Integracion con pipelines existentes de OpenAI: al exponer `/v1/chat/completions`, `tools` y `tool_calls`, se puede sustituir un endpoint remoto por este servidor local sin reescribir el cliente.
- Agentes con tool calling: el soporte de function calling permite orquestar llamadas a APIs externas y razonamiento multi-paso, con el modo thinking activado para tareas complejas.
- Analisis de documentos largos de hasta 32k tokens: los datos de prefill (794,7 tok/s a 32k en Loom frente a 472,3 en llama.cpp) lo hacen adecuado para procesar prompts extensos en local.
- Procesamiento por lotes con 4 streams: la concurrencia de 4 peticiones y 167,6 tok/s agregados permiten atender varias consultas simultaneas en un solo equipo.
- Inferencia local con requisitos de privacidad: al ejecutarse en el propio host con pesos GGUF Q4_K_M y licencia Apache-2.0, encaja en escenarios donde los datos no pueden salir de la maquina.
- Evaluacion y prototipado de runtime: util para comparar Loom frente a llama.cpp ROCm en el mismo GGUF y la misma maquina, con metodologia documentada.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), mismo GGUF y mismas prompts, Loom con espera activa frente a llama.cpp ROCm. Medianas de 1 sesion; carga de la maquina con load average 2,83 al inicio y 4,41 al final sobre 32 nucleos.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,4 | 45,0 | +6 % | 48,8 | 92 % |
| Decode tok/s, contexto 2k | 33,9 | 41,0 | +21 % | 45,9 | 89 % |
| Decode tok/s, contexto 32k | 22,4 | 23,1 | +3 % | 24,3 | 95 % |
| Prefill tok/s, documento 1k | 921,7 | 1516,2 | +65 % | 3087,5 | 49 % |
| Prefill tok/s, documento 2k | 837,4 | 1539,6 | +84 % | 3024,6 | 51 % |
| Prefill tok/s, documento 8k | 774,9 | 1332,7 | +72 % | 2695,2 | 49 % |
| Prefill tok/s, documento 16k | 586,1 | 1093,6 | +87 % | 2353,6 | 46 % |
| Prefill tok/s, documento 32k | 472,3 | 794,7 | +68 % | 1877,5 | 42 % |
| 4 streams, decode agregado tok/s | 132,9 | 167,6 | +26 % | 189,7 | 88 % |
| Decodificacion especulativa | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card tampoco aporta evidencia de las pruebas de correccion (`kernel_tests`, `golden`, `compare`).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete esta pensado para el Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada) y pesos GGUF Q4_K_M.
- GPU de referencia: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W segun la roofline usada.
- Otras GPU: no disponible; el paquete se genero y midio solo en ese dispositivo.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`.
- En hosts con memlock de 8 MiB hay que lanzar `loom-serve` via `systemd-run` con `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Throughput medido: 45,0 tok/s en decode corto, 23,1 tok/s tras 32k de contexto, 1516,2 tok/s de prefill a 1k y 794,7 tok/s a 32k; 167,6 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Aspecto | MiniCPM-o-4_5-vision-loom | OpenBMB/MiniCPM-o-4_5-gguf | MiniCPM-o 4.5 via llama.cpp ROCm |
|---|---|---|---|
| Tipo | Paquete de despliegue Loom | Checkpoint GGUF original | Runtime alternativo sobre el mismo GGUF |
| Formato | `.loom` + `model.json` | GGUF | GGUF |
| Contexto | 40.960 tokens (preset) | No disponible | Configurable por argumentos del servidor |
| Vision / audio | No soportado por Loom | Si (modelo base) | Depende del soporte de llama.cpp |
| Tool calling | Si (OpenAI-style) | No disponible | No disponible |
| Throughput decode corto | 45,0 tok/s | No disponible | 42,4 tok/s |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Disponibilidad | Hugging Face, 221 descargas | Hugging Face | Build de llama.cpp |

## Limitaciones y advertencias

- La capa Loom no soporta entrada de imagen ni audio, aunque el modelo base MiniCPM-o 4.5 si; no es utilizable como modelo de vision en este paquete.
- Las pruebas de correccion (`kernel_tests`, `golden`, `compare`) no tienen evidencia registrada; no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Los benchmarks se midieron en una sola sesion, con la maquina cargada (load average hasta 4,41) y sin barrido de ajustes; los autores los describen como un suelo, no como un numero de maquina en reposo.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que limita la reproducibilidad de la comparativa.
- El muestreo figura como "no determinado".
- La salida maxima esta limitada a 4.096 tokens por el preset.
- La decodificacion especulativa no esta disponible (sin cabeza MTP en el GGUF ni drafter).
- El despliegue requiere hrx-loom 0.3.0 y, en hosts con memlock bajo, lanzar el servidor con `systemd-run` o subir `ulimit -l`.
- Licencia Apache-2.0: permite uso comercial, pero el paquete no documenta sesgos, idiomas soportados ni riesgo de alucinacion.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-o-4.5-vision-loom
- Modelo base: https://huggingface.co/OpenBMB/MiniCPM-o-4_5-gguf
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
