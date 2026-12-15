# loom-draft/bartowski-Qwen2.5-7B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-7B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF `Qwen2.5-7B-Instruct-Q4_K_M.gguf` de bartowski, sin modificar los pesos. El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de 7.600 millones de parametros desarrollado por Alibaba Qwen, con 32.768 tokens de contexto nativo y licencia MIT en esta distribucion. El paquete anade programas `.loom` y un `model.json` generados con `loom-port` para ejecutarse sobre la GPU integrada AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y las Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).

Su relevancia es de infraestructura mas que de modelado: permite servir un 7B cuantizado en Q4_K_M sobre hardware AMD consumer con un runtime propio, con mediciones publicadas frente a llama.cpp ROCm. El autor advierte que el paquete procede de un runtime en borrador (commit `40c6eb6cf9` de loom-port sobre `4804a0259e` de ROCm/hrx-system) y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde ese commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), pesos GGUF sin modificar |
| Parametros totales | 7,6 mil millones (Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (nativo de Qwen2.5); el benchmark mide hasta 32k |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado en este repo) |
| Idiomas soportados | No disponible en la informacion proporcionada (Qwen2.5-Instruct soporta multiples idiomas, pero la ficha no lo detalla) |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-7B-Instruct-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |
| Runtime | Loom (hrx-loom / loom-serve), con backends ROCm; draft runtime de loom-port `40c6eb6cf9` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |
| API | Servidor HTTP compatible con `/v1/chat/completions` (estilo OpenAI) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de 7,6B parametros con atencion causal estandar y ventana de contexto de 32.768 tokens. Este repositorio no entrena ni modifica el modelo: redistribuye el GGUF Q4_K_M de bartowski y anade artefactos de despliegue generados automaticamente con `loom-port` (el generador, sin LLM en el bucle), junto con un `model.json` que describe el preset. No hay informacion en la ficha sobre datos de entrenamiento, composicion del dataset ni si Qwen2.5-Instruct paso por RLHF o DPO; esos datos corresponden a la model card original de Qwen y no se reproducen aqui.

La innovacion tecnica del paquete es el runtime Loom sobre AMD: ejecuta el GGUF con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) o con presupuesto explicito (`--memory_bytes=15000000000`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib` para gfx1201 16 GB), y permite espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), que es la configuracion usada en las mediciones. El benchmark indica que no hay decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat, servida via `/v1/chat/completions`.
- Razonamiento, codigo y matematicas: capacidades heredadas de Qwen2.5-7B-Instruct (no se detallan en la ficha del paquete).
- Contexto largo de hasta 32.768 tokens, con rendimiento medido en prefill y decode a 32k.
- Servicio concurrente: el benchmark incluye una fila de 4 streams agregados (valor no registrado).
- Capacidades multilingues: no detalladas en la informacion proporcionada.
- Tool calling / function calling y modo agente: no documentados en esta ficha; dependen del modelo base, no del paquete.
- Vision y audio: no soportados (modelo solo texto).

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: servir el modelo con `loom-serve` y consumirlo por HTTP desde una aplicacion de chat; el contexto de 32k permite conversaciones largas con historial extenso.
- Procesamiento de documentos de hasta 32k tokens en hardware consumer AMD: el prefill medido (850-1.246 tok/s segun longitud) hace viable resumir o extraer informacion de documentos largos en una GPU integrada.
- Inferencia en estaciones de trabajo con RX 9070 XT / RX 9070 de 16 GB: el preset `chat-16gb` con presupuesto de 15 GB encaja en tarjetas de 16 GB sin depender de CUDA.
- Prototipado de pipelines compatibles con OpenAI: la API `/v1/chat/completions` permite sustituir un endpoint remoto por uno local sin cambiar el cliente.
- Evaluacion comparativa de runtimes AMD: el paquete incluye mediciones frente a llama.cpp ROCm, util para decidir motor de inferencia en flotas AMD.
- Despliegue air-gapped: al ser un paquete autocontenido con licencia MIT y pesos GGUF, puede instalarse con `loom-fetch` en entornos sin acceso a servicios en la nube.
- Servicio multi-cliente moderado: el benchmark contempla 4 streams concurrentes, adecuado para equipos pequenos que comparten una unica GPU.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151), AMD DevLab Dispatch, limite de potencia 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1408` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 46,5 | +0 % |
| Decode tok/s, contexto 2k | 43,7 | +0 % |
| Decode tok/s, contexto 32k | 27,3 | +26 % |
| Prefill tok/s, documento 1k | 1.246,3 | -12 % |
| Prefill tok/s, documento 2k | 1.232,2 | -13 % |
| Prefill tok/s, documento 8k | 1.109,2 | -14 % |
| Prefill tok/s, documento 16k | 1.011,4 | -12 % |
| Prefill tok/s, documento 32k | 850,2 | -9 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplica | No aplica |

Notas de metodologia: margen dentro de +-3 % se considera empate; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa y preset del paquete; sin barrido de ajuste en ninguno de los dos motores. Medicion del 2026-12-15 en runner X2-LA03-S02-D04, Linux, hrx-loom `loom-serve` de loom-port `40c6eb6cf9`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset `chat-16gb` fija un presupuesto de servicio de 15.000.000.000 bytes (unos 14 GB) para GPU gfx1201 de 16 GB; el preset de Strix Halo usa memoria unificada de la APU.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon gfx1201 16 GB (RX 9070 XT, RX 9070).
- GPU NVIDIA: no soportadas por este paquete (runtime Loom sobre ROCm/AMD).
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-7B-Instruct-loom`), con la salvedad de que las versiones publicadas aun no sirven estos programas y hay que compilar `loom-serve` desde el commit de loom-port indicado.
- Throughput estimado: 46,5 tok/s de decode en prompt corto y 27,3 tok/s a 32k de contexto en Strix Halo; prefill de 850-1.246 tok/s segun longitud del documento.
- Latencia: no se publican cifras de latencia extremo a extremo; solo throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct (este paquete, GGUF Q4_K_M sobre Loom) | 7,6B denso | 32.768 | MIT | Paquete `.loom` para AMD gfx1151 y gfx1201 16 GB |
| Qwen2.5-7B-Instruct GGUF (bartowski, via llama.cpp) | 7,6B denso | 32.768 | MIT | GGUF generico, multiplataforma (CPU, CUDA, ROCm, Metal) |
| Qwen2.5-7B-Instruct original (safetensors) | 7,6B denso | 32.768 | MIT | Pesos completos en BF16 para vLLM, TGI, transformers |

El paquete Loom se diferencia de las otras distribuciones del mismo modelo en el motor de ejecucion y el hardware objetivo, no en calidad: en Strix Halo empata en decode a contexto corto y 2k con llama.cpp ROCm (+0 %) y gana un 26 % a 32k, pero pierde entre un 9 % y un 14 % en prefill. No hay datos de comparacion frente a modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `40c6eb6cf9` sobre ROCm/hrx-system `4804a0259e`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos sin recompilar `loom-serve` desde ese commit.
- Restriccion de hardware: solo funciona en AMD Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay soporte CUDA ni de otras GPU en este paquete.
- Cuantizacion unica Q4_K_M: no se ofrecen variantes Q8, Q5 o BF16 en este repositorio, lo que limita el techo de calidad frente a los pesos originales.
- Riesgo de alucinacion y sesgos: inherentes a Qwen2.5-7B-Instruct; la ficha del paquete no documenta evaluaciones de sesgo ni de seguridad.
- Idiomas: no se detalla la cobertura linguistica en la informacion proporcionada; conviene verificar el comportamiento en castellano antes de produccion.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que no se aprovechan esas tecnicas.
- Mediciones con espera activa (`completion_spin_ns=4294967295`): consume CPU mientras hay trabajo en GPU; en despliegues con CPU compartida puede afectar a otros procesos.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Qwen2.5-7B-Instruct debe verificarse en su model card original por si hubiera condiciones adicionales no reflejadas aqui.
- El benchmark no incluye metricas de calidad (MMLU, HumanEval, GSM8K); el rendimiento publicado es solo de throughput.

## Enlaces

- Repositorio del paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-7B-Instruct-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49466700164
