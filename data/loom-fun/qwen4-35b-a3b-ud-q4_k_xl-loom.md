# loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario loom-fun a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantizacion `UD-Q4_K_XL`. No es un modelo nuevo ni un fine-tune: es un artefacto de empaquetado que permite ejecutar el modelo base Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador) sobre GPUs AMD mediante el motor loom-serve del ecosistema HRX/ROCm.

El paquete esta optimizado para el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada y un presupuesto de 123 W en las mediciones publicadas. Incluye decodificacion especulativa con multi-token prediction (MTP), soporte de vision (pipeline image-text-to-text) y una configuracion de chat con modo thinking activado por defecto. La tarjeta reporta mejoras de throughput frente a llama.cpp ROCm y Vulkan en decodificacion y prefill, ademas de soporte de hasta 64 peticiones concurrentes en cola.

Su relevancia es practica: demuestra que un modelo MoE de 35B con vision puede servirse a velocidades interactivas (98 tok/s en decodificacion corta) en hardware de consumo AMD con memoria unificada, un escenario historicamente dominado por CUDA. La licencia MIT del paquete facilita su integracion, aunque las condiciones del modelo base deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; el identificador indica 35B totales / 3B activos |
| Parametros totales | 35.000 millones (segun nomenclatura del ID) |
| Parametros activos | 3.000 millones (segun nomenclatura del ID) |
| Longitud de contexto | Hasta 256k mencionado en las mediciones de prefill; el preset de servicio usa 32k/64k en las comparativas |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, 2 shards); otras cuantizaciones del base no detalladas en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete Loom); licencia del modelo base no indicada en la informacion disponible |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El paquete loom-fun no modifica los pesos: toma el GGUF `UD-Q4_K_XL` de Unsloth (dos shards) y lo envuelve en un preset de ejecucion `vision-mtp` para loom-serve.

La innovacion del paquete esta en el motor de inferencia, no en el entrenamiento. Incorpora decodificacion especulativa con MTP (multi-token prediction) con una tasa de aceptacion de tokens redactados del 70 %, y una gestion de memoria con pool fijo (`--pool_backing=fixed`, ~51,7 GiB en reposo y ~68,2 GiB en pico de GTT) o elastica (`elastic`, ~1,25 GiB en reposo y ~50,9 GiB en pico, con un coste del 2-12 % en prefill en frio de 8k a 256k). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (`reasoning_effort = "high"`), desactivable mediante `chat_template_kwargs`.
- Generacion de codigo, con soporte nativo de continuacion de mensaje final (`continue_final_message`, por ejemplo en depuracion de codigo).
- Razonamiento matematico con soluciones paso a paso (workload "math worked solutions" medido en los benchmarks).
- Vision e image-text-to-text: el preset `vision-mtp` y el pipeline declarado lo confirman.
- Tool calling / function calling con esquemas OpenAI (workload de 4 esquemas medido).
- Servicio concurrente con hasta 64 peticiones en cola (`pending_requests: 64`).
- Decodificacion especulativa con MTP para acelerar la generacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat interactivo en estacion de trabajo AMD: con 98 tok/s de decodificacion en prompt corto y 86-93 tok/s en contextos de 2k-32k, el modelo permite conversaciones multi-turno fluidas en un Ryzen AI Max+ 395 sin GPU dedicada.
- Generacion de codigo en local: el workload de codigo alcanza 140-145 tok/s en Loom (frente a 69-77 tok/s en llama.cpp), adecuado para asistentes de programacion con continuacion de mensaje final en editores.
- Razonamiento matematico asistido: 178-180 tok/s en soluciones trabajadas lo hacen viable para tutoria o verificacion de calculos paso a paso en local.
- Agentes con tool calling: los 112-115 tok/s con esquemas OpenAI permiten pipelines de agentes que encadenan llamadas a funciones sin latencia excesiva.
- Procesamiento de documentos largos: prefill de 3.173 a 4.218 tok/s para documentos de 1k a 32k tokens (hasta 355 % mas rapido que llama.cpp) facilita tareas de resumen y extraccion sobre documentos extensos.
- Atencion al cliente automatizada: el soporte de 64 peticiones concurrentes con 504 tok/s agregados y latencia mediana de 48,6 s en el peor caso permite desplegar un endpoint multiusuario en un solo equipo.
- Analisis de imagenes: el pipeline image-text-to-text habilita descripcion de imagenes, extraccion de informacion de capturas o soporte a tareas multimodales en el mismo servicio.

## Benchmarks y rendimiento

Rendimiento medido en halo3 EVO-X2 (Strix Halo, 123 W) frente a llama.cpp:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 98,0 | +84 % | 76 % |
| Decode tok/s, prompt corto, greedy | 93,5 | +64 % | 67 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 93,3 | +48 % | 63 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 86,2 | +65 % | 63 % |
| Prefill tok/s, documento 1k | 3.173,2 | +213 % | 38 % |
| Prefill tok/s, documento 8k | 4.066,5 | +265 % | 54 % |
| Prefill tok/s, documento 32k | 4.217,8 | +355 % | 73 % |
| 4 streams, decode agregado, muestreo recomendado | 202,3 | +72 % | 17 % |
| Tokens redactados aceptados (especulativa) | 70 % | n/a | n/a |

Decodificacion en prompts estructurados (DFlash2 hybrid, tok/s):

| Workload | Loom greedy | Loom muestreo | llama.cpp ROCm | llama.cpp Vulkan |
|---|---:|---:|---:|---:|
| Codigo (4 prompts) | 144,7 | 140,9 | 71,2 / 69,3 | 76,6 / 76,3 |
| Matematicas (4 prompts) | 178,4 | 180,1 | 82,0 / 79,3 | 88,4 / 83,8 |
| Tool calling (4 esquemas OpenAI) | 115,2 | 112,8 | 86,3 / 83,6 | 91,6 / 84,2 |

Concurrencia (400 tokens de salida, greedy, mediana de 3 ejecuciones):

| Peticiones concurrentes | Motor | Completadas | tok/s agregados | Latencia mediana (s) |
|---|---|---|---:|---:|
| 32 | Loom (esta tarjeta) | 32/32 | 396,1 | 31,1 |
| 32 | llama.cpp ROCm b1397 | 32/32 | 244,6 | 52,3 |
| 64 | Loom (esta tarjeta) | 64/64 | 504,2 | 48,6 |
| 64 | llama.cpp ROCm b1397 | 64/64 | 363,4 | 70,4 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son de rendimiento del motor.

## Requisitos de hardware

- Memoria: pool fijo con ~51,7 GiB en reposo y ~68,2 GiB en pico de GTT; modo elastico con ~1,25 GiB en reposo y ~50,9 GiB en pico (recomendado en maquinas de 64 GB de RAM).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; no se han medido resultados en R9700.
- Cabria en GPUs de consumo con al menos 24-32 GB de VRAM efectiva tras la cuantizacion Q4_K_XL, aunque la informacion proporcionada solo documenta el despliegue en Strix Halo.
- Despliegue: loom-serve (hrx-loom 0.3.0, `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom`) o llama.cpp como alternativa (ROCm o Vulkan).
- Latencia y throughput: 98 tok/s de decodificacion en prompt corto; 3.173-4.218 tok/s de prefill segun longitud; 504 tok/s agregados con 64 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decode corto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-loom | 35B totales / 3B activos | hasta 256k | 98 tok/s (Strix Halo, Loom) | MIT (paquete) | Hugging Face, Lemonade |
| Qwen4-35B-A3B-UD-Q4_K_XL (GGUF original, Unsloth) | 35B / 3B activos | no disponible | 69-77 tok/s via llama.cpp en el mismo hardware | no disponible | Hugging Face |
| llama.cpp ROCm b1397 (motor, no modelo) | n/a | configurable (32k/64k en pruebas) | 244-363 tok/s agregados a 32/64 peticiones | MIT | GitHub |

La comparativa de modelos alternativos de la misma categoria (por ejemplo, otros MoE de ~30-40B con vision) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo esta validado en AMD Strix Halo (gfx1151); el rendimiento en otras GPUs, incluida la R9700, no se ha medido.
- El modo de memoria fija reserva ~51,7 GiB en reposo, lo que puede impedir su uso en equipos con menos de 64 GB de RAM unificada; en ese caso debe usarse `--pool_backing=elastic`.
- El modo thinking esta activado por defecto con `reasoning_effort = "high"`, lo que incrementa el consumo de tokens y la latencia si no se desactiva explicitamente.
- La licencia MIT cubre el paquete Loom, pero la licencia y condiciones del modelo base Qwen4-35B-A3B no se indican en la informacion disponible; debe verificarse antes de uso comercial.
- Los idiomas soportados no estan documentados; no se puede garantizar calidad multilingue.
- No hay datos publicados de calidad (benchmarks academicos) ni de sesgos o tasas de alucinacion en la informacion disponible.
- Las mediciones se realizaron con configuraciones concretas (temperatura 0 o 1.0 con top_p 0.95, top_k 20, semilla 7); otros ajustes de muestreo pueden alterar el throughput.
- Los enlaces de busqueda web encontrados corresponden a servicios no relacionados (Loom.com, Loom.fr, Loom.es); no aportan informacion tecnica sobre el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
