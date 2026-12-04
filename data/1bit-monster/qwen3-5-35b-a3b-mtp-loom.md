# 1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (ficheros `.loom` y un `model.json`) para el checkpoint GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf` publicado por unsloth. Lo distribuye el usuario 1bit-MONSTER y su funcion es permitir servir el modelo Qwen3.5-35B-A3B-MTP sobre GPUs AMD integradas mediante el runtime Loom (hrx-loom), con un preset de memoria fijo y espera activa de completaciones en GPU. No modifica los pesos: el checkpoint subyacente es el original de unsloth.

El modelo base es Qwen3.5-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, publicado por Alibaba Qwen. Incluye decodificacion especulativa multi-token (MTP) con profundidad 3 activada por defecto y una ventana de contexto de 262.144 tokens por peticion. El paquete esta pensado para hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y se genero el 2 de diciembre de 2026.

La relevancia de este paquete es practica: ofrece una alternativa a llama.cpp ROCm en esa APU concreta, con mejor prefill (hasta +127 % en documentos de 32k tokens) a costa de peor decode (entre -16 % y -25 %). Es un artefacto joven (23 descargas, 0 likes) y su utilidad depende del ecosistema Loom, no de una mejora del modelo en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.5-35B-A3B); paquete de despliegue Loom |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (MoE, modelo base) |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL de unsloth); otras no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original); paquete distribuido como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un denso del mismo tamano. El checkpoint empleado es la cuantizacion UD-Q4_K_XL de unsloth, sin modificaciones por parte del autor de este paquete. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la documentacion de Qwen y no se reproducen aqui.

La innovacion tecnica del paquete es el runtime Loom sobre IREE para GPUs AMD: preset de memoria fija (`--pool_backing=fixed`), espera activa de completaciones (`completion_spin_ns=4294967295`) y decodificacion especulativa MTP con profundidad 3 activada por defecto. El paquete incluye un preset de rendimiento medido contra llama.cpp ROCm en la misma maquina, con techo roofline calculado a 228 GB/s y 44 TFLOP/s sostenidos a 85 W en gfx1151.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling estilo OpenAI (`tools` y `tool_calls`) a traves del endpoint `/v1/chat/completions`.
- Decodificacion especulativa MTP con profundidad 3, activa por defecto.
- Concurrencia de hasta 4 peticiones simultaneas.
- Contexto de 262.144 tokens por peticion.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la tiene.
- Audio de entrada y salida: no aplicable.
- Estrategia de muestreo: no determinada.
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Procesamiento de documentos largos en local: con 262.144 tokens de contexto y un prefill de 2.135 a 2.716 tok/s en documentos de 8k a 32k, el modelo es adecuado para resumir o extraer informacion de contratos, informes o expedientes en una unica pasada sobre una APU Strix Halo.
- Asistente de codigo en estacion de trabajo: el tool calling estilo OpenAI permite integrarlo en editores o pipelines que invocan funciones, con la ventaja de ejecutarse en hardware consumer AMD sin GPU dedicada.
- Atencion al cliente automatizada: las 4 peticiones concurrentes y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso en un unico nodo.
- RAG sobre corpus locales: el alto throughput de prefill (+85 % a +127 % frente a llama.cpp ROCm) reduce la latencia de ingestion de fragmentos recuperados en cada consulta.
- Razonamiento por pasos con modo thinking: util para tareas de analisis que requieren cadena de razonamiento, activando o desactivando el modo segun el coste de latencia aceptable.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local sobre una APU, los datos no salen del equipo, lo que encaja en sectores regulados.
- Prototipado de agentes con tool calling: el endpoint compatible con OpenAI permite conectar frameworks de agentes sin adaptadores propietarios.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), comparando Loom frente a llama.cpp ROCm con el mismo GGUF y la misma maquina. Carga del sistema elevada durante la sesion (load average de 3,52 a 7,85 en 32 nucleos), por lo que los valores son un suelo.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 70,3 | 54,0 | -23 % | 81,2 | 67 % |
| Decode tok/s, contexto 2k | 63,3 | 53,1 | -16 % | 80,0 | 66 % |
| Decode tok/s, contexto 32k | 50,8 | 38,2 | -25 % | 65,8 | 58 % |
| Prefill tok/s, documento 1k | 1256,9 | 2319,6 | +85 % | 8611,7 | 27 % |
| Prefill tok/s, documento 2k | 1270,6 | 2550,9 | +101 % | 8475,2 | 30 % |
| Prefill tok/s, documento 8k | 1267,1 | 2715,9 | +114 % | 7739,1 | 35 % |
| Prefill tok/s, documento 16k | 1104,1 | 2494,5 | +126 % | 6936,0 | 36 % |
| Prefill tok/s, documento 32k | 940,9 | 2135,3 | +127 % | 5743,8 | 37 % |
| 4 streams, decode agregado tok/s | 137,4 | 157,3 | +14 % | 322,5 | 49 % |
| Tokens especulativos aceptados | no medido | no medido | n/a | n/a | n/a |

Metodologia: mediana de 1 sesion (4 streams: mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de tuning en ningun motor; decodificacion especulativa activada solo en Loom para las filas de un stream (asimetria reconocida por el autor); argumentos del servidor llama.cpp ROCm no registrados; medicion del 3 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es una cuantizacion Q4_K_XL de un MoE de 35.000 millones de parametros, por lo que requiere memoria unificada o VRAM del orden de decenas de GB. El paquete esta validado en una APU con memoria unificada.
- GPU de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.
- GPUs dedicadas (A100, H100, RTX 4090): no disponibles en la informacion del paquete; el runtime Loom esta orientado a AMD.
- Cabe en GPU consumer: si, en APUs AMD Strix Halo con memoria unificada; no hay datos para GPUs consumer discretas.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; en hosts con memlock de 8 MiB hay que lanzar via `systemd-run` con `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Throughput: decode de 38,2 a 54,0 tok/s en un stream; prefill de 2.135 a 2.716 tok/s; 157,3 tok/s agregados con 4 streams.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (via Loom, este paquete) | 35B totales / 3B activos | 262.144 | 54,0 tok/s decode; 2.716 tok/s prefill 8k | MIT | Paquete Loom en HF |
| Qwen3.5-35B-A3B via llama.cpp ROCm | 35B totales / 3B activos | no disponible en la informacion | 70,3 tok/s decode; 1.267 tok/s prefill 8k | MIT | GGUF upstream de unsloth |
| Otras alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos medidos es la de Loom frente a llama.cpp ROCm sobre el mismo checkpoint y hardware; no se dispone de resultados frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- El paquete no modifica los pesos: cualquier sesgo o limitacion del modelo Qwen3.5-35B-A3B subyacente se hereda sin cambios.
- Riesgo de alucinacion propio de los modelos generativos; el modo thinking activado por defecto puede aumentar la latencia y el consumo de tokens.
- Idiomas soportados no documentados en este paquete.
- Rendimiento de decode inferior a llama.cpp ROCm (hasta -25 %), aunque superior en prefill; la eleccion depende del perfil de carga.
- La comparacion de benchmarks es asimetrica: Loom usa decodificacion especulativa y llama.cpp no, y los argumentos del servidor llama.cpp no se registraron.
- Mediciones con carga del sistema elevada y mediana de una sola sesion: los valores son un suelo, no una referencia estable.
- Entrada de imagen no soportada por Loom pese a que el modelo upstream la tiene.
- Licencia MIT declarada en el paquete; conviene verificar los terminos del checkpoint base de Qwen y de la cuantizacion de unsloth antes de uso comercial.
- Dependencia del ecosistema Loom (hrx-loom 0.3.0) y de hardware AMD gfx1151; el soporte en otras GPUs no esta documentado.
- Proyecto con muy poca traccion (23 descargas, 0 likes) y actualizado en un solo dia; no hay historial de mantenimiento.

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-MTP-GGUF
- Runtime Loom: https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
