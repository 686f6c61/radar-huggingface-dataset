# loom-draft/meta-models-Muse-Glimmer-30B-loom

## Resumen
`loom-draft/meta-models-Muse-Glimmer-30B-loom` es un paquete de ejecucion Loom (`.loom` y `model.json`) generado por `loom-port` para ejecutar el checkpoint GGUF sin modificar `meta-models/Muse-Glimmer-30B-GGUF` (fichero `Muse-Glimmer-30B-KQuant-Dynamic-Q4_K_XL.gguf`, revision `b44f107`) sobre GPUs AMD via ROCm/hrx-system. No es un modelo nuevo: es un empaquetado de inferencia alternativo a llama.cpp, orientado a hardware AMD de gama alta para escritorio, en particular AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Lo relevante ahora es que el paquete proviene de un runtime en estado de borrador: los programas se generaron con `loom-port` `c78994a957` contra ROCm/hrx-system `4804a0259e`, y ni hrx-loom 0.3.0 ni Lemonade pueden servirlos todavia. Ademas, las mediciones de rendimiento y las puertas de correccion sobre Strix Halo aun no se han vuelto a medir, por lo que no hay evidencia publicada de rendimiento ni de fidelidad numerica frente a llama.cpp.

El repo ocupa 0.0 GB segun la API de Hugging Face, tiene 104 descargas y 0 likes, y declara licencia MIT. La model card no aporta datos de arquitectura, parametros, idiomas ni entrenamiento del modelo subyacente; esta ficha recoge unicamente lo documentado en el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre del checkpoint indica 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (KQuant Dynamic), segun el fichero origen |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) empaquetado como programas `.loom` y `weights.loom` |
| Runtime | Loom sobre ROCm/hrx-system, dispositivo `amdgpu://` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura del modelo subyacente (tipo de transformer, atencion, capas, cabezas, datos de entrenamiento, tokens vistos, RLHF/DPO o innovaciones tecnicas). Lo unico indicado es que el checkpoint GGUF se usa sin modificar y que el paquete se genero con `loom-port` (el generador unicamente, sin LLM en el bucle) a partir de `Muse-Glimmer-30B-KQuant-Dynamic-Q4_K_XL.gguf`.

En el plano del runtime, Loom genera kernels y programas especificos para el dispositivo AMD (`amdgpu://`) y expone un servidor compatible con la API de chat de OpenAI. El paquete incluye `model.json` con ficheros fuente fijados por sha256, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medida. El runtime es un borrador: requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Capacidades
- Generacion de texto y chat multi-turno mediante endpoint OpenAI-style `/v1/chat/completions`.
- Ventana de contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: no aplicable segun la model card (el modelo subyacente no declara etiquetas think).
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada en Loom, aunque el modelo original si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion simultanea.

## Casos de uso
- Evaluacion de Loom sobre Strix Halo: servir el GGUF Q4_K_XL con `loom-serve` en una APU Ryzen AI Max+ 395 para medir latencia y throughput frente a llama.cpp en el mismo hardware, una vez re-medidas las puertas.
- Chat local de contexto largo: conversaciones de hasta 40.960 tokens por peticion en un equipo de escritorio con GPU AMD, usando el endpoint compatible con OpenAI.
- Integracion en Lemonade: traer el paquete con `lemonade pull loom-draft/meta-models-Muse-Glimmer-30B-loom` para flujos de escritorio que ya hablan la API de Lemonade, pendiente de que una release de hrx-loom incluya la revision necesaria.
- Banco de pruebas de correccion numerica: ejecutar las puertas `golden`, `compare`, `kl`, `sampling` y `logits` de `loom-benchmark` contra la referencia de llama.cpp sobre el mismo GGUF.
- Desarrollo de kernels ROCm: usar los programas `.loom` generados como caso de prueba para validar kernels `kernel_tests` frente a implementaciones de referencia.
- Prototipado de API compatible con OpenAI en local: exponer `http://127.0.0.1:8080/v1/chat/completions` para clientes que ya consumen ese contrato, con una sola peticion concurrente.
- Reproducibilidad de despliegue: desplegar el paquete con ficheros fijados por sha256 (`model.json.lock`) para comparar resultados entre maquinas AMD.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no aporta evidencia. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es de 30B en cuantizacion Q4_K_XL; el tamano exacto del fichero GGUF no se indica en la model card.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), dispositivo `amdgpu://` en Loom.
- Otras GPU recomendadas (A100, H100, RTX 4090): no disponibles; el paquete esta generado para ROCm/hrx-system y no documenta soporte CUDA.
- Cabe en GPU de consumo: no confirmado; Strix Halo es una APU con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con Bazel), `loom-fetch` para descargar el paquete, Lemonade (`lemonade pull`) pendiente de compatibilidad con la revision del runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete `.loom`.
- Ajustes de ejecucion recomendados en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).
- Latencia y throughput estimados: no disponibles; las mediciones de rendimiento no se han vuelto a medir.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-30B-loom | Muse-Glimmer-30B-GGUF (origen) | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF | GGUF |
| Runtime | Loom (ROCm/hrx-system, borrador) | Generico GGUF | llama.cpp |
| Contexto | 40.960 tokens por peticion | no disponible | no disponible |
| Tool calling | no determinado | no disponible | no disponible |
| Vision | no soportada en Loom | el modelo original la tiene | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Estado de validacion | puertas sin re-medir | no aplica | referencia de las puertas de Loom |

No se dispone de datos de benchmarks ni de especificaciones del modelo subyacente que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias
- Runtime en estado de borrador: los programas provienen de `loom-port` `c78994a957`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`golden`, `compare`, `kl`, `sampling`, `agent`, `vision`, etc.) figuran como no re-medidas; no hay garantia publicada de equivalencia con llama.cpp.
- Sin mediciones de rendimiento: la seccion "Performance vs llama.cpp" para Strix Halo indica que los resultados no se han vuelto a medir.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de produccion con carga.
- Vision no soportada en Loom aunque el modelo original la tenga: no se puede usar entrada de imagen con este paquete.
- Tool calling y muestreo en estado "no determinado": no aptos para produccion basada en agentes o en control fino de decodificacion sin validacion previa.
- Modelo subyacente sin documentar en la ficha: no hay datos de arquitectura, idiomas, sesgos ni datos de entrenamiento; el riesgo de alucinacion no esta caracterizado.
- Licencia MIT declarada para el paquete; la licencia del checkpoint origen no figura en la informacion disponible y conviene verificarla antes de uso comercial.
- Consumo de CPU con `completion_spin_ns=4294967295`: la espera activa usa CPU mientras hay trabajo en GPU.
- El paquete esta ligado a una revision concreta del runtime (`4804a0259e`) y a ficheros fijados por sha256; cambios de version pueden romper la compatibilidad.

## Enlaces
- Paquete en Hugging Face: https://huggingface.co/loom-draft/meta-models-Muse-Glimmer-30B-loom
- Checkpoint origen: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
