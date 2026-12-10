# loom-fun-staging/Qwen-Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue para el motor Loom (hrx-loom) que empaqueta el checkpoint GGUF sin modificar `Qwen4-35B-A3B-Q4_K_M.gguf` del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token. Lo publica la organizacion loom-fun-staging como artefacto listo para servir en GPUs AMD, concretamente en el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y en la Radeon AI PRO R9700 (gfx1201, 32 GB). No es un fine-tune del modelo: el checkpoint de pesos es identico al original, y lo que aporta el paquete son los programas `.loom`, la tarjeta `model.json` y los presets de servicio optimizados para hardware AMD.

El interes practico esta en el rendimiento medido frente a llama.cpp sobre el mismo GGUF y el mismo hardware: en Strix Halo a 85 W, Loom alcanza 83,6 tok/s de decodificacion con prompt corto (un 77 % mas que el mejor llama.cpp) y hasta 3264 tok/s de prefill con documentos de 8k tokens (un 212 % mas). Ademas incorpora decodificacion especulativa mediante MTP (multi-token prediction) con una tasa de aceptacion del 72 % en un solo stream.

El modelo subyacente es multimodal (image-text-to-text), soporta modo thinking opcional y declara contexto nativo de 1.048.576 tokens, aunque en la R9700 de 32 GB el paquete limita el servicio a 66.560 tokens por peticion por restricciones de memoria. La licencia es MIT tanto en el paquete como en el checkpoint base. El repositorio ocupa 40,2 GB y acumula 3204 descargas desde su publicacion el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens nativos; 66.560 tokens por peticion en R9700 (32 GB) |
| Tipos de cuantizacion | Q4_K_M (GGUF) en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen4-35B-A3B-Q4_K_M.gguf), empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 40,2 GB |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Decodificacion especulativa | MTP (multi-token prediction), profundidad de draft 2 en Loom |
| Modo thinking | Opcional, desactivable via `chat_template_kwargs.enable_thinking` |
| Version del runtime | hrx-loom 0.3.0 |

## Arquitectura y entrenamiento

El checkpoint base Qwen4-35B-A3B es un transformer con mezcla de expertos que activa 3B de sus 35B parametros por token, lo que reduce el coste computacional de decodificacion manteniendo la capacidad de un modelo de mayor tamano. Es multimodal: procesa entradas de imagen y texto y genera texto (pipeline image-text-to-text). El paquete incluye soporte de decodificacion especulativa mediante MTP, una cabeza de prediccion multi-token que propone tokens candidatos y que en las mediciones del autor alcanza un 72 % de aceptacion en un solo stream con profundidad de draft 2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; la model card del paquete no los detalla. El paquete en si no modifica los pesos: es un artefacto de despliegue generado con el flujo loom-skills que traduce el GGUF a programas `.loom` ejecutables por `loom-serve`, con presets de memoria (`--memory_bytes`, `--state_slab_bytes`, `--weight_slab_bytes`, `--pool_backing=elastic`) ajustados a cada GPU objetivo. En Strix Halo el presupuesto de memoria de servicio es de 83 GB; en la R9700, de 33,8 GB con pool elastico.

## Capacidades

- Generacion de texto y razonamiento con modo thinking opcional (se desactiva con `enable_thinking: false` en la plantilla de chat).
- Procesamiento de imagen y texto (vision): pipeline image-text-to-text, admite entradas multimodales.
- Decodificacion especulativa integrada via MTP con compuerta de activacion automatica segun carga.
- Servicio multi-stream: el preset soporta 4 peticiones paralelas con decodificacion agregada.
- Contexto largo: hasta 1.048.576 tokens nativos; 66.560 tokens por peticion en la R9700.
- API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Integracion con Lemonade para despliegue mediante `lemonade pull`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: con contexto nativo de hasta 1M tokens y 66.560 tokens por peticion en la R9700, el modelo puede resumir o extraer informacion de contratos, informes o bases de codigo completas sin trocear el contenido, con un prefill de 3264 tok/s en documentos de 8k en Strix Halo.
- Procesamiento de imagenes con descripcion textual: al ser image-text-to-text, sirve para catalogar capturas, extraer texto de imagenes o generar descripciones en pipelines internos, ejecutandose integramente en GPU AMD sin dependencia de la nube.
- Asistente de desarrollo en estacion de trabajo: con 83,6 tok/s de decodificacion en Strix Halo, la latencia percibida es adecuada para autocompletado y chat interactivo sobre el codigo del repositorio local.
- Servicio multiusuario ligero: el preset de 4 streams con 183,1 tok/s agregados permite atender a un equipo pequeno (4 conversaciones simultaneas) en una unica maquina Strix Halo a 85 W.
- Despliegue en infraestructura AMD existente: el paquete evita la dependencia de CUDA y aprovecha Radeon AI PRO R9700 ya instaladas en servidores, con presupuesto de memoria configurable via `--memory_bytes`.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, cualquier cliente compatible con OpenAI puede apuntar a `loom-serve` sin cambios de codigo, util para validar productos antes de migrar a infraestructura mayor.
- Evaluacion comparativa de motores de inferencia: el paquete incluye la metodologia y los resultados frente a llama.cpp ROCm y Vulkan, lo que permite reproducir el benchmark en el mismo tipo de runner.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, Loom frente a llama.cpp (ROCm b1397 y Vulkan b12973), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, sampling recomendado | 83,6 | +77 % | 83 % |
| Decode tok/s, prompt corto, greedy | 87,1 | +76 % | 77 % |
| Decode tok/s, contexto 2k, sampling recomendado | 82,6 | no disponible | 80 % |
| Decode tok/s, contexto 2k, greedy | 83,0 | no disponible | 67 % |
| Decode tok/s, contexto 32k | 73,7 | no disponible | 57 % |
| Prefill tok/s, documento 1k | 2632,5 | +183 % | 34 % |
| Prefill tok/s, documento 2k | 2939,8 | +197 % | 39 % |
| Prefill tok/s, documento 8k | 3264,4 | +212 % | 45 % |
| Prefill tok/s, documento 16k | 3032,8 | +212 % | 41 % |
| Prefill tok/s, documento 32k | 2971,9 | +243 % | 41 % |
| 4 streams, decode agregado, sampling recomendado | 183,1 | +65 % | 41 % |
| 4 streams, decode agregado, greedy | 191,1 | +63 % | 41 % |
| Tokens draft aceptados (especulativa) | 72 % | no aplica | no aplica |

Metodologia: mediana de 2-3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para decode_2k y decode_2k_sampled, una muestra para el resto; 4 streams: mediana de 6). Loom cronometrado por el cliente, llama.cpp por su servidor. Sin barrido de tuning en ninguno de los dos motores. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: Strix Halo configurado con `--memory_bytes=83000000000` (83 GB de presupuesto de servicio); R9700 con `--memory_bytes=33800000000` (33,8 GB) y pool elastico.
- GPU soportadas por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: el modelo cuantizado a Q4_K_M ocupa 40,2 GB de repositorio, por lo que no cabe en GPUs consumer de 24 GB o menos sin offloading; Strix Halo usa memoria unificada y la R9700 dispone de 32 GB.
- Despliegue: `loom-serve` (runtime hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun-staging/Qwen-Qwen4-35B-A3B-loom`).
- Ajuste de rendimiento: `completion_spin_ns=4294967295` activa espera activa en las completaciones de GPU; las mediciones del autor usan este ajuste.
- Throughput: 83,6 tok/s decode y 3264 tok/s prefill (8k) en Strix Halo a 85 W; 183,1 tok/s agregados con 4 streams.
- Latencia: no se publican cifras de latencia por peticion (TTFT) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete) | 35B | 3B | 1.048.576 nativo; 66.560 en R9700 | MIT | Paquete Loom para AMD; MTP especulativo; multimodal |
| Qwen4-35B-A3B (GGUF base) | 35B | 3B | 1.048.576 | MIT | Mismo checkpoint sin empaquetar; sirve en llama.cpp y otros motores |
| llama.cpp ROCm b1397 / Vulkan b12973 | no aplica (motor) | no aplica | segun configuracion | MIT | Baseline del benchmark: 47,2 tok/s decode aprox. (derivado del +77 %) |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo esta validado para dos GPUs AMD concretas (gfx1151 y gfx1201); no hay soporte declarado para NVIDIA, Apple Silicon ni otras Radeon.
- En la R9700 el contexto por peticion queda limitado a 66.560 tokens pese a los 1.048.576 nativos, por el presupuesto de memoria de 33,8 GB.
- El repositorio ocupa 40,2 GB; el despliegue requiere planificacion de memoria y no cabe en GPUs consumer convencionales de 24 GB.
- Los benchmarks los publica el autor del runtime (loom-fun) y comparan contra llama.cpp sin barrido de tuning en ninguno de los dos motores; conviene tratarlos como indicativos y reproducirlos en el hardware propio.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica; la model card no los documenta.
- El modo thinking viene desactivado por defecto en el ejemplo de peticion; si se activa, el consumo de tokens y la latencia aumentan.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- El identificador del repositorio incluye "staging", lo que sugiere que el paquete puede cambiar o retirarse; fijar la version concreta antes de desplegar.
- La decodificacion especulativa depende de una compuerta automatica; en cargas de 4 streams la aceptacion baja al 68 % y el beneficio se reduce.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/loom-fun-staging/Qwen-Qwen4-35B-A3B-loom
- Checkpoint GGUF base: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/47722041654
- Ejecucion de benchmark Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/47845850274/job/146721415502
