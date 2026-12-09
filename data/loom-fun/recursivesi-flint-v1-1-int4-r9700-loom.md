# loom-fun/RecursiveSI-flint-v1.1-int4-R9700-loom

## Resumen

RecursiveSI-flint-v1.1-int4-R9700-loom es un paquete de despliegue para el motor Loom, no un modelo entrenado desde cero. Lo publica el usuario loom-fun y empaqueta el checkpoint original RecursiveSI/flint-v1.1-int4 (ya cuantizado a INT4) en formato de programas `.loom` y una tarjeta `model.json`, generados sobre una GPU AMD Radeon AI PRO R9700 con el flujo de trabajo loom-skills. El objetivo es servir ese checkpoint sobre hardware AMD ROCm a través de Loom, con una API compatible con OpenAI.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE), segun se deduce de la metodologia de roofline de la model card, que menciona explicitamente "this mixture-of-experts model". La model card no detalla el numero de parametros, la composicion del dataset ni el proceso de entrenamiento del checkpoint base; esos datos corresponden al repositorio original RecursiveSI/flint-v1.1-int4.

La relevancia de este paquete es de infraestructura: demuestra que Loom sirve el mismo GGUF que llama.cpp ROCm con mejoras de rendimiento medidas (hasta +70 % en decodificacion de contexto corto y +98 % en prefill de 16k), manteniendo correccion verificada contra la referencia de llama.cpp. Es util para quienes despliegan modelos en GPUs AMD Radeon profesionales y quieren evaluar Loom como alternativa a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun la model card; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; 36.864 tokens por peticion en R9700 con `--memory_bytes=34000000000` |
| Tipos de cuantizacion | INT4 (checkpoint base `flint-v1.1-int4`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model-00000.safetensors`) empaquetado como programas `.loom` + `model.json`; el checkpoint base tambien existe como GGUF para la comparacion |

## Arquitectura y entrenamiento

El checkpoint base es un transformer MoE cuantizado a INT4. La model card de este paquete no documenta el numero de parametros, la distribucion de expertos, el volumen de tokens de entrenamiento ni si hubo RLHF o DPO; esa informacion no esta disponible en el material proporcionado y corresponderia al repositorio RecursiveSI/flint-v1.1-int4.

La innovacion de este repositorio es el empaquetado para Loom: kernels generados para el objetivo gfx1201 (RDNA, Radeon AI PRO R9700), verificados con 51 pruebas unitarias contra implementaciones de referencia, y una validacion golden que compara tokens greedy y top-5 log-probs contra llama.cpp sobre el mismo GGUF en prompts cortos y documentos de 1k a 32k tokens. La decodificacion especulativa no esta soportada (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto). El razonamiento o modo thinking esta siempre activo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling estilo OpenAI: acepta `tools` y devuelve `tool_calls`.
- Razonamiento o thinking siempre activo; no hay control de esfuerzo de razonamiento.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Concurrencia de hasta 4 peticiones simultaneas.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Sin entrada de imagen ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en GPUs AMD Radeon profesionales: el paquete esta precompilado para gfx1201 y permite servir el checkpoint INT4 con `loom-serve` sin recompilar kernels, adecuado para equipos con Radeon AI PRO R9700.
- Evaluacion comparativa de motores de inferencia: util para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones, ya que la model card incluye metodologia reproducible y cifras de referencia.
- Asistentes con tool calling: la API expone `tools` y `tool_calls` en formato OpenAI, lo que permite integrar el modelo en orquestadores de agentes existentes sin adaptadores propietarios.
- Procesamiento de documentos largos: con hasta 36.864 tokens por peticion en la R9700 y prefill medido de 4.479 tok/s a 32k, es viable resumir o extraer informacion de contratos, informes o transcripciones extensas.
- Servicio conversacional multiusuario ligero: con 4 peticiones concurrentes y 424,4 tok/s agregados en decodificacion, encaja en un endpoint interno de baja concurrencia.
- Prototipado de razonamiento con thinking activo: para tareas de analisis paso a paso donde no se necesita desactivar el razonamiento ni ajustar el esfuerzo.
- Banco de pruebas de cuantizacion INT4: permite validar la calidad de un checkpoint INT4 frente a la referencia llama.cpp mediante la puerta de correccion golden incluida.

## Benchmarks y rendimiento

Rendimiento medido en Intel Core i9-14900KF, AMD Radeon AI PRO R9700, Ubuntu 26.04, hrx-loom 0.2.0, el 2026-12-03. Comparacion contra llama.cpp ROCm b1396 con el mismo GGUF.

| Metrica | llama.cpp | Loom | Margen | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 98,1 | 167,2 | +70 % | 370,2 | 45 % |
| Decode tok/s, contexto 2k | 93,4 | 152,8 | +64 % | 350,2 | 44 % |
| Decode tok/s, contexto 32k | 83,4 | 111,7 | +34 % | 234,8 | 48 % |
| Prefill tok/s, documento 1k | 3.379,2 | 5.062,6 | +50 % | 44.426,3 | 11 % |
| Prefill tok/s, documento 2k | 3.553,7 | 6.923,0 | +95 % | 43.327,7 | 16 % |
| Prefill tok/s, documento 8k | 3.596,6 | 6.946,6 | +93 % | 38.029,4 | 18 % |
| Prefill tok/s, documento 16k | 3.175,4 | 6.298,1 | +98 % | 32.698,0 | 19 % |
| Prefill tok/s, documento 32k | 2.679,5 | 4.479,1 | +67 % | 25.537,8 | 18 % |
| 4 streams, decode agregado | 289,9 | 424,4 | +46 % | 1.402,4 | 30 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica validacion de calidad es la puerta de correccion: 51/51 pruebas de kernels superadas y coincidencia token a token con la referencia de llama.cpp, con divergencias solo en empates cercanos.

## Requisitos de hardware

- VRAM: el paquete esta configurado con `--memory_bytes=34000000000` (34 GB) para la Radeon AI PRO R9700 de 32 GB; ese presupuesto limita el contexto a 36.864 tokens por peticion.
- GPU objetivo: AMD Radeon AI PRO R9700 (gfx1201, 32 GB, 2,35 GHz, 613 GB/s, 214 TFLOP/s). Los kernels estan generados para ese objetivo; no se documenta compatibilidad con otras GPU.
- GPU de consumo: no disponible; el paquete no menciona soporte para GPUs consumer AMD o NVIDIA.
- Despliegue: `hrx-loom[hf]==0.2.0` mediante `pipx install`, con `loom-fetch` para materializar el paquete y `loom-serve` para servirlo. La opcion `completion_spin_ns=4294967295` activa espera activa en CPU para las completaciones de GPU.
- Ajustes de memoria: `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`.
- Latencia y throughput: 167,2 tok/s en decodificacion de contexto corto y 6.946,6 tok/s en prefill de 8k, segun la tabla anterior.

## Comparativa con modelos similares

La comparacion disponible es de motor de inferencia, no de modelo, ya que ambos ejecutan el mismo checkpoint (mismo GGUF, misma maquina, mismas peticiones).

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1396 |
|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF |
| Decode contexto corto | 167,2 tok/s | 98,1 tok/s |
| Prefill 16k | 6.298,1 tok/s | 3.175,4 tok/s |
| Decodificacion especulativa | No soportada | No soportada |
| Contexto por peticion | 36.864 tokens (presupuesto 34 GB) | 35.024 tokens (`-c 35024`) con `-np 4` |
| Concurrencia | 4 peticiones | 4 slots |
| Licencia del paquete | MIT | Segun la build de llama.cpp |

No se dispone de datos de otros modelos comparables de la misma categoria (mismo tamano o tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta parametros, idiomas, composicion del dataset ni sesgos del checkpoint base; no es posible evaluar su calidad intrinseca con los datos disponibles.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modo thinking siempre activo no garantiza correccion factual.
- Contexto practico limitado a 36.864 tokens por peticion en la R9700, frente a los 262.144 nativos, por el presupuesto de memoria de 34 GB.
- Solo 4 peticiones concurrentes y 4.096 tokens maximos de salida, insuficiente para cargas de produccion de alta concurrencia.
- Sin decodificacion especulativa, lo que limita el throughput frente a configuraciones con drafter.
- Sin soporte de vision ni audio.
- Compatibilidad de hardware restringida al objetivo gfx1201 documentado; no se garantiza su funcionamiento en otras GPU.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del checkpoint base RecursiveSI/flint-v1.1-int4 de forma independiente.
- El paquete registra 36 descargas y 0 likes; es un artefacto reciente (diciembre de 2026) sin validacion de la comunidad.
- Las cifras de rendimiento son la mediana de 1-2 sesiones y la comparacion de 4 streams es la mediana de 1 sesion, por lo que la variabilidad puede ser alta.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun/RecursiveSI-flint-v1.1-int4-R9700-loom
- Checkpoint base: https://huggingface.co/RecursiveSI/flint-v1.1-int4
- Motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
