# 1bit-MONSTER/minicpm-v-4.5-loom

## Resumen

MiniCPM-V-4_5-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF sin modificar `OpenBMB/MiniCPM-V-4_5-gguf`, concretamente la cuantizacion `MiniCPM-V-4_5-Q4_K_M.gguf`. No es un modelo nuevo ni un reentrenamiento: es un artefacto de empaquetado que permite servir el modelo multimodal MiniCPM-V 4.5 de OpenBMB sobre el runtime Loom, orientado a GPUs AMD integradas, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interes practico esta en el rendimiento medido frente a llama.cpp ROCm sobre el mismo hardware y el mismo GGUF: mejoras de hasta el 82 % en prefill y del 21 % en decodificacion con contexto de 2k tokens, con una utilizacion del 89-95 % del roofline de la maquina en decodificacion. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta tool calling y un modo de razonamiento opcional, con contexto de 40.960 tokens por peticion y hasta 4 peticiones concurrentes.

La limitacion principal es que Loom no soporta entrada de imagen, aunque el modelo subyacente MiniCPM-V 4.5 es multimodal. Por tanto, este paquete sirve como servidor de texto y razonamiento, no como modelo de vision. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-V 4.5; arquitectura interna no detallada en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como paquete Loom con `model.json`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Runtime | hrx-loom 0.3.0 (`loom-serve`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura ni el entrenamiento del modelo base; la model card solo describe el proceso de empaquetado: generacion de programas `.loom` y `model.json` a partir del GGUF `MiniCPM-V-4_5-Q4_K_M.gguf` mediante el flujo de trabajo `loom-skills`, sobre una maquina AMD Ryzen AI Max+ 395. No se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

La innovacion tecnica relevante esta en el runtime, no en el modelo: Loom compila y ejecuta kernels para la GPU AMD, con espera activa de finalizacion (`completion_spin_ns=4294967295`) y pool de memoria fijado por adelantado (`--pool_backing=fixed`). El paquete declara explicitamente que no hay decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter para este modelo). La model card incluye un bloque de "Correctness" con puertas de validacion (`kernel_tests`, `golden`, `compare`, `vision`) cuyo resultado es "no evidence" en los casos mostrados, lo que indica que la equivalencia con la referencia de llama.cpp no esta verificada.

## Capacidades

- Generacion de texto y razonamiento: modo thinking opcional, desactivado por defecto y activable con `chat_template_kwargs: {"enable_thinking": true}`.
- Tool calling estilo OpenAI: acepta `tools` y devuelve `tool_calls`.
- API compatible con OpenAI para integracion directa en clientes existentes.
- Concurrencia de 4 peticiones simultaneas.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos.
- Entrada de imagen: no soportada por Loom, aunque el modelo base la admite.
- Entrada y salida de audio: no aplicable.
- Idiomas soportados: no disponible.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Servicio de chat de texto en hardware AMD integrado: desplegar `loom-serve` en un Ryzen AI Max+ 395 para ofrecer un endpoint compatible con OpenAI sin GPU discreta, aprovechando los 45 tok/s de decodificacion en contexto corto.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y 1.498 tok/s de prefill en documentos de 1k, el modelo puede resumir o extraer informacion de contratos, informes o articulos en una sola pasada.
- Asistentes con tool calling: integrar el endpoint en un agente que invoque funciones externas (busquedas, calculos, APIs internas) mediante el esquema `tools`/`tool_calls` de OpenAI.
- Razonamiento multi-paso con thinking mode: activar `enable_thinking` para tareas de analisis, planificacion o resolucion de problemas donde conviene una cadena de razonamiento explicita antes de la respuesta.
- Backend de prototipado para desarrollo de agentes: al ser compatible con la API de OpenAI, permite sustituir un proveedor en la nube por inferencia local durante el desarrollo y las pruebas.
- Atencion al cliente automatizada en local: conversaciones multi-turno con contexto largo y hasta 4 usuarios concurrentes, con datos que no salen de la maquina.
- Evaluacion comparativa de runtimes: usar el paquete como banco de pruebas para medir Loom frente a llama.cpp ROCm sobre el mismo GGUF y hardware.

## Benchmarks y rendimiento

Datos medidos por el autor el 2026-12-03 en un AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W, comparando Loom con llama.cpp ROCm sobre el mismo GGUF y la misma maquina.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42,5 | 45,0 | +6 % | 48,8 | 92 % |
| Decode tok/s, contexto 2k | 33,8 | 41,0 | +21 % | 45,9 | 89 % |
| Decode tok/s, contexto 32k | 22,4 | 23,1 | +3 % | 24,3 | 95 % |
| Prefill tok/s, documento 1k | 885,9 | 1.498,0 | +69 % | 3.087,5 | 49 % |
| Prefill tok/s, documento 2k | 918,1 | 1.578,1 | +72 % | 3.024,6 | 52 % |
| Prefill tok/s, documento 8k | 764,1 | 1.266,6 | +66 % | 2.695,2 | 47 % |
| Prefill tok/s, documento 16k | 591,2 | 1.075,3 | +82 % | 2.353,6 | 46 % |
| Prefill tok/s, documento 32k | 473,9 | 802,2 | +69 % | 1.877,5 | 43 % |
| 4 flujos, decode agregado tok/s | 131,9 | 168,2 | +28 % | 189,7 | 89 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas metodologicas declaradas: mediana de 1 sesion (4 flujos: mediana de 1), sin barrido de ajuste en ningun motor, argumentos del servidor llama.cpp ROCm no registrados, y margenes dentro de +-3 % considerados empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda, 44 TFLOP/s sostenidos a 85 W; 32 nucleos de CPU y memoria compartida.
- VRAM estimada: no disponible de forma explicita; el modelo se sirve en Q4_K_M sobre memoria unificada del SoC Strix Halo.
- GPU recomendadas: el paquete esta orientado a GPUs AMD integradas Strix Halo; no se documenta soporte para A100, H100 o RTX 4090.
- GPU de consumo: si, en equipos con Ryzen AI Max+ 395; no se confirma compatibilidad con otras GPUs de consumo.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar el paquete y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
- En hosts con memlock de 8 MiB hay que arrancar bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Throughput: 45 tok/s de decodificacion en prompt corto, 168,2 tok/s agregados con 4 flujos, 1.578 tok/s de prefill en documentos de 2k.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Runtime |
|---|---|---|---|---|---|
| MiniCPM-V-4_5-loom (este paquete) | no disponible | 40.960 | No (Loom no la soporta) | MIT | Loom sobre AMD Strix Halo |
| OpenBMB/MiniCPM-V-4_5-gguf (modelo base) | no disponible | no disponible | Si | MIT | llama.cpp y otros runtimes GGUF |
| llama.cpp ROCm (referencia de rendimiento) | mismo GGUF | no registrado | no disponible | MIT | llama.cpp sobre ROCm |

No se dispone de datos de benchmarks de calidad para comparar con otros modelos de la misma categoria; la comparativa disponible se limita al rendimiento de inferencia frente a llama.cpp sobre el mismo hardware.

## Limitaciones y advertencias

- La entrada de imagen no esta soportada por Loom, pese a que el modelo base es multimodal; el paquete solo sirve texto.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `vision`) no tienen evidencia registrada, por lo que la equivalencia de salida con llama.cpp no esta verificada.
- Los benchmarks proceden de una unica sesion (mediana de 1) y de un unico equipo; la variabilidad puede ser alta y los margenes dentro de +-3 % son empates.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que limita la reproducibilidad de la comparacion.
- El hardware objetivo es muy especifico (Strix Halo, gfx1151); no se documenta soporte para otras GPUs.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano.
- El paquete depende de `hrx-loom` 0.3.0 y del flujo `loom-skills`; cambios de version pueden romper la compatibilidad.
- La licencia MIT se hereda del modelo base, pero conviene verificar las condiciones del checkpoint original de OpenBMB antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-v-4.5-loom
- Modelo base: https://huggingface.co/OpenBMB/MiniCPM-V-4_5-gguf
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
